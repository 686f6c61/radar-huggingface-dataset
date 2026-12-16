# Alissonerdx/Qwen3.5-9B-Minimax-H3

## Resumen

Qwen3.5-9B-Minimax-H3 es un paquete de pesos auxiliares (una proyección lineal con MLP residual y un LoRA de rango 16) desarrollado por el usuario Alissonerdx para adaptar el modelo de lenguaje Qwen/Qwen3.5-9B como codificador de condicionamiento multimodal de MiniMax-H3 Ref2VA dentro de ComfyUI. No es un modelo generativo independiente: se carga junto al Qwen3.5-9B base y transforma sus estados ocultos (extraídos en la capa 20) y las características visuales de las imágenes de referencia en el espacio latente que espera el modelo de vídeo MiniMax-H3.

El problema que resuelve es la brecha de representación entre el codificador nativo de MiniMax-H3 (Qwen3-VL-32B) y un codificador alternativo mucho más ligero (Qwen3.5-9B), de modo que se pueda generar vídeo condicionado por texto e imágenes de referencia sin cargar el codificador de 32B. La propuesta es relevante para flujos de trabajo text-to-video en ComfyUI que buscan reducir VRAM y tiempo de carga manteniendo fidelidad de identidad y de prompt.

El repositorio ocupa 34,0 GB, se publica bajo licencia Apache 2.0, está etiquetado solo para inglés y su pipeline declarado es text-to-video. Los pesos se distribuyen en formato safetensors y la integración se realiza mediante el nodo personalizado ComfyUI-Qwen3.5-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer Qwen3.5-9B: proyección lineal 4096 -> 5120 con MLP residual + LoRA de rango 16 en 34 módulos lineales |
| Parametros totales | No disponible (el repositorio no declara el recuento de parámetros de los adaptadores; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para los adaptadores; el codificador base Qwen3.5-9B se ofrece en bf16, int8_convrot y w4a8_gptq en Comfy-Org/Qwen3.5 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (proyección y LoRA por separado; el LoRA se fusiona en los pesos base al cargar) |

## Arquitectura y entrenamiento

El componente principal es una proyección `4096 -> 5120` compuesta por una capa lineal más un MLP residual, que toma los estados ocultos de Qwen3.5-9B en la capa 20 (`tap=20`) y los mapea al espacio de 5120 dimensiones del condicionador de MiniMax-H3. El segundo componente es un LoRA de rango 16 aplicado a 34 módulos lineales: `model.visual.merger` (`linear_fc1`, `linear_fc2`) para adaptar la proyección de parches de las imágenes de referencia `<Picture 1..N>`, y las capas de lenguaje 12–19 (`o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) para alinear los estados ocultos justo antes del punto de extracción en la capa 20. En tiempo de carga, el nodo de ComfyUI fusiona el LoRA en los pesos lineales (`W += (alpha / r) * B @ A`), por lo que no añade sobrecoste de inferencia.

El entrenamiento se realizó de forma conjunta (proyección + LoRA) contra el profesor `Qwen3-VL-32B` de MiniMax-H3. La fase 2 destiló 21.156 muestras en 5.289 pasos: 1.138 muestras cacheadas de v1, 10.339 muestras autogeneradas por MiniMax-H3, 1.679 captions de Higgsfield y 8.000 prompts de VidProM. Las métricas finales reportadas son text cosine 0,9562, vision cosine 0,9021, score global 0,9292 y train_loss 0,3109. La versión v1 original se conserva en la raíz del repositorio como referencia.

## Capacidades

- Codificación de condicionamiento multimodal para MiniMax-H3 Ref2VA: acepta texto y hasta N imágenes de referencia etiquetadas como `<Picture 1..N>` y produce el tensor de condicionamiento esperado por el modelo de vídeo.
- Adaptación de la proyección visual (`model.visual.merger`) para mejorar la fidelidad de identidad y de referencia en la generación de vídeo.
- Alineación de estados ocultos de las capas 12–19 de Qwen3.5-9B con el espacio del profesor Qwen3-VL-32B en el punto de extracción de la capa 20.
- Integración con ComfyUI mediante el nodo personalizado ComfyUI-Qwen3.5-H3, con selector de versión de pesos (`v2 (latest)` y `v1`) a partir de v0.2.7.
- Fusión del LoRA en los pesos base al cargar, sin sobrecoste de inferencia.
- No es un modelo de chat, razonamiento ni generación de texto autónomo: hereda las capacidades del Qwen3.5-9B base solo en la medida en que el pipeline de MiniMax-H3 las consume.

## Casos de uso

- Generación de vídeo con referencias de personaje en ComfyUI: el adaptador permite usar Qwen3.5-9B como codificador de condicionamiento en lugar del Qwen3-VL-32B nativo, reduciendo la VRAM necesaria para el codificador y manteniendo la fidelidad de identidad de las imágenes de referencia.
- Flujos text-to-video con múltiples referencias: los casos publicados cubren 1, 2, 3 y 4 imágenes de referencia; el adaptador está entrenado para manejar varias etiquetas `<Picture 1..N>` en el mismo prompt.
- Prototipado rápido de pipelines de vídeo generativo: al integrarse como nodo de ComfyUI con descarga automática de pesos, permite montar un pipeline Ref2VA sin gestionar manualmente el codificador de 32B.
- Evaluación de codificadores alternativos: sirve como referencia para comparar la calidad de condicionamiento de un codificador de 9B adaptado frente al codificador nativo de 32B en términos de PSNR y correlación de fotogramas.
- Investigación sobre destilación de codificadores multimodales: el repositorio incluye los artefactos de entrenamiento (`training_artifacts/`) con logs, métricas y muestras comparativas, útiles para reproducir o extender el método de destilación proyección + LoRA.
- Despliegue en entornos con GPU de gama alta pero con presupuesto de VRAM ajustado: al sustituir el codificador de 32B por uno de 9B, se libera memoria para el modelo de difusión de vídeo en la misma GPU.

## Benchmarks y rendimiento

Métricas de condicionamiento reportadas por el autor (coseno de similitud frente al profesor Qwen3-VL-32B y métricas de vídeo):

| Variante | Text Cosine | Vision (refs) Cosine | Overall Score | Video Mean PSNR | Video Frame Corr |
|---|---|---|---|---|---|
| Projection Only (No LoRA) | 0,8919 | 0,7873 | 0,8396 | 12,877 dB | 0,4410 |
| Joint LoRA + Projection — Epoch 1 | 0,9417 | 0,8801 | 0,9109 | — | — |
| Joint LoRA + Projection — Epoch 2 | 0,9492 | 0,8867 | 0,9180 | — | — |
| Joint LoRA + Projection — Epoch 3 (actual) | 0,9507 | 0,8879 | 0,9193 | 14,764 dB | 0,6310 |

Métricas por caso publicado (Epoch 3, prompts limpios de H3):

| Caso | Referencias | PSNR | Frame Corr |
|---|---|---|---|
| Case 01 | 1 | 18,353 dB | 0,8359 |
| Case 02 | 2 | 14,858 dB | 0,8223 |
| Case 03 | 3 | 14,743 dB | 0,3852 |
| Case 04 | 4 | 11,104 dB | 0,4808 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el paquete no es un modelo de lenguaje evaluable de forma autónoma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el codificador base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM, y las variantes cuantizadas int8_convrot y w4a8_gptq de Comfy-Org/Qwen3.5 reducen ese requisito; el repositorio de adaptadores ocupa 34,0 GB en disco, pero los safetensors de proyección y LoRA son de tamaño reducido frente al modelo base.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del codificador base, se necesita una GPU con al menos 16–24 GB de VRAM para bf16 (RTX 4090, A100, H100) o GPUs de gama media con las variantes cuantizadas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) con el codificador en bf16 y en GPUs de 12–16 GB con cuantización int8 o w4a8; no se han publicado mediciones concretas.
- Opciones de despliegue: ComfyUI mediante el nodo personalizado ComfyUI-Qwen3.5-H3 (v0.2.7+), que descarga automáticamente los pesos; el codificador base se obtiene de Qwen/Qwen3.5-9B o de Comfy-Org/Qwen3.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Minimax-H3 (este) | Adaptadores sobre 9B (recuento no disponible) | No disponible | Codificador de condicionamiento para MiniMax-H3 | Apache 2.0 | Hugging Face + nodo ComfyUI |
| Qwen3-VL-32B (codificador nativo de MiniMax-H3) | 32B | No disponible | Codificador de condicionamiento nativo | No disponible en la información | Uso interno en MiniMax-H3 |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Modelo multimodal de propósito general | Apache 2.0 | Hugging Face |
| Comfy-Org/Qwen3.5 (text encoders) | 9B (bf16, int8_convrot, w4a8_gptq) | No disponible | Codificadores de texto para ComfyUI | Apache 2.0 | Hugging Face |

La comparativa directa con otros adaptadores de condicionamiento para MiniMax-H3 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como adaptador de Qwen3.5-9B dentro de MiniMax-H3 Ref2VA en ComfyUI; no genera texto ni vídeo por sí mismo.
- Dependencia estricta de versiones: requiere ComfyUI-Qwen3.5-H3 v0.2.7+ para el selector de versión de pesos y v0.2.6+ para la corrección de la selección de capa `tap=20`; versiones anteriores pueden producir resultados incorrectos.
- Solo inglés: la model card declara únicamente `en` como idioma soportado.
- Calidad decreciente con más referencias: el PSNR y la correlación de fotogramas caen de forma notable al pasar de 1 referencia (18,353 dB / 0,8359) a 4 referencias (11,104 dB / 0,4808).
- Riesgo de deriva respecto al profesor: las métricas cosine (0,95 en texto, 0,89 en visión) indican que el condicionamiento no es idéntico al del codificador nativo de 32B; en prompts complejos o escenas con muchos elementos puede haber pérdida de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B y el nodo ComfyUI-Qwen3.5-H3 tienen sus propias condiciones que deben revisarse por separado.
- Repositorio con 0 descargas y creado en noviembre de 2026: ecosistema muy reciente, sin validación independiente de la comunidad ni benchmarks de terceros.
- Los pesos v1 y v2 coexisten en la raíz del repositorio; es necesario seleccionar explícitamente la versión correcta en el nodo para evitar cargar pesos obsoletos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alissonerdx/Qwen3.5-9B-Minimax-H3
- Nodo ComfyUI personalizado: https://github.com/alisson-anjos/ComfyUI-Qwen3.5-H3
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Codificadores de texto Qwen3.5 para ComfyUI: https://huggingface.co/Comfy-Org/Qwen3.5/tree/main/text_encoders
- Muestras de vídeo comparativas: https://huggingface.co/Alissonerdx/Qwen3.5-9B-Minimax-H3/resolve/main/training_artifacts/samples/case_01_proper_comparison.mp4 (y case_02, case_03, case_04 en la misma ruta)
- Artefactos de entrenamiento: https://huggingface.co/Alissonerdx/Qwen3.5-9B-Minimax-H3/tree/main/training_artifacts
