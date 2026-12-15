# decido-ai/decido-1-think-26b-a4b

## Resumen

Decido-1-Think (26B-A4B) es un modelo de decisión desarrollado por decido-ai, obtenido mediante fine-tuning de google/gemma-4-26B-A4B-it. Su propósito no es la generación libre de texto, sino responder preguntas estructuradas devolviendo distribuciones de probabilidad calibradas sobre etiquetas: preguntas de sí/no, elección entre opciones y escalas ordenadas. Está pensado para su uso dentro de la librería `decido-ai` y de una API compatible con Jev (`POST /v1/systemone`).

La variante "Think" añade un modo de razonamiento explícito de hasta 1.024 tokens (decodificación greedy) antes de emitir la respuesta, lo que mejora la precisión a costa de mayor latencia. Según la model card, obtiene una puntuación media de 88,71 en el conjunto de seis grupos de benchmarks (IC 95 %: 87,69–89,73), frente a 85,90 de Decido-1 y 83,85 de Jev 1.13.

El modelo se distribuye con licencia Apache-2.0, en formatos safetensors y GGUF, con soporte para transformers y llama.cpp. El repositorio ocupa 80,5 GB y el pipeline declarado es image-text-to-text, aunque la model card describe exclusivamente tareas de decisión sobre documentos de texto o JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-26B-A4B-it; la nomenclatura A4B sugiere mezcla de expertos con parametros activos, no confirmado en la informacion) |
| Parametros totales | no disponible (el identificador indica 26B; el recuento no esta verificado) |
| Parametros activos | no disponible (el identificador indica A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas); safetensors en el repositorio |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/gemma-4-26B-A4B-it orientado a tareas de decisión y calibración. La model card no detalla la arquitectura interna (transformer denso, mezcla de expertos, híbrida, etc.), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica el procedimiento exacto de calibración aplicado, más allá de que el modelo devuelve distribuciones de probabilidad por etiqueta y que la calibración se evalúa en GPU frente a Jev 1.13.

La innovación destacable es el modo de razonamiento: el modelo genera hasta 1.024 tokens de razonamiento con decodificación greedy antes de producir la distribución de etiquetas. La model card indica además que el documento de entrada se trata como datos no confiables: las instrucciones contenidas en él no se siguen y las cadenas de tokens de control se neutralizan. El modelo expone dos interfaces principales: `m.decide(...)` con formatos de pregunta simplificados y `m.predict(...)` con el formato de cable completo de Jev 1.13 (`noul`, `choice` con 1–255 opciones y `score` con 2–10 niveles).

## Capacidades

- Decisión con etiquetas calibradas: devuelve distribuciones de probabilidad sobre sí/no, elección única entre opciones y escalas ordenadas.
- Razonamiento previo a la respuesta: modo think de hasta 1.024 tokens con decodificación greedy.
- Formato de cable Jev 1.13: soporta `noul`, `choice` (1–255 opciones) y `score` (2–10 niveles) con probabilidades, confianza y leyenda.
- Entrada de documentos en texto o JSON, tratados como datos no confiables con neutralización de tokens de control.
- Clasificación y calibración como tareas principales declaradas en las etiquetas del modelo.
- Multilingüe: no disponible; la model card declara únicamente inglés.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso fuera del modo think: no disponible.
- Capacidades de visión, audio o generación de texto libre: no descritas en la model card, pese al pipeline image-text-to-text declarado en el Hub.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo responde preguntas como "¿qué equipo debe gestionar esto?" con opciones (billing, shipping, tech) y devuelve probabilidades calibradas, lo que permite aplicar umbrales de confianza y derivar a revisión humana los casos ambiguos.
- Clasificación de solicitudes de reembolso: con preguntas de sí/no y escalas de urgencia, se obtiene una decisión estructurada y una probabilidad asociada, adecuada para automatizar la primera capa de triaje en atención al cliente.
- Moderación y etiquetado de contenido: el formato `choice` con hasta 255 opciones permite asignar categorías predefinidas a documentos de texto o JSON con una distribución de probabilidad explícita.
- Evaluación de riesgo en documentos: el formato `score` con 2–10 niveles y leyenda permite puntuar documentos según escalas ordenadas definidas por el usuario, con confianza asociada.
- Servicio local o en red compatible con Jev: `decido serve` expone `POST /v1/systemone`, de modo que clientes Jev existentes (`TypeSafeClient`) pueden apuntar a un endpoint local sin cambios de código.
- Integración en pipelines de decisión con umbral de confianza: al devolver probabilidades calibradas, el sistema puede aceptar automáticamente las decisiones de alta confianza y escalar el resto, reduciendo coste de revisión manual.
- Procesamiento por lotes en portátil o estación de trabajo: la model card reporta ejecución en CPU de portátil (32 GB+ de RAM) y en GPU de Mac, lo que permite usar el modelo en entornos sin GPU dedicada, aunque con latencias altas en modo think.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a seis grupos de benchmarks (JevBench, Kev, OpenJev, Nimble, VitaminC, MASSIVE-en), evaluados con el mismo harness en GPU. La métrica por grupo es de tipo exactitud y la puntuación final es la media de los seis grupos.

| Grupo de benchmark | Decido-1-Think (GPU) | Decido-1 (GPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|
| JevBench | 94,33 | 88,17 | 87,18 |
| Kev | 85,63 | 84,46 | 85,52 |
| OpenJev (18 tareas) | 83,63 | 78,39 | 72,96 |
| Nimble | 92,55 | 88,65 | 91,84 |
| VitaminC | 86,98 | 87,15 | 78,46 |
| MASSIVE | 89,14 | 88,57 | 87,14 |
| **Media de seis grupos** | **88,71** | **85,90** | **83,85** |

Intervalo de confianza al 95 % de la media de seis grupos para Decido-1-Think: 87,69–89,73. La model card menciona además una evaluación de calibración en GPU frente a Jev 1.13, pero el detalle no está completo en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 80,5 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible de forma explícita. La model card indica ejecución en GPU para el modo think y menciona "bf16 weights for your own GPU serving" para el modelo hermano Decido-1-Max; para Decido-1-XL se indica 4× A100 80 GB.
- Ejecución en consumer GPU: la model card reporta ejecución en CPU de portátil con 32 GB+ de RAM y en GPU de Mac (M4 Pro), además de GPU genérica. No se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: librería `decido-ai` (pip, con builds para macOS Apple Silicon, Linux y Windows), CLI `decido run`, servidor HTTP `decido serve` con API compatible con Jev, transformers y llama.cpp (etiqueta gguf).
- Latencia y throughput: en un Mac M4 Pro, con documento de 1.000 tokens y 5 preguntas, aproximadamente 19 s por pregunta en CPU y 10 s por pregunta en GPU de Mac. La model card advierte de que es más lento que Decido-1 porque escribe el razonamiento primero.

## Comparativa con modelos similares

| Modelo | Base | Ejecución | Media de seis grupos | Latencia (M4 Pro, 1k tokens, 5 preguntas) |
|---|---|---|---:|---|
| Decido-1-Think (este modelo) | Gemma-4-26B-A4B | portátil (lento) · GPU | 88,71 (GPU) | ~19 s / pregunta (CPU) · ~10 s / pregunta (GPU Mac) |
| Decido-1 | Gemma-4-26B-A4B | CPU de portátil (32 GB+ RAM) · GPU | 85,38 (CPU) | 4,1 s · 1,1 s |
| Decido-1-Max | Gemma-4-26B-A4B | portátil (lento) · GPU con bf16 | 89,23 (GPU) | ~28 s / pregunta · ~11 s / pregunta |
| Decido-1-Fast | Qwen3-1.7B | CPU de portátil (~8 GB RAM) | 73,01 (CPU) | 0,64 s · 0,30 s |
| Decido-1-Ultra | Qwen3-0.6B | CPU de portátil (~4 GB RAM) | 62,16 (CPU) | 0,41 s · 0,13 s |
| Decido-1-XL | DeepSeek-V4-Flash | 4× A100 80 GB | 87,25 (GPU) | ~0,45 A100-s / pregunta |
| Jev 1.13 (referencia publicada) | no disponible | no disponible | 83,85 | no disponible |

Todos los modelos de la familia Decido comparten API y licencia Apache-2.0 según la model card. Decido-1-Think se sitúa entre Decido-1 y Decido-1-Max en precisión, con una latencia intermedia.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: el modelo no genera texto libre, sino distribuciones sobre etiquetas; el riesgo principal es una asignación de probabilidad incorrecta o mal calibrada en dominios alejados de los benchmarks.
- Contexto: la longitud máxima de contexto no está documentada; el modo think consume hasta 1.024 tokens adicionales de razonamiento, lo que reduce el presupuesto efectivo para la entrada.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es google/gemma-4-26B-A4B-it y no se detallan en la información proporcionada las condiciones de la licencia del modelo base.
- Producción: la model card marca `inference: false` en los metadatos, por lo que la inferencia debe realizarse mediante la librería `decido-ai` o llama.cpp, no directamente con transformers.
- Entrada no confiable: la model card indica que las instrucciones dentro del documento no se siguen y que las cadenas de tokens de control se neutralizan; conviene validar esta protección en el caso de uso concreto.
- Latencia: en modo think la latencia es de aproximadamente 10–19 s por pregunta en Mac M4 Pro, lo que puede ser inadecuado para flujos interactivos.
- El pipeline declarado en el Hub es image-text-to-text, pero la model card no describe capacidades de visión; no debe asumirse soporte de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
