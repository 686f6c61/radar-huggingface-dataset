# catcam/Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4

## Resumen

Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4 es una cuantizacion no oficial en MLX del modelo meta-models/Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs. La publica el usuario catcam en Hugging Face y esta orientada a ejecutar el modelo en un Mac con Apple Silicon de 24 GB de memoria unificada, algo que el checkpoint original en precision completa no permite.

El autor ha aplicado una cuantizacion mixta de 3 y 4 bits con `mlx_lm.convert` (grupo de 64), reduciendo los pesos a unos 12 GB en disco, y ha eliminado el codificador de percepcion (vision tower, adaptador y proyeccion), de modo que la variante solo acepta texto. Tambien ha cambiado la plantilla de chat para que el esfuerzo de razonamiento por defecto sea `medium` en lugar de `xhigh`, ya que en `xhigh` la version cuantizada entra en bucles de razonamiento y a menudo no concluye dentro de 6000 tokens.

Es relevante porque demuestra que un modelo de 30B puede ejecutarse en local en hardware de consumo de Apple con velocidades utilizables (unos 9,3 tok/s de decodificacion) manteniendo un rendimiento razonable en tareas de codigo, aunque con perdidas medibles frente al modelo completo servido por API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer, libreria MLX `muse_glimmer`) |
| Parametros totales | no disponible (el nombre del modelo indica 30B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta 3/4 bits (`mixed_3_4`), group size 64 |
| Idiomas soportados | no disponible (la model card menciona pruebas en croata e ingles) |
| Licencia | Apache 2.0 (sujeta ademas a la USAGE_POLICY.md de Meta) |
| Formato de pesos | safetensors (MLX), ~12,8 GB de tamano de repositorio |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card de esta variante solo indica que el modelo base pertenece a Meta Superintelligence Labs y que el checkpoint original incluye un codificador de percepcion con vision tower, adaptador y proyeccion, lo que confirma que el modelo original es multimodal.

La modificacion aplicada por catcam consiste en tres cambios: eliminacion de los modulos de vision (prefijos `model.vision_tower`, `model.vision_adapter` y `model.vision_projection`), cuantizacion con `mlx_lm.convert` usando el predicado `mixed_3_4` y grupo de 64, y ajuste de la plantilla de chat para fijar `reasoning_effort` en `medium` por defecto. La model card documenta un problema de conversion: `Model.sanitize` de `mlx_lm.models.muse_glimmer` descarta claves que empiezan por `vision_tower`, pero el checkpoint las almacena con el prefijo `model.vision_tower*`, lo que provoca el error "Received 809 parameters not in model"; el autor incluye un parche que filtra esos prefijos antes de llamar al sanitize original.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con esfuerzo configurable (`reasoning_effort`: `xhigh`, `high`, `medium`) mediante etiquetas think en la plantilla de chat.
- Generacion de codigo: el autor reporta 13/14 en un conjunto privado de tareas Python (parsing, cache LRU, checksum OIB, numeros romanos, ordenacion topologica, SQL, retry/backoff, calculadora de expresiones sin eval, justificacion de texto, Dijkstra, async gather con limite, JSON path, base64 desde cero).
- Respuestas en croata: en 10 preguntas de conocimiento practico, todas las respuestas factuales fueron correctas y el modelo respondio "no lo se" en lugar de inventar cuando no sabia.
- No soporta entrada de imagen: el codificador de vision ha sido eliminado en esta variante.
- No hay informacion disponible sobre tool calling, function calling, uso de agentes o capacidades de audio.

## Casos de uso

- Asistente de programacion en local en un Mac de 24 GB: el modelo resuelve tareas de codigo Python de dificultad media (13/14 en el conjunto privado del autor) y puede invocarse con `mlx_lm.generate` o desde oMLX sin conexion a servicios externos.
- Consultas de conocimiento general sin conexion: en las pruebas del autor respondio correctamente a preguntas factuales en croata y admitio desconocimiento ante un dato que no conocia, lo que lo hace util para Q&A offline con control de alucinaciones.
- Prototipado de aplicaciones de chat con razonamiento: el parametro `reasoning_effort` permite ajustar el coste de tokens por peticion (de `medium` a `high` o `xhigh`) segun la dificultad de la tarea.
- Evaluacion de modelos en Apple Silicon: sirve como referencia para medir el impacto de la cuantizacion mixta 3/4 bits frente al modelo completo (4/4 tareas resueltas por API frente a 3/4 en local con `medium`).
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse integramente en local, el codigo y los datos no salen del equipo, lo que encaja en entornos donde no se permite enviar informacion a APIs externas.
- Educacion y experimentacion: el modelo y su proceso de conversion estan documentados, incluido el parche para `Model.sanitize`, lo que facilita reproducir la cuantizacion o adaptarla a otros tamanos de memoria.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de conjuntos privados y mediciones de rendimiento en un M5 de 24 GB con oMLX 0.8.6 y esfuerzo `medium`.

| Metrica | Resultado |
|---|---|
| Tareas de codigo Python (14 tareas privadas) | 13/14 (un fallo en el manejo de errores del decodificador base64) |
| Tareas de codigo con `xhigh` (4 tareas duras) | 0/4 |
| Tareas de codigo con `high` (4 tareas duras) | 2/4 |
| Tareas de codigo con `medium` (4 tareas duras) | 3/4 |
| Modelo completo via API (4 tareas duras) | 4/4, con 800-2100 tokens |
| Velocidad de decodificacion | ~9,3 tok/s |
| Velocidad de prefill | ~200 tok/s |
| Tiempo de carga | ~3,5 s |
| Comparativa local: Qwen4-35B-A3B 3 bits | 13/14 en el mismo conjunto de codigo |

## Requisitos de hardware

- Memoria: aproximadamente 12 GB de memoria unificada libre; el autor recomienda cerrar aplicaciones pesadas en un Mac de 24 GB.
- GPU: Apple Silicon (M5 de 24 GB en las mediciones del autor); no se indican otros chips compatibles.
- No cabe en GPU consumer de NVIDIA ni en GPUs sin memoria unificada, ya que el formato es MLX y requiere Apple Silicon.
- Ajuste del sistema: si macOS no permite reservar suficiente memoria GPU, el autor sugiere `sudo sysctl iogpu.wired_limit_mb=20480` (se reinicia al reiniciar el equipo; devolver a `=0`).
- Despliegue: `mlx-lm` (en una version con soporte para `muse_glimmer`) y oMLX (copiando la carpeta a `~/.omlx/models/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~9,3 tok/s de decodificacion, ~200 tok/s de prefill y ~3,5 s de carga en M5 de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento en el conjunto de codigo del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4 | 30B (segun nombre, sin verificar) | MLX mixta 3/4 bits | no disponible | 13/14 | Apache 2.0 + USAGE_POLICY de Meta | Hugging Face (catcam) |
| Qwen4-35B-A3B (3 bits, local) | 35B (segun nombre) | 3 bits | no disponible | 13/14 | no disponible | local, segun el autor |
| Muse-Glimmer-1.5-30B (completo via API) | 30B (segun nombre) | precision completa | no disponible | 4/4 en 4 tareas duras | Apache 2.0 + USAGE_POLICY de Meta | API alojada, segun el autor |

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no proviene de Meta y no cuenta con soporte del desarrollador original.
- Solo texto: no admite imagenes porque se ha eliminado el codificador de vision.
- Perdida de calidad frente al modelo completo: 3/4 frente a 4/4 en las tareas duras de codigo, y en `xhigh` la version cuantizada entra en bucles de razonamiento y no concluye en 6000 tokens.
- El esfuerzo por defecto se ha cambiado a `medium`; para tareas que requieran `xhigh` hay que pasarlo explicitamente y asumir el riesgo de bucles.
- Riesgo de alucinacion y errores factuales: en las pruebas en croata, los nombres comunes de setas fueron incorrectos (aunque los nombres en latin eran correctos) y la respuesta sobre hemorragias colocaba el torniquete tarde para sangrado arterial; el autor advierte explicitamente de no confiar en ningun LLM para primeros auxilios.
- Los resultados provienen de conjuntos privados pequenos, no de benchmarks estandar, por lo que no son directamente comparables con cifras publicadas de otros modelos.
- Licencia Apache 2.0, pero el uso esta ademas sujeto a la USAGE_POLICY.md de Meta incluida en el repositorio; conviene revisarla antes de un uso comercial.
- Requiere Apple Silicon con al menos 24 GB de memoria unificada para funcionar con holgura; no es desplegable en GPUs NVIDIA con los formatos indicados.
- No hay informacion disponible sobre sesgos, idiomas soportados oficialmente ni longitud de contexto maxima.

## Enlaces

- Hugging Face: https://huggingface.co/catcam/Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Los resultados de busqueda web no contienen enlaces relevantes al modelo (solo paginas de Cat Cams, fabricante de arboles de levas, sin relacion).
