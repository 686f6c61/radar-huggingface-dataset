# exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ6e es una cuantizacion de 6 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez es un ajuste de Gemma 4 31B IT de Google con los rechazos (refusals) eliminados mediante Arbitrary-Rank Ablation de la herramienta Heretic. El resultado es un modelo denso de 31.273 millones de parametros con vision integrada, ventana de contexto de 256K tokens y comportamiento "uncensored" (respuestas sin negativas prefijadas), empaquetado en formato MLX para su uso en Apple Silicon.

La publicacion corre a cargo de exa-quants, un perfil especializado en cuantizaciones oQ (oMLX) de modelos abiertos. Esta variante concreta aplica cuantizacion mixta de 6 bits calibrada con imatrix sobre un dataset de codigo multilingue, manteniendo la torre de vision en BF16 y algunas capas sensibles en 8 bits, lo que reduce el peso en disco a 26,9 GB (25,0 GiB) frente a los aproximadamente 62 GB del modelo original en BF16.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 31B con vision y contexto muy largo en equipos Apple Silicon con memoria unificada de gama alta; por otro, ofrece una variante sin rechazos que resulta util para investigacion sobre alineamiento, evaluacion de sesgos y casos donde las negativas del modelo base interfieren con la tarea. La licencia declarada es Apache 2.0, heredada de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + vision), basado en Gemma 4 |
| Parametros totales | 31.273.088.876 (31,27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (6 bits mixto con imatrix); existen variantes oQ4e y oQ8e del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT, un transformer denso de 31B parametros con 60 capas y una torre de vision de 0,58B parametros que permite entrada image-text-to-text. La variante heretic-ara se genera aplicando Arbitrary-Rank Ablation sobre las capas 2 a 60 del modelo original, una tecnica que proyecta fuera del espacio de activaciones las direcciones asociadas a rechazos, reduciendo las negativas de 98/100 a 5/100 en un conjunto de 100 prompts daninos, con una divergencia KL de solo 0,012 respecto al original segun las mediciones del autor upstream sobre pesos BF16.

La cuantizacion oQ6e se realizo con oMLX v0.8.6rc1 usando calibracion imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). El esquema es mixto: MLP y atencion en 6 bits afines con grupo 64, con 2,08B y 0,98B parametros respectivamente retenidos a 8 bits (las proyecciones de atencion y MLP de 6 de las 60 capas, mas `k_proj` en 2 capas adicionales). La torre de vision se mantiene en BF16 salvo la proyeccion, que va a 6 bits. El resultado global es de 6,87 bits por peso.

No se dispone de informacion sobre el dataset de preentrenamiento original de Gemma 4, el numero de tokens, ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas, con modo de pensamiento opcional activado mediante la etiqueta think al inicio del system prompt (desactivado por defecto).
- Generacion de codigo, incluida la calibracion de la cuantizacion sobre un dataset de codigo multilingue.
- Vision: entrada de imagen y texto combinados (pipeline image-text-to-text), con torre de vision conservada en el cuantizado.
- Comportamiento uncensored: rechazos reducidos drasticamente frente al modelo base.
- Decodificacion especulativa compatible (DFlash) para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 25 GiB y puede ejecutarse con oMLX en equipos con memoria unificada de 32 GB o mas, ofreciendo conversaciones multi-turno con contexto muy largo sin depender de la nube.
- Analisis de documentos e imagenes combinados: gracias a la torre de vision y los 256K tokens de contexto, se puede introducir un PDF escaneado o capturas junto con instrucciones extensas y obtener resumenes o extraccion de datos.
- Generacion de codigo en flujos de desarrollo: la calibracion imatrix sobre codigo multilingue y el contexto largo permiten pasar repositorios o fragmentos amplios como referencia para autocompletado, refactorizacion o explicacion de codigo.
- Investigacion sobre alineamiento y seguridad: la variante heretic permite estudiar como cambia el comportamiento del modelo al eliminar rechazos, comparando respuestas con Gemma 4 31B IT original y midiendo divergencia.
- Evaluacion de sesgos y robustez: util para probar como responde un modelo sin negativas prefijadas ante prompts sensibles, como parte de auditorias internas.
- Razonamiento matematico asistido: el modo de pensamiento (etiqueta think) permite activar cadenas de razonamiento para problemas de varios pasos, con decodificacion especulativa DFlash para reducir latencia.
- Prototipado rapido en local: al estar en formato MLX y con variantes oQ4e/oQ8e, se puede ajustar el equilibrio precision/memoria segun el hardware disponible en el equipo del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas internas del proceso de ablacion y de velocidad:

| Metrica | Gemma 4 31B IT | Heretic ARA |
|---|---:|---:|
| Rechazos (100 prompts daninos) | 98 / 100 | 5 / 100 |
| Divergencia KL respecto al original | 0 | 0,012 |

| Configuracion de decodificacion (M3 Ultra, oMLX 0.8.6rc1) | tok/s | Aceleracion |
|---|---:|---:|
| Sin especulacion | 21 | 1,0x |
| Sin especulacion, KV cache sin comprimir | 23 | — |
| Drafter asistente de Google (VLM MTP) | 50 | 2,2x |
| DFlash, drafter BF16 | 57 | 2,7x |
| DFlash, drafter 8 bits | 51 | 2,4x |
| DFlash, drafter 6 bits | 48 | 2,25x |
| DFlash, drafter 4 bits | 49 | 2,35x |

## Requisitos de hardware

- VRAM/memoria estimada: 25,0 GiB en disco para los pesos oQ6e; se necesita memoria unificada suficiente para pesos mas cache KV (comprimible a 8 bits afines). En la practica, un equipo con 32 GB o mas de memoria unificada es el minimo razonable.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es el hardware de referencia de las mediciones); no esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; si en Mac Studio/MacBook Pro con memoria unificada de 32 GB o superior. Las variantes oQ4e reducen el peso para equipos mas ajustados.
- Opciones de despliegue: oMLX (aplicacion oficial), con soporte de decodificacion especulativa DFlash. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21 tok/s en decodificacion greedy sin especulacion en M3 Ultra; hasta 57 tok/s con DFlash BF16 (2,7x). Las cifras dependen del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31,27B | 256K | Si | Apache 2.0 | MLX safetensors (oQ6e) |
| Gemma-4-31B-IT-Heretic-ARA-oQ8e | no disponible | 256K | Si | Apache 2.0 | MLX safetensors (oQ8e) |
| Gemma-4-31B-IT-Heretic-ARA-oQ4e | no disponible | 256K | Si | Apache 2.0 | MLX safetensors (oQ4e) |
| trohrbaugh/gemma-4-31b-it-heretic-ara (BF16) | 31,27B | 256K | Si | Apache 2.0 | safetensors BF16 |
| google/gemma-4-31B-it (original) | 31B | 256K | Si | Apache 2.0 | safetensors |

Las tres variantes oQ del mismo autor comparten arquitectura y solo difieren en precision y tamano; el modelo BF16 upstream es la referencia de calidad y el original de Google la referencia de comportamiento alineado. No se dispone de datos de rendimiento comparativo entre ellas mas alla de la velocidad de decodificacion y las metricas de rechazo.

## Limitaciones y advertencias

- Modelo uncensored: los rechazos se han reducido deliberadamente (5/100 frente a 98/100), lo que implica un riesgo alto de generar contenido danino, sesgado o inapropiado si se despliega sin filtros adicionales.
- Las metricas de rechazo se midieron sobre pesos BF16 y no se han revalidado sobre esta cuantizacion de 6 bits; el comportamiento real puede diferir.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; la cuantizacion a 6 bits puede aumentar ligeramente la degradacion en tareas de razonamiento fino.
- Limitaciones de idioma: la model card no especifica la lista de idiomas soportados, por lo que no se puede garantizar calidad multilingue mas alla del ingles.
- Restricciones de licencia: aunque se declara Apache 2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo base antes de desplegarlo en produccion.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a equipos Apple Silicon; no es portable a infraestructura NVIDIA sin conversion.
- La decodificacion especulativa DFlash requiere descargar un drafter adicional y su configuracion en oMLX; sin el, el rendimiento cae a 21 tok/s en el hardware de referencia.
- El modo de pensamiento esta desactivado por defecto; para tareas de razonamiento hay que activarlo explicitamente con la etiqueta think en el system prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo base (BF16): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Variante oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 6 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-6bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
