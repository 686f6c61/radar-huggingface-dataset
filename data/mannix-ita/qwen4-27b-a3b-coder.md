# ManniX-ITA/Qwen4-27B-A3B-Coder

## Resumen

Qwen4-27B-A3B-Coder es una version podada (pruned) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario ManniX-ITA. El autor elimina 64 de los 256 expertos enrutados de cada capa (conserva 192), seleccionandolos para preservar sobre todo el uso de herramientas en modo agente y la generacion de codigo. El resultado es un checkpoint BF16 de 27,0B de parametros en el nucleo de texto (frente a 35,0B del original), con unos 3B de parametros activos por token, sin ningun entrenamiento adicional: todos los pesos conservados son identicos bit a bit al modelo base.

La relevancia de esta ficha es doble. Por un lado, muestra una tecnica de reduccion de coste de inferencia en modelos MoE mediante poda de expertos sin reentrenamiento. Por otro, documenta de forma inusualmente transparente el compromiso (trade-off) entre dominios: se gana eficiencia y se mantiene el rendimiento en codigo y agentes, pero se degradan ciencia, chat general y multilingue. El modelo conserva la torre de vision y la tabla de embeddings n-gram del original, por lo que sigue siendo un modelo image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de vision y cabeza MTP (draft) para decodificacion especulativa |
| Parametros totales | 48.563.497.619 (metadatos del Hub); nucleo de texto 26,98B; tabla de embeddings n-gram 20,48B; cabeza draft 0,66B |
| Parametros activos | Aproximadamente 3B por token (sin cambios respecto al original) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles publicados por el autor; el autor indica que deja las escaleras GGUF a los cuantizadores habituales |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (checkpoint de 97,1 GB; repositorio de 97,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado por poda del Qwen4-35B-A3B. En cada capa se eliminan 64 de los 256 expertos enrutados, quedando 192. Los pesos de los expertos enrutados pasan de 32,21B a 24,16B, y el nucleo de texto (bloques, embedding y cabeza) de 35,04B a 26,98B. La cabeza draft (MTP) se poda del mismo modo y baja de 0,86B a 0,66B. La tabla de embeddings n-gram (20,48B) y la torre de vision se mantienen sin cambios, igual que la plantilla de chat.

No hubo entrenamiento ni ajuste fino: los routers y los tensores de expertos se recortan y el resto de tensores permanece intacto, segun el autor verificado tensor a tensor. La seleccion de expertos se optimizo para mantener el uso de herramientas en modo agente y la generacion de codigo. El autor advierte que la perdida de held-out es la medida que discrimina entre distintas podas de 192 expertos, mientras que los benchmarks de codigo no separan de forma fiable unas podas de otras (HumanEval+ vario entre 90,2 % y 94,5 % en doce selecciones sin relacion con la perdida).

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activado por defecto y etiquetas think en la plantilla de chat original.
- Generacion de codigo en multiples lenguajes (Python, Rust, Java, JavaScript, entre otros), evaluado con HumanEval+ y MultiPL-E.
- Uso de herramientas (tool calling) y sesiones agente multi-paso, dominio prioritario de la poda.
- Capacidades de vision: entrada image-text-to-text con la torre de vision original (graficos, documentos, texto en escena, fotos, capturas de UI, paginas web).
- Capacidades multilingues limitadas a ingles y chino, con degradacion medida en el dominio multilingue.
- Decodificacion especulativa mediante cabeza draft (MTP) podada.
- Razonamiento matematico y respuesta a preguntas de ciencia, ambos con degradacion respecto al original.

## Casos de uso

- Agente de programacion autonomo: el modelo conserva el comportamiento de tool calling y sesiones agente del original (perdida de held-out +0,016 en agentic sessions), por lo que es adecuado para bucles de edicion de codigo, ejecucion de comandos y uso de APIs en pipelines de desarrollo.
- Generacion de codigo en produccion: con HumanEval+ de 90,2 % y MultiPL-E de 85,0 %, puede integrarse en asistentes de autocompletado o revision de codigo donde se priorice el coste de inferencia (27B en lugar de 35B) frente a una perdida marginal de precision.
- Extraccion y analisis de documentos con vision: la torre de vision se mantiene intacta y el modelo acerto 8/8 en documentos y 8/8 en texto en escena en la comprobacion del autor, lo que lo hace util para procesar facturas, formularios y capturas de pantalla.
- Atencion al cliente con tool calling: el modelo soporta conversaciones con llamadas a funciones (perdida +0,069 en tool-calling conversations), adecuado para bots que consultan bases de datos o sistemas de ticketing.
- Despliegue en entornos con VRAM limitada: al reducir el checkpoint BF16 de 113,6 GB a 97,1 GB y mantener ~3B activos, permite servir el modelo en configuraciones de GPU donde el original de 35B no cabe con la misma holgura.
- Evaluacion e investigacion sobre poda de expertos MoE: el modelo sirve como referencia reproducible para estudiar el compromiso entre eficiencia y calidad por dominio, con datos de perdida held-out publicados por el autor.
- Tareas de vision en escena y UI: con 24/24 respuestas correctas en fotos, capturas de UI y paginas web, es viable para agentes que interpretan interfaces graficas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre pesos BF16, con vLLM y decodificacion greedy. HumanEval+ con thinking activado; MultiPL-E con thinking desactivado; codigo ejecutado con limite de 30 s por problema. Loop screen: 128 prompts multilingues y de chat, thinking activado, sampler del original (temperatura 1,0, top-p 0,95, top-k 20), tres semillas, hasta 12.000 tokens.

| Modelo | HumanEval+ (164) | MultiPL-E 100 (Rust / Java / JS) | Bucles en 3 x 128 |
|---|---:|---:|---:|
| Qwen4-35B-A3B (original) | 92,7 % | 86,3 % (77 / 88 / 94) | 0 |
| Qwen4-27B-A3B-Coder | 90,2 % | 85,0 % (78 / 87 / 90) | 1 |

Perdida held-out por dominio (incremento en nats por token generado sobre el original, 722 secuencias, 3,6M tokens):

| Dominio | Perdida del original | Incremento de este modelo |
|---|---:|---:|
| Sesiones agente (tool use) | 0,333 | +0,016 |
| Codigo (7 lenguajes + Python) | 0,383 | +0,029 |
| Conversaciones con tool calling | 0,352 | +0,069 |
| Matematicas | 0,299 | +0,025 |
| Imagenes (graficos, documentos, UI, web, fotos, texto en escena) | 0,234 | +0,046 |
| Descripcion de fotos | 0,281 | +0,140 |
| Multilingue | 0,356 | +0,183 |
| Chat general | 0,408 / 0,512 | +0,359 / +0,354 |
| Preguntas de ciencia | 0,241 | +0,453 |

Comprobacion de vision (48 prompts de imagen con referencia, thinking activado): graficos 6/8, documentos 8/8, texto en escena 8/8, fotos/UI/web 24/24, identico o mejor que el original en todas las categorias.

Comparativa con otras podas de 192 expertos del mismo modelo base (selecciones de expertos aplicadas por el autor sobre los pesos BF16 originales, no los archivos publicados por terceros):

| Seleccion de expertos | Agente | Codigo | Multilingue | Imagenes | Total | HumanEval+ | MultiPL-E 100 | Bucles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este modelo | +0,016 | +0,029 | +0,183 | +0,046 | +0,158 | 90,2 % | 85,0 % | 1 |
| swarmagents (REAP, 192) | +0,025 | +0,057 | +0,373 | +0,289 | +0,219 | 92,1 % | 85,7 % | 2 |
| mchen04 (REAP, 192) | +0,052 | +0,116 | +0,555 | +0,301 | +0,224 | 92,1 % | 81,7 % | 4 |
| yanauto (REAP, 192) | +0,059 | +0,100 | +1,025 | +0,481 | +0,309 | 93,3 % | 82,3 % | 4 |
| Original, 256 expertos | 0 | 0 | 0 | 0 | 0 | 92,7 % | 86,3 % | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 97,1 GB, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) para servirlo en BF16. Con cuantizacion a 8 bits el peso rondaria los 48-50 GB (cabe en una A100 80 GB); a 4 bits, unos 25-27 GB (cabe en una RTX 4090 de 24 GB solo con margen muy ajustado o en una A6000/L40S). No hay cuantizaciones publicadas por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para cuantizado, L40S, A6000 o RTX 4090 con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits y contexto moderado; en BF16 no cabe.
- Opciones de despliegue: vLLM (usado por el autor para los benchmarks), transformers; el autor deja las escaleras GGUF a cuantizadores externos (llama.cpp/Ollama serian viables una vez generados los GGUF).
- Latencia y throughput: no disponibles. Al mantener ~3B de parametros activos por token, el coste computacional por token es similar al del original, pero el peso total a cargar en memoria es un 14,5 % menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder (este) | 27,0B nucleo, ~3B activos | No disponible | HumanEval+ 90,2 %, MultiPL-E 85,0 % | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B (original) | 35,0B nucleo, ~3B activos | No disponible | HumanEval+ 92,7 %, MultiPL-E 86,3 % | Apache 2.0 | Hugging Face, BF16 |
| swarmagents/Qwen4-35B-A3B-Bonsai-GGUF (REAP 192) | 192 expertos | No disponible | HumanEval+ 92,1 %, MultiPL-E 85,7 % | No disponible | Hugging Face, GGUF |
| mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX | 192 expertos | No disponible | HumanEval+ 92,1 %, MultiPL-E 81,7 % | No disponible | Hugging Face, MLX 8 bits |
| yanauto/Qwen4-27B-A3B-Heretic-REAP-GGUF | 192 expertos | No disponible | HumanEval+ 93,3 %, MultiPL-E 82,3 % | No disponible | Hugging Face, GGUF (base abliterada) |

Nota: las cifras de las tres podas de terceros corresponden a sus selecciones de expertos aplicadas por el autor sobre los pesos BF16 originales, no a sus archivos publicados.

## Limitaciones y advertencias

- Degradacion notable en ciencia (+0,453 de perdida held-out) y chat general (+0,354 a +0,359): no es adecuado para tareas de conocimiento cientifico o conversacion general de alta calidad.
- Degradacion en multilingue (+0,183) y descripcion de fotos (+0,140), pese a que el multilingue se protegio deliberadamente.
- Idiomas limitados a ingles y chino; no hay soporte declarado de espanol.
- Riesgo de bucles en generacion larga: el loop screen registro 1 bucle en 3 x 128 prompts frente a 0 del original.
- HumanEval+ es el mas bajo de las cuatro podas comparadas (90,2 % frente a 92,1-93,3 %), aunque el autor advierte que las diferencias de pocos problemas no son una clasificacion fiable.
- No hay cuantizaciones oficiales publicadas; el despliegue en GPU de consumo depende de cuantizadores externos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y riesgos de alucinacion del Qwen4-35B-A3B original, no documentados en la informacion disponible.
- Longitud de contexto no disponible en la informacion proporcionada; debe consultarse la model card del modelo base.
- Las metricas de held-out provienen de datos generados por el propio modelo original, lo que favorece a la seleccion de expertos del autor en esas columnas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta de evaluacion: https://github.com/mann1x/omnimergekit
- Poda comparable (swarmagents): https://huggingface.co/swarmagents/Qwen4-35B-A3B-Bonsai-GGUF
- Poda comparable (mchen04): https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Poda comparable (yanauto): https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
