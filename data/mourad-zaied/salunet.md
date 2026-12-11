# Mourad-zaied/SaluNet

## Resumen

SaluNet es una familia de modelos de visión por computador desarrollada por Mourad Zaied que propone sustituir las capas de normalización convencionales (BatchNorm en CNN y LayerNorm en transformers) por un operador de geometría aprendida denominado SALU. El objetivo es eliminar la dependencia de las estadísticas de lote o de token durante la inferencia, lo que permite un comportamiento estable incluso con lotes de tamano 1, escenario donde las redes con BatchNorm colapsan. El trabajo se presenta en el paper "Geometry, Not Statistics: SaluNet for Normalization-Free CNNs and Transformers".

El repositorio aloja seis checkpoints experimentales que cubren dos familias arquitectónicas. SaluNet-C aplica SALU sobre ResNet-18 (CIFAR-10 y CIFAR-100) y ResNet-50 (ImageNet-1K), mientras que SaluNet-T aplica SALU sobre Vision Transformers ViT-B/16 (ImageNet-1K). Adicionalmente se proponen dos funciones de activación derivadas, SWALU y GALU, inspiradas en Swish y GELU respectivamente, que incorporan la compuerta de SALU.

La relevancia del modelo es fundamentalmente metodológica: demuestra que es posible entrenar CNN y transformers competitivos sin normalización por estadísticas, manteniendo precisión razonable y ganando robustez frente al tamano de lote. No es un modelo generativo ni un modelo de propósito general, sino un conjunto de backbones de clasificación de imágenes con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-18, ResNet-50) y Vision Transformer (ViT-B/16) con SALU en lugar de normalizacion |
| Parametros totales | No disponible de forma explicita; ResNet-18 ~11,7 M, ResNet-50 ~25,6 M, ViT-B/16 ~86 M (valores estandar de las arquitecturas base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 224x224 o 288x288) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de la model card); las clases son las de CIFAR-10, CIFAR-100 e ImageNet-1K |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

SaluNet introduce el operador SALU, definido como SALU(x; a, b) = ax / sqrt(1 + abx^2) con coeficientes aprendidos positivos a y b, compartidos entre los elementos de entrada de cada modulo. Cada modulo SALU aprende dos escalares que parametrizan una curva de saturación con amplitud S = sqrt(a/b) y anchura de transición W = 1/sqrt(ab). Sobre esta base se construyen las activaciones SWALU(x) = (x/2)[1 + SALU(x)] y GALU(x) = (x/2)[1 + SALU(psi(x))], donde psi es la aproximación tanh de GELU. Los coeficientes de compuerta se aprenden de forma independiente a los de estabilización.

En SaluNet-C se sustituyen las capas BatchNorm por SALU y, en configuraciones con compuerta, las ReLU por SWALU o GALU; los parametros de compuerta de la CNN se comparten entre llamadas dentro de cada bloque residual, con una compuerta propia en el stem. En SaluNet-T se sustituyen las LayerNorm por SALU y se conserva GELU o se usa SWALU/GALU en el MLP. Los entrenamientos se realizaron desde cero en una única GPU NVIDIA A40 de 24 GB. SaluNet-C-50 se entrenó 150 epocas con lote fisico 180 y efectivo 900 (acumulación de gradiente de 5 pasos, sampler que baraja cuatro copias de cada indice, 600N vistas). SaluNet-T-B/16 se entrenó 300 epocas con lote fisico y efectivo 128, learning rate inicial 0,000125 con 20 epocas de warmup y reanudación desde el checkpoint 150 con learning rate 0,0001, EMA decay 0,999. El preprocesado de ImageNet redimensiona offline al lado mayor 320 con Lanczos y guarda JPEG calidad 95.

## Capacidades

- Clasificación de imágenes en CIFAR-10 (10 clases), CIFAR-100 (100 clases) e ImageNet-1K (1000 clases).
- Inferencia estable con tamano de lote 1: SaluNet-C-18 retiene 76,23 % Top-1 en CIFAR-100 con lote 1, frente a 1,10 % de BN + ReLU.
- Evaluación a resolución superior sin reentrenamiento: los checkpoints de ImageNet se evalúan a 224x224 y 288x288 reutilizando el mismo checkpoint EMA.
- Sustitución directa de capas de normalización en CNN y transformers, lo que facilita integrar SALU en arquitecturas existentes.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en entornos con lotes pequenos o unitarios: el modelo mantiene precisión con batch size 1, adecuado para servir peticiones individuales en produccion sin degradación por estadísticas de lote.
- Despliegue en dispositivos con memoria limitada: al no requerir buffers de media y varianza por capa, SALU reduce el estado persistente y simplifica la exportación a ONNX u otros runtimes.
- Investigación en normalización alternativa: sirve como baseline reproducible para comparar SALU con BatchNorm, LayerNorm, GroupNorm o RMSNorm en el mismo backbone.
- Prototipado de backbones de visión para tareas downstream: ResNet-18 y ViT-B/16 con SALU pueden servir de extractor de características en detección o segmentación tras fine-tuning.
- Evaluación de robustez frente a regimenes de entrenamiento: los checkpoints permiten estudiar el efecto del tamano de lote fisico y efectivo en la convergencia sin normalización.
- Docencia y reproducción de resultados: el repositorio incluye configuraciones y scripts de evaluación, lo que facilita replicar los numeros reportados en el paper.
- Clasificación de imagenes medicas o industriales con lotes pequenos: escenarios donde el lote por GPU es reducido por limitaciones de memoria se benefician de la independencia de estadísticas de lote.

## Benchmarks y rendimiento

| Modelo | Dataset | Epocas | Lote fisico / efectivo | Crop | EMA Top-1 (%) | EMA Top-5 (%) |
|---|---|---:|---:|---:|---:|---:|
| SaluNet-C-18 / SALU + GALU | CIFAR-10 | No disponible | No disponible | No disponible | 97,27 | 99,89 |
| SaluNet-C-18 / SALU + SWALU | CIFAR-100 | No disponible | No disponible | No disponible | 83,02 ± 0,29 (media de 3 ejecuciones) | No disponible |
| SaluNet-C-18 / SALU + SWALU (ejecucion determinista) | CIFAR-100 | No disponible | No disponible | No disponible | 83,42 | No disponible |
| SaluNet-C-18 / SALU + SWALU, lote 1 | CIFAR-100 | No disponible | 1 / 1 | No disponible | 76,23 | No disponible |
| BN + ReLU, lote 1 (referencia) | CIFAR-100 | No disponible | 1 / 1 | No disponible | 1,10 | No disponible |
| SaluNet-C-50 | ImageNet-1K | 150 | 180 / 900 | 224x224 | 79,59 | 94,59 |
| SaluNet-C-50 | ImageNet-1K | 150 | 180 / 900 | 288x288 | 80,16 | 94,96 |
| SaluNet-T-B/16 | ImageNet-1K | 300 | 128 / 128 | 224x224 | 80,12 | 94,79 |
| SaluNet-T-B/16 | ImageNet-1K | 300 | 128 / 128 | 288x288 | 80,28 | 94,74 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo es exclusivamente de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: ResNet-18 en FP32 en torno a 1-2 GB incluyendo overhead; ResNet-50 en FP32 en torno a 3-4 GB; ViT-B/16 en FP32 en torno a 6-8 GB. Cifras orientativas segun el tamano estandar de cada backbone, no publicadas por el autor.
- GPU recomendadas: el autor entrenó con una única NVIDIA A40 de 24 GB. Para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, todas las variantes caben en GPUs con 8 GB o mas en FP32; en FP16 o cuantizacion INT8 caben en GPUs de 4-6 GB.
- Opciones de despliegue: los pesos estan en formato PyTorch (.pth), por lo que se cargan con `torch.load`. Es posible exportar a ONNX o TorchScript para servir con ONNX Runtime, TensorRT o Triton. No hay versiones GGUF ni integracion directa con llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del backbone, la resolucion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaluNet-C-50 | ~25,6 M (ResNet-50 con SALU) | Imagen 224x224 o 288x288 | 79,59 / 80,16 (EMA) | MIT | Hugging Face (.pth) |
| SaluNet-T-B/16 | ~86 M (ViT-B/16 con SALU) | Imagen 224x224 o 288x288 | 80,12 / 80,28 (EMA) | MIT | Hugging Face (.pth) |
| ResNet-50 estandar (torchvision) | ~25,6 M | Imagen 224x224 | ~76,1 (referencia publica) | BSD-3 | torchvision |
| ViT-B/16 estandar (torchvision) | ~86 M | Imagen 224x224 | ~81,1 (referencia publica) | BSD-3 | torchvision |

Las cifras de referencia de ResNet-50 y ViT-B/16 estandar son valores publicos habituales de torchvision y no proceden de la informacion proporcionada; se incluyen solo como contexto orientativo. SaluNet no supera a los backbones estandar en precision absoluta, pero su ventaja declarada es la robustez con lotes pequenos y la eliminación de estadísticas de normalización.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes; no genera texto, no soporta tool calling ni agentes.
- Solo se evaluó en CIFAR-10, CIFAR-100 e ImageNet-1K; el comportamiento en otros dominios (medico, satelital, industrial) no está caracterizado.
- Los resultados de ImageNet provienen de una única ejecución por backbone, sin intervalos de confianza ni repeticiones, lo que limita la significancia estadística.
- El entrenamiento se realizó con recursos limitados (una A40, lote efectivo 128 en ViT-B/16 frente a 4096 del recipe Derf), por lo que los numeros pueden no reflejar el potencial máximo del método.
- Los resultados con lote 1 corresponden a una sola ejecución y no aíslan la contribución de estabilización frente a la de compuerta.
- Riesgo de sobreajuste a las tres resoluciones y preprocesados descritos; cambios en el pipeline de evaluación pueden alterar los resultados.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No hay versiones cuantizadas publicadas ni integración con runtimes de inferencia de alto nivel.
- El identificador arXiv 2606.02927 no es verificable como publicación real en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Mourad-zaied/SaluNet
- Paper (arXiv): https://arxiv.org/abs/2606.02927
- Codigo, configuraciones y scripts de evaluacion: https://github.com/MouradZaied/SaluNet
- Checkpoint SaluNet-C-18 CIFAR-10: https://huggingface.co/Mourad-zaied/SaluNet/resolve/main/best_ema_model_SaluNet-C-18_C10_97.27.pth
- Repositorio completo de checkpoints: https://huggingface.co/Mourad-zaied/SaluNet/tree/main
