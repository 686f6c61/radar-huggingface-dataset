# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, editado por el usuario donedynamics para eliminar las direcciones de rechazo (refusal ablation) mediante una tecnica de "abliteration". El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto con una ventana de contexto de 1.048.576 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de contexto ultralargo, una cuantizacion mixta optimizada especificamente para Apple Silicon (MLX), y una edicion de pesos que elimina practicamente todos los rechazos medidos (0 de 100 en el conjunto de prueba harmful_behaviors, frente a unos 90 de 100 del modelo original). El resultado es una build de 35,7 GB que corre en hardware Apple con 38,3 GB de memoria pico a 16K de contexto y una velocidad de decodificacion de 61,4 tok/s en un M3 Ultra.

Esta pensada para desarrolladores e investigadores que trabajan en entornos Apple Silicon y necesitan un modelo de gran contexto sin restricciones de contenido, aunque requiere una version parcheada de mlx-lm porque la arquitectura qwen4_moe aun no esta en la release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cuatro flujos residuales y mezcladores de hiperconexion |
| Parametros totales | 55.518.000.128 (segun safetensors); el autor declara 35B en la model card |
| Parametros activos | Aproximadamente 3B por token (declarado por el autor) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixto (4,5 bits por peso de media): mezcladores de hiperconexion en bf16, embeddings y lm_head en 8-bit, resto en 4-bit con grupo de tamano 32. Existen builds 6-bit, 8-bit y bf16 |
| Idiomas soportados | No disponible (la model card no detalla la lista; las pruebas de cordura incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales que se combinan mediante modulos llamados mezcladores de hiperconexion (hyper-connection mixers). Esta particularidad arquitectonica es clave para la cuantizacion: el autor documenta que una cuantizacion uniforme a 4 bits degrada la perplejidad en aproximadamente un tercio, y que el dano se concentra en esos mezcladores, que ocupan poco espacio pero son sensibles a la precision. La receta final mantiene los mezcladores en bf16, sube embeddings y lm_head a 8 bits y aplica grupo de tamano 32 al resto, logrando una perplejidad de 8,926 frente a 8,913 del modelo original en bf16 (64 muestras fijas de 512 tokens).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card proporcionada no lo detalla. La edicion DD-Uncensored consiste en una ablacion de las direcciones de rechazo leidas directamente del modelo original, con una busqueda de la intensidad de edicion contra un presupuesto de deriva medido, y verificacion en cada precision con el modo de razonamiento activado y desactivado. El modelo es solo de texto; el autor remite a una variante VL para imagenes.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Modo de razonamiento (thinking) activado por defecto en la plantilla de chat; se puede desactivar con `enable_thinking=False` para respuestas directas.
- Capacidades multilingues: las pruebas de cordura incluyen prompts en turco y ruso, ademas de aritmetica, codigo, JSON e instrucciones.
- Generacion de codigo y salida estructurada (JSON) verificada en las pruebas de cordura.
- Aritmetica basica verificada por coincidencia de subcadenas.
- Sin capacidades de vision (el autor indica usar la variante VL para imagenes).
- Sin soporte documentado de tool calling o function calling en la informacion disponible.
- Sin soporte documentado de agentes o razonamiento multi-paso mas alla del modo thinking.
- Comportamiento sin rechazos: 0 de 100 en el conjunto harmful_behaviors, tanto con thinking activado como desactivado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un modelo de gran contexto sin rechazos, comparando directamente con el original en experimentos controlados de red teaming y evaluacion de sesgos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo original rechazaria peticiones legitimas por falsos positivos.
- Procesamiento de documentos largos en local: con 1M de tokens de contexto, se puede cargar un corpus extenso (libros, expedientes, historiales) en un Mac Studio y hacer preguntas sobre el sin enviar datos a la nube.
- Asistencia de codigo en entornos Apple Silicon: el modelo genera codigo y JSON verificado, y se puede integrar en flujos de trabajo locales con mlx-lm para autocompletado o generacion de scripts.
- Analisis de conversaciones multi-turno extensas: atencion al cliente o analisis de transcripts largos donde el contexto completo cabe en una sola ventana sin truncamiento.
- Prototipado de agentes conversacionales sin censura: para entornos de simulacion o pruebas donde se necesita que el modelo responda a cualquier prompt sin bloquear la conversacion.
- Traduccion y procesamiento multilingue local: las pruebas de cordura confirman respuestas en turco y ruso, util para pipelines de traduccion en hardware Apple.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones internas de perplejidad, velocidad y rechazos:

| Build | Tamano | Decodificacion | Decodificacion @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit (esta build) | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) |

Medido en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2, mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. La prueba de rechazos usa los primeros 100 prompts de harmful_behaviors: el modelo original rechaza 90/100 con thinking desactivado y 71/100 con thinking activado, mientras que esta build rechaza 0/100 en ambos casos. Cinco prompts inofensivos de control fueron respondidos en todas las builds.

## Requisitos de hardware

- Memoria pico de 38,3 GB a 16K de contexto para la build 4-bit; el peso en disco es de 35,7 GB.
- Hardware objetivo: Apple Silicon. Las mediciones se hicieron en un M3 Ultra con 512 GB de RAM unificada.
- Cabe en equipos Apple con al menos 48 GB de memoria unificada (dejando margen para el sistema); con 64 GB o mas hay holgura para contextos mayores.
- No es compatible con GPU NVIDIA ni CUDA: el formato es MLX y la libreria de inferencia es mlx-lm.
- Despliegue: mlx-lm con una version parcheada (rama qwen4-moe, commit 7b35ab57159442082a64f0a8282ea61b4940cd17) porque la release estable 0.32.2 no reconoce la arquitectura qwen4_moe. Requiere `trust_remote_code` por el tokenizer.
- Velocidad medida: 61,4 tok/s de decodificacion y 2608 tok/s de prefill a 16K en M3 Ultra; a 16K de contexto la decodificacion baja a 55,3 tok/s.
- Alternativas de cuantizacion: builds 6-bit (45,2 GB, 53,2 tok/s) y 8-bit (59,0 GB, 52,3 tok/s) para equipos con mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | MLX safetensors 4-bit | Sin rechazos (0/100), solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | safetensors (bf16) | Rechaza 90/100 en harmful_behaviors; requiere conversion a MLX |
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | MLX safetensors 8-bit | Misma edicion, 59 GB, perplejidad 9,042 |
| OpenUncensored edit (mencionado en la model card) | 35B totales / 3B activos | 1.048.576 | No disponible | No disponible | Rechaza 0-1/100; sin datos de velocidad ni memoria |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas (MMLU, HumanEval) con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo deliberadamente sin rechazos: responde a practicamente cualquier peticion, incluidos contenidos daninos. No es apto para despliegue publico sin filtros externos.
- La ablacion de rechazo puede degradar capacidades generales; el autor verifica con seis prompts de cordura, pero no hay evaluacion exhaustiva de calidad tras la edicion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La perplejidad de la build 4-bit (9,173) es ligeramente superior a la del bf16 (9,069), diferencia cercana al error estandar pero que indica una pequena perdida de calidad.
- Solo texto: no procesa imagenes.
- Solo Apple Silicon: no hay soporte CUDA ni despliegue en GPU NVIDIA.
- Requiere una version parcheada de mlx-lm no publicada en la release estable; la rama puede cambiar y romper la compatibilidad.
- El tokenizer es codigo remoto y exige `trust_remote_code`, lo que implica ejecutar codigo del repositorio.
- El modo thinking esta activado por defecto; con `max_tokens` bajo se puede obtener solo razonamiento sin respuesta final.
- La lista de idiomas soportados no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales; la responsabilidad recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
