# bassatbassat/pe-core-b16-person-text-retrieval

## Resumen

PE-Core-B/16 person-text-retrieval es un modelo de vision-lenguaje derivado de `timm/PE-Core-B-16` (arquitectura ViT-B/16 con torre de texto tipo CLIP, librería `open_clip`), afinado por el autor `bassatbassat` para la tarea de recuperación de personas en vídeo a partir de descripciones textuales. El modelo recibe una descripción en lenguaje natural del tipo "una mujer con pelo largo y vestido rojo con un bolso blanco" y devuelve la similitud coseno frente a los recortes (crops) de una persona, permitiendo localizar y seguir a esa persona en secuencias de vídeo.

Forma parte del benchmark SHAWAF, un estudio comparativo de modelos vision-lenguaje para recuperación de tracklets de personas, y es el modelo de referencia de los tres afinados publicados. El ajuste se realizó con LoRA (rango 16) sobre atención y MLP de ambas torres, con pérdida InfoNCE identity-aware y SDM, y los pesos publicados aplican un blend WiSE-FT (α = 0,5) entre el modelo base y el afinado para mantener robustez fuera de dominio.

Es relevante porque demuestra que un ViT-B/16 de ~86 M de parámetros y embeddings de 1024 dimensiones puede mejorar de forma notable (hasta +23 puntos de Rank-1) la recuperación texto-persona frente al modelo base, con opciones de cuantización INT8/INT4 y despliegue en ONNX Runtime sobre GPU de consumo. Su licencia es estrictamente de investigación, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (torre de visión) + torre de texto tipo CLIP, librería open_clip |
| Parametros totales | no disponible (modelo base timm/PE-Core-B-16, familia ViT-B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo; ventana de texto limitada por el tokenizador CLIP) |
| Tipos de cuantizacion | FP16 (pesos publicados), FP32 (ONNX), INT8 PTQ, INT8 QAT, INT4 ONNX, ModelOpt QAT |
| Idiomas soportados | no disponible (el entrenamiento es en inglés según los datasets: CUHK-PEDES, ICFG-PEDES, RSTPReid) |
| Licencia | research-only (etiqueta `license: other`, `license_name: research-only`) |
| Formato de pesos | safetensors (FP16), ONNX (FP32/INT8/INT4), PyTorch `.pt` (checkpoint crudo) |

## Arquitectura y entrenamiento

El modelo parte de `timm/PE-Core-B-16`, un encoder de visión ViT-B/16 con torre de texto emparejada, del ecosistema `open_clip`. El afinado se realizó con LoRA de rango 16 sobre las capas de atención y MLP de ambas torres, fusionando los adaptadores en los pesos finales, junto con la cabeza de proyección de visión. La función de pérdida combina InfoNCE identity-aware con SDM (una variante de pérdida de margen para re-identificación). El entrenamiento duró 15 épocas con batch 128 por GPU en 2× Tesla T4, learning rate 0,0002, y la mejor época de validación fue la 14, con un coste total de 18,6 GPU-horas.

Los datos de entrenamiento son exclusivamente splits de train de AVA actions, CUHK-PEDES, HICO-DET, ICFG-PEDES, RSTPReid, SYNTH-PEDES y TVPReid; nunca se entrenó con Alexandria ni GroOT, que se usan como conjuntos held-out. Los pesos publicados no son el checkpoint crudo (`best.pt`) sino un blend WiSE-FT con α = 0,5 (mitad afinado, mitad base), fijado por el protocolo para todas las familias de modelos. Este blend conserva la mayor parte de la ganancia en dominio mientras mantiene la robustez en vídeo fuera de dominio.

## Capacidades

- Recuperación texto-persona: dado un texto descriptivo, calcula similitud coseno contra recortes de personas y devuelve los candidatos mejor puntuados.
- Recuperación texto-vídeo a nivel de tracklet: cada tracklet se codifica como ventanas de 8 fotogramas de recortes con letterbox, y la consulta se puntúa contra su mejor ventana.
- Clasificación zero-shot de imágenes (pipeline declarado `zero-shot-image-classification`).
- Codificación de imágenes y de texto en el mismo espacio de 1024 dimensiones, con normalización L2.
- Búsqueda eficiente en galerías grandes: vectores precomputados y búsqueda exacta top-10 sobre 1M vectores en 11,5 ms en GPU FP16.
- Variantes cuantizadas INT8/INT4 del tower de visión para despliegue en ONNX Runtime (CPU y GPU).
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso ni tool calling, y no dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: el operador describe verbalmente a un individuo ("hombre con chaqueta negra y vaqueros azules caminando hacia la izquierda") y el sistema recupera los tracklets candidatos ordenados por similitud coseno, aprovechando que solo se ejecuta el encoder de texto en tiempo de consulta y los vectores de la galería están precomputados.
- Re-identificación (ReID) en sistemas de seguimiento multi-cámara: el modelo actúa como extractor de embeddings de apariencia para asociar detecciones de la misma persona entre cámaras, con la ventaja de que el protocolo de ventanas de 8 fotogramas mitiga cambios de pose y oclusión.
- Anotación y etiquetado de datasets de vídeo: dado un conjunto de tracklets sin etiquetar, se generan descripciones textuales y se usa el modelo para verificar o agrupar identidades, reduciendo el trabajo manual de anotación en proyectos de visión.
- Búsqueda semántica en archivos deportivos: en secuencias de campus o eventos (tipo Alexandria), filtrar jugadores o asistentes por descripción de vestimenta y apariencia para generar clips automáticos.
- Control de acceso y verificación asistida: combinar la descripción textual de una persona autorizada con los recortes captados por cámara para priorizar revisiones humanas, siempre que el uso encaje en la licencia research-only.
- Benchmark y evaluación de modelos VLM: el modelo sirve como referencia del protocolo `shawaf-protocol-1.0` para comparar variantes cuantizadas, podadas o arquitecturas alternativas bajo las mismas condiciones experimentales.
- Despliegue en borde o CPU: las variantes INT8 ONNX (94 MB) permiten ejecutar el encoder de visión en 169 ms/fotograma en CPU de 4 núcleos, viable para aplicaciones de indexación offline por lotes.

## Benchmarks y rendimiento

Resultados del protocolo congelado `shawaf-protocol-1.0`, Rank-1 de tracklet en porcentaje. "Zero-shot base" es `timm/PE-Core-B-16` sin afinar, mismo protocolo.

| Dataset | Zero-shot base | Este modelo | Cambio |
|---|---:|---:|---:|
| Alexandria (vídeo de campus, held out) | 76,0 | 82,2 | +6,2 |
| GroOT-MOT17 combined (held out) | 27,0 | 29,9 | +2,9 |
| GroOT-MOT17 appearance (held out) | 23,8 | 28,2 | +4,4 |
| RSTPReid test | 33,5 | 52,4 | +18,9 |
| ICFG-PEDES test | 19,7 | 34,6 | +14,9 |
| TVPReid PRID | 34,5 | 56,3 | +21,8 |
| TVPReid iLIDS | 19,3 | 39,3 | +20,0 |
| TVPReid Duke | 14,5 | 37,6 | +23,1 |

Rendimiento de las variantes cuantizadas del tower de visión (texto en FP16), Rank-1 medido con el propio fichero ONNX en ONNX Runtime:

| Fichero | Tamano | Alexandria R1 | GroOT R1 | RSTPReid R1 | ORT GPU ms/frame (T4) | ORT CPU ms/frame (4 nucleos) |
|---|---:|---:|---:|---:|---:|---:|
| FP32 `onnx/vision_fp32.onnx` (referencia) | 360 MB | 82,2 | 29,9 | 52,4 | 11,1 | 222 |
| INT8 PTQ `quantized/vision_int8_ptq.onnx` | 94 MB | 83,7 | 32,6 | 52,9 | 12,3 | 169 |

El resto de variantes INT8 QAT e INT4 están mencionadas en la model card pero sus cifras no aparecen en la información disponible.

Coste de despliegue medido en Kaggle Tesla T4:

| Paso | Coste |
|---|---:|
| Torre de visión, PyTorch FP16 (batch 32) | 2,62 ms / fotograma |
| Torre de visión, PyTorch FP16 + torch.compile | 2,11 ms / fotograma |
| Torre de visión, ONNX Runtime CUDA FP32 | 10,48 ms / fotograma |
| Consulta de texto, PyTorch FP16 (batch 1) | 12,1 ms |
| Búsqueda exacta top-10 sobre 1M vectores (GPU FP16) | 11,5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero FP16 pesa 854 MB, por lo que la inferencia en FP16 ocupa aproximadamente 1,5-2 GB de VRAM sumando activaciones con batches moderados; el ONNX FP32 (360 MB) ronda 1 GB; las variantes INT8 (94 MB) caben en menos de 1 GB.
- GPU recomendadas: Tesla T4 (usada en las mediciones del autor), cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) para FP16; A100/H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU con las variantes INT8 ONNX (169 ms/fotograma en 4 núcleos).
- Opciones de despliegue: PyTorch con `open_clip` y safetensors; ONNX Runtime (CUDA y CPU); `torch.compile` reduce el coste de 2,62 a 2,11 ms/fotograma en T4. No hay soporte GGUF ni llama.cpp porque no es un modelo generativo.
- Latencia y throughput: 2,11-2,62 ms/fotograma en T4 con PyTorch FP16 (batch 32); 12,1 ms por consulta de texto en batch 1; 11,5 ms para búsqueda top-10 sobre 1M vectores en GPU FP16. En ONNX Runtime CUDA FP32 la torre de visión tarda 10,48-11,1 ms/fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Embedding | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-B/16 person-text-retrieval (este) | ViT-B/16, embedding 1024 | no disponible / 1024 dims | Alexandria 82,2; RSTPReid 52,4; TVPReid Duke 37,6 | research-only | Hugging Face |
| timm/PE-Core-B-16 (base) | ViT-B/16, embedding 1024 | no disponible / 1024 dims | Alexandria 76,0; RSTPReid 33,5; TVPReid Duke 14,5 | según timm/PE-Core-B-16 | Hugging Face |
| Otros afinados SHAWAF (dos variantes adicionales) | no disponible | no disponible | no disponible | research-only | Hugging Face (mencionados en la model card) |

No se dispone de datos de benchmarks de otros modelos de recuperación texto-persona (como CLIP vanilla, SigLIP o modelos ReID específicos) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio estudio SHAWAF.

## Limitaciones y advertencias

- Licencia estrictamente research-only: no está permitido el uso comercial sin autorización expresa del autor; cualquier despliegue en producción requiere revisión legal.
- Sesgos conocidos: el entrenamiento se basa en datasets de ReID en inglés (CUHK-PEDES, ICFG-PEDES, RSTPReid, TVPReid) con sesgos demográficos y de vestimenta propios de esas colecciones; las descripciones en otros idiomas no están garantizadas.
- Riesgo de degradación fuera de dominio: en GroOT-MOT17 (vídeo real held out) la mejora es modesta (+2,9 a +4,4 puntos) y los valores absolutos son bajos (28-30 % Rank-1), lo que indica que el modelo no es fiable en escenarios muy distintos al de entrenamiento.
- Limitaciones de contexto: es un modelo de embeddings, no generativo; no admite instrucciones complejas ni razonamiento multi-paso, y la longitud de la consulta textual está limitada por el tokenizador CLIP.
- El head temporal experimental (`temporal_head.pt`) mejora en TVPReid pero empeora en el resto de conjuntos, por lo que el autor no lo recomienda.
- La cuantización INT8 PTQ mantiene o mejora el Rank-1 en los tres conjuntos medidos, pero las variantes INT4 y QAT no tienen cifras publicadas en la información disponible; conviene validarlas antes de usarlas en producción.
- El modelo no incluye detección de personas: requiere un pipeline externo de detección y tracking que genere los recortes y tracklets de entrada.
- Los pesos publicados son un blend WiSE-FT (α = 0,5), no el checkpoint afinado puro; si se necesita el máximo rendimiento en dominio, habría que evaluar `best.pt` con el código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval
- Modelo base: https://huggingface.co/timm/PE-Core-B-16
- Repositorio GitHub del benchmark SHAWAF: https://github.com/BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-
- Sitio de resultados: https://bassat-bassat.github.io/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-/site/
