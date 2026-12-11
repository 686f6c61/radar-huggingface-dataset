# ERISLab/FGIRFT

## Resumen

FGIRFT es una colección de 246 checkpoints de Vision Transformer ViT-B/16 preentrenados en ImageNet-21k y ajustados de extremo a extremo (full fine-tuning) para clasificación de imágenes de grano fino (FGIR, fine-grained image recognition). Lo desarrolla ERIS Lab y se publica como benchmark de referencia para esta tarea, cubriendo 21 conjuntos de datos especializados con un rango de 37 a 3263 clases.

El modelo no es un único artefacto sino un zoo organizado por resolución de entrada: 111 checkpoints en `ft_224` (224 px) y 131 en `ft_448` (448 px). Cada checkpoint combina el backbone ViT-B/16 completo con una cabeza de clasificación específica (lineal `cls`, GLSim, MAWS/FFVT, PSM/TransFG, CAL, MPN-COV o attention-rollout), lo que permite comparar el efecto de la cabeza y de la resolución sobre el rendimiento en dominios ultra-específicos como hojas de soja o algodón.

Su relevancia radica en ser la contraparte de fine-tuning completo de los trabajos de adaptación parametralmente eficiente del mismo laboratorio (ILA, SAW, AAA en `ERISLab/FGIR-ViT`), lo que facilita medir cuánto se pierde al congelar el backbone. La colección se carga mediante la librería independiente `fgir_zoo`, sin necesidad del repositorio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (transformer de visión, patch size 16) |
| Parametros totales | no disponible (ViT-B/16 estándar, ~86 M en backbone; el total depende de la cabeza y de `num_classes`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 o 448x448 px) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, dict con `config`, `model`, `accuracy`, `epoch`) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-B/16 estándar con parche de 16x16, preentrenado en ImageNet-21k y sometido a fine-tuning completo: se entrena todo el backbone, no solo la cabeza, a diferencia de los adaptadores ILA/SAW/AAA del trabajo hermano. Cada checkpoint incorpora una única cabeza de clasificación de grano fino entre siete variantes: clasificador lineal simple (`cls`), GLSim, MAWS (cabeza de FFVT), PSM (cabeza de TransFG), CAL, MPN-COV y cabezas de attention-rollout (por ejemplo `avg_cls_rollout_3` o `avg_cls_rollout_1002`).

El entrenamiento cubre 21 datasets con `num_classes` entre 37 y 3263, incluyendo conjuntos generales de grano fino (CUB, NABirds, Aircraft, Stanford Cars, Stanford Dogs, Oxford Flowers, Oxford Pets, Food-101, VegFru, DAFB, Moe) y conjuntos ultra-finos de hojas (Cotton, SoyAgeing y sus cinco subconjuntos estacionales, SoyGene, SoyGlobal, SoyLocal). Se emplea una semilla por configuración y se publica únicamente el checkpoint de la última época. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a clasificación). El `manifest.csv` documenta para cada archivo el dataset, la cabeza, el serial, la resolución, `num_classes`, la precisión top-1 y el sha256.

## Capacidades

- Clasificación de imágenes de grano fino en 21 dominios especializados, con 37 a 3263 clases por tarea.
- Extracción de características visuales mediante ViT-B/16 preentrenado en ImageNet-21k y ajustado de extremo a extremo.
- Comparación controlada de cabezas de clasificación (lineal, GLSim, MAWS, PSM, CAL, MPN-COV, attention-rollout) sobre el mismo backbone.
- Evaluación a dos resoluciones de entrada: 224 px y 448 px.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: cabezas de attention-rollout para localización implícita de partes discriminativas; subconjuntos estacionales de soja para estudiar variación temporal.

## Casos de uso

- Identificación de especies de aves en aplicaciones de observación ciudadana: los checkpoints sobre CUB y NABirds permiten clasificar entre cientos de especies con un ViT-B/16 ya ajustado, sin reentrenar.
- Clasificación de modelos de coches y aeronaves en catálogos o seguros: los checkpoints de Stanford Cars y Aircraft sirven para reconocer variantes visualmente muy similares en flujos de tasación automática.
- Control de calidad agrícola en hojas de soja y algodón: los conjuntos SoyAgeing, SoyGene y Cotton permiten detectar estados de senescencia o variedades en imágenes de campo, con la ventaja de incluir subconjuntos estacionales para evaluar robustez temporal.
- Reconocimiento de alimentos para aplicaciones de dietética: el checkpoint de Food-101 clasifica 101 categorías de platos a partir de una foto.
- Identificación de razas de perros y gatos en apps veterinarias o de adopción: los checkpoints de Stanford Dogs y Oxford Pets cubren decenas de razas con una sola pasada.
- Benchmarking de métodos de adaptación eficiente: al ser la referencia de fine-tuning completo, permite cuantificar la brecha de precisión frente a ILA/SAW/AAA sobre backbone congelado en el mismo conjunto de datos.
- Investigación en cabezas de clasificación de grano fino: el zoo permite aislar el efecto de GLSim, MAWS, PSM, CAL o MPN-COV manteniendo constante el backbone y la resolución.

## Benchmarks y rendimiento

La model card indica que `manifest.csv` incluye la precisión top-1 de cada checkpoint, pero no se han publicado en la información disponible los valores numéricos concretos ni comparaciones con modelos similares. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ViT-B/16 a 224 px en FP32 se sitúa típicamente en torno a 1-2 GB por lote pequeño, y a 448 px el coste de activaciones crece aproximadamente de forma cuadrática con la resolución.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, una RTX 3090/4090 o A100/H100 son suficientes para inferencia y fine-tuning.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores para inferencia a 224 px; a 448 px conviene 16 GB o más.
- Opciones de despliegue: carga directa con `torch.load` y la librería `fgir_zoo` (`pip install git+https://github.com/arkel23/fgir-zoo.git`); requiere `torch>=2.5`, `timm==0.9.12`, `huggingface_hub`, `safetensors`, `einops` y `ml_collections`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FGIRFT (este) | ViT-B/16 + cabeza (no disponible el total) | 224 px y 448 px | Clasificación FGIR, 21 datasets | no disponible | Hugging Face (`ERISLab/FGIRFT`) |
| ERISLab/FGIR-ViT (ILA/SAW/AAA) | ViT-B/16 congelado + adaptadores | 224 px (no confirmado) | Clasificación FGIR con adaptación eficiente | no disponible | Hugging Face (`ERISLab/FGIR-ViT`) |
| ERISLab/FGIR-Backbones | Diversos backbones | no disponible | Estudio de backbones y preentrenamiento para FGIR | no disponible | Hugging Face (`ERISLab/FGIR-Backbones`) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets académicos de grano fino, puede heredar sesgos de recolección y de distribución geográfica de las imágenes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución, especialmente con 3263 clases.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; solo imágenes. La resolución de entrada está fijada por checkpoint (224 o 448 px).
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Un solo seed por configuración y solo el checkpoint de la última época: no hay estimación de varianza entre semillas ni selección por validación.
- Los checkpoints son `.pth` con `weights_only=False`; cargarlos implica ejecutar pickle, por lo que conviene verificar el sha256 del `manifest.csv` antes de usarlos.
- Dependencia estricta de `timm==0.9.12`: versiones distintas pueden romper la carga del código vendorizado.
- El repositorio ocupa 87.9 GB, lo que complica su descarga completa; se recomienda descargar solo los checkpoints necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ERISLab/FGIRFT
- Colección FGIRFT: https://huggingface.co/collections/ERISLab/fgirft-full-fine-tuning-benchmark-for-fgir-6ab2e8940f3a28ec7ba0bfbf
- Modelo hermano FGIR-ViT (ILA/SAW/AAA): https://huggingface.co/ERISLab/FGIR-ViT
- Colección FGIR-Backbones: https://huggingface.co/collections/ERISLab/fgir-backbones-fgvc13-cvpr-2026-6ab234cc19fcfd2de1f796a4
- Repositorio FGIR-Backbones: https://huggingface.co/ERISLab/FGIR-Backbones
- Librería `fgir_zoo`: https://github.com/arkel23/fgir-zoo
