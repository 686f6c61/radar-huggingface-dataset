# CyberBrainLab/Huihui-Qwen3.8-27B-abliterated-mmproj-Q8_XL-GGUF

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un proyector de visión (mmproj) cuantizado en formato GGUF para el modelo multimodal Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (sin rechazo de contenido) del Qwen3.8-27B de Qwen. Lo publica CyberBrainLab y está pensado para usarse con llama.cpp junto al modelo de lenguaje en GGUF, aportando la torre de visión que permite tareas de image-text-to-text.

El objetivo concreto es ofrecer una alternativa "Q8_XL" al mmproj en BF16/F16: cuantiza a Q8_0 las matrices 2-D que cumplen la condición de bloque (longitud de fila múltiplo de 32) y mantiene en BF16 los tensores más sensibles (los merger `mm.0`/`mm.2`, los bloques de visión primero y último, y las 27 matrices `ffn_down`). El resultado reduce el tamaño de 0,87 GiB (BF16) a 0,64 GiB, con una pérdida de fidelidad mínima (coseno ≥ 0,99992 en la dequantización).

Es relevante para quienes despliegan Qwen3.8-27B multimodal en local con llama.cpp y quieren ahorrar VRAM sin renunciar a precisión en la torre de visión. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño total de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de visión (mmproj) para un modelo multimodal basado en transformer; no es un modelo de lenguaje completo |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo de lenguaje base Qwen3.8-27B) |
| Tipos de cuantizacion | Q8_XL: 75 tensores Q8_0, 35 BF16, 224 F32; `general.file_type` = MOSTLY_Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj) |
| Tamano del archivo | 0,64 GiB (`mmproj-Huihui-Qwen3.8-27B-abliterated-Q8_XL.gguf`); BF16 de referencia: 0,87 GiB |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated (base: Qwen/Qwen3.8-27B) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El archivo es un proyector de visión (mmproj) derivado del `mmproj-model-bf16.gguf` publicado en huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF. No se ha entrenado desde cero: la modificación consiste en recuantizar a Q8_0 las matrices 2-D BF16 cuya longitud de fila es múltiplo de 32, sin cambiar el resto de pesos.

La estrategia de cuantización preserva en BF16 los tensores más sensibles: el merger hacia el modelo de lenguaje (`mm.0`, `mm.2`), todos los tensores de los bloques de visión primero y último (`v.blk.0.*`, `v.blk.26.*`) y las 27 matrices `ffn_down` (cuya longitud de fila, 4304, no es múltiplo del tamaño de bloque de Q8_0). Los tensores F32 (normas, biases, patch embedding y position embedding) se mantienen sin cambios. El resultado son 75 tensores Q8_0, 35 BF16 y 224 F32, y cada tensor Q8_0 dequantiza de vuelta al BF16 original con coseno ≥ 0,99992. Los metadatos provienen del mmproj original, con `general.file_type` ajustado a MOSTLY_Q8_0.

El autor indica que no comprobó si esta torre de visión difiere de la oficial de Qwen3.8-27B. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el repo solo contiene la recuantización del proyector.

## Capacidades

- Proporciona la codificación visual necesaria para tareas image-text-to-text cuando se combina con el modelo de lenguaje Huihui-Qwen3.8-27B-abliterated en llama.cpp.
- Permite describir imágenes, responder preguntas sobre ellas y extraer información visual (el autor reporta coincidencia con BF16 en conteos, colores, texto visible y posiciones de sujetos en sus pruebas).
- Se integra en llama.cpp mediante `llama-server` con el parámetro `--mmproj`.
- No es un modelo de lenguaje autónomo: no genera texto por sí solo ni soporta tool calling, agentes o razonamiento multi-paso de forma independiente; esas capacidades dependen del modelo de lenguaje base.
- Capacidades multilingües: no disponibles (no documentadas en el repo).
- No se documentan modos especiales (thinking, audio, etc.) en este repositorio.

## Casos de uso

- Despliegue local de Qwen3.8-27B multimodal con llama.cpp: usar este mmproj junto al GGUF del modelo de lenguaje para habilitar entrada de imágenes con un coste de VRAM menor que el mmproj BF16 (224 MiB menos según la prueba del autor con UD-IQ4_XS en RTX 3090).
- Asistentes de descripción de imágenes en local: el proyector permite que el modelo base describa escenas, objetos y texto visible; el autor verificó coincidencia con BF16 en conteos, colores, texto y posiciones.
- Preguntas y respuestas sobre documentos escaneados o capturas: al conservar en BF16 los bloques de visión primero y último y el merger, se preserva la fidelidad en la extracción de texto visible, útil para OCR asistido en entornos sin conexión.
- Prototipado de pipelines image-text-to-text en estaciones de trabajo con GPU consumer: la reducción de 0,87 GiB a 0,64 GiB del proyector libera VRAM para el modelo de lenguaje cuantizado.
- Evaluación comparativa de cuantizaciones de mmproj: el repo documenta una metodología (4 imágenes x 2 preguntas, greedy) que puede replicarse para medir el impacto de la cuantización en tareas visuales.
- Integración en servidores llama.cpp compartidos: `llama-server` expone la capacidad multimodal vía API, adecuada para servicios internos de análisis de imagen con el modelo base abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye una comparación cualitativa en llama.cpp con Huihui-Qwen3.8-27B-abliterated UD-IQ4_XS sobre RTX 3090:

| mmproj | VRAM tras carga | Respuestas idénticas a BF16 (greedy, 4 imágenes x 2 preguntas) | Similitud media de texto con BF16 |
|---|---|---|---|
| BF16 | 16.759 MiB | - | - |
| Q8_XL (este repo) | 16.535 MiB (-224 MiB) | 3 / 8 | 0,70 |

El autor señala que es una prueba pequeña y no un benchmark: los conteos, colores, texto visible y posiciones de sujetos coincidieron con BF16 en las cuatro imágenes, y las diferencias fueron principalmente de redacción.

## Requisitos de hardware

- VRAM del proyector: 0,64 GiB en disco para el archivo Q8_XL (frente a 0,87 GiB del BF16); en la prueba del autor, la carga completa con el modelo de lenguaje UD-IQ4_XS ocupó 16.535 MiB en una RTX 3090, 224 MiB menos que con el mmproj BF16.
- GPU recomendadas: el autor validó en RTX 3090 (24 GB). No se documentan pruebas en A100, H100 ni otras GPU.
- GPU consumer: cabe en GPU consumer de 24 GB junto al modelo de lenguaje cuantizado (UD-IQ4_XS) según la prueba reportada; no hay datos para GPU de menor VRAM.
- Opciones de despliegue: llama.cpp, concretamente `llama-server -m Huihui-Qwen3.8-27B-abliterated-<quant>.gguf --mmproj mmproj-Huihui-Qwen3.8-27B-abliterated-Q8_XL.gguf`. No se documentan vLLM, Ollama ni TGI para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / archivo | Tipo | Tamano | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmproj Q8_XL (este repo) | Proyector de visión GGUF | 0,64 GiB | Q8_0 + BF16 selectivo | Apache 2.0 | Hugging Face (CyberBrainLab) |
| mmproj BF16 de huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | Proyector de visión GGUF | 0,87 GiB | BF16 | Apache 2.0 | Hugging Face (huihui-ai) |
| mmproj Q8_0 "plano" (mencionado por el autor) | Proyector de visión GGUF | No disponible | Q8_0 en todas las matrices elegibles | No disponible | No disponible |

El autor indica que, en diciembre de 2026, los repos GGUF de Qwen3.8-27B y sus fine-tunes ofrecían el mmproj solo en BF16/F16 o como Q8_0 plano, sin equivalente "XL" que mantuviera en BF16 los tensores sensibles. No se dispone de comparativas con proyectores de otros modelos.

## Limitaciones y advertencias

- El modelo base es una variante "abliterated" (huihui-ai/Huihui-Qwen3.8-27B-abliterated), que elimina mecanismos de rechazo; esto implica un mayor riesgo de generar contenido inapropiado o no filtrado en producción.
- El autor advierte que no comprobó si esta torre de visión difiere de la oficial de Qwen3.8-27B.
- La cuantización Q8_XL introduce diferencias de redacción frente a BF16: solo 3 de 8 respuestas fueron idénticas en la prueba del autor, con similitud media de texto de 0,70 (aunque los elementos visuales clave coincidieron).
- Es un componente parcial: no funciona sin el modelo de lenguaje Huihui-Qwen3.8-27B-abliterated en GGUF y sin llama.cpp con soporte de mmproj.
- No hay datos de idiomas soportados, contexto ni benchmarks estandar en la información disponible.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay validación comunitaria ni mantenimiento documentado.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base (Qwen/Qwen3.8-27B) y de la variante abliterated; conviene revisar las licencias de ambos antes de desplegar.
- El recuento de parámetros del repo está sin verificar; no debe inferirse VRAM ni tamaño del modelo de lenguaje a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CyberBrainLab/Huihui-Qwen3.8-27B-abliterated-mmproj-Q8_XL-GGUF
- Modelo base (variante abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Repositorio GGUF de origen del mmproj BF16: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
