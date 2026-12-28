# jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX es una cuantizacion en 4 bits en formato MLX de un modelo multimodal de 30B de parametros (segun el identificador del repositorio; el recuento de parametros no esta verificado), derivado de la fusion de los pesos de Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX con la edicion sin censura de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Lo publica el usuario jongstra y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx y la pila mlx-vlm / oMLX.

El modelo resuelve la necesidad de desplegar localmente un checkpoint conversacional con vision y razonamiento sobre hardware de Apple, sin adaptadores adicionales: la edicion "uncensored" ya esta integrada en los pesos cuantizados. Incorpora niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, con `xhigh` por defecto) y soporta decodificacion especulativa con un asistente DFlash2 de 4 bits que acelera la generacion en oMLX.

Es relevante ahora porque el autor ha actualizado la plantilla de chat el 22 de diciembre de 2026 para corregir llamadas a herramientas con nombre duplicado (de 7 de 57 respuestas iniciales afectadas a 0 de 59 en sus pruebas) y porque recomienda ya una V2 del paquete para nuevas instalaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint multimodal vision-lenguaje; la model card no describe el backbone) |
| Parametros totales | 30B nominales segun el nombre del repo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (4 bits, packed Q4 con QAD) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamanos citados de 16,53 GB para el modelo y 1,71 GB para el asistente DFlash2 |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura del backbone (tipo de transformer, atencion, numero de capas o dimension de contexto) ni sobre el corpus de entrenamiento, numero de tokens o si se aplico RLHF o DPO. La model card solo indica que el checkpoint es la fusion de la edicion no censurada en los pesos originales cuantizados QAD de 4 bits y que es capaz de procesar imagen y texto, por lo que el pipeline es image-text-to-text.

Los elementos tecnicos destacables son: cuantizacion QAD (quantization-aware distillation) a INT4, soporte de decodificacion especulativa DFlash2 con un draft model de 4 bits (activada manualmente en oMLX 0.8.7), activaciones FP16 como opcion de ejecucion recomendada en M1/M2 y un modo de razonamiento configurable por peticion mediante `chat_template_kwargs` con `reasoning_effort` en cuatro niveles.

## Capacidades
- Generacion de texto y conversacion multi-turno con modos de razonamiento (`low`, `medium`, `high`, `xhigh`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidades de vision declaradas en los tags.
- Programacion y resolucion de problemas de codigo: el autor reporta superar evaluaciones multiturno y problemas de programacion dificiles (8 de 8 intentos con `xhigh`, 4 de 8 con `high`).
- Llamada a herramientas (tool calling), con una plantilla de chat actualizada que reduce nombres duplicados; los escenarios de uso de herramientas simulados se superaron en las pruebas del autor.
- Ejecucion de agentes y razonamiento en varios pasos (las pruebas del autor incluyen nueve etapas multtuno y escenarios con herramientas).
- Edicion sin censura integrada en los pesos, sin adaptadores adicionales.
- Aceleracion por decodificacion especulativa DFlash2 en oMLX mediante un asistente separado de 4 bits.

## Casos de uso
- Programacion dificil asistida localmente: ejecutar el modelo con `xhigh` en un Mac con chip Apple Silicon mediante oMLX para tareas de depuracion profunda, donde las pruebas del autor indicaron 8 de 8 intentos superados en problemas de programacion exigentes.
- Edicion rapida de codigo en bucle: usar `high` en lugar de `xhigh` para recortar tiempos (en el benchmark del autor, 30 minutos frente a 34 min 47 s en la carga multitono).
- Asistentes de escritorio con vision en macOS: integrar el pipeline image-text-to-text en herramientas locales de captura y analisis de pantalla, aprovechando la cuantizacion INT4 (16,53 GB) para cargar el modelo en memoria unificada.
- Agentes automatizados con herramientas: desplegar flujos con llamadas a `bash` u otras utilidades usando la plantilla de chat corregida, que elimina los nombres duplicados detectados en la version anterior (0 de 59 frente a 7 de 57).
- Evaluacion de contenido sensible en entornos controlados: la edicion sin censura permite estudiar escenarios de seguridad de IA en laboratorio sin adaptadores adicionales.
- Inferencia local con latencia reducida en Apple Silicon: activar DFlash2 con el asistente de 4 bits; el autor reporta incrementos de 35,1 a 62,1 tok/s en prompt de codigo corto y de 33,5 a 43,8 tok/s en un prompt de 4.031 tokens con un M2 Ultra, activaciones FP16 y 256 tokens fijos.
- Prototipado de pipelines multimodales sin GPU dedicada: usar safetensors MLX con mlx-vlm en equipos Mac dentro de un flujo de desarrollo e investigacion.

## Benchmarks y rendimiento
| Prueba | Resultado reportado por el autor | Entorno |
|---|---|---|
| Evaluacion multiturno de programacion (9 etapas), 7 peticiones individuales y 3 escenarios con herramientas | Superada con `high` y con `xhigh` | Mac Studio M2 Ultra, oMLX 0.8.7 |
| Tiempo de ejecucion de la carga anterior | 30 min con `high`; 34 min 47 s con `xhigh` | Mac Studio M2 Ultra |
| Cuatro problemas de programacion dificiles, dos veces | `xhigh`: 8 de 8 aprobados en 1 h 37 min; `high`: 4 de 8 en 1 h 52 min | Mac Studio M2 Ultra |
| Razonamiento `high` con un intento de casi media hora | no disponible (el dato queda incompleto en la model card) | Mac Studio M2 Ultra |
| Generacion con DFlash2 y FP16 frente a sin asistente | 35,1 -> 62,1 tok/s (prompt corto); 33,5 -> 43,8 tok/s (4.031 tokens) | M2 Ultra, oMLX 0.8.7, tres ejecuciones por ajuste |
| Llamadas a herramientas con nombre duplicado tras la actualizacion de plantilla | 7 de 57 respuestas iniciales antes; 0 de 59 despues | Prueba sobre una compilacion estrechamente relacionada |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Plataforma objetivo: Apple Silicon con memoria unificada; el modelo ocupa 16,53 GB en pesos MLX y el asistente DFlash2 anade 1,71 GB.
- VRAM / memoria unificada estimada: alrededor de 18 GB para los pesos; se necesita margen adicional para el contexto y las activaciones, ademas de activaciones FP16 recomendadas en M1 y M2.
- GPU recomendadas: chips Apple M1 Max, M2 Ultra, M3/M4 de gama alta; no hay indicacion de ejecucion en CUDA.
- Cabe en Mac consumer con memoria suficiente de gama alta; no cabe en Macs con 8 o 16 GB de memoria unificada por el tamanos de los pesos.
- Despliegue: oMLX 0.8.7 o similar con soporte de mlx-vlm y DFlash2; el modelo puede ejecutarse sin asistente, aunque todas las pruebas de calidad del autor lo usaron.
- Latencia y throughput: con DFlash2 y FP16 sobre un M2 Ultra, el autor reporta hasta 62,1 tok/s en prompt corto y 43,8 tok/s en prompt de 4.031 tokens; sin asistente, 35,1 y 33,5 tok/s respectivamente.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Plataforma | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX (este) | 30B nominales (no verificado) | no disponible | MLX safetensors INT4 | Apple Silicon | Apache 2.0 |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | no disponible | no disponible | MLX safetensors INT4 | Apple Silicon | no disponible |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | no disponible | no disponible |
| jongstra/Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX | 30B nominales | no disponible | MLX safetensors INT4 | Apple Silicon | Apache 2.0 |

La comparativa tecnica de rendimiento frente a modelos alternativos de otros proveedores no esta disponible en la informacion suministrada.

## Limitaciones y advertencias
- El modelo esta etiquetado como experimental; el autor recomienda la V2 para nuevas instalaciones por ajustar el esfuerzo de razonamiento de forma automatica y responder mejor a peticiones inocuas.
- El modelo es una edicion sin censura: puede producir contenido inapropiado y necesita politicas de moderacion externas en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card no aporta tasas de alucinacion.
- El valor de parametros de 30B proviene del nombre; segun la informacion de Hugging Face, el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM, mas alla de los tamanos citados por el autor (16,53 GB y 1,71 GB).
- Idiomas soportados no disponibles; la evaluacion publicada se limita a tareas en ingles y en plataforma Apple.
- Longitud de contexto no disponible; los benchmarks del autor incluyen un prompt de 4.031 tokens, pero no acredita la ventana maxima.
- El rendimiento depende del asistente DFlash2: todas las pruebas de calidad usaron un asistente fijado a un commit concreto; omite el asistente reduce el throughput.
- Los numeros de rendimiento proceden de pruebas manuales del autor (tres ejecuciones por ajuste, 256 tokens fijos) y no de suites reproducibles.
- Requiere Apple Silicon con memoria unificada cercana o superior a 18 GB; no se indica soporte CUDA ni en Linux.
- La licencia APL 2.0 figura en el repositorio, pero la model card no detalla restricciones adicionales de los modelos base; conviene revisar las licencias de los tres modelos implicados antes de uso comercial.
- El paquete incluye documentacion y ajustes de oMLX; no se asocia ningun dato de sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX
- Version recomendada V2: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX
- Asistente DFlash2 de 4 bits: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Commit fijado del asistente: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit/tree/5cff2e6493d8983b9d8510efc8163f3bd4696238
- Modelo base cuantizado: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
