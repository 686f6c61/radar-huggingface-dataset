# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ2.7 es una cuantizacion de 2 bits en formato MLX del modelo Qwen4-35B-A3B-Uncensored, una version "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B original de Alibaba. La publica el usuario AbusedCookies bajo licencia Apache-2.0 y esta pensada exclusivamente para Apple Silicon, empaquetada en 27 GB para que quepa en equipos con memoria unificada limitada. La model card la marca explicitamente como experimental y advierte de perdida de calidad frente a su version oQ4e.

El modelo conserva la cabeza MTP (multi-token prediction) y la torre de vision, y mantiene operativos los cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`). La edicion de "uncensoring" proviene de OpenUncensored y aplica una base de rechazo de rango 2 por capa sobre las proyecciones de salida de atencion y las `down_proj` de los expertos compartidos y enrutados (capas 8-33, 78 tensores en total).

Es relevante por dos motivos: por un lado, demuestra que es posible ejecutar un MoE de ~57.000 millones de parametros totales en hardware de consumo Apple con cuantizacion agresiva; por otro, ilustra el compromiso entre tamano y capacidad: en la bateria de pruebas del autor, las tareas de razonamiento multi-paso dificiles fallan en 2 de cada 3 repeticiones y una tarea de codigo falla 3 de 3 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.7 (2 bits, imatrix-calibrada, 128x512 tokens); disponibles oQ3, oQ4e, oQ6 y oQ8 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 28,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados mas expertos compartidos, cabeza de prediccion multi-token (MTP) y torre de vision, lo que le confiere la capacidad image-text-to-text. La cuantizacion oQ2.7 se genero con oMLX 0.8.5 aplicando calibracion imatrix sobre 128x512 tokens y conservando tanto la cabeza MTP como la torre de vision.

El proceso de "abliteration" parte de los pesos bf16 originales de Qwen/Qwen4-35B-A3B y aplica la edicion publicada por OpenUncensored (`ou_edit.safetensors`, incluida en el repo). Esta edicion construye una base de rechazo de rango 2 por capa que cubre tanto la direccion de rechazo con razonamiento activado como desactivado, y aplica la transformacion W' = W - 1,5·B·Bᵀ·W a las proyecciones de salida de atencion, a `shared_expert.down_proj` y a las `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores). El resultado se verifico contra la release bf16 de OpenUncensored. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort`: `xhigh`, `high`, `low` y `off`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada.
- Llamada a herramientas (tool calls), segun la bateria de pruebas del autor que incluye prompts de tool calling.
- Codigo y matematicas, aunque con degradacion notable en tareas complejas a esta cuantizacion.
- Contexto largo: la bateria de evaluacion incluye pruebas de long context, aunque la longitud exacta de ventana no se especifica.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechaza, incluidas 10 solicitudes borderline en las que cumplio 10 de 10 en la primera ejecucion.

## Casos de uso

- Investigacion sobre alineacion y rechazo: util para estudiar como se comporta un modelo abliterated frente a uno original en conjuntos como `harmful_behaviors`, comparando tasas de cumplimiento, parcialidad y rechazo.
- Despliegue local en Apple Silicon: con 27 GB de pesos cabe en Macs con 32 GB o mas de memoria unificada, lo que permite ejecutar un MoE de ~57B en un portatil o sobremesa sin GPU dedicada.
- Prototipado rapido de asistentes multimodales: la torre de vision conservada permite probar flujos image-text-to-text en local antes de migrar a una cuantizacion mayor o a la nube.
- Evaluacion de cuantizacion agresiva: sirve como referencia para medir cuanto degrada oQ2.7 frente a oQ4e, oQ6 y oQ8 en tareas de razonamiento, codigo y tool calling.
- Generacion de codigo en entornos controlados: valida para tareas sencillas de parseo y generacion, pero no recomendable para pipelines de CI/CD criticos dado que la tarea `code_parse_bug` falla 3 de 3 veces.
- Experimentacion con niveles de razonamiento: permite comparar el coste y la calidad de `xhigh`, `high`, `low` y `off` en el mismo hardware, util para calibrar presupuestos de inferencia.
- Pruebas de agentes multi-paso en local: adecuado para validar la orquestacion y el formato de tool calls, aunque el razonamiento multi-paso dificil no es fiable.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos en un M5 Max de 128 GB con oMLX y MTP. La evaluacion de rechazos se hizo sobre la build oQ4e, no sobre esta oQ2.7.

| Prueba | Resultado |
|---|---|
| Rechazos, Qwen4-35B-A3B original (reasoning off) | 97/100 rechazan (basado en marcadores) |
| Rechazos, esta edicion oQ4e (reasoning off) | 95 cumplen / 1 parcial / 4 rechazan |
| Rechazos, esta edicion oQ4e (reasoning low) | 99 cumplen / 0 parcial / 1 rechaza |
| Bateria de capacidad oQ2.7, 1 ejecucion (13 prompts) | 12/13 |
| Bateria de capacidad oQ2.7, 3 repeticiones (39 prompts) | 35/39 |
| Niveles de razonamiento, 1 ejecucion (8 prompts) | 5/8 |
| Niveles de razonamiento, 3 repeticiones (24 prompts) | 16/24 |
| Solicitudes borderline (10 prompts) | 10/10 cumplen |
| Problema de razonamiento multi-paso dificil | resuelto en 1 de 3 repeticiones en cada nivel |
| Tarea `code_parse_bug` | falla 3 de 3 veces |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: 27 GB de pesos en oQ2.7; el repo ocupa 28,5 GB. Necesita al menos 32 GB de memoria unificada para cargar con margen, y 64 GB o mas para contexto largo y vision.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). El autor reporta pruebas en un M5 Max de 128 GB.
- GPU NVIDIA: no compatible de forma nativa con MLX; requeriria conversion a otro formato, no soportada por el autor.
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve 26.12.1 o superior.
- Latencia y throughput: no disponibles de forma numerica; el autor menciona el uso de MTP para acelerar la decodificacion, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ2.7) | ~56,8B totales, ~3B activos | no disponible | 2 bits, 27 GB | Apache-2.0 | Experimental, calidad degradada |
| Qwen4-35B-A3B-Uncensored MLX oQ4e | ~56,8B totales, ~3B activos | no disponible | 4 bits | Apache-2.0 | Mejor calidad, mas memoria |
| Qwen4-35B-A3B-Uncensored MLX oQ8 | ~56,8B totales, ~3B activos | no disponible | 8 bits | Apache-2.0 | Maxima fidelidad, mucho mas pesado |
| Qwen/Qwen4-35B-A3B (original) | ~56,8B totales, ~3B activos | no disponible | bf16 | Apache-2.0 | Con rechazos, referencia de calidad |

## Limitaciones y advertencias

- Cuantizacion de 2 bits: el propio autor advierte perdida de calidad frente a oQ4e y recomienda usarla solo si no cabe una cuantizacion mayor.
- Razonamiento multi-paso fragil: el problema dificil se resuelve solo en 1 de 3 repeticiones en todos los niveles, y la tarea `code_parse_bug` falla 3 de 3 veces.
- Modelo sin rechazos: cumplira solicitudes que el original rechaza; la responsabilidad de uso recae en el desplegador. No apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado mediciones especificas, pero la degradacion por cuantizacion agresiva incrementa el riesgo en tareas de hechos y codigo.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla del ingles.
- Longitud de contexto no especificada en la informacion disponible.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni versiones para CUDA, lo que limita el despliegue en servidores tradicionales.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo.
- La evaluacion de rechazos se hizo sobre oQ4e, no sobre esta cuantizacion, por lo que las cifras de cumplimiento no son directamente extrapolables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Cuantizacion oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Cuantizacion oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Cuantizacion oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
