# eyes-ml/TML-d24-varloop-research

## Resumen

TML-d24-varloop-research es un modelo multimodal de investigación desarrollado por Thinking Machines Lab, Inc. (distribuido en Hugging Face bajo el espacio eyes-ml) que acepta entradas de texto e imagen y genera texto. Se trata de la variante "variable-looped" de Inkling 2 Mini: mientras que Inkling 2 Mini ejecuta siempre sus capas con bucle un número fijo de veces, este modelo permite elegir en tiempo de inferencia cuántas veces se repiten las capas centrales, lo que facilita estudiar cómo el cómputo adicional por bucle afecta al razonamiento interno y a las capacidades del modelo usando un único conjunto de pesos.

La arquitectura es un transformer decoder-only de 24 capas con capas de alimentación forward sparse Mixture-of-Experts (MoE). Las 12 capas centrales se ejecutan un número variable de veces compartiendo pesos, con entre 1 y 5 pasadas durante el entrenamiento. El modelo tiene 26.4B parámetros totales y 3.4B activos en una pasada, con una ventana de contexto de hasta 1M tokens. Se publica con licencia Apache 2.0 y pesos abiertos, como checkpoint único de aproximadamente 20 GB en precisión nativa mixta NVFP4/MXFP8/BF16.

Su relevancia actual radica en que es una herramienta de investigación sobre modelos con bucles ("looped models"): al poder variar el número de pasadas sobre los mismos pesos, permite comparaciones limpias del efecto del cómputo recurrente sin cambiar el modelo. No está disponible vía API (ni Tinker); solo se distribuye como pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 24 capas con MoE sparse y 12 capas centrales con bucle de pesos compartidos; multimodal nativo con vision transformer |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B en 1 pasada; ~5.4B en 3 pasadas; ~7.4B en 5 pasadas (~1.0B efectivos adicionales por pasada) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Precisión nativa mixta: capas de expertos en NVFP4, últimas cuatro en MXFP8 y resto en BF16; versiones GGUF cuantizadas disponibles vía llama.cpp/Unsloth |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único de ~20 GB); GGUF disponible en ggml-org/TML-d24-varloop-research-GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas decoder-only y capas feed-forward MoE sparse. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. Las 12 capas centrales se ejecutan un número variable de veces con pesos compartidos, elegido en inferencia; el modelo se entrenó con entre 1 y 5 pasadas. La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder.

El entrenamiento comparte el pretraining y la primera etapa de midtraining con Inkling 2 Mini. En el resto del midtraining se entrenó con 1 a 5 pasadas por las capas con bucle, muestreadas en proporción 1:2:6:2:1, y después se hizo post-entrenamiento con 3 pasadas. Como 3 pasadas dominaron el entrenamiento tras introducir el bucle, el rendimiento en otros números de pasadas puede subestimar lo que lograrían modelos entrenados específicamente para esos recuentos. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, terceros, generación interna y datos sintéticos o aumentados, con procesos de limpieza, deduplicación y filtrado. La model card advierte de que las etapas posteriores de entrenamiento difieren de las de Inkling 2 Mini, por lo que no debe compararse directamente con él.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento multimodal: procesamiento conjunto de texto e imágenes en un espacio oculto compartido.
- Conversación multi-turno (tag conversational).
- Ventana de contexto de hasta 1M tokens, adecuada para documentos e historiales largos.
- Control del cómputo por bucle en inferencia (1 a 5 pasadas), útil para estudiar el efecto del cómputo recurrente.
- Soporte multilingüe general, con inglés como idioma principal.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Entrada de imagen con dimensiones óptimas entre 40 px y 4096 px por lado.

## Casos de uso

- Investigación sobre modelos con bucles: el modelo permite ejecutar la misma arquitectura con 1, 2, 3, 4 o 5 pasadas sobre los mismos pesos y comparar cómo el cómputo recurrente adicional afecta a la precisión en tareas de razonamiento, sin cambiar el checkpoint.
- Análisis de eficiencia cómputo-rendimiento: al variar las pasadas se puede trazar la curva de calidad frente a parámetros activos efectivos (de 3.4B a 7.4B por token), útil para decidir el presupuesto de inferencia en producción.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens permite analizar informes, contratos o expedientes extensos que combinan texto e imágenes en una sola pasada.
- Asistentes conversacionales multimodales: el pipeline image-text-to-text y el tag conversational lo hacen apto para diálogos multi-turno donde el usuario adjunta capturas, fotos o diagramas.
- Evaluación de cuantización y precisión nativa: al distribuirse en NVFP4/MXFP8/BF16 nativo, sirve para estudiar el impacto de precisiones bajas en modelos MoE con bucles.
- Investigación académica reproducible: al ser pesos abiertos Apache 2.0 y no estar detrás de una API, permite experimentos reproducibles en entornos locales con 32 GB de memoria.
- Post-entrenamiento y ajuste fino: la model card indica soporte para post-entrenamiento con Miles y SkyRL, útil para experimentos de RL o SFT sobre la arquitectura con bucle.

## Benchmarks y rendimiento

La model card menciona una sección de evaluaciones con puntuaciones en porcentaje para 1 a 5 pasadas frente a Inkling 2 Mini (siempre 3 pasadas), e incluye la métrica PMPP-Hard (área bajo la curva), pero los valores concretos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB; requiere una máquina con al menos 32 GB de GPU o memoria unificada.
- Configuraciones de ejemplo indicadas por el autor: 1x NVIDIA DGX Spark; 1x GPU NVIDIA con 32 GB o más de VRAM (por ejemplo GeForce RTX 5090 o RTX PRO 6000 Blackwell); Mac con Apple silicon y 32 GB o más de memoria unificada (por ejemplo Mac mini).
- La precisión nativa mixta NVFP4/MXFP8/BF16 no requiere cuantización adicional; existen versiones GGUF cuantizadas para llama.cpp/Unsloth.
- Frameworks de despliegue soportados: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas GGUF cuantizadas), llama.cpp, Llama App, Ollama y Exo Labs en Apple silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasadas del bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research | 26.4B totales, 3.4B activos (1 pasada) | 1M tokens | Variable, 1 a 5 | Apache 2.0 | Pesos abiertos en Hugging Face; sin API |
| Inkling 2 Mini | No disponible en la información proporcionada | No disponible | Fija, 3 | No disponible | Pesos abiertos y recetas en SGLang, vLLM, NIM, etc. |
| Otros modelos MoE multimodales de tamaño comparable | No disponible | No disponible | No aplica | No disponible | No disponible |

La comparación directa con Inkling 2 Mini no es recomendable según el propio autor, porque las etapas posteriores de entrenamiento difieren.

## Limitaciones y advertencias

- El rendimiento en números de pasadas distintos de 3 puede estar subestimado, ya que el post-entrenamiento se hizo con 3 pasadas y el muestreo de midtraining estuvo dominado por 3 pasadas.
- No debe compararse directamente con Inkling 2 Mini por diferencias en las etapas posteriores de entrenamiento.
- Es un modelo de investigación: no está disponible vía API (ni Tinker) y su uso previsto es la investigación sobre modelos con bucles.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: inglés y soporte multilingüe general, sin lista detallada de idiomas evaluados.
- Licencia Apache 2.0, pero el autor enlaza una Model Acceptable Use Policy que puede imponer condiciones adicionales de uso.
- Requiere al menos 32 GB de GPU o memoria unificada; no cabe en GPUs de consumo con menos VRAM.
- La información de benchmarks no está completa en la documentación proporcionada, lo que limita la evaluación previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyes-ml/TML-d24-varloop-research
- Checkpoint del autor: https://huggingface.co/thinkingmachines/tml-d24-varloop-research
- GGUF cuantizado: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Blog de Inkling 2 Mini en Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Llama App: https://llama.app/
- Miles (post-entrenamiento): https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL (post-entrenamiento): https://docs.skyrl.ai/docs/models/inkling2
