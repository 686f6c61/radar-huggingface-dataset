# ayoubft/fraXteX

## Resumen
fraXteX es un conjunto de modelos de segmentación de imágenes publicados por el usuario ayoubft en Hugging Face, orientados a la detección automática de fracturas en imágenes de afloramientos geológicos. Incluye cuatro arquitecturas: U-Net y SegFormer (con entrada RGB o RGB+DEM) y SAM 2 (solo RGB), exportadas a ONNX y pensadas para ejecutarse con onnxruntime.

El objetivo es servir de línea base reproducible en el marco de benchmarking FraXet, que compara filtros clásicos, CNN y transformers para cartografía de fracturas. Se publican dos modalidades de entrada de forma deliberada: modelos de 4 canales (RGB + modelo digital de elevaciones) y de 3 canales (solo RGB), para escenarios sin DEM disponible.

La relevancia actual radica en su despliegue ligero en predicción por teselas, con variantes FP16 para Apple Silicon y grafos reescritos para Core ML, lo que permite ejecutar la segmentación en hardware de consumo con latencias de milisegundos por parche. El repo ocupa 2,4 GB y los modelos tienen entre 21,87 M y 33,12 M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (desde cero), SegFormer (decoder `smp` sobre ResNet-34 ImageNet), SAM 2.1 hiera-tiny fine-tuned |
| Parametros totales | U-Net: 31,03 M; SegFormer: 21,87 M; SAM 2: 33,12 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; teselas de 256×256 o 512×512 fijas según variante) |
| Tipos de cuantizacion | FP32 y FP16 (variantes `-fp16.onnx` para U-Net y SegFormer) |
| Idiomas soportados | no disponible |
| Licencia | MIT para U-Net y SegFormer; Apache-2.0 para SAM 2; licencia compuesta `mit-and-apache-2.0` (por archivo, ver `LICENSE.md`) |
| Formato de pesos | ONNX (onnxruntime) y checkpoints PyTorch (`.pt`) |

Detalle por archivo:

| Archivo | Arquitectura | Modalidad | Canales | Backbone | Params | Tesela | Preprocesado |
|---|---|---|---|---|---|---|---|
| `rgbdem/unet-rgbdem.onnx` | U-Net | RGB + DEM | 4 | desde cero, `init_features=64` | 31,03 M | 256×256 fija | externo |
| `rgbdem/segformer-rgbdem.onnx` | SegFormer | RGB + DEM | 4 | decoder `smp` sobre ResNet-34 (ImageNet) | 21,87 M | 256×256 fija, batch 1 | externo |
| `rgb/unet-rgb.onnx` | U-Net | RGB | 3 | desde cero, `init_features=64` | 31,03 M | múltiplo de 16 | en grafo |
| `rgb/sam2-rgb.onnx` | SAM 2 | RGB | 3 | SAM 2.1 hiera-tiny, fine-tuned extremo a extremo | 33,12 M | 512×512 fija, batch 1 | en grafo |

Cada modelo emite un mapa sigmoide monocanal: probabilidad de fractura por píxel en el rango [0, 1].

## Arquitectura y entrenamiento
El repositorio agrupa cuatro arquitecturas de segmentación semántica binaria. Las U-Net se entrenan desde cero con `init_features=64`; el SegFormer emplea un decoder de la librería `segmentation_models_pytorch` sobre un backbone ResNet-34 preentrenado en ImageNet; el modelo SAM 2 parte de una copia fine-tuned del encoder de SAM 2.1 hiera-tiny de Meta y se ajusta extremo a extremo. La modalidad de entrada varía según el modelo: 4 canales RGB+DEM o 3 canales RGB.

El entrenamiento se realiza sobre el dataset FraXet, un conjunto de imágenes de afloramientos etiquetadas a nivel de píxel para mapeo de fracturas geológicas. No se han publicado en la información disponible el número de tokens (no aplica, es un modelo de visión), la composición detallada del dataset ni si se emplearon técnicas como RLHF o DPO (no aplicables a segmentación). Como innovación técnica destacable, los grafos ONNX de SegFormer y SAM 2 se reescribieron para que Core ML acepte el grafo completo: batch fijado a 1, aritmética de formas plegada con onnxsim, `Resize` con `scales` en lugar de `sizes` constantes, downsample bilineal reemplazado por `AveragePool` 2×2 y `Reshape` de rango 6 reducidos a rango 5 (límite de Core ML). Los pesos y el cómputo no cambian: en CPU la salida coincide con la exportación original con error menor o igual a 5e-6. Cada archivo `.onnx` embebe 15 claves de metadatos con su contrato de entrada, incluida la cita DOI.

## Capacidades
- Segmentación binaria de fracturas píxel a píxel sobre imágenes de afloramientos (mapa sigmoide en [0, 1]).
- Aceptación de dos modalidades de entrada: RGB (3 canales) y RGB + DEM (4 canales) según modelo.
- Ejecución en ONNX Runtime en CPU, y en Core ML / Neural Engine en Apple Silicon con las variantes FP16.
- Grafos optimizados y compatibles con Core ML para SegFormer y SAM 2 (pesos y cómputo idénticos).
- Metadatos embebidos en cada `.onnx` con contrato de entrada, preprocesado y cita DOI.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso con etiquetas think ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso
- Cartografía automática de fracturas en campo: procesar fotografías de afloramientos con un modelo rgbdem para obtener un mapa binario de fracturas usando RGB y modelo digital de elevaciones como canales de entrada; la modalidad 4 canales mejora la discriminación de rasgos geomorfológicos. Como alternativa, usar los modelos `rgb/` cuando no haya DEM disponible.
- Benchmarking de arquitecturas en geología: emplear los cuatro modelos como líneas base en pipelines de investigación que comparen filtros clásicos, CNN y transformers sobre el dataset FraXet; la publicación en *Solid Earth* (2026) y el dataset en Zenodo facilitan la reproducibilidad.
- Procesamiento de macrografías de laboratorio: ejecutar `unet-rgb.onnx` con teselas de cualquier múltiplo de 16 para segmentar fracturas en muestras fotografiadas; el modelo permite preprocesado interno al grafo y reduce el código de integración.
- Despliegue en dispositivos Apple: usar `unet-rgb-fp16.onnx` o `segformer-rgbdem-fp16.onnx` con Core ML para procesar lotes de imágenes en Apple Silicon; con teselas fijas de 256×256, la U-Net tarda 7,5 ms por parche en un M3 Pro (IoU 0,997 frente a FP32 en CPU) y SegFormer 5,0 ms (IoU 0,999).
- Análisis offline en equipos sin GPU: con la variante FP32 en CPU bajo onnxruntime y `CoreMLExecutionProvider` o EP por defecto, un procesamiento por teselas de 256×256 se mantiene viable (338 ms por parche en U-Net y 48,5 ms en SegFormer en el conjunto de pruebas citado).
- Segmentación interactiva de mayor resolución con SAM 2: emplear `sam2-rgb.onnx` con teselas de 512×512 para generar máscaras de fracturas sin necesidad de reentrenamiento; en Core ML tarda 650 ms por tesela frente a 1.490 ms en CPU, útil para lotes grandes.
- Integración en un pipeline de anotación semi-asistida: el mapa de probabilidad por píxel permite fijar umbrales personalizables (por ejemplo 0,5) para preetiquetar y reducir el trabajo manual de anotación geológica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de segmentación (IoU, F1, etc.) en la información proporcionada. Sí se incluyen mediciones de rendimiento de ejecución en un Apple M3 Pro (onnxruntime 1.32, `CoreMLExecutionProvider`, `MLProgram`, `ALL`):

| Modelo | Configuración | Tiempo por parche (ms) | IoU a 0,5 vs FP32 en CPU |
|---|---|---|---|
| `unet-rgb` | FP32, CPU | 338 | 1 |
| `unet-rgb` | FP32, Core ML | 24 | 1,000 |
| `unet-rgb` | FP16, Core ML | 7,5 | 0,997 |
| `unet-rgbdem` | FP16, Core ML | no disponible | 0,999 |
| `segformer-rgbdem` | FP32, CPU | 48,5 | 1 |
| `segformer-rgbdem` | FP32, Core ML | 11,5 | 1 |
| `segformer-rgbdem` | FP16, Core ML | 5,0 | 0,999 |
| `sam2-rgb` (512×512) | CPU | 1490 | no disponible |
| `sam2-rgb` (512×512) | Core ML | 650 | igual a CPU |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Por tamaño de pesos, los modelos caben en menos de 200 MB en FP32 (U-Net 31 M parámetros, SegFormer 21,9 M, SAM 2 33,1 M) y las variantes FP16 pesan 62 MB (U-Net) y 44 MB (SegFormer) según la model card.
- GPU recomendadas: no se especifican en la información disponible; las pruebas reportadas se hicieron en CPU y en Neural Engine sobre un Apple M3 Pro.
- GPU de consumo: todos los modelos del repositorio (21,9–33,1 M de parámetros) son desplazables en GPU de consumo; el tamaño nulo de VRAM necesario en FP32/FP16 lo hace viable en cualquier GPU moderna.
- Despliegue: onnxruntime (CPU y `CoreMLExecutionProvider`), Core ML para Apple Silicon; los checkpoints PyTorch (`.pt`) permiten otros entornos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de visión de este tipo).
- Latencia y throughput: 7,5 ms por tesela 256×256 en U-Net FP16 y 5,0 ms en SegFormer FP16 en Core ML (M3 Pro); 338 ms y 48,5 ms respectivamente en CPU FP32; SAM 2 a 512×512 requiere 650 ms en Core ML y 1490 ms en CPU. No se reporta throughput agregado en lote.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con modelos equivalentes dentro de la información proporcionada. Dentro del propio repo se pueden comparar las cuatro variantes:

| Modelo | Params | Contexto (tesela) | Rendimiento (ms/tesela) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U-Net RGB | 31,03 M | múltiplo de 16 | 7,5 (FP16 Core ML) | MIT | ONNX + `.pt` |
| U-Net RGB+DEM | 31,03 M | 256×256 fija | 7,5 (FP16 Core ML) | MIT | ONNX + `.pt` |
| SegFormer RGB+DEM | 21,87 M | 256×256 fija | 5,0 (FP16 Core ML) | MIT | ONNX + `.pt` |
| SAM 2 RGB | 33,12 M | 512×512 fija | 650 (Core ML) | Apache-2.0 | ONNX + `.pt` |

Las alternativas externas equivalentes (otros segmentadores publicados para detección de fracturas en afloramientos) no constan en la información disponible.

## Limitaciones y advertencias
- Es un modelo de segmentación binaria de dominio muy específico (fracturas en afloramientos geológicos); no es aplicable a otras tareas de visión general ni a generación de texto.
- No se documentan sesgos conocidos, pero el dataset FraXet puede reflejar sesgos de geografía, iluminación y litología de las imágenes usadas en el entrenamiento.
- Riesgo de alucinación: no aplica como tal, pero el modelo emite un mapa de probabilidades que puede producir falsos positivos en texturas similares a fracturas; conviene calibrar el umbral y revisar visualmente las salidas.
- Limitaciones de contexto o idioma: la entrada es una imagen; las teselas tienen tamaño fijo (256×256 o 512×512 en la mayoría) o múltiplos de 16 solo en `unet-rgb`; los modelos con DEM requieren un alineamiento exacto de modalidades.
- Restricciones de licencia: la licencia es por archivo; el modelo SAM 2 (que incluye una copia fine-tuned del encoder de Meta) está bajo Apache-2.0 con las obligaciones correspondientes; U-Net y SegFormer bajo MIT. Revisar `LICENSE.md` antes de uso comercial.
- En producción, las variantes FP16 solo tienen sentido en Core ML; en CPU no aportan ganancia y la model card recomienda usar el archivo FP32. SAM 2 en Core ML tarda unos 50 s por sesión, por lo que solo resulta rentable con imágenes grandes.
- No hay datos publicados de precisión de segmentación (IoU o F1 sobre FraXet) en la información disponible; cualquier evaluación de calidad requiere medir por cuenta propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ayoubft/fraXteX
- Paper (Solid Earth, 2026): https://doi.org/10.5194/se-17-1087-2026
- Dataset FraXet en Zenodo: https://doi.org/10.5281/zenodo.17069947
- Repositorio GitLab: https://gitlab.com/fraxtex/fractex2D.pt
- Organización GitLab: https://gitlab.com/fraxtex
- Demo en Hugging Face Spaces: https://ayoubft-fractex2d-tuto.hf.space
- DOI adicional (benchmarking): https://doi.org/10.5281/zenodo.17866853
