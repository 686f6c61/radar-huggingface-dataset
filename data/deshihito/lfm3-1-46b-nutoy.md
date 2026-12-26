# deshihito/LFM3-1.46B-Nutoy

## Resumen

LFM3-1.46B-Nutoy es una variante modificada de LiquidAI/LFM3-1.7B publicada por el usuario deshihito en Hugging Face. Se trata de un modelo de generacion de texto de tipo conversacional en el que parte de los pesos se ha sacado del modelo mediante una tecnica denominada "Nutoy extraction", reduciendo los parametros efectivos de 1.7B a aproximadamente 1.46B (1.464.560.384 parametros segun los metadatos del Hub).

El modelo hereda la arquitectura Liquid Foundation Model de tercera generacion (LFM3) de LiquidAI, disenada para despliegue eficiente en dispositivos con recursos limitados, y se distribuye en formato safetensors con codigo personalizado que debe ejecutarse con `trust_remote_code=True`. La innovacion principal frente al modelo base es la capacidad de mantener una parte de los pesos ("Nutoy") fuera de la memoria del modelo, ubicandolos en GPU, memoria principal o SSD, lo que permite ajustar el consumo de memoria al hardware disponible.

Es relevante para desarrolladores porque demuestra una tecnica de compresion dinamica de pesos aplicada a un modelo pequeno, con un script de chat interactivo que permite cambiar la ubicacion de los pesos en tiempo de ejecucion. El modelo se publico el 26 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model 3 (LFM3), transformers con custom_code |
| Parametros totales | 1.464.560.384 (1.46B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, carga con dtype="auto") |
| Idiomas soportados | No disponible |
| Licencia | LFM 1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (repo de 4.7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-1.7B, un modelo de la familia LFM3 de LiquidAI orientada a inferencia eficiente. La modificacion principal consiste en aplicar "Nutoy extraction": un subconjunto de los pesos se desplaza fuera del modelo, de modo que el modelo resultante opera con 1.464.560.384 parametros efectivos. Los pesos extraidos se ubican en tres ubicaciones seleccionables mediante el parametro `nutoy`: `"gpu"` (memoria de GPU), `"memory"` (memoria principal) y `"ssd"` (almacenamiento SSD, valor por defecto).

No se proporciona informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla el mecanismo interno de Nutoy mas alla de la instalacion necesaria (`torch`, `transformers>=5.27.1`, `accelerate`, `safetensors`, `numpy`) y la advertencia de que sin `trust_remote_code=True` el modelo se carga sin Nutoy.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Modo de razonamiento opcional mediante etiquetas think, controlado con `enable_thinking=False` en la llamada de generacion.
- Soporte de codigo personalizado en la carga del modelo, necesario para activar Nutoy.
- Ejecucion interactiva en terminal mediante `chat.py`, con comandos `/nutoy off`, `/nutoy on`, `/info` y `/new`.
- Capacidad de reubicar los pesos entre GPU, memoria principal y SSD en tiempo de ejecucion.
- Capacidades multilingues: no disponibles.
- Vision, audio y tool calling: no disponibles.

## Casos de uso

- Inferencia en dispositivos con VRAM limitada: el modo `nutoy="ssd"` o `nutoy="memory"` permite ejecutar el modelo cuando no cabe completo en GPU, moviendo parte de los pesos fuera de la memoria del modelo.
- Experimentacion con tecnicas de compresion de modelos: el modelo sirve como banco de pruebas para evaluar el impacto de extraer pesos de un LFM3 de 1.7B y ubicarlos en distintos niveles de memoria.
- Chatbots conversacionales ligeros en entornos de escritorio: el script `chat.py` ofrece una interfaz de terminal con gestion de conversaciones y comandos de diagnostico (`/info`), adecuado para prototipos.
- Ajuste fino del consumo de memoria por hardware: el parametro `nutoy` permite comparar rendimiento y uso de memoria entre GPU, RAM y SSD en la misma tarea.
- Despliegue en servidores sin dedicacion exclusiva de GPU: al cargar parcialmente los pesos en memoria principal, el modelo puede cohabitar con otros procesos.
- Investigacion sobre arquitecturas LFM3: al ser un fine-tune del LFM3-1.7B, permite estudiar el comportamiento del modelo base tras la extraccion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el repo ocupa 4.7 GB en disco y, con `nutoy="ssd"` o `"memory"`, parte de los pesos no reside en VRAM.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible; el modelo tiene 1.46B parametros efectivos, lo que en principio es compatible con GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: `transformers>=5.27.1` con `accelerate`, `safetensors` y `torch`; script de chat incluido (`chat.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la necesidad de `trust_remote_code=True` hace que los motores que no ejecutan el codigo del repositorio carguen el modelo sin Nutoy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros efectivos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| deshihito/LFM3-1.46B-Nutoy | 1.464.560.384 | no disponible | LFM 1.0 | Hugging Face, codigo personalizado |
| LiquidAI/LFM3-1.7B (modelo base) | 1.7B | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos de ~1.5B | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado en la informacion proporcionada es el modelo base LiquidAI/LFM3-1.7B, del que deriva esta version con extraccion Nutoy.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`; sin ello el modelo se carga sin Nutoy, por lo que el comportamiento puede diferir del previsto.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de generacion tras la extraccion de pesos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones largas.
- La licencia LFM 1.0 puede imponer restricciones de uso comercial; debe revisarse el archivo LICENSE antes de usar el modelo en produccion.
- El repositorio no registra descargas ni likes, y no hay benchmarks publicados que validen el impacto de Nutoy en la calidad de las respuestas.
- No hay soporte documentado de tool calling, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/deshihito/LFM3-1.46B-Nutoy
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
