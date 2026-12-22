# lautiss/lectio-nemotron-e4b-p7-GGUF

## Resumen

Lectio (p7) es un ajuste fino (finetune) del modelo NVIDIA Nemotron 3.5 Bolt E4B, desarrollado por el usuario lautiss y distribuido en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo está especializado como asistente de estudio en español: responde únicamente a partir del material documental que se le proporciona, cita textualmente con indicación de la fuente y declara explícitamente cuando un dato no aparece en el material, en lugar de inventarlo.

La relevancia de este modelo radica en su enfoque anti-alucinación aplicado a tareas de estudio y RAG (retrieval-augmented generation) sobre documentos en español. Con 7.518.069.290 parámetros en los metadatos del Hub, se ofrece en dos cuantizaciones (Q4_K_M de 5,3 GB y Q8_0 de 8,0 GB) que permiten ejecutarlo en equipos de consumo con 8 GB o más de RAM.

El ajuste se realizó mediante QLoRA de 4 bits con Unsloth (r=16, alpha=16) sobre 791 ejemplos en español durante 1 época, y los pesos resultantes se fusionaron en BF16 y se cuantizaron con llama.cpp. El modelo es solo de texto, sin capacidades de visión ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Nemotron 3.5 Bolt E4B) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q8_0 (8,0 GB) |
| Idiomas soportados | español (es) y inglés (en) |
| Licencia | nvidia-nemotron-base-model-license (licencia "other") |
| Formato de pesos | GGUF (safetensors del base en BF16 en el modelo original) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base NVIDIA Nemotron 3.5 Bolt E4B en la información proporcionada (tipo de transformer, mecanismos de atención, etc.). El ajuste fino se realizó con QLoRA de 4 bits mediante Unsloth, con rango r=16 y alpha=16, sobre un conjunto de 791 ejemplos en español durante 1 época. Los pesos adaptados se fusionaron en los pesos BF16 del modelo base y posteriormente se cuantizaron con llama.cpp en dos variantes (Q4_K_M y Q8_0).

El modelo se entrenó con un system prompt específico que instruye al asistente a trabajar solo con el material proporcionado, citar literalmente entre comillas indicando la fuente numérica (por ejemplo, [2]), y declarar "no está" cuando un dato no aparece en el material. Se recomienda usar el modelo con el razonamiento (thinking) desactivado, temperature 0, y el material entre etiquetas `<documento>` con fragmentos de aproximadamente 300 palabras etiquetados con su fuente.

El 21/12/2026 se re-exportaron los GGUF con el tokenizer y la plantilla de chat del modelo base de NVIDIA, lo que corrigió las llamadas a herramientas, la filtración de la etiqueta `<|think|>` y el corte al finalizar el turno. Los pesos son los mismos de la prueba 7.

## Capacidades

- Generación de texto y respuesta a preguntas basada exclusivamente en material documental proporcionado (RAG).
- Citación textual literal entre comillas con indicación de la fuente numérica cuando el material tiene fuentes numeradas.
- Declaración explícita de ausencia de información ("no está") en lugar de completar con conocimiento paramétrico.
- Gestión de preguntas mixtas: responde la parte cubierta por el material y aclara la que no lo está.
- Soporte de tool calling / function calling (corregido en la re-exportación del 21/12/2026).
- Capacidades multilingües limitadas a español e inglés, con entrenamiento principal en español.
- Modo de razonamiento (thinking) disponible pero desaconsejado para el caso de uso previsto; se recomienda desactivarlo.
- Solo texto: sin visión ni audio.

## Casos de uso

- Estudio de apuntes y materiales académicos en español: el modelo responde preguntas sobre fragmentos de apuntes, libros o PDFs proporcionados en etiquetas `<documento>`, citando literalmente la fuente y declarando cuándo un dato no aparece, lo que reduce el riesgo de respuestas inventadas durante el estudio.
- Sistemas RAG sobre documentación en español: integrado en un pipeline de recuperación que pasa fragmentos de ~300 palabras con su fuente, el modelo genera respuestas trazables con citas numéricas verificables.
- Asistente de preparación de exámenes: con temperature 0 y thinking desactivado, produce respuestas deterministas y fieles al temario, útiles para repasar contenidos sin desviaciones.
- Verificación de citas y localización de referencias: al exigir citas textuales con número de fuente, permite comprobar rápidamente en qué fragmento aparece un dato concreto.
- Despliegue local en portátil o equipo de consumo: la cuantización Q4_K_M (5,3 GB) cabe en equipos con 8 GB de RAM mediante Ollama o llama.cpp, sin necesidad de GPU dedicada.
- Integración en herramientas de escritorio de estudio: LM Studio y Ollama permiten importar el GGUF y configurar el system prompt, temperature 0 y thinking apagado para uso interactivo.
- Automatización de preguntas y respuestas sobre normativa o documentación interna en español: el modelo prioriza la fidelidad al material sobre el conocimiento general, adecuado para consultas sobre textos cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M requiere aproximadamente 8 GB de RAM o VRAM; Q8_0 requiere aproximadamente 12 GB.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño de las cuantizaciones, el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070) o en CPU con RAM suficiente.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en equipos de 8 GB o más.
- Opciones de despliegue: Ollama (mediante el `Modelfile` incluido), llama.cpp (`llama-server` con `--jinja`, `-c 8192`, `--chat-template-kwargs '{"enable_thinking": false}'` y `--temp 0`), LM Studio (importando el `.gguf`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base es NVIDIA Nemotron 3.5 Bolt E4B (BF16), del cual este es un ajuste fino cuantizado a GGUF; no se conocen en la información disponible otros ajustes finos comparables de estudio en español sobre la misma base.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Lectio (p7) | 7.518.069.290 | no disponible | nvidia-nemotron-base-model-license | GGUF |
| NVIDIA Nemotron 3.5 Bolt E4B (base) | no disponible | no disponible | nvidia-nemotron-base-model-license | BF16 (safetensors) |

## Limitaciones y advertencias

- Entrenado principalmente con textos de estudio en español; el rendimiento fuera de ese dominio puede degradarse.
- Diseñado para estudiar con un texto delante, no como modelo de conocimiento general: fuera del material proporcionado no debe usarse como fuente de datos.
- Riesgo de alucinación mitigado por el entrenamiento, pero las citas deben comprobarse siempre contra el material original.
- El modo thinking debe desactivarse para el caso de uso previsto; en versiones anteriores se filtraba la etiqueta `<|think|>` (corregido en la re-exportación del 21/12/2026).
- Restricciones de licencia: sujeto a la licencia de NVIDIA Nemotron 3.5 Bolt E4B, orientada a uso personal y de estudio; revisar los términos antes de cualquier uso comercial.
- Solo texto: sin capacidades de visión ni audio.
- El tamaño de contexto no está especificado en la información disponible; el ejemplo de llama-server usa 8192 tokens.
- El ajuste se realizó sobre 791 ejemplos y 1 época, un conjunto pequeño que puede limitar la generalización a estilos de pregunta o formatos de material distintos a los de entrenamiento.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/lautiss/lectio-nemotron-e4b-p7-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
