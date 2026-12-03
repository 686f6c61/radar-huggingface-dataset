# ma-xu/Harmony-SD3.5M

## Resumen

Harmony-SD3.5M es un conjunto de checkpoints LoRA (rank 32, alpha 64, aplicados a las proyecciones de atención) sobre Stable Diffusion 3.5 Medium, un modelo de difusión texto-a-imagen desarrollado por Stability AI. Lo publica Xu Ma y colaboradores como material de reproducción del artículo *Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning*, que propone un método de RL multi-recompensa que no requiere un modelo de recompensa unificado con pesos entrenables.

El modelo base es un transformer de difusión (MMDiT) de 2.500 millones de parámetros con contexto de texto de 256 tokens, y estos adaptadores lo ajustan mediante RL para alinear la generación con varias recompensas simultáneas: OCR (para renderizado de texto), PickScore, HPSv3 y CLIPScore. El repositorio contiene seis subcarpetas, cada una correspondiente a una configuración distinta (prompts de texto o generales, algoritmo DiffusionNFT o Flow-GRPO-Fast, y variante Harmony estándar o Harmony-λ).

Es relevante ahora porque demuestra que el ajuste fino con RL multi-objetivo puede aplicarse a modelos de difusión abiertos con recursos modestos (48 prompts × 24 imágenes por iteración, 500 iteraciones, 512 × 512, sin CFG), y porque publica los adaptadores junto con el código de evaluación, lo que permite reproducir y comparar los resultados del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MMDiT de Stable Diffusion 3.5 Medium |
| Parámetros totales | no disponible (adaptadores LoRA de rank 32; el modelo base tiene 2.500 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de texto (modelo base SD3.5 Medium) |
| Tipos de cuantización | no disponible (pesos LoRA en safetensors; el base admite fp16/bf16) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Stability AI Community License |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre el transformer MMDiT de Stable Diffusion 3.5 Medium, que combina atención multimodal texto-imagen con bloques de difusión. El LoRA tiene rank 32, alpha 64 y se inyecta en las proyecciones de atención. El ajuste se realiza con Harmony, un método de RL multi-recompensa que calcula ventajas sin un modelo de recompensa con pesos entrenables (weight-free), evitando el coste y la rigidez de un reward model unificado.

El entrenamiento usa 48 prompts × 24 imágenes por iteración, 500 iteraciones, resolución 512 × 512, seed 42, y se ejecuta sin CFG (guidance scale 1). Cada subcarpeta es el modelo EMA de una ejecución de la Tabla 2 del paper. Las recompensas de entrenamiento son OCR, PickScore, HPSv3 y CLIPScore para los prompts de texto, y PickScore, HPSv3 y CLIPScore para los generales. Los algoritmos base son DiffusionNFT y Flow-GRPO-Fast, y las variantes Harmony-λ imponen una restricción de OCR medio ≥ 0.92.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural.
- Renderizado de texto en imagen mejorado (subcarpetas `ocr_*`), orientado a carteles, señales y rótulos legibles.
- Generación de imágenes generales alineadas con preferencias humanas (subcarpetas `general_*`).
- Alineación multi-recompensa: combina calidad estética, fidelidad al prompt y legibilidad de texto en un solo ajuste.
- Inferencia sin CFG (guidance scale 1), lo que reduce el coste computacional frente a la decodificación con classifier-free guidance.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Generación de carteles y rótulos con texto legible: las variantes `ocr_*` están entrenadas con recompensa OCR, por lo que son adecuadas para producir imágenes con texto renderizado correctamente (por ejemplo, señales de neón o carteles de tienda).
- Prototipado de material gráfico para marketing: las variantes `general_*` generan imágenes alineadas con preferencias estéticas y de fidelidad al prompt, útiles para bocetos rápidos a 512 × 512.
- Reproducción de experimentos de RL multi-recompensa: los seis checkpoints permiten comparar DiffusionNFT frente a Flow-GRPO-Fast y Harmony frente a Harmony-λ con el mismo seed y presupuesto.
- Investigación en alineación de modelos de difusión: sirven como referencia para estudiar cómo afectan distintas combinaciones de recompensas al equilibrio entre estética, fidelidad y legibilidad.
- Evaluación comparativa de recompensas held-out: el código de `t2i/eval/` permite medir OCR-VL, ImageReward, Aesthetic y UnifiedReward sobre las imágenes generadas.
- Generación de imágenes sin CFG en entornos con presupuesto computacional limitado: al usar guidance scale 1, se evita duplicar el coste de inferencia típico de CFG.

## Benchmarks y rendimiento

Rango medio sobre todas las recompensas (nueve en texto, siete en generales), promediado sobre las últimas cinco evaluaciones; menor es mejor.

| Método | Texto, DiffusionNFT | Texto, Flow-GRPO-Fast | General, DiffusionNFT | General, Flow-GRPO-Fast |
|---|---:|---:|---:|---:|
| Weighted Sum | 4.56 | 5.78 | 3.43 | 3.29 |
| GDPO | 2.89 | 3.17 | 2.43 | 2.57 |
| Harmony | 2.33 | 2.94 | 2.00 | 1.86 |
| Harmony-λ | 3.44 | 3.50 | – | – |

No se han publicado en la información disponible resultados absolutos por benchmark individual (OCR-VL, ImageReward, Aesthetic, UnifiedReward); solo el rango medio agregado.

## Requisitos de hardware

- VRAM estimada: el modelo base SD3.5 Medium en fp16 requiere aproximadamente 10-12 GB; los adaptadores LoRA añaden una cantidad marginal (repo de 0.5 GB).
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090 (24 GB) para inferencia y ajuste ligero.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB); en 16 GB puede requerir offloading o cuantización del base.
- Opciones de despliegue: `diffusers` con `StableDiffusion3Pipeline` y `peft.PeftModel`; también es compatible con pipelines que carguen adaptadores LoRA sobre SD3.5 Medium.
- Latencia y throughput: no disponibles en la información proporcionada; el paper usa 40 pasos de inferencia a 512 × 512 sin CFG.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Harmony-SD3.5M (este) | LoRA sobre 2.500 M | 256 tokens | Stability AI Community | Hugging Face |
| Stable Diffusion 3.5 Medium (base) | 2.500 M | 256 tokens | Stability AI Community | Hugging Face |
| Stable Diffusion 3.5 Large | 8.000 M | 256 tokens | Stability AI Community | Hugging Face |
| FLUX.1-dev | 12.000 M | 512 tokens | no comercial | Hugging Face |

La comparación de rendimiento cualitativo con alternativas no está disponible en la información proporcionada; el paper solo compara variantes internas de Harmony frente a Weighted Sum y GDPO sobre el mismo modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado a 512 × 512; no hay garantía de calidad a resoluciones superiores sin reentrenamiento.
- Entrenado sin CFG (guidance scale 1); usar guidance scale distinto puede degradar la alineación aprendida.
- Presupuesto de entrenamiento reducido (48 prompts × 24 imágenes, 500 iteraciones), lo que limita la generalización frente a ajustes a mayor escala.
- Riesgo de sesgos heredados del dataset de Stable Diffusion 3.5 Medium y de los modelos de recompensa (PickScore, HPSv3, CLIPScore, OCR).
- Riesgo de alucinación visual: el modelo puede generar texto o elementos incoherentes, especialmente en las variantes `general_*` sin recompensa OCR.
- Licencia Stability AI Community: restricciones para uso comercial según el umbral de ingresos anuales establecido por Stability AI; revisar el texto completo antes de producción.
- Idiomas soportados no documentados; los ejemplos y prompts de entrenamiento están en inglés.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ma-xu/Harmony-SD3.5M
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Página del proyecto: https://ma-xu.github.io/Harmony/
- Código: https://github.com/ma-xu/Harmony
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
