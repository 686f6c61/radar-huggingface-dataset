# ipattis/Inkling-2-Mini-Pager

## Resumen

Inkling-2-Mini-Pager es un adaptador LoRA de rango bajo de 6,7 MB desarrollado por el usuario ipattis sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es ensenar al modelo base a resolver consultas de enrutamiento sobre varias tablas encadenadas y devolver directamente una de seis opciones (A-F) sin emitir razonamiento escrito. El adaptador se entreno mediante destilacion de conocimiento a partir de respuestas y puntuaciones verificadas generadas por openai/gpt-oss-20b sobre 1.719 ejemplos sinteticos.

La relevancia de esta publicacion reside en su enfoque: demuestra que un adaptador de apenas 6,7 MB puede inducir un modo de respuesta corto y directo, reduciendo el numero de tokens generados a cinco por consulta (la letra mas cuatro tokens de formato o parada) y eliminando por completo el contenido en el canal de razonamiento. En 684 preguntas sinteticas retenidas, la version de tres pasos del adaptador acerto 680.

El modelo esta orientado a Apple Silicon y se distribuye en formato MLX/Safetensors con un cargador personalizado. Su licencia Apache 2.0 permite uso comercial, si bien requiere descargar el modelo base por separado (aproximadamente 20 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Inkling-2-Mini, descrito en tags como looped-transformer) |
| Parametros totales | Adaptador de 6,7 MB (96 tensores LoRA en FP32); parametros del base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en FP32; el base se descarga aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 archivos, uno por capa fisica adaptada) en formato MLX; indice en model.safetensors.index.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo que modifica 12 capas fisicas del modelo base thinkingmachines/Inkling-2-Mini (pinneado al commit 5703cc2), un modelo con arquitectura MoE y looped-transformer segun las etiquetas de la model card. El adaptador consta de 96 tensores en precision FP32 mapeados a traves de un indice propio y se carga mediante un loader personalizado incluido en el repositorio (station/release.py), ya que los cargadores genericos de PEFT y Transformers no han sido validados para esta disposicion.

El entrenamiento se realizo por destilacion de conocimiento: se generaron 1.719 respuestas y puntuaciones verificadas con el profesor openai/gpt-oss-20b (commit 6cee5e8) sobre datos sinteticos de enrutamiento multi-salto. La tarea consiste en seguir una cadena de tablas (alerta, servicio, equipo, pager) y devolver una letra A-F. La version publicada corresponde a un adaptador de tres pasos ("three-pass adapter"), donde pasadas adicionales mejoran el rendimiento en rutas mas largas que los ejemplos de entrenamiento. El modelo aprende a omitir por completo el razonamiento escrito, emitiendo cero tokens en el canal de razonamiento incluso con decodificacion greedy sin restricciones.

## Capacidades

- Generacion de texto en ingles orientada a tareas de enrutamiento multi-salto sobre tablas encadenadas.
- Respuesta directa con una unica letra (A-F) en cinco tokens generados, sin razonamiento intermedio.
- Seguimiento de cadenas de tablas con orden explicito en el prompt (alerta, servicio, equipo, pager).
- Modo opcional `--rank` que admite un prefijo de canal final y selecciona la letra por puntuacion.
- Integracion con MLX-VLM y MLX-LM sobre Apple Silicon.
- Capacidad de generalizacion a rutas mas largas que las vistas en entrenamiento al aumentar el numero de pasadas.
- No dispone de soporte documentado de tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutamiento de alertas y guardias: el modelo sigue las tablas de alerta, servicio, equipo y pager para devolver el pager correcto (A-F) en una sola letra. Es adecuado porque elimina el razonamiento escrito y responde en cinco tokens, reduciendo la latencia y el coste por consulta.
- Integracion en pipelines de on-call: con 252 ms de media por peticion frente a los 464 ms del profesor gpt-oss-20b, puede colocarse delante de un sistema de gestion de incidencias para clasificar alertas en tiempo real.
- Ejecucion local en Apple Silicon: el despliegue en un M5 Max con 128 GB de memoria unificada permite ejecutar el sistema sin servicios de inferencia remotos ni pesos de GPT-OSS.
- Validacion offline de etiquetas: el repositorio incluye un solver independiente de tablas que verifica etiquetas y puntuaciones, util para auditar predicciones antes de produccion.
- Reduccion de costes por tokens: con una tasa ilustrativa, el prompt y la respuesta mas cortos reducen el coste estimado por tokens en un 52,1% respecto al profesor, lo que lo hace atractivo para alto volumen de consultas.
- Deteccion de memorizacion en evaluacion: los pares de ejemplos con asignaciones intercambiadas permiten comprobar que el modelo no memoriza destinos fijos para una misma alerta.

## Benchmarks y rendimiento

| Modelo | On-call / 360 | Shipping / 180 | 5-6 pasos / 144 | Thinking | Output | Total | Media ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor GPT-OSS 20B | 355 | 180 | 142 | 31,5 | 42,5 | 221,5 | 464 |
| Inkling 2 Mini original | 360 | 180 | 144 | 72,6 | 80,6 | 212,6 | 2313 |
| Adaptador de tres pasos sobre 684 preguntas retenidas | 680 de 684 correctas (agregado) | |||||

Todos los aciertos del adaptador en las 684 preguntas retenidas se obtuvieron con cinco tokens generados por respuesta, cero tokens de razonamiento y decodificacion greedy sin restricciones. Los datos exactos por subconjunto del adaptador publicados en la model card estan truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB de memoria MLX durante el proceso de inferencia probado; el modelo base requiere unos 20 GB de descarga. Se recomienda dejar margen adicional para el sistema operativo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; la configuracion probada es Apple M5 Max con 128 GB de memoria unificada, Metal y Python 3.12.
- Cabe en GPU de consumo: no hay datos para GPU NVIDIA o consumer discrete; el repositorio solo documenta ejecucion en Apple Silicon.
- Opciones de despliegue: MLX 0.33.0, MLX-LM 0.32.2 y MLX-VLM 0.8.6 con Transformers 5.27.1 (entorno bloqueado en requirements.lock). El despliegue se realiza mediante el cargador personalizado del repositorio (station.route.Router o python -m station.route).
- Latencia y throughput: 252 ms de media por peticion en las 360 preguntas de on-call, frente a 464 ms del profesor gpt-oss-20b con un modelo caliente. El primer request incluye arranque de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pager (adaptador) | 6,7 MB de LoRA | No disponible | 680/684 en holdout sintetico; 252 ms/peticion | Apache 2.0 | Hugging Face (repo ipattis) |
| Inkling 2 Mini original | No disponible | No disponible | 360/360 on-call; 180/180 shipping; 144/144 en 5-6 pasos; 2313 ms/peticion | No disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| GPT-OSS 20B (profesor) | No disponible | No disponible | 355/360 on-call; 180/180 shipping; 142/144 en 5-6 pasos; 464 ms/peticion | No disponible | Hugging Face (openai/gpt-oss-20b) |

El original Inkling 2 Mini obtiene mas aciertos brutos que el adaptador en algunas particiones, pero con 72,6 tokens de razonamiento y 2313 ms por peticion. El adaptador prioriza latencia y coste por tokens, con un intercambio de precision marginal en los holdouts.

## Limitaciones y advertencias

- El modelo unicamente responde con una letra A-F; no es un asistente general de genera texto abierto.
- Solo soporta ingles.
- Los cargadores genericos de PEFT y Transformers no han sido validados para la disposicion de tensores; es obligatorio usar el loader incluido.
- El modelo se evaluo unicamente en Apple Silicon con MLX; no hay evidencia de ejecucion en CUDA o CPU.
- Se recomienda tratar respuestas nulas, errores o paradas inesperadas como fallo.
- El adaptador se entreno con datos sinteticos generados por un profesor; puede heredar sesgos y errores del dataset sintetico.
- El repo ocupa 0,0 GB en Hugging Face y el modelo base debe descargarse por separado (unos 20 GB), con autenticacion para copias privadas.
- La licencia Apache 2.0 del adaptador es permisiva, pero deben revisarse las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipattis/Inkling-2-Mini-Pager
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini (commit 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c)
- Profesor: https://huggingface.co/openai/gpt-oss-20b (commit 6cee5e81ee83917806bbde320786a8fb61efebee)
