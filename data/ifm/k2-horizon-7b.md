# IFM/K2-Horizon-7B

## Resumen

K2-Horizon-7B es un modelo de lenguaje de tipo decoder-only denso desarrollado por IFM, presentado como el miembro intermedio de la familia K2-Horizon. Con un nucleo de 7B parametros (6,9B sin contar embeddings de entrada y cabeza de salida; 9,0B contando todas las capas), esta disenado como una linea base densa evaluada en tareas de agentes, programacion, contexto largo y razonamiento. Su rasgo diferencial es una ventana de contexto nativa de 524.288 tokens (512K), extendida durante la fase de midtraining.

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0 y acompana el lanzamiento con recursos de entrenamiento y evaluacion completamente publicos: codigo de entrenamiento (xllm), codigo de evaluacion (Eval360), navegador de datos (DATA_NAVIGATOR) y los datasets utilizados (TxT360-v2, Code-Reasoning, Math-Reasoning y Pretrain-Behaviors). Tambien se publican checkpoints intermedios para estudiar la evolucion de capacidades a lo largo del entrenamiento, y adaptadores de difusion (K2-Horizon-7B-Uno) orientados a acelerar la inferencia.

Su relevancia actual radica en combinar un tamano manejable en GPU de consumo con un contexto excepcionalmente largo y un rendimiento competitivo en benchmarks de ingenieria de software y matematicas de competicion, todo ello con transparencia total sobre datos y receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (clase k2_horizon) |
| Parametros totales | 9,0B (incluyendo embeddings de entrada y LM head); 6,9B sin esas capas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

K2-Horizon-7B es un transformer decoder-only denso con un nucleo de 7B parametros. La longitud de contexto se amplia a 512K tokens durante la fase de midtraining, y todos los checkpoints posteriores al final de esa fase soportan la ventana completa. El modelo emplea codigo personalizado (`custom_code`) dentro de la libreria transformers, lo que implica que la carga requiere confiar en implementaciones remotas del repositorio.

El entrenamiento se apoya en cuatro conjuntos de datos publicos de IFM: TxT360-v2 (pretraining general), Code-Reasoning, Math-Reasoning y Pretrain-Behaviors. La receta completa, el codigo de entrenamiento (xllm) y el codigo de evaluacion (Eval360) estan disponibles en GitHub. Se publican checkpoints intermedios para permitir el estudio de la evolucion de capacidades. Existe ademas una variante con adaptadores de difusion (K2-Horizon-7B-Uno) para acelerar la inferencia. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico avanzado, incluyendo matematicas de competicion (HMMT Feb 2026: 77,8).
- Ingenieria de software y resolucion de issues en repositorios reales (SWE-bench Verified: 72,4).
- Procesamiento de contexto largo gracias a su ventana nativa de 512K tokens.
- Capacidades agenticas y de razonamiento multi-paso, evaluadas en benchmarks agenticos segun la model card.
- Generacion de codigo y tareas de programacion evaluadas en benchmarks de coding.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto, el modelo puede ingerir bases de codigo extensas o multiples ficheros relacionados y responder preguntas sobre arquitectura, dependencias o bugs sin necesidad de fragmentar el contexto.
- Resolucion automatizada de issues en CI/CD: su rendimiento de 72,4 en SWE-bench Verified lo hace adecuado para pipelines que reciben un issue, localizan el codigo relevante y proponen un parche que se valida con tests.
- Asistentes de programacion en IDE: integrado via transformers con codigo personalizado, puede ofrecer autocompletado, explicaciones y refactorizaciones en entornos de desarrollo con contexto de proyecto amplio.
- Tutoria y resolucion de problemas matematicos: su puntuacion de 77,8 en HMMT Feb 2026 lo posiciona para aplicaciones educativas de matematicas de nivel competitivo, con generacion de soluciones paso a paso.
- Procesamiento de documentos largos: contratos, informes tecnicos o libros completos caben en una sola ventana de 512K tokens, permitiendo resumenes, extraccion de entidades y preguntas y respuestas sobre el documento integro.
- Investigacion sobre dinamica de entrenamiento: los checkpoints intermedios publicados permiten estudiar como emergen capacidades a lo largo del entrenamiento, util para equipos de investigacion en interpretabilidad y scaling.
- Despliegue en infraestructura limitada: al ser un modelo denso de 7B con licencia Apache 2.0, puede servirse en una unica GPU de consumo o profesional con cuantizacion, reduciendo costes frente a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | K2-Horizon-7B | Gemma 4-12B | Qwen3.5-9B | Granite 4.2-8B |
|---|---|---|---|---|
| HMMT Feb 2026 (matematicas de competicion) | 77,8 | 63,1 | 65,7 | 66,5 |
| SWE-bench Verified (ingenieria de software) | 72,4 | 30,6 | no disponible | 47,7 |

La model card menciona evaluaciones adicionales en benchmarks agenticos, de contexto largo y de razonamiento, pero los valores completos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un modelo denso de 9,0B parametros en FP16 requiere aproximadamente 18 GB de VRAM solo para pesos, mas memoria para KV cache, que con contexto de 512K puede ser muy elevada.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabria en A100 40/80 GB, H100 y GPUs profesionales con 24 GB o mas en cuantizacion.
- GPU de consumo: previsiblemente viable en RTX 4090 (24 GB) con cuantizacion de 8 bits o inferior; en GPUs de 16 GB requeriria cuantizacion agresiva (4 bits) y contextos reducidos.
- Opciones de despliegue: transformers con `custom_code` (soporte oficial); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible. Existe una variante con adaptadores de difusion (K2-Horizon-7B-Uno) para acelerar la inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HMMT Feb 2026 | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| K2-Horizon-7B | 9,0B (6,9B nucleo) | 512K | 77,8 | 72,4 | Apache 2.0 |
| Gemma 4-12B | 12B (aprox.) | no disponible | 63,1 | 30,6 | no disponible |
| Qwen3.5-9B | 9B (aprox.) | no disponible | 65,7 | no disponible | no disponible |
| Granite 4.2-8B | 8B (aprox.) | no disponible | 66,5 | 47,7 | no disponible |

K2-Horizon-7B supera a los tres modelos de referencia en los dos benchmarks con datos comparables, destacando especialmente en SWE-bench Verified (72,4 frente a 47,7 del siguiente mejor). La comparativa de contexto y licencia de los modelos de referencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El uso de `custom_code` en transformers implica ejecutar codigo remoto del repositorio; conviene auditar la implementacion antes de desplegar en produccion.
- El contexto de 512K incrementa significativamente el consumo de memoria KV cache; en GPUs de consumo sera necesario limitar la longitud efectiva o aplicar tecnicas de compresion.
- El tamano del repositorio (1260 GB) sugiere la inclusion de multiples checkpoints y artefactos; descargar el modelo completo puede ser inviable en entornos con almacenamiento limitado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero deben respetarse las obligaciones de atribucion.
- No se dispone de informacion sobre tool calling, modo de razonamiento explicito ni capacidades multimodales, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-7B
- Variante con adaptadores de difusion: https://huggingface.co/IFM/K2-Horizon-7B-Uno
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv): 2611.21003
