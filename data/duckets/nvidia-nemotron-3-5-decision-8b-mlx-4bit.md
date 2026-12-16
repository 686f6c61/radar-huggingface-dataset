# Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit es una conversion no oficial al formato MLX cuantizado a 4 bits del modelo NVIDIA Nemotron 3.5 Decision 8B (BF16) de NVIDIA. La publica el usuario Duckets en Hugging Face y esta pensada para ejecutar el modelo en Apple Silicon y en LM Studio, aprovechando el framework MLX de Apple. El modelo base pertenece a la familia Nemotron 3.5 y esta orientado a tareas de "decision", es decir, seleccion de una opcion entre varias mediante una plantilla de decision especifica.

La conversion se realizo con mlx-lm 0.32.2 a partir de la publicacion oficial en BF16 y se cuantizo a 4 bits en formato MLX. El repositorio ocupa 4,8 GB y mantiene la misma licencia OpenMDW-1.1 del modelo original. Existe tambien una build MLX a precision completa publicada por el mismo autor.

Su relevancia es practica: permite probar un modelo de 8B parametros de NVIDIA en hardware Apple sin depender de CUDA, aunque se trata de un artefacto de terceros sin validacion oficial de NVIDIA y con un aviso explicito sobre la salida en bruto del chat (puede incluir etiquetas think sueltas y repetir la eleccion). No se dispone de datos de arquitectura, contexto ni entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de modelo base: ministral3) |
| Parametros totales | no disponible (el nombre indica 8B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (existe build MLX a precision completa) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX safetensors (repo de 4,8 GB) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento ni proceso de alineacion en la informacion disponible. El tag del modelo base apunta a `ministral3` y el nombre indica un modelo de 8B parametros, pero no hay confirmacion de tipo de transformer, numero de capas, atencion o uso de MoE.

La unica informacion tecnica del proceso es la conversion: realizada con mlx-lm 0.32.2 desde la version oficial BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`), cuantizada a 4 bits en MLX y verificada en carga y generacion dentro de LM Studio en Apple Silicon. El modelo esta disenado para producir una "decision" siguiendo una plantilla, e incluye un archivo `decision_template.jinja` para formatear la salida.

## Capacidades

- Generacion de texto en chat, orientada a tareas de decision (seleccionar una opcion entre varias).
- Salida estructurada mediante plantilla de decision (`decision_template.jinja`).
- Ejecucion local en Apple Silicon mediante MLX y en LM Studio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. La model card menciona que la salida en bruto puede incluir etiquetas think sueltas, lo que sugiere un modo de razonamiento en el modelo base, pero no se detalla.

## Casos de uso

- Clasificacion y enrutado de peticiones en local: el modelo puede recibir varias opciones y devolver una eleccion, util para decidir a que agente, herramienta o cola derivar una solicitud dentro de una aplicacion de escritorio en Mac.
- Prototipado de agentes en Apple Silicon: permite probar flujos de decision (que accion tomar a continuacion) sin GPU NVIDIA, usando LM Studio o mlx-lm como backend.
- Evaluacion comparativa de cuantizaciones: el repo sirve para medir la perdida de calidad de la cuantizacion 4-bit frente a la build MLX a precision completa del mismo autor en tareas de decision.
- Filtrado y seleccion de candidatos en pipelines de datos: dado un conjunto de opciones (por ejemplo, etiquetas o categorias), el modelo puede elegir la mas adecuada en un paso de anotacion local.
- Asistentes de escritorio con privacidad: al ejecutarse en local en un Mac, se pueden procesar decisiones sobre datos sensibles sin enviarlos a la nube.
- Formateo y parseo de decisiones en aplicaciones: integrando `decision_template.jinja` y un parser de la salida, se puede usar como componente de decision dentro de un flujo mayor (por ejemplo, seleccion de herramienta o de respuesta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 4,8 GB en 4-bit, por lo que se necesita al menos ese espacio mas el overhead de ejecucion; no se dispone de cifra oficial de memoria en inferencia.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 8 GB o superior (estimacion basada en el tamano del repo, no verificada).
- Opciones de despliegue: MLX (mlx-lm 0.32.2 o superior), LM Studio en Apple Silicon. vLLM, llama.cpp, Ollama y TGI no son compatibles con pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit (este) | 8B (segun nombre, sin verificar) | no disponible | MLX 4-bit | openmdw-1.1 | Hugging Face, conversion no oficial |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B (segun nombre) | no disponible | BF16 (safetensors) | openmdw-1.1 | Hugging Face, oficial de NVIDIA |
| Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX | 8B (segun nombre) | no disponible | MLX precision completa | openmdw-1.1 | Hugging Face, conversion no oficial |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: NVIDIA no valida ni mantiene este repositorio; cualquier problema de calidad debe contrastarse con el modelo base oficial.
- Salida en bruto no limpia: la model card advierte de que el chat puede incluir etiquetas think sueltas y repetir la eleccion dos veces; es necesario parsear la decision o usar `decision_template.jinja`.
- Cuantizacion 4-bit: puede degradar la precision en tareas de decision frente al BF16 original; no hay evaluacion publicada de esa perdida.
- Compatibilidad limitada: los pesos MLX solo funcionan en Apple Silicon con MLX o LM Studio; no son utilizables en CUDA, vLLM, llama.cpp ni Ollama.
- Sin datos de sesgos, idiomas, contexto ni alucinacion en la informacion disponible.
- Licencia OpenMDW-1.1: deben respetarse sus terminos (ver LICENSE y NOTICE del repo) antes de un uso comercial.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Build MLX a precision completa del mismo autor: https://huggingface.co/Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX
