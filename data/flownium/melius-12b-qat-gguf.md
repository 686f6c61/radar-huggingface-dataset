# Flownium/melius-12b-qat-GGUF

## Resumen

Melius-12B-QAT (GGUF) es una variante afinada mediante LoRA con entrenamiento consciente de cuantizacion (QAT-LoRA) del checkpoint base `google/gemma-4-12B-it-qat-q4_0-unquantized` de Google, publicada por el usuario Flownium en Hugging Face. El modelo se distribuye en tres ficheros GGUF listos para inferencia local con llama.cpp, Hermes Agent, LM Studio y Ollama, y esta orientado a tareas de programacion en terminal, edicion de codigo con diffs unificados, razonamiento matematico y tool calling multi-paso.

El objetivo declarado del autor es cubrir el nicho de agentes de codigo privados y offline sobre hardware de consumo: la mayoria de modelos abiertos fiables en tool calling y shell requieren entre 24 y 48 GB de VRAM, mientras que los cuantizados a 4 bits de menor tamano suelen perder precision en argumentos de herramientas y sintaxis de shell. Melius-12B-QAT parte directamente de los pesos BF16 del pipeline QAT de Gemma 4 y aplica una cuantizacion falsa simetrica INT4 por grupos de 32 elementos con Straight-Through Estimator durante el afinado, de modo que las ganancias se conservan en los formatos Q4_K_M, Q5_K_M y Q4_0.

Arquitectonicamente es un transformer denso de Gemma 4 con 11.907.350.576 parametros, pensado para despliegue cuantizado a 4 y 5 bits en GPU consumer de 8 a 16 GB de VRAM o memoria unificada, o incluso en CPU. Su relevancia inmediata radica en que propone una receta reproducible de QAT-LoRA sobre un modelo base ya preparado para cuantizacion, evitando la deriva de redondeo tipica de la cuantizacion post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Gemma 4 |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la guia de hardware cubre rangos de 8K a 64K) |
| Tipos de cuantizacion | Q4_K_M (6,87 GB), Q5_K_M (7,96 GB) y Q4_0 (6,50 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportados desde pesos BF16 del checkpoint QAT) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it-qat-q4_0-unquantized`, un checkpoint BF16 extraido directamente del pipeline de QAT de Gemma 4, con 328 capas lineales LoRA repartidas entre los bloques de atencion y MLP. El afinado usa una estrategia de QAT en dos niveles: primero se carga el checkpoint base ya preparado para baja precision y despues, en cada paso forward, el peso efectivo fusionado (`W_base + (B @ A) * scale`) de todas las capas LoRA se somete a una cuantizacion falsa INT4 simetrica con grupos de 32 elementos, alineada con el tamano de bloque de GGUF, empleando un Straight-Through Estimator para el calculo de gradientes. De esta forma las actualizaciones LoRA permanecen alineadas con las rejillas de cuantizacion de 4 y 5 bits.

La mezcla de datos de entrenamiento declarada es de un 51 % de codigo y terminal y un 49 % de flujos de trabajo de Hermes Agent y razonamiento. Entre las tareas cubiertas figuran comandos de shell de Linux y macOS (`find`, `grep`/`rg`, `awk`, `sed`, `git`, `tar`, tuberias, inspeccion de procesos y discos), edicion de codigo con diffs unificados (`--- a/...`, `+++ b/...`, `@@ ... @@`), implementaciones en Python, llamadas nativas de herramientas de Gemma 4 con la sintaxis `call:...` entre etiquetas de tool call, planificacion estructurada en JSON con esquemas estrictos y razonamiento matematico paso a paso con respuesta final en `\boxed{...}`. No se detalla en la informacion disponible el volumen total de tokens de entrenamiento, la composicion completa de los datasets ni si se aplicaron fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat compatible con el pipeline `text-generation`.
- Programacion en terminal y CLI: comandos Unix/Linux/macOS sintacticamente validos, depuracion de fallos de tests y navegacion de repositorios reales.
- Edicion de codigo y aplicacion de diffs unificados sobre Python sin corromper el contexto circundante.
- Razonamiento matematico y logico paso a paso, con salida final en formato `\boxed{...}`.
- Tool calling nativo de Gemma 4 con esquemas de argumentos (`bash`, `read`, `edit`, `write` y API cotidianas como calendario, correo, notificaciones, gestores de tareas y webhooks), servido con `--jinja` en llama.cpp.
- Planificacion estructurada en JSON y extraccion con esquemas estrictos dentro de bucles de agente.
- Orquestacion de llamadas multi-paso y multiples tools por turno.
- Modo de razonamiento desactivable mediante `enable_thinking=False`, segun la configuracion empleada en los benchmarks del autor.
- Ejecucion completamente local y sin claves de API, orientada a privacidad.
- Capacidades multimodales, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en terminal: conectado a un servidor `llama-server --jinja` con endpoint `/v1/chat/completions`, el modelo emite comandos de shell y llamadas a herramientas `bash`, `read`, `edit` y `write` para automatizar tareas rutinarias en repositorios sin enviar codigo a servicios externos.
- Automatizacion personal con Hermes Agent: gestion de calendario, correo, notificaciones, gestores de tareas y webhooks desde un flujo multi-paso; el modelo fue afinado especificamente sobre un 49 % de datos de este tipo de agentes.
- Revisión y edicion de parches en Python: generacion de diffs unificados limpios sobre ficheros existentes, util en utilidades de refactor asistido o en la preparacion de pull requests para revision humana.
- Generacion de comandos y scripts de administracion: por ejemplo, construccion de tuberias con `find`, `grep`, `awk`, `sed`, `git` o `tar` para limpieza de artefactos, auditoria de discos o extraccion de informes, con validacion sintactica previa mediante `bash -n`.
- Extraccion y planificacion estructurada: produccion de JSON conforme a esquemas estrictos para pipelines de automatizacion, clasificacion de tickets o generacion de tareas accionables a partir de texto libre.
- Tutoria o asistencia en problemas cuantitativos: resolucion de ejercicios tipo GSM8K o MATH-500 mostrando el desarrollo y devolviendo la respuesta en `\boxed{...}`, util en plataformas de practica academicas.
- Entorno educativo o de laboratorio sin conexion: ejecucion en CPU o GPU de gama media con una huella de 6,5 a 8 GB, adecuada para demostraciones offline en aula o centros con restricciones de red.
- Asistente de desarrollo en portatiles con GPU de 8-16 GB: alternativa a API comerciales para autocompletado, explicacion de comandos y depuracion de tests en proyectos individuales.

## Benchmarks y rendimiento

El autor publica resultados en llama.cpp `b13710` con CUDA, `llama-server --jinja`, `temperature=0.0` y `enable_thinking=False`, comparando sus tres GGUF frente a los GGUF equivalentes de `google/gemma-4-12B-it-qat` (incluido `google/gemma-4-12B-it-qat-q4_0-gguf`) sobre un conjunto de test freshly held-out de 58 elementos, sin solapamiento exacto y sin duplicados aproximados de 5-gramas. La composicion del conjunto es: 15 tareas de ejecucion de tests unitarios en Python (MBPP), 15 de razonamiento matematico (GSM8K + MATH-500), 13 de CLI/Bash (NL2SH-ALFA + nl2bash), 8 de diffs unificados de Python (CommitPackFT) y 7 de tool calling (Glaive).

La tabla comparativa con las puntuaciones completas por cuantizacion aparece truncada en la informacion proporcionada: solo esta disponible el encabezado con las columnas quantizacion, stock Gemma 4 12B QAT, Melius-12B-QAT, victorias/derrotas/empates emparejados, delta con intervalo de confianza bootstrap al 95 % y desglose por materia. Por tanto, las cifras concretas de las filas no estan disponibles. Si el autor indica como orientacion que Q4_K_M es la opcion por defecto con la mejor puntuacion en test fresh y mejor equilibrio calidad/velocidad, y que Q5_K_M es la opcion de mayor precision en ejecucion de Python no vista.

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion segun la guia del autor para contextos de 8K a 64K: Q4_K_M, entre 9 y 12 GB; Q5_K_M, entre 10 y 14 GB; Q4_0, entre 8 y 11 GB.
- Tamano en disco de los ficheros: 6,50 GB (Q4_0), 6,87 GB (Q4_K_M) y 7,96 GB (Q5_K_M); el repositorio completo ocupa 22,9 GB.
- GPU recomendadas: el autor no publica una lista especifica de GPU (A100, H100, RTX 4090, etc.). Los benchmarks se ejecutaron con CUDA en llama-server; la recomendacion anunciada es hardware con 8-16 GB de VRAM o memoria unificada, lo que incluye GPU consumer de gama media y portatiles.
- Cabecera en GPU consumer: si, con 8-16 GB; el modelo esta disenado expresamente para ese rango y para inferencia solo en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` para tool calling nativo), Hermes Agent, LM Studio y Ollama. El tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Solo se menciona que Q4_0 ofrece la inferencia mas rapida en CPU y en dispositivos edge, y que Q4_K_M ofrece el mejor equilibrio velocidad/calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Melius-12B-QAT (Flownium) | 11.907.350.576 | no disponible | GGUF (Q4_0, Q4_K_M, Q5_K_M) | Apache 2.0 | Afinado QAT-LoRA sobre Gemma 4 12B QAT, orientado a terminal, codigo y tool calling |
| google/gemma-4-12B-it-qat-q4_0-unquantized (Google) | 12B (estimado por nombre) | no disponible | BF16 (checkpoint sin cuantizar) | no disponible en la informacion proporcionada | Modelo base del que deriva Melius; referencia frente a la que se miden los deltas |
| google/gemma-4-12B-it-qat-q4_0-gguf (Google) | 12B (estimado por nombre) | no disponible | GGUF Q4_0 | no disponible en la informacion proporcionada | GGUF oficial de Google usado como comparador en los benchmarks del autor |

No se dispone de datos numericos de rendimiento de los modelos comparados dentro de la informacion proporcionada, por lo que la comparativa de calidad queda limitada a la estructura del test del autor sin cifras publicadas.

## Limitaciones y advertencias

- Sesgos: son los heredados del checkpoint base `google/gemma-4-12B-it-qat-q4_0-unquantized` y de los datasets de codigo, shell y tool calling empleados en el afinado; la informacion disponible no detalla auditoria de sesgos.
- Riesgo de alucinacion: como cualquier LLM de 12B, puede inventar comandos, rutas, APIs o argumentos de herramientas; en un agente de terminal conviene ejecutar con permisos limitados y validacion previa (`bash -n`, tests, revision humana).
- Idioma: el modelo esta etiquetado solo para ingles; su rendimiento en castellano u otros idiomas no esta garantizado ni medido.
- Contexto: la longitud maxima de contexto no se indica en la informacion disponible; la guia de memoria solo cubre hasta 64K, sin afirmar que el modelo lo soporte de forma efectiva.
- Licencia: Apache 2.0 sobre la derivacion, pero las condiciones de la licencia de Gemma (base de Google) deben revisarse antes de uso comercial o redistribucion, ya que los metadatos del autor no aclaran como aplica sobre un derivado de Gemma.
- Metadatos inconsistentes: la libreria declarada es `hermes` en lugar de un formato estandar de llama.cpp, y la model card esta parcialmente truncada; conviene verificar los ficheros GGUF y sus configuraciones antes de desplegar en produccion.
- Adopcion practica: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado el 2026-12-25, por lo que no hay evidencia comunitaria de estabilidad o reproducibilidad.
- Los benchmarks del autor emplean un conjunto de solo 58 elementos, de dominio muy especifico y con configuracion determinista (`temperature=0.0`, thinking desactivado); las conclusiones no se extrapolan directamente a otros dominios o a decodificacion con muestreo.
- Valores de escalado y calibracion de cuantizacion: los ficheros estan pensados para Q4/Q5; usarlos en precisiones inferiores (Q2, Q3) o superiores (FP16) queda fuera de lo validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flownium/melius-12b-qat-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- GGUF oficial de Google citado en los benchmarks: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
