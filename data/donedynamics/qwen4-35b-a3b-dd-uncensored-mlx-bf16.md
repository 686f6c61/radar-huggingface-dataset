# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 es una compilacion en formato MLX bf16 del modelo Qwen4-35B-A3B de Qwen, editado por el usuario donedynamics para eliminar el comportamiento de rechazo (abliteracion de direcciones de refusal). Se trata de un modelo de arquitectura MoE (mixture of experts) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, disenado especificamente para ejecutarse en Apple Silicon mediante el framework MLX.

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, soporte de contexto de hasta 1.048.576 tokens y un cabezal de prediccion multi-token (MTP) que acelera la decodificacion especulativa. La edicion DD-Uncensored elimina las respuestas de rechazo del modelo original: segun la model card, rechaza 0 de 100 prompts en el test de comportamientos daninos, frente a aproximadamente 90 de 100 del modelo original.

Su relevancia radica en que ofrece una via de ejecucion local en hardware Apple (M3 Ultra y superiores) con velocidades de decodificacion de 63,2 tok/s (115,3 tok/s con MTP) y una receta de cuantizacion optimizada que preserva la perplejidad casi intacta respecto a bf16. El checkpoint real almacenado en safetensors suma 56.376.690.595 parametros, y el repositorio ocupa 223,8 GB, aunque el peso en disco de la build bf16 es de 112,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabezal MTP y mezcladores de hiperconexion de cuatro flujos residuales |
| Parametros totales | 56.376.690.595 (segun safetensors); nominal 35B con 3B activos |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); tambien disponibles 4-bit, 6-bit y 8-bit en repos hermanos |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 112,8 GB (bf16); repo total 223,8 GB |
| Memoria pico | 113,6 GB a contexto de 16K |
| Vision | no (existe una variante VL separada) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa aproximadamente 3 mil millones de parametros por token sobre un total nominal de 35B. Incorpora una innovacion estructural notable: mezcladores de hiperconexion que combinan cuatro flujos residuales, modulos pequenos que resultan criticos para la calidad y que se degradan severamente bajo cuantizacion uniforme de 4 bits. Ademas incluye un cabezal de prediccion multi-token (MTP) con una capa MoE y 31 tensores, que permite decodificacion especulativa: el cabezal propone varios tokens y el modelo completo los verifica en una sola pasada.

La edicion DD-Uncensored fue realizada por donedynamics leyendo las direcciones de rechazo del modelo original, buscando la intensidad de edicion contra un presupuesto de deriva medido y verificando el resultado en cada precision con el modo thinking activado y desactivado. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, por lo que esos datos no estan disponibles. El cabezal MTP se mantiene tal como fue publicado por Qwen (subida del 2026-12-07) y fue entrenado sobre el modelo original, no sobre la edicion.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con modo thinking activable o desactivable mediante `enable_thinking`.
- Razonamiento multi-paso y cadenas de pensamiento (el template de chat razona por defecto antes de responder).
- Generacion de codigo y manejo de JSON e instrucciones estructuradas (verificado en las pruebas de sanidad 6/6).
- Capacidades multilingues parciales: las pruebas de sanidad incluyen turco y ruso, superadas correctamente.
- Decodificacion especulativa mediante cabezal MTP, que acelera la generacion (hasta 115,3 tok/s frente a 63,2 tok/s sin MTP en M3 Ultra).
- Contexto ultralargo de hasta 1.048.576 tokens para procesamiento de documentos extensos.
- Sin capacidades de vision (requiere la variante VL).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, bases de codigo o expedientes legales en una sola pasada sin fragmentacion, lo que resulta adecuado para resumen y extraccion de informacion sobre corpus muy largos.
- Generacion de codigo en local sobre Apple Silicon: la build bf16 con MTP alcanza 115,3 tok/s en M3 Ultra, lo que permite integrarla en flujos de autocompletado y generacion de codigo en estaciones de trabajo Mac sin depender de la nube.
- Asistentes conversacionales sin filtros de rechazo: la abliteracion permite desplegar el modelo en escenarios de investigacion sobre seguridad, red teaming y analisis de contenido sensible donde las respuestas de rechazo del modelo original interferirian con la evaluacion.
- Analisis de texto multilingue: las pruebas de sanidad confirman manejo correcto de turco y ruso, por lo que puede emplearse en tareas de traduccion, clasificacion y extraccion en esos idiomas junto con el ingles.
- Procesamiento por lotes en hardware Apple: con la build de 4 bits (35,7 GB y 55,3 tok/s a 16K), se puede ejecutar en un Mac Studio con memoria unificada suficiente para pipelines de generacion masiva sin GPU dedicada.
- Investigacion sobre alineacion y refusal: al comparar este modelo con el original (0/100 frente a ~90/100 rechazos), sirve como herramienta para estudiar como se codifican las direcciones de rechazo en modelos MoE y como afecta la edicion a la calidad general.
- Evaluacion de decodificacion especulativa: el cabezal MTP incluido permite medir la tasa de aceptacion de borradores y el speedup en distintos contextos, util para investigacion sobre tecnicas de aceleracion de inferencia.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad, memoria y perplejidad, pero no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Build | Tamano | Decode (tok/s) | Decode @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 | 55,3 | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) |
| 6bit | 45,2 GB | 53,2 | 48,4 | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) |
| 8bit | 59,0 GB | 52,3 | 47,5 | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) |
| bf16 | 111,1 GB | 46,9 | 43,0 | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) |

Mediciones realizadas en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5; decodificacion greedy de 128 tokens. La perplejidad se calculo sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 9,069 ± 0,154. La build bf16 con MTP alcanza 115,3 tok/s de decodificacion (frente a 63,2 sin MTP) en las mismas condiciones. Prueba de rechazo: 0 de 100 en harmful_behaviors frente a ~90 de 100 del modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB para bf16 a contexto de 16K; 38,3 GB para la build de 4 bits; 47,8 GB para 6 bits; 61,6 GB para 8 bits.
- Hardware objetivo: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en Mac Studio con M3 Ultra y 512 GB. El modelo no esta pensado para GPU NVIDIA (formato MLX).
- Cabe en consumer GPU: no aplica en el sentido tradicional; requiere Mac con memoria unificada. La build de 4 bits (38,3 GB pico) podria caber en configuraciones de Mac con 64 GB o mas, aunque no se confirma en la informacion disponible.
- Despliegue: `mlx-lm` (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, commit 7b35ab57159442082a64f0a8282ea61b4940cd17) u oMLX (`brew install jundot/omlx/omlx`). La version publicada de mlx-lm 0.32.2 no soporta la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code` por el tokenizador de codigo remoto; para MTP se necesita oMLX con `mtp_enabled: true`.
- Throughput: 46,9 tok/s (bf16 sin MTP), 63,2 tok/s (bf16 con MTP), 61,4 tok/s (4 bits); prefill de ~2600 tok/s a 16K en todas las builds.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 56,4B totales / ~3B activos | 1.048.576 | MLX safetensors | apache-2.0 | Editado sin rechazo, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B / ~3B activos | 1.048.576 | safetensors | apache-2.0 | Modelo base con rechazo (~90/100); disponible en formatos estandar |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 56,4B / ~3B activos | 1.048.576 | MLX safetensors | apache-2.0 | Misma edicion, 35,7 GB, perplejidad 9,173 |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cualitativo con alternativas de otros fabricantes; la comparacion se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo abliterado: elimina deliberadamente los rechazos de seguridad, lo que lo hace inadecuado para despliegues de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto con aparente seguridad.
- Requiere codigo remoto (`trust_remote_code`) y una rama no fusionada de mlx-lm; la version estable de la libreria no carga la arquitectura, lo que complica el mantenimiento y la reproducibilidad.
- Exclusivo para Apple Silicon: no es desplegable en GPU NVIDIA ni en entornos CUDA, lo que limita su uso en infraestructura de servidores convencional.
- El cabezal MTP fue entrenado sobre el modelo original, no sobre la edicion; su tasa de aceptacion puede diferir de la optima aunque se midio sobre esta build.
- Con modo thinking activado por defecto, un `max_tokens` bajo puede devolver solo razonamiento sin respuesta final; es necesario pasar `enable_thinking=False` para respuestas directas.
- Sin soporte de vision; para imagenes hay que usar la variante VL.
- La lista de idiomas soportados no esta documentada; las pruebas de sanidad solo cubren turco y ruso ademas del ingles.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados en crudo: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- oMLX: https://github.com/jundot/omlx
