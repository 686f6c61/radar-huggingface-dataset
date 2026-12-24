# HollowRose/kev-0.8b-voicebuilder-v2

## Resumen

Kev-0.8B Voice Builder v2 es un adaptador LoRA (con cabeza de decisión) desarrollado por HollowRose sobre el modelo base Qwen/Qwen3.5-0.8B-Base, orientado a tareas de clasificación de texto y decisión estructurada. No es un modelo generativo generalista, sino un clasificador de opciones múltiples que, en cada turno de una conversación, lee el texto del hablante junto con el estado de la interfaz y responde preguntas concretas del flujo de la aplicación "Pick Your AI Voice Builder" (ranura rellenada, intención, postura, comparaciones, hardware, etc.) en un único forward pass, devolviendo una probabilidad por cada opción.

El modelo se presenta como un checkpoint del ecosistema Kev (inspirado en el enfoque de System One de TypeSafe), con API compatible para sustituir a otros modelos de decisión en el pipeline de la aplicación. Su relevancia radica en el tamaño reducido (0,8B de parámetros base, adaptador de 0,1 GB en repositorio) combinado con una precisión reportada de 98,8% en un conjunto de desarrollo de 4.099 preguntas, lo que permite ejecutarlo en GPU de consumo con latencias de ~0,26 s por registro.

La información disponible sobre arquitectura, datos de entrenamiento, benchmarks y requisitos de hardware procede exclusivamente de la model card del autor; los campos no cubiertos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Qwen/Qwen3.5-0.8B-Base) con adaptador LoRA y cabeza de decisión (pointer head) |
| Parámetros totales | No disponible (modelo base de 0,8B; tamaño de adaptador no especificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó `--max_state 4096 --row_budget 4096` |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors + PEFT (adaptador LoRA); cabeza en `head.pt` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y añade un adaptador LoRA junto con una cabeza de decisión (pointer head) que produce una distribución de probabilidad sobre las opciones de cada pregunta. Se inicializa desde `jaredpalmer/kev-0.8b` (warm-start) y se entrena mediante la librería `kev.train`. El despliegue se realiza con el servidor `kev.serve`, que expone la misma API que el System One de TypeSafe.

Los datos de entrenamiento consisten en 3.250 registros (18.874 preguntas) generados a partir del flujo de la aplicación Voice Builder, más 693 registros para calibración y 713 para desarrollo, divididos por sesión. Las etiquetas se obtienen de dos modelos de etiquetado fuerte (Kimi K3.1 Pro y GLM-5.4): cuando ambos coinciden, se asigna 0,92 a la respuesta acordada; las 303 preguntas con desacuerdo se reparten entre ambas respuestas; y 265 preguntas con respuesta conocida mantienen su etiqueta exacta. La receta de entrenamiento es LoRA en bf16 con gradient checkpointing, learning rate 2e-5, acumulación 4, 1 época, 813 pasos, 0,66 s por registro en una L40S y pérdida final de 0,408. Se destaca que un límite de `--max_state` de 1536 descarta la mayoría de registros de hardware y el modelo no llega a aprender esa pregunta.

## Capacidades

- Clasificación de texto y decisión estructurada de opciones múltiples con probabilidad por opción.
- Respuesta a preguntas específicas del flujo Voice Builder: tipo de ranura, intención, fortaleza de la postura, comparaciones, selección de hardware, alfabetización técnica, entre otras.
- Procesamiento en un único forward pass por turno, combinando texto del hablante y estado de pantalla.
- Calibración por tipo de pregunta mediante temperatura almacenada en `head.pt` (0,965) y ajuste opcional de temperatura y sesgo por tipo.
- Soporte multilingüe limitado al inglés.
- API compatible con el SDK de TypeSafe y con el servidor `kev.serve`.
- No dispone de generación de texto libre, tool calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Integración en el flujo de Pick Your AI Voice Builder: el modelo actúa como componente de decisión en cada turno, determinando qué ranura de la interfaz se ha rellenado y qué intención tiene el usuario, con latencia de ~0,26 s por registro en RTX 3080.
- Sustitución de modelos de decisión de mayor tamaño en entornos con recursos limitados: al ser un adaptador sobre un base de 0,8B, puede desplegarse en GPUs de consumo manteniendo una precisión reportada del 98,8% frente al 99,2% de Kev-Q4 v2 (35B).
- Clasificación de intención en asistentes de voz con estado de interfaz: permite combinar texto transcrito y contexto de pantalla para resolver preguntas de intent y stance en una sola pasada.
- Enrutamiento de opciones de hardware y comparaciones en asistentes de configuración técnica: el modelo responde preguntas de tipo `named`, `compare` y `hardware` con probabilidades calibradas, útil para recomendaciones de configuración.
- Evaluación y calibración de sistemas de etiquetado: la cabeza de decisión puede emplearse para comparar el juicio del modelo frente a anotaciones de referencia mediante ECE por tipo de pregunta.
- Prototipado de clasificadores específicos de dominio con LoRA: el repositorio sirve como ejemplo reproducible de entrenamiento con `kev.train` (LoRA, bf16, gradient checkpointing) para adaptar Qwen3.5-0.8B-Base a flujos concretos.
- Despliegue de bajo coste en servidores propios: el servidor `kev.serve` puede levantarse con `uv run --extra serve` y exponerse a un endpoint de decisión en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de desarrollo (texto con plantilla), evaluados contra una clave de respuestas formada por las 4.099 preguntas donde Kimi K3.1 Pro y GLM-5.4 coinciden (acuerdo del 98,3%; ambos responden correctamente las 62 preguntas de respuesta conocida):

| Tipo de pregunta | n | Este modelo | Kev-Q4 v2 (35B) | Profesor anterior (d3-nano) |
|---|---|---|---|---|
| Total | 4099 | 98,8% | 99,2% | 68,5% |
| slot | 2064 | 99,0% | 99,4% | 67,4% |
| intent | 1450 | 99,2% | 99,4% | 71,2% |
| strength | 144 | 100% | 100% | 68,8% |
| split / guard | 72 / 72 | 100% / 100% | 100% / 100% | 98,6% / 100% |
| named | 70 | 98,6% | 98,6% | 15,7% |
| compare | 66 | 97,0% | 97,0% | 21,2% |
| literacy | 64 | 89,1% | 96,9% | 89,1% |
| stance | 59 | 89,8% | 88,1% | 39,0% |
| sounds | 38 | 92,1% | 100% | 89,5% |

- Preguntas de respuesta conocida: 55/62. Los fallos corresponden a preguntas raras con listas de opciones largas (5 selecciones de hardware, 1 endpoint, 1 tarea), donde el modelo responde "none".
- Velocidad: aproximadamente 0,26 s por registro (unas 60 preguntas) en una RTX 3080.
- Calibración: temperatura 0,965 almacenada en `head.pt`; el modelo es ligeramente infraconfiado (entrenado con objetivos de 0,92). El ajuste de temperatura y sesgo por tipo de pregunta con 10 registros etiquetados por tipo reduce el ECE mediano por tipo de 0,086 a 0,006 sin pérdida de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del base (0,8B) y el adaptador (0,1 GB), el modelo es compatible con GPUs de consumo, pero la ficha no publica cifras de VRAM.
- GPU recomendadas: el autor reporta ejecución en una RTX 3080 (inferencia a ~0,26 s/registro) y entrenamiento en una L40S (0,66 s/registro). No se especifican otras GPUs.
- Cabe en GPU de consumo: sí, según la prueba del autor en RTX 3080; no se detallan otras.
- Opciones de despliegue: servidor `kev.serve` (con `uv sync --extra serve` y `python -m kev.serve --run HollowRose/kev-0.8b-voicebuilder-v2 --port 8009`); compatible con el SDK de TypeSafe. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~0,26 s por registro (unas 60 preguntas) en RTX 3080; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (dev, total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-0.8B Voice Builder v2 (este) | Base 0,8B + LoRA (tamaño de adaptador no disponible) | No disponible | 98,8% (4099 preguntas) | Apache-2.0 | Hugging Face (27 descargas) |
| Kev-Q4 v2 | 35B | No disponible | 99,2% (4099 preguntas) | No disponible | No disponible |
| Profesor anterior (d3-nano) | No disponible | No disponible | 68,5% (4099 preguntas) | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de la clave de respuestas: la clave y las etiquetas de entrenamiento provienen de los mismos dos modelos (Kimi K3.1 Pro y GLM-5.4) y del mismo prompt; el 98,8% indica que el modelo aprendió fielmente su juicio, no que ese juicio sea siempre correcto.
- Datos de texto con plantilla, no habla real: la precisión sobre voz real no está medida.
- Acoplamiento al conjunto de preguntas del Voice Builder (`app/schema.json`); no es un clasificador de propósito general.
- Idiomas: solo inglés; no se reporta soporte multilingüe.
- Fallos en preguntas raras con listas de opciones largas (responde "none" en 7 de las 62 preguntas de respuesta conocida).
- El límite `--max_state` debe ser 4096: con 1536 se descartan la mayoría de registros de hardware y el modelo no aprende esa pregunta.
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial; las etiquetas generadas con Kimi K3.1 Pro (MIT modificada) y GLM-5.4 (MIT-style) no restringen el entrenamiento de otros modelos según el autor.
- Calibración: el modelo es ligeramente infraconfiado de serie (objetivos de 0,92); conviene aplicar el ajuste de temperatura/sesgo por tipo si se usan las probabilidades como confianza.
- El repositorio tiene 27 descargas y 0 likes; el ecosistema Kev y la API TypeSafe son externos y su disponibilidad debe verificarse antes de integrar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/kev-0.8b-voicebuilder-v2
- Blog sobre RLCD (referenciado en la model card): https://blog.verdantbloom.bar/what-is-rlcd/
- Repositorio Pick Your AI Voice Builder: https://github.com/Pick-Your-AI/pick-your-ai-voice-builder
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Checkpoint de referencia: https://huggingface.co/jaredpalmer/kev-0.8b
