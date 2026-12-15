# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de una edicion propia del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario donedynamics. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y torre de vision integrada, lo que lo habilita para tareas image-text-to-text. La edicion aplicada por el autor elimina las direcciones de rechazo (refusal abliteration) del modelo original, de modo que el modelo apenas rechaza peticiones que el modelo base rechazaria.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantizacion agresiva a 4 bits con una receta mixta que preserva modulos criticos en bf16, soporte de vision, y una ventana de contexto de un millon de tokens. Ademas, el modelo incorpora una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, lo que eleva el rendimiento de decodificacion de 117,8 a 185,8 tok/s en un Apple M3 Ultra. El repositorio ocupa 73,7 GB y el checkpoint en disco 37,2 GB.

Es importante senalar que el modelo requiere una rama no fusionada de mlx-lm (pull request ml-explore/mlx-lm#2141) para funcionar, ya que la version publicada de mlx-lm no reconoce la arquitectura qwen4_moe. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con torre de vision y cabeza MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media); existen builds 6bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las pruebas de sanity cubren aritmetica, turco, ruso, codigo, JSON e instrucciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |
| Tamano en disco | 37,2 GB (repo: 73,7 GB) |
| Memoria pico | 39,2 GB a 16K de contexto |
| Pipeline | image-text-to-text |
| Velocidad de decodificacion | 117,8 tok/s; 185,8 tok/s con MTP (M3 Ultra, oMLX, prompt de 4K, thinking off) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, e incluye una torre de vision que se conserva intacta en esta build. La model card menciona "hyper-connection mixers" que mezclan cuatro flujos residuales del modelo; estos modulos son pequenos pero sensibles a la cuantizacion, y por eso la receta de cuantizacion los mantiene en bf16. Tambien se conserva la torre de vision en bf16, ya que la primera build VL en 4 bits la cuantizaba y el modelo "misread shapes". Los embeddings y el lm_head se cuantizan a 8 bits, y el resto usa group size 32.

La receta de cuantizacion se justifica con mediciones de perplejidad sobre 64 muestras fijas de 512 tokens: la cuantizacion uniforme en 4 bits con group 64 (la que hace mlx_lm.convert -q) sube la perplejidad de 8,913 a 11,945; mantener los hyper-connection mixers en bf16 la baja a 9,361; anadir embeddings y lm_head a 8 bits la baja a 9,201; y usar group size 32 la situa en 8,926. La build 4bit final mide 9,173 de perplejidad (diferencia de +0,104 respecto a bf16), con 6/6 en las pruebas de sanity.

El autor aplica una edicion de abliteration (eliminacion de direcciones de rechazo) calculada a partir del modelo stock, con la fuerza de edicion buscada contra un presupuesto de deriva medido. En la prueba de 100 prompts de harmful_behaviors, el modelo rechaza 0 de 100 frente a aproximadamente 90 del modelo stock. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo incluye una cabeza de prediccion multi-token (una capa MoE, 31 tensores) para decodificacion especulativa, almacenada en el layout de runtime de oMLX.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 1.048.576 tokens.
- Razonamiento con modo thinking activable o desactivable mediante enable_thinking; el template de chat razona por defecto.
- Comprension de imagenes (image-text-to-text) mediante torre de vision conservada en bf16; cada token de imagen se pasa con --image en orden.
- Generacion de codigo y formato estructurado (JSON), verificado en las pruebas de sanity.
- Capacidades multilingues parciales: las pruebas de sanity incluyen turco y ruso, aunque no se declara lista oficial de idiomas.
- Decodificacion especulativa mediante cabeza MTP, con aumento de velocidad de 117,8 a 185,8 tok/s en M3 Ultra.
- Comportamiento sin rechazos (uncensored/abliterated): 0 de 100 rechazos en la prueba de harmful_behaviors.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1.048.576 tokens de contexto, lo que permite cargar manuales, expedientes o informes extensos junto con figuras y diagramas en una sola pasada, sin trocear el contenido.
- Asistente local en Apple Silicon: al estar empaquetado en MLX y ocupar 37,2 GB en disco con 39,2 GB de memoria pico a 16K, es adecuado para ejecucion offline en Mac Studio o Mac con chip M-series de memoria unificada alta, sin depender de la nube.
- Generacion de codigo y JSON en pipelines locales: las pruebas de sanity confirman generacion correcta de codigo y JSON, por lo que puede integrarse en flujos de transformacion de datos o generacion de scripts en entornos de desarrollo con Apple Silicon.
- Procesamiento de imagenes con preguntas abiertas: la prueba de vision sintetica (circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026") se resuelve 4/4, lo que lo hace util para tareas de inspeccion visual, extraccion de texto en imagenes y descripcion de escenas.
- Investigacion sobre alineacion y seguridad: al ser una edicion abliterated con 0/100 rechazos frente a ~90 del stock, sirve como material de estudio para analizar direcciones de rechazo, deriva de comportamiento y efectos de la edicion en distintos niveles de cuantizacion.
- Razonamiento con modo thinking para problemas complejos: el template de chat permite activar el razonamiento interno antes de responder, util para tareas de matematicas o analisis que requieren pasos intermedios, con la precaucion de ajustar max_tokens para no truncar la respuesta.
- Decodificacion de alto rendimiento en local: con la cabeza MTP se alcanzan 185,8 tok/s en M3 Ultra, lo que permite aplicaciones interactivas de chat o generacion en tiempo real sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos medidos por el autor son de perplejidad, velocidad y memoria en Apple M3 Ultra:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (esta build) | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. La velocidad de decodificacion con MTP asciende a 185,8 tok/s (frente a 117,8 tok/s sin MTP) en M3 Ultra con oMLX, prompt de 4K y thinking off. La prueba de vision sintetica obtiene 4/4.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de memoria pico a 16K de contexto; el checkpoint ocupa 37,2 GB en disco. Para contextos cercanos a 1M de tokens la memoria crecera de forma proporcional al KV cache.
- GPU recomendadas: Apple Silicon con memoria unificada alta, en particular Mac Studio con M3 Ultra de 512 GB (configuracion medida por el autor). No se proporcionan datos para GPUs NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos ~40 GB de memoria unificada disponibles; no hay datos para RTX 4090 u otras GPUs consumer NVIDIA.
- Opciones de despliegue: mlx-lm (rama qwen4-moe-vision del PR ml-explore/mlx-lm#2141, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) y oMLX para el layout con cabeza MTP. Requiere trust_remote_code por el tokenizer.
- Latencia y throughput: 61,3 tok/s de decodificacion a contexto corto y 54,8 tok/s a 16K; prefill de 2607,7 tok/s a 16K; 117,8 tok/s con oMLX y 185,8 tok/s con MTP en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit (esta build) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX | 4 bits mixta, vision, abliterated, MTP |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX | 46,1 GB, perplejidad 9,042 |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX | 59,9 GB, perplejidad 9,042 |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX | 112,0 GB, perplejidad 9,069 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Modelo stock, ~90/100 rechazos en harmful_behaviors |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated elimina los rechazos (0/100 en harmful_behaviors frente a ~90 del stock), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es apto para despliegues publicos sin moderacion adicional.
- Requiere una rama no fusionada de mlx-lm (PR #2141) y trust_remote_code; la version publicada de mlx-lm no reconoce la arquitectura qwen4_moe. Esto supone una dependencia fragil para produccion.
- El modo thinking esta activado por defecto en el template de chat; con max_tokens pequenos la respuesta puede contener solo razonamiento y truncarse antes de la respuesta final. Hay que pasar enable_thinking=False para respuestas directas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de alucinacion; el modelo es una edicion no oficial del base, por lo que el comportamiento puede divergir del original.
- La cuantizacion 4 bits introduce una degradacion medible de perplejidad (+0,104 respecto a bf16), aunque dentro de un error estandar; para tareas sensibles a precision conviene usar 6bit u 8bit.
- No se declara lista oficial de idiomas soportados; las pruebas multilingues se limitan a turco y ruso en sanity checks.
- La licencia Apache 2.0 se hereda del modelo base, pero la edicion abliterated es responsabilidad del autor de la build; conviene revisar implicaciones legales y de uso responsable antes de un despliegue comercial.
- Los datos de rendimiento provienen de una unica maquina (M3 Ultra) y de una sola ejecucion por build; el propio autor los califica como guia, no como suite de benchmarks.
- El repositorio ocupa 73,7 GB y el checkpoint 37,2 GB; el espacio en disco y la memoria unificada necesarios son elevados para equipos consumer.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama qwen4-moe-vision: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados brutos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
