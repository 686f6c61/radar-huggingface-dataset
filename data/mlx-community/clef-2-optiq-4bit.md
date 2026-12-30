# mlx-community/clef-2-OptiQ-4bit

## Resumen

`mlx-community/clef-2-OptiQ-4bit` es una cuantizacion mixta en formato MLX del modelo `Cloudflare/clef-2`, un modelo de decision de Cloudflare construido sobre el backbone Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del backbone). La cuantizacion la publica la organizacion `mlx-community` mediante el toolkit `mlx-optiq`, orientado a ejecutar modelos en Apple Silicon.

El modelo no genera texto: recibe un estado (un fragmento de informacion en lenguaje natural) y un conjunto de preguntas tipadas (si/no, eleccion entre opciones y puntuacion) y devuelve, en una sola pasada forward, una probabilidad para cada opcion de cada pregunta. La interfaz de peticion y respuesta replica la API de Jev / SystemOne, con lo que se evita cualquier parseo de salida generada.

Su relevancia practica es de despliegue: el repo ocupa 33,7 GB en disco gracias a una asignacion de bits por capa (3, 4, 5, 6 y 8 bits), lo que permite servir el modelo en equipos con memoria unificada de Apple Silicon inferior al tamano del modelo mediante streaming de pesos de expertos desde SSD. Es una publicacion muy reciente (creada el 29 de diciembre de 2026) y no cuenta con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con cabeza de esquema conjunto para decisiones tipadas |
| Parametros totales | No disponible de forma verificada; el backbone Qwen4-35B-A3B sugiere 35B totales |
| Parametros activos | No disponible de forma verificada; el backbone Qwen4-35B-A3B sugiere 3B activos |
| Longitud de contexto | No disponible (la guia de decision models de mlx-optiq la documenta, pero no se indica el valor) |
| Tipos de cuantizacion | Mixta OptiQ: 63 capas a 3-bit, 41 a 4-bit, 69 a 5-bit, 80 a 6-bit, 449 a 8-bit; torre de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (pesos principales + `optiq_vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base, `Cloudflare/clef-2`, es un modelo de decision derivado de Qwen4-35B-A3B. Su funcionamiento es el de un clasificador estructurado: en una unica pasada forward sobre un estado textual y un esquema de preguntas tipadas, emite probabilidades por opcion, sin decodificacion autoregresiva de texto. El pipeline declarado en el Hub es `text-classification`, coherente con este diseño. La model card menciona una "joint schema head" (cabeza de esquema conjunto) cuyos pesos permanecen sin cambios respecto al modelo base en esta cuantizacion, y una torre de vision en bf16 tambien heredada del base.

Esta version concreta no se ha reentrenado: es una cuantizacion de precision mixta de `Cloudflare/clef-2` generada con `mlx-optiq`. La asignacion de bits por capa se reutiliza de la cuantizacion `Qwen4-35B-A3B-OptiQ-4bit` del propio backbone y no se ha vuelto a medir sobre este modelo. La etiqueta "4bit" identifica la familia de cuantizacion, no un promedio real de bits. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Clasificacion y decision estructurada sobre estado textual con tres tipos de pregunta: booleana (si/no, `noul` en el ejemplo de la card), eleccion entre opciones con criterios y puntuacion.
- Salida de probabilidades por opcion en una sola pasada forward, sin texto generado ni necesidad de parseo.
- Exposicion directa vía API compativel con Jev / SystemOne (`/v1/systemone`) con el servidor `mlx-optiq`.
- Soporte de esquemas compuestos: varias preguntas de distinto tipo en la misma peticion.
- Ejecucion en Apple Silicon con streaming de pesos de expertos desde SSD cuando la memoria disponible es menor que el modelo.
- Capacidad de vision no activa: el repo incluye la torre de vision en bf16, pero la entrada de imagenes o video se rechaza explicitamente con un error, por lo que en la practica solo acepta texto.
- No disponible: tool calling general, generacion de codigo libre, agentes multi-paso o razonamiento extenso, que no son el proposito de un modelo de decision.

## Casos de uso

- Triaje de incidencias y urgencias en soporte: el modelo recibe la descripcion de un ticket y varias preguntas tipadas ("¿es urgente?", "¿a que equipo corresponde?") y devuelve la probabilidad de cada opcion, util para enrutado automatico sin parsear texto.
- Monitorizacion de estado de produccion: frente a fragmentos de logs o alertas, evalua preguntas booleanas como "¿se esta degradando a los usuarios?" y puntuaciones de severidad, integrable en pipelines de alertado.
- Moderacion y politica de contenido: con preguntas de eleccion y criterios predefinidos, obtiene probabilidades por categoria para clasificar contenido con umbrales explicables.
- Enrutado de modelos en pipelines de IA: como decision model que decide que tratamiento aplicar a una peticion (por ejemplo, si escalar a un modelo grande o resolver con uno pequeno) con una latencia de una pasada.
- Ejecucion local en portatiles y estaciones Apple Silicon: los 33,7 GB en disco y el streaming de expertos permiten servir el modelo en Macs con memoria inferior al del modelo, util para prototipos y entornos sin GPU dedicada.
- Evaluacion de candidatos o solicitudes: con preguntas de puntuacion y criterios, produce una distribucion de puntuaciones por opcion para priorizar colas o solicitudes, sin generar explicaciones de texto.
- Experimentacion con cuantizacion mixta en MLX: el repo sirve de referencia para estudiar el reparto de bits por capa (3/4/5/6/8 bits) en un MoE y su efecto en tareas de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta cuantizacion no fue evaluada y remite a la card de `Cloudflare/clef-2` para los resultados del modelo original, que no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Espacio en disco: 33,7 GB (pesos MLX en safetensors, incluyendo `optiq_vision.safetensors` en bf16).
- Memoria: no disponible un requisito exacto; en Apple Silicon se puede servir con memoria unificada inferior al tamano del modelo mediante streaming de pesos de expertos desde SSD, lo que reduce la memoria necesaria a costa de latencia de lectura.
- Aceleradores: disenado para Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-optiq` (`pip install -U mlx-optiq`, `optiq serve --model mlx-community/clef-2-OptiQ-4bit`), que activa automaticamente el endpoint de decisiones `POST /v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La arquitectura MoE con expertos activados por token y la precision mixta con capas a 8-bit implican que el rendimiento dependera fuertemente del ancho de banda de memoria y del almacenamiento en caso de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlx-community/clef-2-OptiQ-4bit` | 35B (MoE, 3B activos segun backbone) | No disponible | Decision model (clasificacion tipada) | Apache 2.0 | MLX / mlx-optiq |
| `mlx-community/clef-OptiQ-4bit` (Clef, 27B) | 27B | No disponible | Decision model | No disponible | MLX / mlx-optiq |
| `mlx-community/clef-flash-OptiQ-4bit` (Clef-Flash, 9B) | 9B | No disponible | Decision model | No disponible | MLX / mlx-optiq |
| `Cloudflare/clef-2` (modelo base) | 35B (MoE, segun backbone) | No disponible | Decision model | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo acepta texto: las peticiones con imagenes o video se rechazan con un error, aunque la torre de vision este presente en bf16.
- No es un modelo generativo: no explica sus respuestas ni produce texto libre; la salida son probabilidades por opcion y el umbral de decision lo fija el usuario.
- La cuantizacion no ha sido evaluada: no hay datos que respalden su calidad frente al modelo base, y el reparto de bits se reutilizo de otra cuantizacion del backbone sin medirlo de nuevo.
- La etiqueta "4bit" no describe la precision media real (hay 449 capas a 8-bit y 80 a 6-bit).
- Los idiomas soportados no estan documentados, por lo que la calidad multilingue no puede asumirse.
- La longitud de contexto no esta publicada en la informacion disponible.
- Riesgo de sesgo y alucinacion: no hay informacion sobre sesgos ni sobre calibracion de probabilidades; en produccion conviene validar la calibracion de las salidas con datos propios antes de usar umbrales automaticos.
- Licencia Apache 2.0: permite uso comercial, pero la informacion disponible no detalla condiciones adicionales del modelo base `Cloudflare/clef-2`, que conviene revisar.
- Dependencia de implementacion: el cifrado de la cuantizacion es especifico de MLX y `mlx-optiq`; no se documentan rutas de despliegue alternativas.
- El recuento de parametros del Hub no esta verificado; las cifras de 35B/3B provienen de la nomenclatura del backbone Qwen4-35B-A3B y deben confirmarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlx-community/clef-2-OptiQ-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Toolkit de cuantizacion: https://mlx-optiq.com
- Guia de modelos de decision: https://mlx-optiq.com/docs/decision-models
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Cuantizzacion del backbone reutilizada: https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit
- Clef (27B): https://huggingface.co/mlx-community/clef-OptiQ-4bit
- Clef-Flash (9B): https://huggingface.co/mlx-community/clef-flash-OptiQ-4bit
