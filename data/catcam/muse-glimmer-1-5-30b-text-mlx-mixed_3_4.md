# catcam/Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4

## Resumen

Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4 es una cuantizacion no oficial en formato MLX del modelo meta-models/Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario catcam. La variante elimina por completo el codificador de percepcion (torre de vision, adaptador y proyeccion), por lo que el modelo resultante es exclusivamente de texto y no acepta imagenes. La cuantizacion se realizo con mlx_lm.convert usando el predicado mixed_3_4 con tamano de grupo 64, dejando los pesos en unos 12 GB en disco.

El objetivo es ejecutar un modelo de 30.000 millones de parametros en un Mac con Apple Silicon y 24 GB de memoria unificada, algo inviable con los pesos originales. Ademas, se modifico la plantilla de chat para fijar el esfuerzo de razonamiento por defecto en medium en lugar del xhigh original, ya que en esta cuantizacion el modo xhigh entra en bucles de razonamiento y no converge dentro de 6000 tokens.

Su relevancia radica en demostrar que es posible mantener un rendimiento de codigo cercano al modelo completo (13/14 en un conjunto privado de tareas Python) con menos de la mitad de los pesos y en hardware de consumo, aunque con limitaciones de velocidad (en torno a 9,3 tok/s en decodificacion) y sin soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para texto (arquitectura muse_glimmer en mlx_lm; el codificador de vision ha sido eliminado) |
| Parametros totales | 30B segun el nombre del modelo base (no verificado de forma independiente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed 3/4-bit, tamano de grupo 64 |
| Idiomas soportados | no disponible (la model card menciona pruebas en croata, pero no declara lista oficial) |
| Licencia | apache-2.0 (sujeta ademas a USAGE_POLICY.md de Meta) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs. Emplea la arquitectura muse_glimmer implementada en mlx_lm; la model card no detalla si es un transformer denso o MoE, ni datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO. El checkpoint original incluye componentes de vision (vision_tower, vision_adapter y vision_projection) que han sido eliminados en esta variante.

La conversion requirio un parche sobre `Model.sanitize` de mlx_lm.models.muse_glimmer, porque el sanitizador descarta claves que empiezan por `vision_tower` pero el checkpoint las almacena con prefijo `model.`, lo que provocaba el error "Received 809 parameters not in model". El ajuste de la plantilla chat_template.jinja cambia el esfuerzo de razonamiento por defecto de xhigh a medium, configurable por peticion mediante `reasoning_effort` o `chat_template_kwargs`.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo think, con niveles de esfuerzo (`xhigh`, `high`, `medium`) configurables por peticion.
- Generacion de codigo: en una prueba privada de 14 tareas Python (LRU cache, topological sort, Dijkstra, base64 desde cero, SQL, parser de expresiones sin eval, retry/backoff, entre otras) resolvio 13.
- Matemáticas y problemas de logica (se menciona un puzzle logico resuelto correctamente en la bateria de preguntas en croata).
- Q&A factual con comportamiento de absteccion: ante una pregunta sobre un dato desconocido respondio "I don't know".
- Sin soporte de vision ni audio: el codificador de percepcion fue eliminado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y multi-step reasoning: no disponibles como caracteristica declarada; el razonamiento extendido esta limitado por el problema de convergencia de la cuantizacion en modos altos.
- Capacidades multilingues: no declaradas oficialmente; se probo con 10 preguntas en croata con respuestas factuales correctas, salvo nombres comunes de setas (los nombres en latin si fueron correctos).

## Casos de uso

- Programacion asistida en local sobre Mac: generar funciones y scripts Python (caches LRU, algoritmos de grafos, parsers) sin enviar codigo a la nube, usando `mlx_lm.generate` o oMLX con `--max-tokens 4000`.
- Prototipado de agentes y asistentes con razonamiento moderado: fijando `reasoning_effort="medium"` se obtiene un equilibrio estable entre profundidad y consumo de tokens, evitando los bucles de xhigh.
- Asistencia offline en entornos sin conexion: Q&A en portatiles Apple Silicon sin acceso a internet, ya que el modelo cabe en 12 GB de memoria unificada.
- Educacion y depuracion de ejercicios de algoritmos: respuestas razonadas con explicacion paso a paso en Python para tareas de nivel intermedio.
- Generacion de codigo de infraestructura y consultas SQL: tareas de una sola respuesta donde la tasa de 9,3 tok/s es aceptable.
- Evaluacion experimental de cuantizacion mixed 3/4-bit: comparar rendimiento del modelo completo en API frente a la version cuantizada en local sobre el mismo conjunto de prompts.
- Uso en idiomas minoritarios como el croata con reservas: util para borradores y consultas factuales, pero no para terminologia especializada como micologia o primeros auxilios.

## Benchmarks y rendimiento

Datos de pruebas privadas del autor (M5, 24 GB, oMLX 0.8.6, esfuerzo medium); no son benchmarks estandar.

| Tarea | Resultado | Referencia |
|---|---|---|
| 4 tareas de codigo dificiles, effort xhigh | 0/4 | — |
| 4 tareas de codigo dificiles, effort high | 2/4 | — |
| 4 tareas de codigo dificiles, effort medium | 3/4 | 4/4 en modelo completo via API (800-2100 tokens) |
| Conjunto privado de 14 tareas Python | 13/14 | Qwen4-35B-A3B 3-bit local: 13/14 |
| Velocidad de decodificacion | ~9,3 tok/s | — |
| Velocidad de prefill | ~200 tok/s | — |
| Tiempo de carga | ~3,5 s | — |
| Q&A en croata (10 preguntas) | respuestas factuales correctas; "no lo sé" ante dato desconocido; nombres comunes de setas incorrectos | — |

## Requisitos de hardware

- Memoria: unos 12 GB de memoria unificada libre; en maquinas de 24 GB hay que cerrar aplicaciones pesadas.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (equipo de referencia: M5). No se contempla GPU NVIDIA.
- Cabida en GPU de consumo: solo Mac con Apple Silicon de 24 GB o superior; no supera la memoria de una RTX de 24 GB sin soporte MLX.
- Ajuste del sistema: si macOS no reserva suficiente memoria GPU, ejecutar `sudo sysctl iogpu.wired_limit_mb=20480` (se reinicia al reiniciar; volver a `=0` para deshacer).
- Opciones de despliegue: mlx_lm (requiere una version con soporte de muse_glimmer) y oMLX 0.8.6 copiando la carpeta en `~/.omlx/models/`.
- Latencia y throughput medidos: ~9,3 tok/s de decodificacion, ~200 tok/s de prefill, carga ~3,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| catcam/Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4 | 30B (nombre del base) | no disponible | 13/14 en conjunto privado Python; 3/4 en tareas dificiles (medium) | apache-2.0 + USAGE_POLICY de Meta | Hugging Face, 128 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | 4/4 en tareas dificiles (API, 800-2100 tokens) | apache-2.0 | Hugging Face (oficial) |
| Qwen4-35B-A3B (cuantizacion 3-bit local) | 35B | no disponible | 13/14 en el mismo conjunto privado | no disponible | no disponible |

## Limitaciones y advertencias

- No es una publicacion oficial de Meta; el autor declara que el modelo fue cuantizado y probado por catcam con ayuda de Claude.
- Sin entrada de imagenes: el codificador de vision fue eliminado.
- En esfuerzo xhigh el modelo cuantizado razona en circulos y no termina dentro de 6000 tokens; se recomienda medium por defecto.
- Rendimiento sensiblemente inferior al modelo completo en tareas de codigo dificiles (3/4 frente a 4/4 en API).
- Idiomas no declarados oficialmente; los nombres comunes de especies en croata fueron incorrectos aunque los latin correctos.
- No debe usarse para primeros auxilios ni decisiones medicas: la propia model card advierte que la respuesta sobre hemorragias situaba el torniquete demasiado tarde en sangrado arterial.
- Riesgo de alucinacion moderado pero no nulo; aunque respondio "no lo sé" en un caso, el comportamiento no esta garantizado.
- Licencia Apache 2.0 heredada, sujeta a la politica de uso de Meta (USAGE_POLICY.md incluida en el repositorio).
- Tamaño de parametros sin verificar de forma independiente y contexto no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/catcam/Muse-Glimmer-1.5-30B-text-MLX-mixed_3_4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Autor: https://huggingface.co/catcam
- Los resultados de busqueda web corresponden a catcams.com y catcams.fr (fabricante de arboles de levas) y no guardan relacion con el modelo.
