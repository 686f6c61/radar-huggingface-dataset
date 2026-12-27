# guo925658/ET5

## Resumen

ET⁵ (Efficient Initialization for Linearizing Vision Transformers with Test-Time Training) es un método de inicialización y una colección de pesos publicados por Guangfu Guo, Xiaoqian Lu, Linsey Pang, Weiran Yao, Haolin Chen, Long Cheng y Kunpeng Liu para linealizar Vision Transformers preentrenados sustituyendo la atención softmax por capas de Test-Time Training (TTT). El repositorio de Hugging Face (guo925658/ET5) reúne los checkpoints resultantes para clasificación de imágenes (ImageNet-1K), generación condicionada a clase con DiT-XL/2 y generación texto-imagen con SD3.5-Medium.

El problema que resuelve es el arranque deficiente de las conversiones T⁵: al reemplazar la atención por capas TTT, los parámetros nuevos se inicializan aleatoriamente y el modelo convertido parte cerca del azar, lo que exige largos ciclos de fine-tuning. ET⁵ ajusta cada capa TTT de forma que el operador resultante tras su actualización interna reproduzca la atención softmax del profesor, diferenciando exactamente a través de la actualización interna, capa por capa y con unos pocos miles de imágenes sin etiquetar.

La relevancia actual estriba en que permite obtener estudiantes lineales con precisión cercana al profesor sin entrenamiento adicional (por ejemplo, DeiT-III ViT-L/16: 83,87 / 84,29 frente a 84,78 del profesor en ImageNet-1K top-1), lo que reduce el coste de convertir modelos de visión a arquitecturas de atención lineal. El repositorio ocupa 28,0 GB y contiene múltiples variantes (T⁵ y T⁵⁺, tamaños tiny/small/base/large y checkpoints de difusión), con licencia mixta heredada de cada profesor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con atención linealizada mediante capas Test-Time Training (TTT); variante T⁵⁺ con ½ TTT + ½ atención de vecindad 5×5; también DiT-XL/2 y SD3.5-Medium linealizados |
| Parametros totales | No disponible de forma agregada; el repositorio contiene múltiples variantes (tiny, small, base, large, DiT-XL/2, SD3.5-Medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mixed (license: other; cada carpeta incluye la licencia de su profesor) |
| Formato de pesos | safetensors (pytorch); checkpoints DiT⁵-XL/2 en FP32 |

## Arquitectura y entrenamiento

ET⁵ parte de la conversión T⁵ (Transformer-to-TTT), que sustituye la atención softmax de un ViT preentrenado por capas TTT que heredan todos los pesos preentrenados. La innovación de ET⁵ es la inicialización: en lugar de parámetros aleatorios, ajusta cada capa TTT para que el operador que resulta después de su actualización interna coincida con la atención softmax del profesor, diferenciando exactamente a través de esa actualización interna, capa por capa, sobre unos pocos miles de imágenes sin etiquetar. La variante T⁵⁺ combina la mitad de capas TTT con atención de vecindad 5×5.

El repositorio incluye estudiantes de DeiT-Tiny/Small/Base (con y sin 5 épocas de fine-tuning con destilación de logits), ViTs grandes preentrenados (DeiT-III ViT-L/16, DINOv2 ViT-L/14 con cabeza lineal, CLIP ViT-L/14 y SigLIP ViT-L/16-256) con solo los módulos de atención convertidos (24 bloques, `et5_attention.safetensors`), estudiantes DiT⁵-XL/2 para ImageNet 256² condicionados a clase y adaptaciones sobre SD3.5-Medium para texto-imagen 1024². También se publican líneas base con inicialización aleatoria para reproducir las comparativas. No se detalla la composición completa del dataset de entrenamiento ni el uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Clasificación de imágenes (pipeline `image-classification`) en ImageNet-1K, ImageNetV2 y evaluación zero-shot.
- Generación de imágenes condicionada a clase con DiT⁵-XL/2 (ImageNet 256²) y texto-imagen 1024² con SD3.5-Medium linealizado.
- Conversión de ViTs preentrenados (DeiT, DINOv2, CLIP, SigLIP) a atención lineal mediante TTT con inicialización ET⁵.
- Evaluación zero-shot en modelos CLIP/SigLIP linealizados.
- Ajuste ligero con LoRA rank-8 sobre los modelos linealizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingües.

## Casos de uso

- Aceleración de inferencia en clasificación de imágenes: sustituir la atención softmax por capas TTT inicializadas con ET⁵ permite desplegar ViTs con atención lineal manteniendo una precisión cercana al profesor (por ejemplo, T⁵⁺-Base con 81,25 top-1 frente a 81,80 de DeiT-Base) sin reentrenar desde cero.
- Conversión de modelos de producción sin etiquetas: al ajustar las capas TTT con unos pocos miles de imágenes sin etiquetar, se puede linealizar un ViT propio sin disponer de un dataset etiquetado ni de presupuesto de fine-tuning.
- Backbones de visión para extracción de características: linealizar DINOv2 ViT-L/14 (76,87 / 77,35 frente a 77,99 en ImageNetV2 top-1 con cabeza lineal) para pipelines de embeddings con coste de atención reducido.
- Recuperación multimodal y búsqueda semántica: usar CLIP ViT-L/14 o SigLIP ViT-L/16-256 linealizados en modo zero-shot (71,30 / 72,25 y 76,69 / 77,64 respectivamente) para indexación de imágenes a gran escala.
- Generación de imágenes condicionada a clase en investigación: emplear los checkpoints DiT⁵-XL/2 (FID-50K 2,46 con 8 épocas de fine-tuning) como referencia reproducible para estudiar la linealización de modelos de difusión.
- Texto-imagen de alta resolución: adaptar SD3.5-Medium con los pesos ET⁵ (DPG-Bench 84,23 sin fine-tuning; 85,46 y GenEval 0,71 con LoRA de 800 pasos) para generación a 1024² con menor coste de atención.
- Reproducibilidad académica: los checkpoints de línea base (`baseline-*`) permiten verificar las comparativas del paper frente a inicializaciones aleatorias con las mismas recetas y orden de datos.
- Evaluación de técnicas de inicialización: usar los distintos niveles de ajuste (0 épocas, 5 épocas, fit 12K/30K, LoRA, 8 épocas) para medir el compromiso entre coste de conversión y calidad final.

## Benchmarks y rendimiento

Clasificación ImageNet-1K de estudiantes T⁵ / T⁵⁺ de DeiT (top-1, 0 épocas = solo ajuste ET⁵; 5 épocas = ajuste ET⁵ + 5 épocas con destilación de logits):

| Carpeta | Profesor (top-1) | Top-1, 0 ep | Top-1, 5 ep |
|---|---|---|---|
| `t5-tiny-et5-0ep/`, `t5-tiny-et5-5ep/` | GAP DeiT-Tiny (72,05) | 70,41 | 71,12 |
| `t5plus-tiny-et5-0ep/`, `t5plus-tiny-et5-5ep/` | GAP DeiT-Tiny (72,05) | 71,32 | 71,62 |
| `t5-small-et5-0ep/`, `t5-small-et5-5ep/` | DeiT-Small (79,83) | 78,10 | 78,95 |
| `t5plus-small-et5-0ep/`, `t5plus-small-et5-5ep/` | DeiT-Small (79,83) | 78,93 | 79,05 |
| `t5-base-et5-0ep/`, `t5-base-et5-5ep/` | DeiT-Base (81,80) | 80,74 | 81,15 |
| `t5plus-base-et5-0ep/`, `t5plus-base-et5-5ep/` | DeiT-Base (81,80) | 81,25 | 81,24 |

Referencia T⁵ publicada con inicialización aleatoria: 71,19 (T⁵-Tiny) y 72,06 (T⁵⁺-Tiny) tras 30 épocas.

ViTs grandes preentrenados sin entrenamiento adicional (valores T⁵ / T⁵⁺, profesor entre paréntesis):

| Carpeta | Profesor | Evaluación | ET⁵ (profesor) |
|---|---|---|---|
| `deit3-l-t5-et5/`, `deit3-l-t5plus-et5/` | DeiT-III ViT-L/16 | ImageNet-1K top-1 | 83,87 / 84,29 (84,78) |
| `dinov2-l-t5-et5/`, `dinov2-l-t5plus-et5/` | DINOv2 ViT-L/14 + cabeza lineal | ImageNetV2 top-1 | 76,87 / 77,35 (77,99) |
| `clip-l-t5-et5/`, `clip-l-t5plus-et5/` | OpenAI CLIP ViT-L/14 | ImageNet-1K zero-shot | 71,30 / 72,25 (73,47) |
| `siglip-l-t5-et5/`, `siglip-l-t5plus-et5/` | SigLIP ViT-L/16-256 | ImageNet-1K zero-shot | 76,69 / 77,64 (78,63) |

DiT-XL/2 condicional en ImageNet 256² (250 pasos DDPM, CFG 1,5):

| Carpeta | Configuración | Resultado |
|---|---|---|
| `dit5-xl2-et5-0ep/` | Ajuste ET⁵ (512 imágenes, 3K pasos por bloque), sin fine-tuning | FID-50K 9,56 |
| `dit5-xl2-et5-fit12k/` | Fit en streaming escalado, 12K pasos, sin fine-tuning | FID-10K 5,71 |
| `dit5-xl2-et5-fit30k/` | Fit en streaming escalado, 30K pasos, sin fine-tuning | FID-10K 5,57 |
| `dit5-xl2-et5-1ep/` (`ema`, `raw`) | ET⁵ + 1 época de fine-tuning completo | FID-50K 3,94 (EMA) / 3,73 (raw) |
| `dit5-xl2-et5-fit12k-lora1ep/` (`ema`, `raw`) | 12K fit + 1 época LoRA rank-8 (fusionado) | FID-10K 5,25 (EMA) / 5,02 (raw) |
| `dit5-xl2-et5-8ep/` (`ema`) | ET⁵ + 8 épocas (80K pasos) de fine-tuning completo | FID-50K 2,46, IS 258,0 |

SD3.5-Medium, texto-imagen 1024²:

| Carpeta | Configuración | Resultado |
|---|---|---|
| `sd35-t5-medium-et5/` | Ajuste ET⁵, sin fine-tuning (2,3 H100 GPU-horas) | DPG-Bench 84,23, GenEval 0,65 |
| `sd35-t5-medium-et5-lora800/` | ET⁵ + 800 pasos LoRA rank-8 (requiere `sd35-t5-medium-et5/`) | DPG-Bench 85,46, GenEval 0,71 |

Líneas base con inicialización aleatoria (recetas oficiales):

| Carpeta | Configuración | Resultado |
|---|---|---|
| `baseline-t5-tiny-random-30ep/` | T⁵-Tiny, receta oficial T⁵, 30 épocas | top-1 71,33 |
| `baseline-t5-tiny-random-kd-30ep/` | T⁵-Tiny, receta KD igual que los modelos ET⁵ de 5 épocas, 30 épocas | top-1 71,85 |
| `baseline-dit5-xl2-random-5ep/` (`ema`, `raw`) | DiT⁵-XL/2, 5 épocas de fine-tuning completo, misma receta y orden de datos que ET⁵ | FID-50K 2,62 (EMA) / 4,60 (raw) |
| `baseline-sd35-t5-medium-t5recipe-3000/` | SD3.5-T⁵ Medium, receta T⁵, 3.000 pasos de parámetros completos (24,6 H100 GPU-horas) | DPG-Bench 83,81, GenEval 0,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 28,0 GB e incluye variantes que van desde Tiny/Small/Base (ViT) hasta ViT-Large, DiT-XL/2 (checkpoints en FP32) y adaptadores SD3.5-Medium. Los checkpoints DiT⁵-XL/2 en FP32 implican un consumo de memoria elevado sin cuantizar.
- GPU recomendadas: las cifras de coste de entrenamiento citadas usan H100 (2,3 H100 GPU-horas para el ajuste ET⁵ de SD3.5-Medium; 24,6 H100 GPU-horas para la línea base de 3.000 pasos). No se indican recomendaciones específicas para inferencia.
- Cabe en GPU de consumo: no disponible; los modelos Tiny/Small/Base de DeiT son ligeros, pero no se publican cifras de VRAM.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors, con código en GitHub (`KwongFuk/idea-ET5`) y scripts de evaluación en `scripts/`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ET⁵ (este repo) | ViT linealizado con TTT, DiT y SD3.5 adaptados | Variantes tiny a large, DiT-XL/2 y SD3.5-Medium | No disponible | DeiT-Base linealizado 81,25 top-1; DiT⁵ FID-50K 2,46 | mixed (heredada del profesor) | Hugging Face `guo925658/ET5` |
| T⁵ (Transformer-to-TTT) | ViT con atención TTT, inicialización aleatoria | Tiny/Small/Base/Large según profesor | No disponible | T⁵-Tiny 71,19 top-1 y T⁵⁺-Tiny 72,06 tras 30 épocas | No disponible | GitHub `LeapLabTHU/Transformer-to-TTT` |
| DeiT-Tiny/Small/Base (profesores) | ViT con atención softmax | Tiny (5,7 M aprox., no confirmado), Small, Base | No disponible | 72,05 / 79,83 / 81,80 top-1 | No disponible | Hugging Face / repositorios de referencia |
| DiT-XL/2 (profesor) | Diffusion Transformer | XL/2 | No disponible | FID-50K de referencia en ImageNet 256² | No disponible | Repositorio oficial de DiT |

No se dispone de datos suficientes para comparar con otros métodos de linealización de atención distintos de T⁵ en la información proporcionada.

## Limitaciones y advertencias

- Licencia mixta (`license: other`, `license_name: mixed`): cada carpeta incluye la licencia de su profesor. Es imprescindible revisar cada `LICENSE` antes de uso comercial, ya que los términos varían entre checkpoints.
- Los modelos SD3.5 no redistribuyen la base `stabilityai/stable-diffusion-3.5-medium`: los archivos se cargan sobre ella y heredan sus restricciones.
- Al ser pesos derivados de profesores preentrenados, arrastran los sesgos de esos datasets (ImageNet y datasets de texto-imagen), no cuantificados en la documentación.
- No se han publicado datos sobre alucinación, idiomas ni robustez fuera de distribución en la información disponible.
- Los resultados de ET⁵ sin fine-tuning (0 épocas) quedan por debajo del profesor en todos los casos; para uso en producción se recomienda al menos el ajuste de 5 épocas o el checkpoint completo correspondiente.
- El checkpoint de 5 épocas de DiT⁵ que respalda el FID-50K 2,50 del paper no se conservó; se publica el de 8 épocas de la misma ejecución.
- Latencia, VRAM y soporte de servidores de inferencia no están documentados, por lo que requieren validación propia antes de desplegar.
- `checksums.json` permite verificar la integridad de los pesos; conviene comprobarlo al descargar dado el tamaño del repositorio (28,0 GB).

## Enlaces

- Hugging Face: https://huggingface.co/guo925658/ET5
- Código (GitHub): https://github.com/KwongFuk/idea-ET5
- Página del proyecto: https://kwongfuk.github.io/idea-ET5/
- T⁵ (repositorio de referencia): https://github.com/LeapLabTHU/Transformer-to-TTT
- Modelo base SD3.5-Medium (no redistribuido): https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Paper: no disponible en la información proporcionada.
