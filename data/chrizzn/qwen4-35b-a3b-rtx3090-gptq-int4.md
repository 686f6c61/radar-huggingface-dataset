# chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por Alibaba Qwen, con capacidades multimodales (image-text-to-text) y una ventana de contexto de 256k tokens. Esta ficha corresponde a la cuantizacion GPTQ INT4 realizada por el usuario chrizzn, disenada especificamente para ejecutarse en una unica GPU RTX 3090 de 24 GB de VRAM, manteniendo el contexto completo de 256k y el soporte de imagenes.

La cuantizacion emplea una tecnica poco habitual: los expertos enrutados se almacenan en INT4 asimetrico con grupo 128, aplicando GPTQ sobre entradas rotadas con bloques Hadamard de 128x128. Ademas, incorpora una tabla n-gram de 20.5B parametros en NVFP4 que reside en RAM del host y se usa para decodificacion especulativa mediante un modelo draft (Dflash2) convertido a INT8. El resultado es un checkpoint de 33.5 GB que cabe en una sola GPU consumer de gama alta.

La relevancia de esta ficha es practica: demuestra que un modelo MoE de ~48B parametros totales (con ~33B en expertos enrutados y ~3B activos por token) puede desplegarse en hardware de consumo con calidad cercana al BF16 original (KL de 0.060 y 92.9% de coincidencia en el token top frente al modelo base). No obstante, requiere un parche especifico en vLLM y no es compatible con motores de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con attention, Gated DeltaNet, shared experts, hyper-connections y vision tower; modelo base qwen4_moe |
| Parametros totales | 48.018.533.011 (segun safetensors); ~33.0B en expertos enrutados, 20.5B en tabla n-gram |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | GPTQ INT4 asimetrico (grupo 128) en expertos; INT8 per channel en attention, Gated DeltaNet y shared experts; INT8 per row en lm_head y embeddings; NVFP4 en tabla n-gram; BF16 en vision tower, routers y norms; draft model en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes hibridos: capas de attention, Gated DeltaNet (un mecanismo de estado recurrente lineal), expertos compartidos y hyper-connections. Incluye ademas un vision tower para entrada de imagenes, lo que habilita el pipeline image-text-to-text. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion principal de esta ficha es la receta de cuantizacion. Los expertos enrutados se cuantizan a INT4 con GPTQ sobre entradas previamente rotadas mediante bloques Hadamard de 128x128, lo que reduce el error de cuantizacion en comparacion con el redondeo INT4 simple (KL de 0.060 frente a 0.093). La calibracion uso 477k tokens. Adicionalmente, se incorpora una tabla n-gram de 20.5B parametros en NVFP4 (11.5 GB) que permanece en RAM del host y alimenta un esquema de decodificacion especulativa junto con un modelo draft Dflash2 en INT8. El checkpoint requiere un parche especifico (0008) en la imagen de vLLM; sin el, el motor puede cargar los pesos sin error pero producir respuestas incorrectas.

## Capacidades

- Generacion de texto en prosa, codigo, matematicas, JSON y texto agentico, con velocidades medidas en RTX 3090 de 225-235 tok/s (prosa), 370-378 tok/s (codigo), 375-383 tok/s (JSON) y 299-312 tok/s (texto agentico).
- Procesamiento de imagenes (image-text-to-text) gracias al vision tower conservado en BF16.
- Contexto largo de 256k tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa integrada mediante tabla n-gram en host RAM y modelo draft Dflash2 INT8.
- Soporte multi-usuario: 565 tok/s agregados con 8 usuarios concurrentes.
- Lectura de prompts a aproximadamente 5,500 tok/s.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion de trabajo con una sola RTX 3090: el checkpoint de 33.5 GB y la tabla n-gram en RAM permiten servir el modelo con contexto de 256k en hardware consumer, ideal para investigadores que no tienen acceso a A100/H100.
- Analisis de documentos largos: con 256k tokens de contexto, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada, leyendo prompts a ~5,500 tok/s.
- Asistencia de codigo en local: los 370-378 tok/s en generacion de codigo permiten integrar el modelo en un IDE o pipeline de CI/CD sin depender de APIs externas, con licencia Apache-2.0 que facilita el uso comercial.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Servicio multi-usuario en pequena escala: los 565 tok/s agregados con 8 usuarios concurrentes lo hacen viable para equipos pequenos que necesiten un endpoint OpenAI-compatible en port 8000.
- Generacion de JSON estructurado: los 375-383 tok/s en JSON y la calidad medida (KL 0.060) lo hacen adecuado para extraccion de datos y pipelines de automatizacion.
- Experimentacion con decodificacion especulativa: la receta incluye tabla n-gram y draft model, sirviendo como referencia para investigar tecnicas de aceleracion en hardware consumer.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 original, medida sobre 40k tokens de prosa, codigo, matematicas, chat y JSON en cada posicion:

| Metrica | Este checkpoint | Redondeo INT4 simple | EXL3 4.17 bpw (turboderp) | Mia-AiLab EXL3-24GB |
|---|---|---|---|---|
| KL divergence | 0.060 | 0.093 | 0.051 | 0.047 |
| Coincidencia token top | 92.9% | 91.1% | 92.8% | 93.5% |

Rendimiento en RTX 3090 a 370 W, prompts no vistos, una peticion:

| Tarea | Throughput (tok/s) |
|---|---|
| Prosa | 225-235 |
| Codigo | 370-378 |
| JSON | 375-383 |
| Texto agentico | 299-312 |
| Lectura de prompts | ~5,500 |
| 8 usuarios concurrentes (agregado) | 565 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GB (una RTX 3090); el checkpoint ocupa 33.5 GB en disco pero los pesos cuantizados caben en 24 GB de VRAM.
- RAM del sistema: 32 GB, de los cuales 11.5 GB estan fijados para la tabla n-gram.
- Disco: aproximadamente 34 GB.
- GPU recomendadas: RTX 3090 (objetivo principal de la receta). Otras GPUs con >=24 GB de VRAM podrian funcionar, pero no estan validadas en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3090 (y potencialmente en RTX 4090 con 24 GB, no confirmado).
- Opciones de despliegue: exclusivamente la imagen parcheada de vLLM de la receta (patch 0008) mediante Docker Compose. Transformers, vLLM estandar, SGLang, llama.cpp y ExLlama no son compatibles.
- Latencia y throughput: 225-383 tok/s segun tarea en una peticion; ~5,500 tok/s de lectura de prompts; 565 tok/s agregados con 8 usuarios. Primer arranque del contenedor: 6-8 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B GPTQ INT4) | 48.0B totales | 256k | Apache-2.0 | Hugging Face, requiere vLLM parcheado | KL 0.060, 92.9% top token; 24 GB VRAM |
| Qwen/Qwen4-35B-A3B (BF16 original) | 48.0B totales | 256k | Apache-2.0 | Hugging Face | Referencia de calidad; requiere mucho mas VRAM |
| EXL3 4.17 bpw (turboderp) | no disponible | no disponible | no disponible | no disponible | KL 0.051, 92.8% top token |
| Mia-AiLab EXL3-24GB | no disponible | no disponible | no disponible | no disponible | KL 0.047, 93.5% top token |

Las alternativas EXL3 muestran mejor fidelidad (KL mas bajo y mayor coincidencia de token top) pero no se dispone de datos sobre su contexto maximo, licencia ni requisitos de despliegue en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente la imagen de vLLM parcheada (patch 0008) de la receta; otros motores pueden cargar los pesos sin error y producir respuestas incorrectas.
- No es lossless: donde el modelo original tiene mas del 90% de confianza, el token top cambia en el 0.26% de las posiciones.
- La tabla n-gram de 20.5B parametros consume 11.5 GB de RAM fijada en el host, lo que limita el despliegue a sistemas con al menos 32 GB de RAM.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; no cuantificado en la informacion disponible.
- Limitaciones de idioma: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el draft model deben respetar sus propias licencias (ambas Apache-2.0 segun la model card).
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La receta esta atada a una RTX 3090; el rendimiento en otras GPUs no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/chrizzn/Qwen4-35B-A3B-RTX3090-GPTQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de la receta: https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
