# JoeLeelyf/ForenEvolve

## Resumen

ForenEvolve es un detector binario de imágenes generadas por IA desarrollado por JoeLeelyf. Se construye sobre el backbone oficial DINOv3-ViT-H+/16 de Meta (checkpoint `facebook/dinov3-vith16plus-pretrain-lvd1689m`), al que se añade un adaptador LoRA de rango 8 en las proyecciones de atención de los 32 bloques del transformer. La lectura final se realiza con una cabeza lineal de 1280 dimensiones sobre la media de tres vistas de cada imagen.

El modelo no es un LLM ni un generador: es un clasificador de visión para forense de imágenes. Recibe una fotografía y devuelve una puntuación de decisión lineal (no calibrada como probabilidad) junto con un umbral fijo de −0,6158, de modo que `fake = score >= threshold`. El programa de detección fue encontrado mediante una búsqueda dirigida por agentes LLM sobre programas de detector, de ahí el nombre.

Es relevante por su cobertura experimental: se evalúa sobre 12 benchmarks públicos con 848.940 imágenes en total, con un umbral fijo elegido en entrenamiento y sin ajuste en test. Alcanza un bACC medio del 94,34 % y un AUROC del 98,15 % sobre los 12 benchmarks, y mantiene 91,94 % / 96,91 % en los tres benchmarks L2 excluidos por completo de la búsqueda (test limpio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3-ViT-H+/16 (transformer de visión, parche 16) + adaptador LoRA r=8 sobre proyecciones de atención + cabeza lineal de 1280 dimensiones |
| Parametros totales | No disponible (el repo solo publica el adaptador LoRA de 11 MB y la cabeza lineal de 1280-d; el backbone se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen; ventana de 224×224 en tres vistas) |
| Tipos de cuantizacion | No disponible (la inferencia de referencia se ejecuta en FP32) |
| Idiomas soportados | No disponibles (no es un modelo de texto) |
| Licencia | dinov3-license (licencia `other`, enlazada a Meta) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + `head.json` para la cabeza lineal |

## Arquitectura y entrenamiento

El detector hereda el backbone DINOv3-ViT-H+/16 de Meta, congelado salvo por un adaptador LoRA de rango 8, alpha 16 y dropout 0 aplicado a `q_proj`, `k_proj`, `v_proj` y `o_proj` en los 32 bloques. La puntuación se obtiene extrayendo `pooler_output` de tres vistas 224×224 de cada imagen —raw, escala al 50 % y redimensionado a corto lado 224—, normalizando cada vista con media y desviación de ImageNet, L2-normalizando cada vector de características, promediando y volviendo a normalizar. Sobre ese vector de 1280 dimensiones se aplica una regresión logística regularizada en L2 (C=1).

El entrenamiento usa OpenFake-20K: 10.000 fotografías reales (JPEG, 14 fragmentos de origen) y 10.000 imágenes generadas por 55 generadores distintos, entre ellos FLUX.1-dev, Midjourney 6, DALL·E 3, Stable Diffusion 1.x/XL/Turbo, Qwen-Image, Imagen 4 y Seedream 4. Se entrena 2 épocas con batch 32, learning rate 1e-4 y recortes nativos de 224 píxeles. La pérdida combina BCE con un término de geometría de parches condicional a la clase (0,5 × suelo de varianza por dimensión de 0,5 más coseno interclase) y un término de margen por pares sobre la media de tokens de parche (0,25). Ambas clases reciben aumentación: con probabilidad 0,7, reducción y recuperación bicúbica con factor aleatorio en [0,6, 1,0].

## Capacidades

- Clasificación binaria de imágenes: distingue fotografías reales de imágenes generadas por IA.
- Forense de imágenes: produce una puntuación de decisión lineal y un umbral fijo precalculado (−0,6158).
- Robustez a cambio de resolución y reescalado: evalúa tres vistas (raw, reducida 2× y redimensionada a 224) y fusiona sus características.
- Detección multi-generador: entrenado frente a 55 generadores con arquitecturas y estilos distintos.
- Inferencia por lotes desde línea de comandos: `inference.py` imprime una línea JSON por imagen con `score`, `threshold` y `fake`.
- No dispone de tool calling, agentes, generación de texto, visión abierta ni capacidades multilingües: es un clasificador visual de propósito específico.

## Casos de uso

- Moderación de contenidos en plataformas sociales: filtrar imágenes de aspecto fotográfico creadas por IA antes de la publicación, usando la puntuación continua para priorizar revisiones humanas en la zona de incertidumbre alrededor del umbral.
- Verificación en redacción periodística: comprobar rápidamente si una fotografía recibida por correo o redes corresponde a un generador, antes de verificarla con fuentes externas.
- Control de integridad en mercados de contenidos: detectar catálogos de imágenes stock o NFTs que incorporan material sintético no declarado.
- Pipelines de análisis forense: procesar lotes de imágenes decomisadas o recibidas como evidencia con `inference.py`, registrando la puntuación lineal de cada archivo para su clasificación posterior.
- Auditoría de datasets de investigación: revisar colecciones de fotografías reales antes de usarlas como clase negativa en entrenamiento, reduciendo la contaminación con imágenes generadas.
- Evaluación comparativa de detectores: usar el adaptador y la cabeza publicados como referencia reproducible sobre DINOv3-H+ para contrastar nuevas propuestas sobre los mismos benchmarks (AIGI-Now, GenImage, DRCT-2M, etc.).
- Filtrado en el punto de entrada de un CMS o gestor de medios: ejecutar la detección sobre las imágenes subidas para etiquetar automáticamente la probabilidad de origen sintético.

## Benchmarks y rendimiento

Resultados completos sobre 12 benchmarks públicos (848.940 imágenes) con un único umbral fijo nunca ajustado en test. bACC = precisión balanceada al umbral; L0 = puntuaciones visibles al agente de búsqueda, L1 = solo puntuación agregada, L2 = nunca entró en la búsqueda (test limpio).

| Nivel | Benchmark | Imagenes | bACC (%) | AUROC (%) |
|---|---|---:|---:|---:|
| L0 | AIGI-Now | 36.000 | 94,73 | 98,13 |
| L0 | Chameleon | 26.033 | 94,87 | 99,00 |
| L0 | SynthWildX | 1.782 | 94,37 | 99,10 |
| L0 | AIGIBench | 212.802 | 88,21 | 95,81 |
| L1 | GenImage | 100.000 | 97,57 | 99,22 |
| L1 | Synthbuster | 10.000 | 99,72 | 100,00 |
| L1 | AIGCDetectionBenchmark | 152.597 | 96,42 | 99,05 |
| L1 | WildRF | 2.503 | 98,40 | 99,90 |
| L2 | CommunityForensics | 51.636 | 97,09 | 99,41 |
| L2 | DRCT-2M | 57.000 | 99,26 | 99,94 |
| L2 | RealChain | 13.999 | 84,91 | 93,77 |
| L2 | DailyBench-Fake | 184.588 | 86,52 | 94,53 |

Comparativa con el mismo backbone (DINOv3-H+) y los mismos datos de entrenamiento (OpenFake-20K), macro media sobre benchmarks (bACC / AUROC, %):

| Detector | Los 12 | L0 (visible en busqueda) | L1 (solo agregado) | L2 (excluido) |
|---|---|---|---|---|
| Sonda lineal DINOv3-H+ congelado | 84,25 / 92,01 | 82,17 / 91,74 | 90,79 / 96,08 | 79,79 / 88,22 |
| DINOv3-H+ + LoRA BCE estandar | 90,20 / 95,77 | 87,16 / 95,36 | 95,99 / 98,65 | 87,44 / 93,31 |
| Effort (mismo backbone y datos) | 91,72 / 96,27 | 90,29 / 96,07 | 95,72 / 98,28 | 89,13 / 94,46 |
| ForenEvolve (este modelo) | 94,34 / 98,15 | 93,04 / 98,01 | 98,03 / 99,54 | 91,94 / 96,91 |

Según la model card, este modelo supera a cada fila anterior en los 12 benchmarks y en ambas métricas. "Effort" es la receta Effort (ICML'25, adaptación por residuo SVD) reentrenada por los autores con el mismo presupuesto, la más fuerte de tres recetas publicadas trasplantadas (Effort, SAFE y alineamiento tipo DDA).

## Requisitos de hardware

- VRAM estimada: no disponible en la información publicada. La inferencia de referencia ejecuta el backbone DINOv3-ViT-H+/16 en FP32 junto con el adaptador fusionado; el tamaño exacto del backbone no se indica en el repo (el adaptador pesa 11 MB y la cabeza lineal 1280 valores).
- GPU recomendadas: no disponible; la model card no especifica hardware ni latencias.
- GPU de consumo: no disponible. Dado que el backbone es un ViT-H+/16 ejecutado en FP32 sobre tres vistas de 224×224 por imagen, el requisito de memoria y el tiempo por imagen deben medirse en el entorno de destino antes de planificar despliegue.
- Opciones de despliegue: paquete `transformers` + `peft` con `inference.py` incluido en el repo; el backbone se descarga de ModelScope o se enlaza como copia local con `--base`. No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama (no aplican a un clasificador de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto/entrada | Rendimiento (12 benchmarks, bACC/AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForenEvolve | DINOv3-ViT-H+/16 + LoRA r=8 | adaptador 11 MB + cabeza 1280-d | tres vistas 224×224 | 94,34 / 98,15 | dinov3-license | Hugging Face y ModelScope |
| DINOv3-H+ + LoRA BCE estandar | DINOv3-ViT-H+/16 | LoRA estándar | 224×224 | 90,20 / 95,77 | dinov3-license | receta en la model card |
| Effort | DINOv3-ViT-H+/16 | adaptación SVD residual | 224×224 | 91,72 / 96,27 | dinov3-license | receta en la model card |
| Sonda lineal congelada | DINOv3-ViT-H+/16 | solo cabeza lineal | 224×224 | 84,25 / 92,01 | dinov3-license | baseline |

No se proporcionan comparaciones con detectores externos de la literatura (por ejemplo, CLIP-based o CNN-based) en la información disponible.

## Limitaciones y advertencias

- Selección: el programa fue el mejor de una búsqueda cuya retroalimentación incluyó los benchmarks L0, por lo que los resultados L0 y L1 deben considerarse de desarrollo; solo L2 es test limpio.
- La puntuación es un valor de decisión lineal, no una probabilidad calibrada: no debe interpretarse directamente como confianza.
- El umbral (−0,6158) está fijado en entrenamiento; cambiarlo altera el equilibrio de falsos positivos y negativos.
- Rendimiento más bajo en ReaLChain (84,91 % bACC, 93,77 % AUROC) y DailyBench-Fake (86,52 % / 94,53 %), los dos benchmarks L2 más difíciles.
- Entrenado con 55 generadores de OpenFake-20K; no hay garantía de detección frente a generadores posteriores o no representados.
- El preprocesado no aplica rotación EXIF y amplía a 448 píxeles el lado corto de imágenes pequeñas; desviarse de ese pipeline altera las puntuaciones.
- Licencia `dinov3-license` (Meta): hay que revisar sus términos antes de cualquier uso comercial o redistribución, incluida la del backbone subyacente.
- El repo pesa 0,0 GB y no incluye el backbone: es necesario descargar `facebook/dinov3-vith16plus-pretrain-lvd1689m` por separado y verificar el sha256 indicado.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-29: modelo recién publicado, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoeLeelyf/ForenEvolve
- Backbone base (Hugging Face): https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Backbone base (ModelScope): https://modelscope.cn/models/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Copia del modelo en ModelScope: https://modelscope.cn/models/joeleelyf/ForenEvolve
- Repositorio de código: https://github.com/JoeLeelyf/ForenEvolve
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
