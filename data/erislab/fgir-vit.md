# ERISLab/FGIR-ViT

## Resumen

FGIR-ViT es una colección de checkpoints de visión por computador para reconocimiento de imágenes ultra-fino (UFGIR, *ultra-fine-grained image recognition*), es decir, la tarea de distinguir variedades o cultivares dentro de una misma especie (soja, algodón y otros conjuntos de hojas) donde las clases difieren por márgenes visuales mínimos y hay pocas muestras por clase. Lo desarrolla el ERIS Lab y se publica bajo el identificador ERISLab/FGIR-ViT en Hugging Face.

Casi todos los checkpoints son un ViT-B/16 preentrenado en ImageNet-21k con el backbone congelado; solo se entrena un conjunto reducido de módulos adaptadores, de modo que cada modelo es un fichero de unos 340 MB del que apenas unos 2 M de parámetros son realmente aprendidos. El grupo `ila_saw_resnet_448` aplica SAW sobre un ResNet-50 de timm congelado (ficheros de unos 96 MB).

El repositorio agrupa los checkpoints de dos líneas de trabajo del ERIS Lab: ILA (adaptador entre capas con down-sampling) y SAW (un calentamiento de adaptación semántica sobre ILA), y AAA (adaptador de agregación por atención que sustituye el down-sampler convolucional de ILA por una atención con cuello de botella). Contiene 878 checkpoints, una semilla por configuración y solo la última época, descritos en `manifest.csv` y cargables por nombre con la librería independiente `fgir_zoo`. El benchmark de fine-tuning completo (FGIRFT) vive en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (ImageNet-21k) con backbone congelado y adaptadores PETL; variante ResNet-50 congelado en `ila_saw_resnet_448` |
| Parametros totales | No disponible (backbone ViT-B/16 más adaptadores; ficheros de ~340 MB en ViT y ~96 MB en ResNet-50) |
| Parametros activos | No aplica (no es MoE); ~2 M parametros entrenables por checkpoint ViT |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes); resolución de evaluación 224, 448 o 672 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.pth` (checkpoints PyTorch); manifiesto en `manifest.csv` con sha256 |

## Arquitectura y entrenamiento

La arquitectura base es un ViT-B/16 preentrenado en ImageNet-21k cuyo backbone permanece congelado durante todo el entrenamiento. Sobre él se inserta una familia de adaptadores: un adaptador PETL plano, el adaptador con down-sampling de ILA o el adaptador de agregación por atención de AAA. En la variante CNN, el backbone es el `resnet50` de timm, también congelado, y el adaptador es un `ConvAdapter` de cuello de botella 1x1 sobre la salida de cada bloque ResNet; la variante ILA añade el adaptador de down-sampling antes de la última etapa. Las imágenes se normalizan con estadísticas de ImageNet y se evalúan a 224, 448 o 672 px.

Los runs de SAW añaden una etapa de calentamiento supervisado-contrastivo antes de entrenar el clasificador. Cada checkpoint incorpora una `config` (un namespace de argparse guardado en el fichero) que registra los ajustes exactos del run. Solo se conserva la última época y hay una semilla por configuración. El repositorio cubre ablaciones de diseño de ILA, runs de SAW sobre ViT, DeiT, DeiT III, Swin, DINOv2 ViT-B/14 y ResNet-50, controles de cómputo igualado, pruebas de amplitud sobre FungiTastic y runs de imagen médica (IDRiD).

## Capacidades

- Clasificación de imágenes ultra-fina: distinción de cultivares o variedades dentro de una especie (soja, algodón, hojas) con márgenes visuales mínimos.
- Clasificación de imágenes genérica en los conjuntos evaluados (diez conjuntos UFGIR, CUB, NABirds, FungiTastic, IDRiD).
- Aprendizaje con pocas muestras por clase gracias al entrenamiento parameter-efficient sobre backbone congelado.
- Adaptación a nuevos dominios mediante adaptadores entrenables sin reentrenar el backbone.
- Evaluación a múltiples resoluciones (224, 448 y 672 px) según el grupo de checkpoints.
- Carga por nombre mediante la librería `fgir_zoo`, sin necesidad del repositorio de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de clasificación de imágenes.

## Casos de uso

- Identificación de variedades de soja en inspección agrícola: los checkpoints de los grupos `ila_main` y `aaa_main` clasifican cultivares de soja a partir de imágenes de hoja, donde las diferencias entre clases son mínimas y el número de muestras por clase es bajo.
- Clasificación de variedades de algodón en control de calidad: el grupo `ila_saw_resnet_448` incluye el conjunto de algodón y permite desplegar un ResNet-50 congelado con adaptadores ligeros (~96 MB) en entornos con recursos limitados.
- Monitorización de enfermedades o estados fenológicos en cultivos: los conjuntos soyageing y sus variantes (r1, r3, r4, r5, r6) permiten entrenar y evaluar clasificadores de envejecimiento de semilla con adaptadores de bajo coste.
- Investigación en reconocimiento fino: los grupos de ablaciones (`ila_ablations`, `aaa_ablations`) sirven como base reproducible para estudiar el efecto de la anchura, la colocación del módulo, la ventana de atención y los bloques de inserción.
- Clasificación en imagen médica: los grupos `medical_idrid` y `medical_petl` aplican PETL y resoluciones variables al conjunto IDRiD, útil para experimentos de retinopatía diabética con backbone congelado.
- Prototipado rápido con backbone congelado: al entrenar solo ~2 M parámetros, un equipo puede adaptar el modelo a un nuevo conjunto de cultivos con recursos de GPU modestos y comparar variantes (PETL, ILA, AAA) con una sola semilla por configuración.
- Evaluación comparativa de métodos PETL: el repositorio reúne arms congelados, con adaptador, con ILA++ y con AAA sobre los mismos diez conjuntos UFGIR, lo que facilita reproducir comparativas entre métodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye en `manifest.csv` la accuracy top-1 por fichero, pero no se proporcionan aquí los valores numéricos ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ViT-B/16 a 224 px en fp32 se sitúa habitualmente en el rango de 2 a 4 GB, y a 448 o 672 px aumenta de forma aproximadamente cuadrática con la resolución.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí para ViT-B/16 a 224 px en fp16, aunque no se confirma en la documentación.
- Opciones de despliegue: carga mediante la librería `fgir_zoo`; los pesos son `.pth` de PyTorch, por lo que se pueden servir con PyTorch/TorchScript o exportar a ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros entrenables | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FGIR-ViT (ERISLab) | ViT-B/16 congelado + adaptadores ILA/SAW/AAA | ~2 M | 224 / 448 / 672 px | no disponible | Hugging Face, 878 checkpoints |
| FGIRFT (ERISLab) | Fine-tuning completo del benchmark FGIR | no disponible | no disponible | no disponible | Hugging Face, repositorio separado |
| AdaptFormer / PETL sobre ViT-B/16 | ViT-B/16 congelado + adaptador | del orden de millones | 224 px | según implementación | público en la literatura |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Entrenado con una sola semilla por configuración y conservando solo la última época, lo que limita el análisis de varianza entre ejecuciones.
- El backbone está congelado; el rendimiento depende fuertemente de la calidad del preentrenamiento en ImageNet-21k y de la representación del dominio objetivo.
- Los conjuntos UFGIR tienen pocas muestras por clase, lo que aumenta el riesgo de sobreajuste en dominios nuevos.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica a un clasificador), pero sí puede haber sesgos de dominio por la composición de los conjuntos de hojas y cultivos.
- El tamaño del repositorio (498,9 GB) y la ausencia de cuantizaciones publicadas complican el despliegue en entornos con almacenamiento limitado.
- Los resultados de `manifest.csv` corresponden a top-1 accuracy en los conjuntos evaluados y no deben extrapolarse a otros dominios sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ERISLab/FGIR-ViT
- Repositorio FGIRFT: https://huggingface.co/ERISLab/FGIRFT
- Colección ERISLab FGIR-ViT: https://huggingface.co/collections/ERISLab/fgir-vit-ila-saw-and-aaa-6ab2dc3a730388cfe7a5f7b4
- Paper de ILA (ECCV 2024 EFM workshop): no disponible en la información proporcionada
- Paper de SAW (IEEE Transactions on AgriFood Electronics): no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
