# fastforks/nnfoundation

## Resumen

nnFoundation es un conjunto de codificadores fundacionales de imagen médica tridimensional desarrollados por DKFZ (Centro Alemán de Investigación Oncológica) y presentados por Harsy et al. en 2026. Se trata de dos familias de encoders preentrenados de forma auto-supervisada (nnssl) sobre 2,1 millones de volúmenes de CT, MRI y PET procedentes de 125 conjuntos de datos institucionales y públicos (Human Radiome Project). No es un modelo generativo: devuelve mapas de características del volumen de entrada para su uso en ajuste fino o como extractor congelado.

La variante `nnfoundation-cnn` es el encoder ResEnc-L de nnU-Net (6 etapas, 32-320 canales, strides 1-32) y la variante `nnfoundation-vit` es el ViT Primus (40 capas, anchura 1056, parches de 8³, entrada fija 192³). El checkpoint publicado no incluye el decodificador MAE.

El repositorio `fastforks/nnfoundation` que nos ocupa es únicamente una model card de terceros: no aloja pesos, sino que describe los enlaces a los repositorios originales de MIC-DKFZ y las comprobaciones SHA-256, junto con código de descarga e inferencia (fastforks). Su relevancia radica en que facilita la experimentación reproducible con el cuantizado por kernels en GPU de consumo, con ahorros de tiempo de 1,4x a 1,8x frente a la implementación portable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResEnc-L U-Net, 6 etapas, 32-320 canales, strides 1-32) y ViT (Primus, 40 capas, anchura 1056, parches 8³) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (imagen 3D); la CNN admite volúmenes D x H x W arbitrarios, la ViT entrada fija 192³ (grid fijo) |
| Tipos de cuantizacion | fp16 y fp32 en los backends portable y kernels; TensorRT fp16/fp32 |
| Idiomas soportados | no disponible (no lingüístico) |
| Licencia | CC-BY-SA-4.0 (pesos); código fastforks Apache-2.0 |
| Formato de pesos | checkpoint PyTorch `.pth` (checkpoints originales de MIC-DKFZ, no alojados en este repo) |

## Arquitectura y entrenamiento

El modelo consta de dos codificadores 3D entrenados de forma auto-supervisada con el framework nnssl sobre 2,1 millones de volúmenes de CT, MRI y PET agregados de 125 fuentes (Human Radiome Project); la lista completa de datasets no se publica junto con los pesos. La variante CNN es un encoder ResEnc-L de nnU-Net con 6 etapas, canales de 32 a 320 y strides 1-32, que acepta volúmenes de tamaño arbitrario sin reescalado. La variante ViT es un Primus ViT con 40 capas, anchura 1056 y parches de 8³, con entrada fija de 192³ (cada lado hasta su grid). El checkpoint no incluye el decodificador MAE; solo el encoder y, por tanto, salidas de tipo `features`.

El paquete `fastforks` implementa dos backends de inferencia (`portable` y `kernels`) y cuenta con seguimiento de versiones (`nnfoundation-cnn@1`, `nnfoundation-vit@1`) con verificación SHA-256 contra los checkpoints originales. La entrada típica es un volumen CT `[D, H, W]` en unidades Hounsfield (o MRI) junto con su espaciado de vóxel en mm (`volume.read_nifti`). No se describen procesos de RLHF, DPO ni instrucciones específicas, al tratarse de un modelo de visión no generativo.

## Capacidades

- Segmentación 3D de volúmenes médicos (CT, MRI, PET) como salida de tipo `features` para tareas de segmentación y clasificación aguas abajo.
- Extracción de características con el encoder congelado o para ajuste fino.
- Acepta volúmenes de cualquier tamaño `D x H x W` sin reescalado en la variante CNN.
- Entrada normalizada por z-score; el repo `fastforks` valida y prepara la entrada de NIfTI (Hounsfield + spacing).
- Hasta 384³ en `nnfoundation-cnn` y 192³ en `nnfoundation-vit` probadas en GPU de 16 GB (fp16, portable).
- Backends `portable` y `kernels` con kernel CUDA optimizado para ahorrar tiempo y VRAM (hasta 1,8x en ViT y 1,4x en CNN frente a portable).
- Soporte TensorRT y `torch.compile` para despliegue.
- No incluye decodificador MAE, no es un modelo de texto/visión-lenguaje ni soporta tool calling.

## Casos de uso

- Segmentación de órganos y estructuras en estudios de TC: usar el encoder como inicialización (encoder preentrenado con nnssl sobre 2,1 M volúmenes) y añadir un cabeza de segmentación o decodificador U-Net para cada tarea, aprovechando volúmenes 3D completos sin reescalado en la variante CNN.
- Transferencia con pocas etiquetas en radiología: congelar el encoder y entrenar solo la cabeza, útil en hospitales con datasets pequeños (por ejemplo, segmentación tumoral con cientos de volúmenes) y en pipelines de validación clínica.
- Aprendizaje multimodal CPT/MRI/PET: aprovechar que los pesos se entrenaron sobre volumen multimodal para extraer características comparables entre modalidades en tareas de segmentación o clasificación de lesiones.
- Procesamiento en GPU de consumo: usar los kernels CUDA portables (hasta 14,2 GiB reservados en 384³ para CNN y 1,8 GiB en 192³ para ViT con una RTX 5060 Ti 16 GB) para investigación con recursos limitados.
- Análisis de imágenes en ensayos clínicos y farmacológicos: extraer características de cohortes para tareas de segmentación, localización y caracterización de estructuras en TC/MRI/PET sin entrenar desde cero.
- Despliegue con TensorRT o `torch.compile`: integrar el encoder en un pipeline de inferencia en producción con latencias medidas (por ejemplo 159 ms en CNN 200×200 y 940 ms en ViT 192×192 con kernels).
- Investigación en modelos fundacionales médicos: fine-tuning de los checkpoints y publicación de resultados bajo CC-BY-SA-4.0, o comparativa de características entre CNN y ViT.

## Benchmarks y rendimiento

No se publican resultados de benchmarks de precisión (Dice, MMLU, etc.) en la información disponible. Sí se incluyen datos de velocidad y memoria en RTX 5060 Ti 16 GB (sm_120):

| Modelo | Entrada | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Speed-up kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| nnfoundation-cnn | 200x200 | 501 | 220 | 159 | 1,7x | 2092 / 2652 (alloc/reserved) |
| nnfoundation-vit | 192x192 | OOM | 1730 | 940 | 2,1x | 1474 / 1544 |

| Modelo | Tamaño fijo | Portable (ms) | Kernels (ms) | Memoria pico (MiB) |
|---|---|---|---|---|
| nnfoundation-cnn | 128³ | 45,7 | 37,8 | 613 / 872 |
| nnfoundation-cnn | 256³ | 433,2 | 379,5 | 3653 / 4612 |

Tiempos de carga y primera llamada en equipos con GPU: carga portable de 0,72 s (CNN) y 1,00 s (ViT); kernels de 1,06 s (CNN) y 7,22 s (ViT). Con `torch.compile` la primera llamada en frío toma 19,8 s (CNN) y 69,5 s (ViT). TensorRT fp16 tarda 255 ms (CNN) y 7024 ms en fp32 (ViT, motor fijo 192³). En fijado 128³ y 256³ los datos son de CNN; no hay mediciones equivalentes para ViT en estos tamaños.

## Requisitos de hardware

- VRAM: probado en RTX 5060 Ti 16 GB con fp16 portable; `nnfoundation-cnn` a 384³ llega a 14,2 GiB asignados / 14,8 reservados; `nnfoundation-vit` a 192³ apenas 1,6 / 1,8 GiB. A 256³ el CNN usa 3,4-4,6 GiB; a 128³, 0,6-0,9 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia (sm_120, CUDA); en general se necesita al menos 8 GB para CNN a tamaños moderados, y 16 GB para 384³. ViT 192³ cabe cómodamente en 4 GB.
- GPU de consumo: sí, cabe en GPUs consumer con 8-16 GB para CNN y ViT; en la referencia las mediciones son con una RTX 5060 Ti 16 GB.
- Despliegue: backends `portable` (PyTorch) y `kernels` (CUDA de fastforks), `torch.compile`, TensorRT (ONNX + engine). No se reporta soporte de vLLM, llama.cpp, TGI ni Ollama por tratarse de un modelo de visión.
- Latencia y rendimiento: CNN 200×200 159 ms (kernels), 220 ms (portable); ViT 192×192 940 ms (kernels), 1730 ms (portable); CNN 128³ 37,8 ms y 256³ 379,5 ms con kernels. TensorRT: 255 ms (CNN) y 7024 ms en fp32 (ViT).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnFoundation CNN (ResEnc-L, 6 etapas 32-320) | Encoder 3D auto-supervisado | no disponible | Volumen arbitrario sin reescalado | CC-BY-SA-4.0 | Checkpoint `.pth` en MIC-DKFZ/nnFoundationCNN; card en fastforks |
| nnFoundation ViT (Primus, 40 capas, 1056) | Encoder 3D autosupervisado | no disponible | Fija 192³, parches 8³ | CC-BY-SA-4.0 | Checkpoint `.pth` en MIC-DKFZ/nnFoundationViT |
| nnU-Net v2 (ResEnc-L) | Segmentación 3D entrenada por tarea | no disponible | Arbitraria | Apache-2.0 / según dataset | Código MIC-DKFZ/nnUNet |
| Otros modelos médicos fundacionales (MedSAM, Merlin, etc.) | Segmentación/encoder | no disponible | Imagen 2D o 3D | variable | no disponible |

La información no permite una comparación cuantitativa de rendimiento con alternativas, porque no se publican cifras de Dice ni benchmarks de precisión. La ventaja diferencial documentada es el preentrenamiento auto-supervisado sobre 2,1 M de volúmenes y el soporte de inferencia portable/kernels con TensorRT frente al código original de nnssl.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card; los pesos deben descargarse de `MIC-DKFZ/nnFoundationCNN` y `MIC-DKFZ/nnFoundationViT` y verificarse contra el SHA-256 (`ac262d3e8c22` para CNN y `022ad18fc388` para ViT, prefijos de 12 dígitos).
- Licencia CC-BY-SA-4.0: cualquier modelo ajustado (fine-tuning) se considera obra derivada y debe mantener la misma licencia (share-alike). El uso comercial se permite según la model card, pero conviene revisar las condiciones exactas.
- Los pesos provienen de investigación; la model card original incluye cadenas de "research-use package" y una nota de comprobar la licencia antes de cualquier otro uso.
- El modelo no incluye decodificador MAE; no es un modelo generativo ni expone etiquetas textuales.
- No hay resultados de precisión (Dice, sensibilidad) publicados en la información disponible, por lo que no se puede validar su rendimiento clínico.
- La lista de 125 datasets de entrenamiento no se publica, lo que dificulta auditar sesgos por institución, modalidad o población.
- La variante ViT exige entrada fija 192³ y parches de 8³; la CNN acepta volúmenes arbitrarios, pero a 384³ el consumo supera 14 GiB.
- Se desconoce el número total de parámetros y la composición exacta del preentrenamiento (tokens, épocas, ratios CT/MRI/PET).
- Latencia: el ViT con TensorRT en fp32 (7024 ms) es más lento que portable fp16, lo que indica que la ruta TensorRT no siempre compensa; hay que medir por caso.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/nnfoundation
- Weights CNN: https://huggingface.co/MIC-DKFZ/nnFoundationCNN
- Weights ViT: https://huggingface.co/MIC-DKFZ/nnFoundationViT
- Checkpoint CNN: https://huggingface.co/MIC-DKFZ/nnFoundationCNN/resolve/f443c09319988e833b3d9589bf95909e4443d7b2/checkpoint_final.pth
- Checkpoint ViT: https://huggingface.co/MIC-DKFZ/nnFoundationViT/resolve/c691f2115140458ec64017712eb8ebbc8dde6ae4/checkpoint_final.pth
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original nnssl: https://github.com/MIC-DKFZ/nnssl (commit 3d774e942256)
- Licencia dynamic-network-architectures: https://github.com/MIC-DKFZ/dynamic-network-architectures/blob/main/LICENSE
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia CNN: https://huggingface.co/MIC-DKFZ/nnFoundationCNN/blob/f443c09319988e833b3d9589bf95909e4443d7b2/README.md
- Evidencia de licencia ViT: https://huggingface.co/MIC-DKFZ/nnFoundationViT/blob/c691f2115140458ec64017712eb8ebbc8dde6ae4/README.md
- Card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/volume/models/nnfoundation/card.toml
