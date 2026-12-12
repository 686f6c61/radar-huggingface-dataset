# BitesBytesLab/DepthPro2-B-CoreML

## Resumen

DepthPro2-B CoreML es una conversión optimizada para el Apple Neural Engine (ANE) del modelo de estimación de profundidad monocular `apple/DepthPro2-B`. Lo publica el usuario independiente BitesBytesLab y deriva del modelo original de Apple Machine Learning Research. El modelo resuelve la estimación de profundidad métrica densa a partir de una sola imagen RGB, devolviendo profundidad inversa en coma flotante de 32 bits. Su relevancia radica en que empaqueta un transformer de visión de 96,51 millones de parámetros en un `.mlmodelc` de apenas 104 MB con el 99,4 % de las operaciones ejecutándose en la NPU del dispositivo, lo que permite inferencia en tiempo real en iPhone.

La arquitectura subyacente combina un backbone `vit_base_patch16_dinov3` (12 bloques) con un decodificador DPT. La conversión a Core ML aplica paletización K-Means de 8 bits por canal agrupado (`group_size=64`) sobre los pesos del ViT, manteniendo el decodificador y la cabeza en FP16. El resultado son dos variantes: una comprimida LUT8 de 104,35 MB y una de referencia FP16 de 184,71 MB, ambas a resolución 384×512.

La ficha se centra en la variante LUT8 por ser la recomendada para despliegue en iOS. Es importante señalar desde el inicio que la licencia `apple-amlr` restringe el uso a investigación científica no comercial y desarrollo académico, lo que limita su adopción en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 DINOv3 (12 bloques) + decodificador DPT |
| Parametros totales | 96,51 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | LUT8 K-Means `per_grouped_channel` (`group_size=64`) en ViT; FP16 en DPT/cabeza; variante FP16 completa (`divisor=8`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | `apple-amlr` (Apple Machine Learning Research Model License), solo investigación no comercial |
| Formato de pesos | Core ML `.mlpackage` y `.mlmodelc` (`mlprogram`, iOS 18+ / macOS 15+) |
| Resolucion de entrada | 384×512 (4:3) |
| Salida | profundidad inversa métrica en `float32` |
| Tamano del modelo | 104,35 MB (LUT8) / 184,71 MB (FP16) |
| Residencia en ANE | 99,4 % (504/507 operaciones) |

## Arquitectura y entrenamiento

El modelo original `apple/DepthPro2-B` emplea un backbone Vision Transformer base con parches de 16×16, preentrenado con el objetivo DINOv3, al que se acopla un decodificador DPT que reconstruye un mapa de profundidad denso a resolución completa. La conversión de BitesBytesLab no reentrena el modelo: parte de los pesos de Apple y aplica transformaciones de compresión y calibración numérica para que el grafo completo sea compatible con el ANE.

La innovación técnica de esta conversión está en el ajuste fino de la estabilidad numérica en FP16. El autor documenta un divisor de varianza de LayerNorm reducido de 16 a 8 tras auditar el rango dinámico de los 12 bloques DINOv3, donde la varianza residual abarca ocho órdenes de magnitud. Además, aplica centrado de claves y atención dividida (`logit_divisor=64.0`) solo en el bloque 0, siguiendo el export oficial de Apple, y deja los bloques 1 a 11 sobre `scaled_dot_product_attention` fusionada. La paletización LUT8 sustituye a la cuantización lineal por canal porque los pesos del ViT contienen valores atípicos de canal de 10× a 33× que degradaban la precisión. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Estimación de profundidad métrica monocular densa a partir de una sola imagen RGB.
- Salida de profundidad inversa en `float32`, adecuada para reconstrucción 3D y medición de distancias.
- Ejecución íntegra en el Apple Neural Engine con entrada de vídeo de copia cero mediante `CVPixelBuffer` (`ImageType`).
- Soporte de `outputBackings` con 6/6 aciertos de copia cero, lo que evita copias intermedias de memoria.
- Procesamiento en tiempo real: 26,7 fps en iPhone 17 Pro (A19 Pro) con la variante LUT8.
- Funcionamiento con `reshapeFrequency = .infrequent`, optimizado para flujos de vídeo continuo.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Realidad aumentada en iOS: el modelo genera mapas de profundidad por fotograma a 26,7 fps, lo que permite ocluir objetos virtuales con geometría real y colocar contenido 3D de forma coherente en el entorno capturado por la cámara.
- Escaneo 3D y fotogrametría móvil: a partir de la profundidad inversa métrica se puede reconstruir una nube de puntos densa de una escena con un solo iPhone, útil para modelado de interiores o documentación de patrimonio.
- Edición fotográfica con desenfoque de profundidad: la salida permite generar máscaras de profundidad para aplicar efecto bokeh sintético o segmentación por planos en aplicaciones de retoque, con la ventaja de ejecutarse en el dispositivo sin subir imágenes a la nube.
- Asistencia a la navegación para personas con discapacidad visual: la profundidad métrica en tiempo real puede alimentar avisos de proximidad de obstáculos mediante audio o háptica, aprovechando la latencia de 37,51 ms por inferencia.
- Robótica móvil y drones de bajo consumo: al ejecutarse en Apple Silicon con el 99,4 % en ANE, el modelo libera CPU y GPU para otras tareas de percepción y planificación, y su tamaño de 104 MB cabe en el almacenamiento de un dispositivo embebido.
- Captura de vídeo con profundidad para postproducción: la variante FP16, con mayor relación señal-ruido (6 a 12 dB superior), es adecuada cuando se prioriza la calidad del mapa de profundidad sobre el tamaño de la aplicación, por ejemplo en la generación de metrajes con profundidad para composición digital.
- Investigación académica en visión por computador: sirve como referencia reproducible de un modelo de profundidad monocular comprimido para estudiar el impacto de la paletización LUT8 en la precisión de la profundidad, dado su script de conversión y verificación multi-escena incluido.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones en un iPhone 17 Pro físico (A19 Pro) con entrada `CVPixelBuffer` de copia cero. La precisión se evalúa frente a PyTorch FP32 `DepthPro2.infer()`.

| Variante | Tamaño `.mlmodelc` | Unidades de cómputo | Residencia ANE | Carga en frío | Mediana en caliente | `phys_footprint` (Δ) |
|---|---|---:|---:|---:|---:|---:|
| V3 384×512 LUT8_g64 | 104,35 MB | `.cpuAndNeuralEngine` | 99,4 % | 4,80 s | 37,51 ms (26,7 fps) | 100,7 MB (−5,7 MB) |
| V3 384×512 LUT8_g64 | 104,35 MB | `.cpuAndGPU` | — | 211 ms | 53,94 ms (18,5 fps) | 266,1 MB (+168,4 MB) |
| V3 384×512 FP16 | 184,71 MB | `.cpuAndNeuralEngine` | 99,4 % | 4,74 s | 37,78 ms (26,5 fps) | 88,5 MB (+4,3 MB) |
| V3 384×512 FP16 | 184,71 MB | `.cpuAndGPU` | — | 300 ms | 51,98 ms (19,2 fps) | 283,3 MB (+197,8 MB) |

Métricas de precisión multi-escena citadas por el autor (sin tabla completa en la información disponible): la variante LUT8 reduce el error relativo `p99` en escenas no vistas del 28,13 % al 5,88 % frente a la V2 W8Mix, y mejora la SNR en 8,9 dB. La variante FP16 presenta una SNR entre 6 y 12 dB superior a la LUT8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de profundidad.

## Requisitos de hardware

- Inferencia en iPhone 17 Pro (A19 Pro) con 100,7 MB de `phys_footprint` para la variante LUT8 y 88,5 MB para la FP16.
- Requiere iOS 18 o macOS 15 como mínimo por el formato `mlprogram`.
- Diseñado específicamente para el Apple Neural Engine; en `.cpuAndGPU` la latencia sube a 53,94 ms y el consumo de memoria a 266,1 MB.
- Cabe en cualquier dispositivo Apple Silicon con ANE (iPhone, iPad, Mac con chip M-series), aunque las cifras de rendimiento medidas corresponden solo al A19 Pro.
- Despliegue mediante Core ML (`mlpackage`/`mlmodelc`) con entrada `ImageType` y `CVPixelBuffer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia en caliente de 37,51 ms (26,7 fps) en ANE y 53,94 ms (18,5 fps) en GPU; carga en frío de 4,80 s en ANE y 211 ms en GPU.
- No se dispone de requisitos para GPU de escritorio NVIDIA ni de estimaciones de VRAM, ya que el modelo no está pensado para ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| DepthPro2-B CoreML (LUT8) | 96,51 M | 384×512 | `apple-amlr` (no comercial) | Core ML, ANE | 26,7 fps en A19 Pro, 104 MB |
| DepthPro2-B CoreML (FP16) | 96,51 M | 384×512 | `apple-amlr` (no comercial) | Core ML, ANE | 26,5 fps, 185 MB, mayor SNR |
| `apple/DepthPro2-B` (original) | 96,51 M | no disponible | `apple-amlr` | PyTorch | Referencia FP32, sin optimización ANE |
| Depth Anything V2 (referencia de categoría) | no disponible en la información | no disponible | no disponible | no disponible | Modelo de profundidad monocular comparable por tarea; sin datos de esta conversión |

No se dispone de datos de benchmarks cruzados con alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Licencia `apple-amlr`: uso estrictamente limitado a investigación científica no comercial y desarrollo académico; no permite uso comercial sin autorización de Apple.
- El modelo estima profundidad inversa, no distancia directa; requiere inversión y calibración para obtener métricas absolutas.
- Resolución de entrada fija de 384×512; escenas con relaciones de aspecto muy distintas pueden requerir recorte o redimensionado que afecte a la precisión.
- La variante LUT8 introduce pérdida de precisión frente a FP32; el autor reporta `p99` de error relativo del 5,88 % en escenas no vistas, aceptable para RA pero no para medición de precisión.
- La variante FP16 ocupa 80 MB más de espacio en la aplicación; hay que valorar el compromiso tamaño/precisión.
- El rendimiento medido corresponde a un único dispositivo (iPhone 17 Pro); en iPhones anteriores o iPads el throughput y la residencia en ANE pueden diferir.
- No se han documentado sesgos específicos del modelo de profundidad, pero al ser un modelo de visión puede degradarse en escenas de baja luz, sobreexpuestas o con superficies reflectantes, según la auditoría multi-escena del autor.
- Riesgo de alucinación geométrica: en regiones ocluidas o sin textura el mapa de profundidad puede interpolar geometría inexistente.
- Sin soporte de texto, audio ni otras modalidades; no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/DepthPro2-B-CoreML
- Modelo base: https://huggingface.co/apple/DepthPro2-B
- Licencia Apple AML R (incluida en el repo como `LICENSE`)
- Script de conversión y verificación: `convert_depthpro2_b_coreml_v3.py` (incluido en el repositorio)
- Export oficial de Apple: `ml-depth-pro-2/demo/export` (referenciado en la model card)
