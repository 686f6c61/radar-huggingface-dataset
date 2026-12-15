# alphaedge-ai/gemma-3-270m-it-ukr-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-ukr-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it`, derivada mediante reduccion del vocabulario a 32.768 tokens para optimizarla en ucraniano. El recorte reduce el numero de parametros totales de 268.098.176 a 121.297.536, lo que supone un 54,76% menos de parametros, y el vocabulario pasa de 262.144 a 32.768 tokens (una reduccion del 87,50%). El resultado es un modelo de generacion de texto de 0,12 mil millones de parametros con un espacio en disco de aproximadamente 0,2 GB en el repositorio.

El modelo esta pensado para despliegues con recursos muy limitados en ucraniano: al eliminar los tokens poco frecuentes en ese idioma, se reduce la huella de memoria y se acelera la inferencia, manteniendo un comportamiento esperado similar al del modelo original para ese idioma. Es relevante ahora porque el recorte de vocabulario es una tecnica barata y reproducible para adaptar modelos pequenos a idiomas concretos sin reentrenar desde cero.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (texto), transformer decoder-only (`gemma3_text`) |
| Parametros totales | 121.297.536 (frente a 268.098.176 del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo incluye "32768", pero no se detalla en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; el modelo base figura como relacion "quantized" en los metadatos) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`: un transformer decoder-only de la familia Gemma 3 orientado a generacion de texto y conversacion. No se reentrena la arquitectura; la adaptacion consiste en un recorte del vocabulario al estilo del blog "Introduction to Trimming" de Hugging Face, que reduce la matriz de embeddings y las capas de salida asociadas al vocabulario, manteniendo el resto del modelo.

El vocabulario se selecciono mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, quedando en 32.768 tokens. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de pretraining, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla si hubo un ajuste adicional tras el recorte.

## Capacidades

- Generacion de texto en ucraniano con formato conversacional (modelo `-it`, con plantilla de chat).
- Razonamiento basico y generacion de codigo limitada, heredadas del modelo base, aunque el recorte de vocabulario puede degradar tokens no ucranianos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ucraniano; la model card advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco usados en el idioma objetivo.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el modelo es solo de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en ucraniano en dispositivos con poca memoria: el modelo ocupa aproximadamente 0,2 GB en el repositorio, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de texto corto.
- Chatbots ligeros de atencion al cliente en ucraniano: el formato conversacional (`apply_chat_template`) permite integrarlo en flujos de dialogo simple donde la latencia y el coste importan mas que la calidad maxima.
- Clasificacion y etiquetado de textos en ucraniano: al ser un modelo pequeno, puede usarse para generar etiquetas o resumenes breves en pipelines de procesamiento por lotes.
- Prototipado y pruebas de concepto en entornos de desarrollo: su tamano permite cargarlo rapidamente en notebooks y validar plantillas de prompt antes de pasar a modelos mayores.
- Generacion de borradores de texto en aplicaciones embebidas o de borde: el bajo consumo de memoria facilita su despliegue en dispositivos con recursos limitados.
- Filtrado y preprocesamiento de corpus en ucraniano: puede usarse para generar texto sintetico o reformulaciones en tareas de aumento de datos.
- Experimentacion con tecnicas de trimming: sirve como referencia reproducible para evaluar el impacto del recorte de vocabulario en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 121.297.536 parametros, en precision completa (fp32) serian unos 0,49 GB solo de pesos, y en fp16/bf16 unos 0,24 GB, mas el espacio para el contexto y la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama baja y en CPU.
- Cabe en GPU consumer: si, por su tamano reducido (0,2 GB en el repositorio), aunque no se detallan modelos concretos.
- Opciones de despliegue: `transformers` (ejemplo incluido en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-ukr-32768` | 121.297.536 | no disponible | ucraniano | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` (modelo base) | 268.098.176 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

El modelo recortado mantiene la licencia Gemma y reduce el numero de parametros a menos de la mitad respecto al base, a cambio de perder cobertura de vocabulario fuera del ucraniano.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en ucraniano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo de 0,12 mil millones de parametros, es esperable una capacidad limitada de razonamiento y factualidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: la model card no detalla la longitud de contexto efectiva; el nombre del modelo incluye "32768", pero no se confirma en la documentacion.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: el modelo no ha sido evaluado en benchmarks publicados y su uso en produccion deberia validarse con pruebas propias en ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-ukr-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
