# ERISLab/TGDA

## Resumen

TGDA (Teacher-Guided Data Augmentation) es un conjunto de 193 checkpoints de modelos de visión por computador para reconocimiento fino de imágenes (fine-grained image recognition), publicado por ERISLab y asociado al artículo *Fine-Grained Image Recognition from Scratch with Teacher-Guided Data Augmentation* (arXiv:2507.12157). No se trata de un modelo generativo ni de un LLM, sino de una colección de clasificadores de imagen entrenados desde cero (sin preentrenamiento en ImageNet) que aprenden de un profesor de reconocimiento fino: un ResNet-101 entrenado con counterfactual attention learning (CAL).

El problema que aborda es el coste de entrenar clasificadores finos de alta precisión sin depender de pesos preentrenados a gran escala. La propuesta es que un profesor especializado guíe tanto la destilación como la aumentación de datos consciente del contenido (data-aware augmentation) sobre el alumno, de modo que alumnos pequeños (ResNet-18/34/50, LRNet, EfficientViT, MobileViT, LeViT, PVT-v2, TinyViT, ViTFS) alcancen precisiones competitivas en CUB-200-2011, Stanford Cars y FGVC-Aircraft.

El repositorio ocupa 11 GB y contiene checkpoints individuales por configuración (última época de una semilla), con configuración de entrenamiento, state dict, precisión y época, pero sin estado del optimizador. Es relevante para investigadores que quieran reproducir o reutilizar los resultados del artículo y para quien necesite clasificadores finos ligeros (algunos por debajo de 5 M de parámetros) desplegables en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet, LRNet) y transformers de visión (EfficientViT, MobileViT, LeViT, PVT-v2, TinyViT, ViTFS, Swin) |
| Parametros totales | Variable por checkpoint; alumnos desde modelos tiny/micro/nano (p. ej. TinyViT 5M) hasta ResNet-101; profesor ResNet-101 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen; resolución de entrada 128, 224 o 448 px según configuración) |
| Tipos de cuantizacion | No disponible (checkpoints en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | Dict `torch.save` con `config`, `model` (state dict), `accuracy` y `epoch`; sin estado del optimizador |

## Arquitectura y entrenamiento

El núcleo metodológico es la destilación desde un profesor ResNet-101 entrenado con counterfactual attention learning (CAL), un mecanismo de atención que mejora la localización de partes discriminativas en categorías visualmente similares. Los alumnos se entrenan desde cero (sin inicialización ImageNet) y reciben del profesor no solo la señal de destilación, sino también la guía para una aumentación de datos adaptada al contenido de la imagen (crop, mask, mix y combinaciones, incluyendo mezcla intra-clase).

El repositorio cubre varias familias de experimentos: la tabla principal de estado del arte con alumnos ResNet-18/34/50/101 a 448 px y TGDA con TrivialAugment, label smoothing y stochastic depth; alumnos de baja resolución LRNet a 128 px desde profesor de 448 px; ViTs eficientes y variantes ViTFS a 448, 224 y 128 px; un grupo de control `vit_ce_448` entrenado solo con entropía cruzada (sin profesor); transferencia de un alumno TGDA a dos datasets nuevos con entropía cruzada; y ablaciones del tipo de aumentación para LRNet-14 y ResNet-18. Cada checkpoint corresponde a la última época de una semilla, con la precisión top-1 almacenada en el propio fichero.

## Capacidades

- Clasificación de imágenes de grano fino en tres dominios: CUB-200-2011 (aves), Stanford Cars (vehículos) y FGVC-Aircraft (aeronaves).
- Clasificación de 200 clases en CUB, 196 en Cars y 100 en Aircraft, según el checkpoint.
- Extracción de representaciones visuales mediante el state dict del alumno (backbone reutilizable con timm).
- Alumnos de muy bajo coste (TinyViT 5M, LeViT-128S, LCNet-0.35) aptos para inferencia en CPU o GPU de gama baja.
- Variantes de alta resolución (448 px) para detalles finos y variantes de baja resolución (128 px) para eficiencia.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidades multilingües: no aplica.

## Casos de uso

- Identificación de especies de aves en aplicaciones de observación ciudadana: un checkpoint `sota_448` con alumno ResNet-18 alcanza 87,49 % top-1 en CUB-200-2011 con un coste muy inferior al profesor, adecuado para clasificar fotos de campo en un servicio web.
- Reconocimiento de modelos de vehículos en flotas o tasación automática: los alumnos ResNet a 448 px superan el 94 % top-1 en Stanford Cars, suficiente para preclasificar matrículas visuales o inventarios fotográficos.
- Identificación de aeronaves en imágenes satelitales o de spotting: los checkpoints de Aircraft (hasta 94,81 % con ResNet-101) permiten etiquetar grandes volúmenes de imágenes aéreas.
- Despliegue en dispositivos de borde: los alumnos ViTFS tiny/micro/nano a 128 px y TinyViT 5M permiten clasificación fina en GPUs integradas o CPUs, con precisiones en torno al 85-88 % en CUB.
- Investigación en destilación y aumentación de datos: los 193 checkpoints con configuración completa permiten reproducir ablaciones (tipo de aumentación, resolución, familia de alumno) sin reentrenar.
- Transferencia a nuevos dominios finos: el grupo `vitfs_transfer` demuestra la reutilización de un alumno TGDA en dos datasets nuevos con ajuste por entropía cruzada, útil como inicialización para taxonomías propias.
- Filtrado y curación de datasets: usar los clasificadores como etiquetadores automáticos para preanotar imágenes de aves, coches o aviones antes de la revisión humana.

## Benchmarks y rendimiento

Precisión top-1 (%) almacenada en cada checkpoint sobre el split de test del dataset, al final del entrenamiento (una semilla; los agregados del artículo pueden diferir ligeramente).

| Configuración | Alumno | Aircraft | Cars | CUB |
|---|---|---|---|---|
| sota_448 | ResNet-101 | 94,81 | 95,19 | 89,25 |
| sota_448 | ResNet-18 | 93,73 | 94,86 | 87,49 |
| sota_448 | ResNet-34 | 94,24 | 95,04 | 88,40 |
| sota_448 | ResNet-50 | 94,78 | 95,16 | 88,95 |
| lrnet_128 | LRNet-14 | 89,02 | 92,74 | 80,48 |
| lrnet_128 | LRNet-50 | 91,81 | 93,74 | 84,12 |
| vitfs_448 | MobileViTv2-100 | 94,36 | 94,57 | 87,59 |
| vitfs_448 | EfficientViT-M2 | 92,50 | 94,11 | 85,42 |
| vitfs_448 | TinyViT-5M | 93,37 | 94,43 | 88,45 |
| vitfs_448 | LeViT-128S | 88,66 | 91,98 | 81,24 |
| vitfs_448 | ViT-T16 | 61,00 | no disponible | 58,70 |

No se han publicado en la información disponible comparaciones directas con modelos de terceros; los datos anteriores son los del propio repositorio.

## Requisitos de hardware

- VRAM estimada: los alumnos ligeros (TinyViT 5M, LeViT-128S, LCNet) caben en menos de 1 GB en FP32 a 128-224 px; los ResNet-18/34 a 448 px requieren del orden de 2-4 GB en FP32 para lotes pequeños; el ResNet-101 profesor a 448 px puede requerir 6-10 GB según lote.
- GPU recomendadas: RTX 4090, A100 o H100 para entrenamiento o inferencia por lotes a 448 px; RTX 3060/4060 y GPUs integradas para alumnos pequeños a 128 px.
- Cabe en GPU de consumo: sí, prácticamente todos los alumnos; el profesor ResNet-101 a 448 px es el más exigente.
- Despliegue: PyTorch nativo y `fgir-zoo` (carga de checkpoints); los backbones son de timm, por lo que pueden exportarse a TorchScript u ONNX para servir con TorchServe, Triton o similar. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables de terceros (por ejemplo, clasificadores finos preentrenados en ImageNet o modelos de la familia CLIP) medidos sobre los mismos splits. La comparación interna relevante es la del grupo de control `vit_ce_448` (entrenado solo con entropía cruzada, sin profesor) frente a `vitfs_448` (con TGDA), que el artículo usa para aislar la contribución del profesor; los valores concretos de esa comparación no están incluidos en la información disponible.

## Limitaciones y advertencias

- Modelos de visión especializados: no procesan texto, audio ni instrucciones; no sirven como asistentes conversacionales.
- Dominio cerrado: cada checkpoint clasifica solo las clases de su dataset (200 aves, 196 coches, 100 aviones); no generalizan a categorías no vistas sin reentrenamiento o ajuste.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; verificar antes de producción.
- Un solo checkpoint por configuración y semilla: la precisión almacenada puede no coincidir con los agregados del artículo; no hay intervalos de confianza en los ficheros.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde estos checkpoints.
- Riesgo de sesgo y alucinación de clase: en imágenes fuera de distribución el modelo asignará una de sus clases con alta confianza (p. ej. 0,9855 en el ejemplo de la model card), por lo que conviene añadir detección de out-of-distribution o umbrales de confianza.
- Resolución fija: el pipeline de preprocesado debe respetar `test_resize_size`, `image_size` y `student_image_size` de la configuración; usar otra resolución degrada la precisión.
- Rendimiento desigual entre familias: ViT-T16 muestra precisiones muy bajas (61,00 % en Aircraft, 58,70 % en CUB), por lo que no todos los checkpoints son aptos para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ERISLab/TGDA
- Colección TGDA: https://huggingface.co/collections/ERISLab/tgda-fgir-from-scratch-with-teacher-guided-augmentation-6ab32cd151f4fc1063b55f64
- Artículo: https://arxiv.org/abs/2507.12157
- Código: https://github.com/arkel23/TGDA
- Librería de carga: https://github.com/arkel23/fgir-zoo
