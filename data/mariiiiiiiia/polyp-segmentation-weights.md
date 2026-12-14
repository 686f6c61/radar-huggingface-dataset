# Mariiiiiiiia/polyp-segmentation-weights

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de pesos entrenados en PyTorch para segmentación binaria de pólipos en imágenes de colonoscopia. Lo publica el usuario Mariiiiiiiia en Hugging Face y agrupa varios checkpoints fruto de un estudio comparativo de arquitecturas y factores de entrenamiento: U-Net con backbone ResNet34 preentrenado en ImageNet, variantes de ablación (sin normalización, sin weight decay, sin aumento de datos, pérdida de contorno, relleno de brillos), U-Net++, DeepLabV3+ y SegFormer B2, además de un decodificador de máscaras de SAM ViT-B afinado.

El objetivo es resolver la detección y delineación precisa de pólipos en fotogramas de endoscopia, una tarea con implicaciones clínicas directas en cribado de cáncer colorrectal. Los autores entrenan sobre Kvasir-SEG (800 imágenes de entrenamiento, 100 de validación, 100 de test) y evalúan la transferencia fuera de dominio sobre CVC-ClinicDB (612 imágenes), lo que permite medir la generalización entre centros y equipos de captura distintos.

Es relevante ahora porque publica no solo los pesos finales, sino también el pipeline congelado, el manifiesto de particiones y las curvas de aprendizaje para distintos tamaños de muestra (n = 10, 50, 200, 800), lo que facilita reproducir el estudio y evaluar el coste real de anotar datos en imagen médica. El repositorio ocupa 1,7 GB y no declara licencia ni idiomas, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (ResNet34), U-Net++, DeepLabV3+, SegFormer B2 (MiT-B2), SAM ViT-B (solo decodificador de máscaras) |
| Parametros totales | no disponible (no se especifica el recuento por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, resolución no especificada) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pth) empaquetados en archivos .zip; SAM requiere `sam_vit_b_01ec64.pth` de Meta como base |
| Tarea | Segmentación binaria de pólipos en imágenes de colonoscopia |
| Datasets de entrenamiento | Kvasir-SEG (800/100/100) y CVC-ClinicDB (612 imágenes) para transferencia inversa |
| Métricas declaradas | Dice e IoU |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de arquitecturas. La línea principal es U-Net con encoder ResNet34 preentrenado en ImageNet, sobre la que se realizan ablaciones sistemáticas: inicialización aleatoria (`unet_scratch`), eliminación del aumento de datos (`unet_noaug`), `weight_decay=0` (`unet_no_wd`), `weight_decay=1e-2` (`unet_wd1e2`), normalización en rango [0, 1] (`unet_no_norm`), aumento agresivo (`unet_strong`), pérdida de contorno (`unet_boundary`) y relleno de reflejos especulares (`unet_glare_inpaint`). Se comparan además U-Net++ (`unetpp`), DeepLabV3+ (`deeplab`) y SegFormer B2 con backbone MiT-B2 (`segformer_b2`).

El pipeline final congelado (`frozen_pipeline.json`) combina SegFormer con test-time augmentation (TTA), umbral de decisión t=0,6 y un filtro posterior de componentes. Para SAM se afina únicamente el decodificador de máscaras de ViT-B con n=800, manteniendo el encoder congelado, y se evalúa en dos regímenes: con caja delimitadora ground truth y con caja automática. También se incluyen checkpoints de curva de aprendizaje para n = 10, 50, 200 y 800, y un modelo de transferencia inversa entrenado en CVC-ClinicDB. No se detalla el número de épocas, el optimizador ni la composición exacta de los aumentos de datos en la información disponible.

## Capacidades

- Segmentación binaria de pólipos en imágenes de colonoscopia, con salida de máscara por píxel.
- Comparación controlada de arquitecturas CNN (U-Net, U-Net++, DeepLabV3+) y transformer (SegFormer B2).
- Afinamiento eficiente de SAM limitado al decodificador de máscaras, reutilizando el encoder ViT-B preentrenado.
- Evaluación de transferencia fuera de dominio entre Kvasir-SEG y CVC-ClinicDB, en ambos sentidos.
- Análisis de sensibilidad a factores de entrenamiento: inicialización, normalización, regularización, aumento de datos y pérdida de contorno.
- Estudio de curvas de aprendizaje con subconjuntos reducidos (n = 10, 50, 200, 800) para estimar el impacto del volumen de anotaciones.
- Inferencia con TTA y umbral calibrado sobre validación, integrada en el pipeline congelado.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Sistemas de apoyo a la detección en colonoscopia: el pipeline final (SegFormer + TTA + umbral 0,6) ofrece Dice de 0,896 en Kvasir y 0,869 en CVC, adecuado para resaltar pólipos en tiempo real sobre el vídeo endoscópico.
- Segunda lectura asistida por ordenador: el modelo de mayor rendimiento, SAM ViT-B con caja ground truth, alcanza Dice de 0,948 en Kvasir y 0,918 en CVC, útil para revisión posterior de fotogramas ya delimitados por el endoscopista.
- Investigación en generalización entre dominios: los checkpoints de transferencia directa e inversa permiten estudiar la degradación de Dice al cambiar de centro o equipo (por ejemplo, de 0,896 a 0,869 en el pipeline final).
- Docencia y validación de anotaciones: la comparación entre U-Net inicializado desde cero (Dice 0,823) y preentrenado en ImageNet (0,879) sirve para justificar decisiones de transferencia en cursos de visión médica.
- Selección de arquitectura en proyectos con recursos limitados: la tabla comparativa permite elegir entre U-Net (más ligera) y SegFormer B2 (mejor Dice) según la VRAM disponible en el despliegue.
- Estudio del coste de anotación: los checkpoints de curva de aprendizaje para n = 10, 50, 200 y 800 permiten estimar cuántas imágenes etiquetadas hacen falta para alcanzar un Dice objetivo antes de lanzar un etiquetado a gran escala.
- Análisis de robustez a artefactos: la variante `unet_glare_inpaint` permite evaluar el impacto de los reflejos especulares típicos de la endoscopia en la calidad de la máscara.

## Benchmarks y rendimiento

Resultados declarados en la model card (Dice e IoU sobre test de Kvasir-SEG y transferencia a CVC-ClinicDB):

| Modelo | Kvasir Dice | Kvasir IoU | CVC Dice | CVC IoU |
|---|---:|---:|---:|---:|
| `unet_scratch` (inicialización aleatoria) | 0,823 | 0,738 | 0,685 | 0,582 |
| `unet_noaug` | 0,865 | 0,799 | 0,775 | 0,697 |
| `unet_no_wd` (weight_decay=0) | 0,850 | 0,786 | 0,812 | 0,731 |
| `unet_n800_s42` (baseline) | 0,879 | 0,815 | 0,820 | 0,745 |
| `unet_no_norm` ([0, 1]) | 0,872 | 0,805 | 0,827 | 0,751 |
| `unet_strong` | 0,873 | 0,809 | 0,829 | 0,751 |
| `unet_wd1e2` (weight_decay=1e-2) | 0,874 | 0,810 | 0,836 | 0,761 |
| `unet_boundary` | 0,878 | 0,815 | 0,838 | 0,757 |
| `deeplab` (DeepLabV3+) | 0,886 | 0,821 | 0,839 | 0,758 |
| `segformer_b2` (MiT-B2) | 0,887 | 0,826 | 0,862 | 0,784 |
| `final` (SegFormer + TTA + t=0,6 + filtro) | 0,896 | 0,841 | 0,869 | 0,793 |
| SAM afinado n=800 (caja GT) | 0,948 | 0,903 | 0,918 | 0,856 |
| SAM afinado n=800 (caja automática) | 0,844 | 0,762 | 0,788 | 0,694 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, U-Net con ResNet34 y SegFormer B2 son modelos ligeros que caben con holgura en GPUs de consumo; SAM ViT-B requiere más memoria por el encoder, aunque en este repositorio solo se afina el decodificador.
- GPU recomendadas: no especificadas por el autor. Para inferencia de U-Net o SegFormer B2 basta una GPU consumer moderna; para SAM ViT-B se recomienda al menos una GPU con 8-16 GB de VRAM según resolución y tamaño de lote.
- Cabe en GPU consumer: sí para U-Net, U-Net++, DeepLabV3+ y SegFormer B2; SAM ViT-B también es viable en GPUs consumer con memoria suficiente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación). El despliegue natural es PyTorch nativo o exportación a ONNX/TorchScript, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Dice Kvasir (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `final` (SegFormer + TTA) de este repo | Segmentación visual | no disponible | no aplica | 0,896 | no disponible | Hugging Face |
| SAM ViT-B afinado (este repo) | Segmentación promptable | no disponible (solo decodificador) | no aplica | 0,948 (caja GT) / 0,844 (auto) | no disponible | Hugging Face + pesos base de Meta |
| U-Net ResNet34 baseline (este repo) | Segmentación visual | no disponible | no aplica | 0,879 | no disponible | Hugging Face |
| Otros modelos públicos de segmentación de pólipos | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación con modelos externos de la misma categoría.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No es un dispositivo médico ni ha pasado validación regulatoria; los resultados son de investigación y no deben usarse para diagnóstico clínico sin evaluación prospectiva.
- El entrenamiento se limita a Kvasir-SEG y CVC-ClinicDB, dos conjuntos con características de captura concretas; la generalización a otros equipos, poblaciones o protocolos de limpieza intestinal no está garantizada.
- La caída de Dice en SAM con caja automática frente a caja ground truth (0,948 a 0,844 en Kvasir) muestra una dependencia fuerte de la calidad de la localización inicial.
- No se documentan sesgos demográficos ni análisis por subgrupos (edad, sexo, etnia, tipo de pólipo), lo que impide evaluar equidad del modelo.
- Riesgo de falsos negativos en pólipos planos o de bajo contraste, no cuantificado en la información disponible.
- El repositorio contiene múltiples checkpoints y archivos comprimidos; el pipeline congelado debe respetarse para reproducir los números reportados.
- Los checkpoints de SAM contienen solo el decodificador de máscaras y requieren los pesos base `sam_vit_b_01ec64.pth` de Meta, con su propia licencia.
- No hay información sobre el número de épocas, optimizador, resolución de entrada ni composición exacta del aumento de datos, lo que dificulta la reproducción completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mariiiiiiiia/polyp-segmentation-weights
- Pesos base de SAM ViT-B (Meta): https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth
- Dataset Kvasir-SEG: https://datasets.simula.no/kvasir-seg/
- Dataset CVC-ClinicDB: https://polyp.grand-challenge.org/CVCClinicDB/
- Repositorio de Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Repositorio de SegFormer: https://github.com/NVlabs/SegFormer
