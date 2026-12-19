# IFM/K2-Horizon-7B-FP8

## Resumen

K2-Horizon-7B-FP8 es la version cuantizada a FP8 de K2-Horizon-7B, un modelo denso de tipo decoder-only desarrollado por IFM. Se trata de una cuantizacion de pesos y activaciones a FP8 sobre el modelo base en BF16, pensada para reducir la huella de memoria y acelerar la inferencia en hardware con soporte FP8 sin degradar de forma apreciable las evaluaciones del autor.

El modelo base pertenece a la familia K2-Horizon como miembro denso de tamano medio. Segun la model card, cuenta con 6.9B parametros excluyendo embeddings de entrada y la cabeza LM, y 9.0B incluyendolos (el metadato del Hub reporta 8.999.178.240 parametros de pesos completos). Su rasgo mas destacado es una ventana de contexto nativa de 524.288 tokens (512K), ampliada durante la fase de midtraining.

La relevancia de esta variante FP8 reside en que permite desplegar un modelo de 7B con contexto de 512K en infraestructura mas modesta que la requerida por el checkpoint BF16, manteniendo un rendimiento declarado muy cercano al original. La licencia Apache 2.0 y la publicacion de datos, receta de entrenamiento y codigo de evaluacion lo hacen especialmente interesante para investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia k2_horizon) |
| Parametros totales | 9.0B con embeddings y LM head; 6.9B sin ellos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | FP8 (pesos estaticos, escalas por bloque 128x128; activaciones dinamicas, escalas por grupo 1x128 en la dimension de canal de entrada); todas las capas lineales excepto `lm_head` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

K2-Horizon-7B es un modelo denso decoder-only de 7B parametros de nucleo con ventana de contexto nativa de 524.288 tokens. La extension de contexto se realizo durante la fase de midtraining, y segun la model card todos los checkpoints desde el final de esa fase soportan la ventana completa. El autor publica checkpoints intermedios para permitir el estudio de la evolucion de capacidades a lo largo del entrenamiento.

Los datasets declarados en los metadatos son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, lo que indica un entrenamiento con componentes especificos de codigo, razonamiento matematico y comportamientos de pretraining. No se dispone en la informacion proporcionada del numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion FP8 de esta variante aplica pesos estaticos con una escala por bloque de 128x128 y activaciones dinamicas con una escala por grupo de 1x128 a lo largo de la dimension de canal de entrada, excluyendo `lm_head`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas de competicion (evaluado en HMMT Feb 2026).
- Generacion y resolucion de codigo en tareas de ingenieria de software (evaluado en SWE-bench Verified).
- Capacidades agenticas y de razonamiento multi-paso, segun la evaluacion declarada en benchmarks agenticos.
- Manejo de contexto largo gracias a la ventana nativa de 512K tokens.
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto, el modelo puede ingerir codebases extensos o multiples ficheros de un proyecto para tareas de revision, refactorizacion o respuesta a preguntas sobre el codigo sin trocear el contexto.
- Resolucion de incidencias de software: su rendimiento declarado en SWE-bench Verified (70.6) lo hace adecuado para agentes que localizan y corrigen bugs en repositorios reales dentro de pipelines de desarrollo.
- Asistencia matematica avanzada: con 73.3 en HMMT Feb 2026, puede emplearse en tutoria o generacion de soluciones paso a paso para problemas de competicion y matematicas de nivel avanzado.
- Procesamiento de documentos largos: contratos, informes tecnicos o expedientes de cientos de miles de tokens pueden analizarse en una sola pasada gracias a la ventana de 512K.
- Despliegue en hardware con FP8: al reducir la huella de memoria respecto al BF16, es apto para servir inferencia en GPUs con soporte FP8 (por ejemplo, H100 o L40S) en entornos de produccion con restricciones de VRAM.
- Investigacion reproducible sobre entrenamiento: la publicacion de checkpoints intermedios, datos y codigo de entrenamiento y evaluacion permite estudiar la evolucion de capacidades y reproducir resultados en entornos academicos.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como componente de revision automatica o generacion de parches en flujos de integracion continua, aunque el soporte de tool calling no esta confirmado en la informacion disponible.

## Benchmarks y rendimiento

Resultados declarados en la model card (modelo base K2-Horizon-7B; la variante FP8 se declara cercana al BF16 en las evaluaciones del autor):

| Benchmark | K2-Horizon-7B | Gemma 4-12B | Qwen3.5-9B | Granite 4.2-8B |
|---|---|---|---|---|
| HMMT Feb 2026 (matematicas de competicion) | 73.3 | 63.1 | 65.7 | 66.5 |
| SWE-bench Verified (ingenieria de software) | 70.6 | no disponible | no disponible | no disponible |

La model card menciona ademas evaluaciones en benchmarks agenticos, de codigo, de contexto largo y de razonamiento, pero en la informacion proporcionada solo se incluyen los dos resultados de la tabla anterior. No se han publicado en la informacion disponible resultados numericos adicionales ni la comparativa completa de la figura del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11.1 GB en safetensors FP8 (incluyendo tensores de escala); en la practica se requiere margen adicional para la cache KV, que con 512K tokens de contexto puede ser muy elevada y dominar el consumo de memoria.
- GPU recomendadas: GPUs con soporte nativo FP8 como H100, H200 o L40S para aprovechar la aceleracion; en GPUs sin FP8 (A100, RTX 4090) la cuantizacion puede ejecutarse con de-cuantizacion, con menor ventaja de rendimiento.
- Cabe en GPU de consumo: si, en GPUs con 16-24 GB de VRAM para contextos moderados; para contextos cercanos a 512K la cache KV excede la capacidad de GPUs de consumo.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`); no se confirma en la informacion disponible soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint FP8 con compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor afirma que la version FP8 permite inferencia mas rapida en hardware compatible con FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HMMT Feb 2026 | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| K2-Horizon-7B-FP8 | 9.0B (6.9B sin embeddings/LM head) | 512K | 73.3 | 70.6 | Apache 2.0 | Hugging Face (IFM) |
| Gemma 4-12B | no disponible | no disponible | 63.1 | no disponible | no disponible | no disponible |
| Qwen3.5-9B | no disponible | no disponible | 65.7 | no disponible | no disponible | no disponible |
| Granite 4.2-8B | no disponible | no disponible | 66.5 | no disponible | no disponible | no disponible |

Los modelos de referencia aparecen en la model card del autor con los resultados mostrados; no se dispone en la informacion proporcionada de sus especificaciones completas de parametros, contexto o licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas de alucinacion.
- La cuantizacion FP8 introduce una perdida potencial de precision frente al BF16; el autor afirma que el rendimiento es cercano, pero no se publican diferencias numericas detalladas por benchmark.
- El contexto de 512K implica un consumo de cache KV muy alto, lo que puede limitar el despliegue en GPUs de consumo para contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los datasets de entrenamiento declarados.
- El soporte de tool calling, function calling y comportamiento agentico no esta confirmado explicitamente en la informacion disponible.
- El numero de parametros del sidebar de Hugging Face no coincide con el conteo real del modelo porque los tensores cuantizados van empaquetados con tensores de escala adicionales.
- El modelo usa `custom_code`, por lo que la carga requiere `trust_remote_code` y revision del codigo personalizado antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-7B-FP8
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper: arxiv:2611.21003 (referenciado en los metadatos del Hub)
