# localhost-pl/Bocian-35B-A3B

## Resumen

Bocian-35B-A3B (version Bocian S 1.01) es un ajuste fino del modelo Qwen/Qwen4-35B-A3B orientado al idioma polaco y al uso de herramientas (tool calling) en flujos de agentes. Lo desarrolla Bartosz Ferenc dentro del proyecto localhost.pl, y se distribuye bajo licencia Apache-2.0. El modelo parte de una arquitectura MoE (mixture of experts) de Qwen4 con 35B de parametros totales y A3B de parametros activos, y se ha entrenado y publicado directamente en formato NVFP4 (W4A4), lo que lo hace especialmente interesante para despliegues en GPU NVIDIA con SGLang.

La relevancia actual del modelo radica en que cubre un nicho poco atendido: modelos de agentes y tool calling con buen rendimiento en polaco, no solo en ingles. Incluye modos de razonamiento configurables (niveles low, high y xhigh, ademas de modo sin pensamiento) y una version 1.01 que corrige problemas de cierre del bloque de razonamiento y reduce las fugas de caracteres chinos en respuestas en polaco mediante el ajuste directo de los pesos de la capa de salida.

El autor publica tambien una variante GGUF para Apple Silicon (llama.cpp) y un informe de resultados y metodologia en su web, lo que facilita la evaluacion y el despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 35B (segun el nombre del modelo y el modelo base Qwen4-35B-A3B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo) |
| Longitud de contexto | 32.768 tokens (probado hasta 32k; el ejemplo de SGLang usa `--context-length 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A4), 8-bit, compressed-tensors; existe variante GGUF para llama.cpp |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4, compressed-tensors); GGUF en el repo Bocian-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B de parametros totales y aproximadamente 3B activos por token. El ajuste fino se realizo a partir del punto de partida NVFP4 de kenwaylabs/Qwen4-35B-A3B-NVFP4, y los pesos finales se mantienen en NVFP4 (W4A4), el formato en el que el modelo fue entrenado. Segun la model card, el modelo requiere cuantizacion de activaciones A4: ejecutado sin ella (por ejemplo, en BF16) produce texto defectuoso.

El autor indica que en la version 1.0 sustituyo los expertos chinos por expertos polacos, y en la 1.01 realizo un reentrenamiento adicional en todos los modos de pensamiento para corregir el cierre del bloque de razonamiento, ademas de reducir los pesos de todos los tokens del alfabeto chino en la capa de salida. Este ultimo cambio esta en los propios pesos, por lo que funciona en cualquier motor de inferencia. No se publican datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto en polaco e ingles, con enfasis en calidad en polaco.
- Razonamiento con modos de esfuerzo configurables: `reasoning_effort` con niveles `low`, `high` (por defecto) y `xhigh`, y modo sin pensamiento (`enable_thinking: false`).
- Tool calling y function calling, con parsers especificos para Qwen4 en SGLang (`--tool-call-parser qwen4`).
- Uso en agentes y razonamiento multi-paso, con soporte para el parser de razonamiento (`--reasoning-parser qwen4`).
- Capacidades multilingues limitadas a polaco e ingles; el modelo puede escribir en chino si se le solicita, aunque se han reducido los pesos de los tokens chinos para evitar fugas.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en polaco: el modelo gestiona conversaciones multi-turno con hasta 32k tokens de contexto y puede invocar herramientas (consultas a bases de datos, gestion de pedidos) mediante tool calling, con el modo de pensamiento activado para tareas complejas.
- Agentes de automatizacion de tareas: integrado en pipelines con SGLang y la API compatible con OpenAI, el modelo puede planificar y ejecutar llamadas a herramientas en varios pasos, con niveles de razonamiento ajustables segun la complejidad.
- Asistentes de codigo y desarrollo en entornos polacos: soporta tool calling para integrarse en flujos de CI/CD o editores, generando y revisando codigo con instrucciones en polaco.
- Extraccion estructurada de informacion: el modo sin pensamiento permite respuestas rapidas y de baja latencia para clasificacion, extraccion de entidades o resumen de documentos en polaco.
- Chatbots de soporte tecnico con acceso a fuentes: el modelo puede combinarse con recuperacion (RAG) para reducir alucinaciones, ya que el autor advierte de que puede dar informacion falsa y recomienda verificar o dar acceso a fuentes.
- Despliegue en Apple Silicon: mediante la variante GGUF y llama.cpp, el modelo puede ejecutarse en equipos Mac para prototipado y uso local.
- Evaluacion de agentes en polaco: util como modelo de referencia para benchmarks de tool calling y agentes en polaco (BFCL-PL, tau2-bench PL).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (comparativa entre versiones 1.0 y 1.01):

| Test | 1.0 | 1.01 |
|---|---|---|
| tau2-bench PL (con pensamiento, media de 3 dominios) | 0,633 | 0,640 |
| Alucinacion ante preguntas sobre cosas inexistentes | 31% | 12% (con pensamiento: 0%) |
| BFCL-PL simple / multiple / irrelevance | 89,8 / 91,5 / 87,5 | 90,3 / 93,5 / 90,0 |
| Open PL LLM Leaderboard | 68,39 | 68,32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 66,5 GB en safetensors NVFP4, por lo que se requiere una GPU con memoria suficiente para cargar los pesos y las activaciones en A4.
- GPU recomendadas: el autor indica que la ruta principal es GPU NVIDIA con SGLang (imagen `lmsysorg/sglang:qwen4`); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el requisito de cuantizacion de activaciones A4 y el tamano del repo sugieren GPUs de gama alta o profesional.
- Opciones de despliegue: SGLang (recomendado, con parsers `qwen4` para tool calling y razonamiento, `--trust-remote-code`, `--mem-fraction-static 0.8`), y llama.cpp mediante la variante GGUF para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bocian-35B-A3B (1.01) | 35B totales / ~3B activos (MoE) | 32k | tau2-bench PL 0,640; BFCL-PL simple 90,3; Open PL LLM Leaderboard 68,32 | Apache-2.0 | Hugging Face (safetensors NVFP4 y GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kenwaylabs/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede generar informacion falsa; el autor recomienda verificar las respuestas o proporcionar acceso a fuentes.
- Solo se ha probado con texto y contexto de hasta 32.000 tokens.
- Requiere cuantizacion de activaciones A4 (NVFP4 W4A4); ejecutado en BF16 u otros formatos produce texto defectuoso.
- Idiomas soportados limitados a polaco e ingles; puede haber fugas de caracteres chinos, aunque se han mitigado en la version 1.01.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad y la evaluacion de sesgos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y del punto de partida NVFP4 (ambos Apache-2.0).
- El recuento de parametros del repositorio no esta verificado; el tamano de 35B/A3B proviene del nombre del modelo y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Variante GGUF: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Punto de partida NVFP4: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Informe y metodologia: https://localhost.pl/raport
- Repositorio GitHub: https://github.com/localhost-pl-ai-lab/bocian
- Web del autor: https://localhost.pl
