# google/glr-v4

## Resumen

GLR v4.0 (GNM Landmark Regressor) es un modelo de visión por computador desarrollado por Google que predice 729 puntos faciales 2D densos (663 de rostro y 66 de lengua, variante `dense_663_with_tongue`) junto con estimaciones de incertidumbre espacial por punto a partir de una única imagen RGB recortada de un rostro. Forma parte del ecosistema GNM (GNM v4.0), donde actúa como regresor de landmarks que alimenta el ajuste posterior de mallas 3D y el seguimiento de cabeza para avatares digitales y animación facial.

Técnicamente es una red Vision Transformer (ViT) que opera a resolución 448 × 448 con una cabeza de regresión de landmarks 2D densos, exportada en formato TFLite (fp32, batch estático de 1). Se distribuye en dos variantes: GLR-Small (ViT Edge XXS entrenado desde cero, ~33 MB) orientada a inferencia de baja latencia en CPU, y GLR-Large (ViT-L preentrenado con TIPSv2, ~1,59 GB) orientada a seguimiento de alta fidelidad y ajuste offline.

Su relevancia radica en que combina detección densa de landmarks con incertidumbre por punto (varianza isotrópica en píxeles), lo que permite filtrar o ponderar keypoints ocluidos o ambiguos en pipelines de captura de movimiento facial, telepresencia y VFX, con licencia Apache 2.0 y evaluación de equidad desglosada por género, edad, etnia y tono de piel Monk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de regresion de landmarks 2D densos |
| Parametros totales | no disponible (GLR-Small: ViT Edge XXS; GLR-Large: ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 448 × 448 × 3) |
| Tipos de cuantizacion | fp32 (unico formato exportado) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`model.tflite`) + `metadata.json` (~75 KB) |

Especificaciones adicionales de entrada/salida (firma `serving_default`):

| Direccion | Clave | Forma | Dtype | Descripcion |
|---|---|---|---|---|
| Entrada | `image` | `[1, 448, 448, 3]` | uint8 | Rostro RGB recortado, valores en [0, 255], batch estatico 1 |
| Salida | `landmarks_pixel` | `[1, 729, 2]` | float32 | Coordenadas (x, y) en pixeles del ROI, origen arriba-izquierda |
| Salida | `landmarks_variances` | `[1, 729, 1]` | float32 | Varianza isotropica positiva en pixeles^2; menor es mas confiable |

## Arquitectura y entrenamiento

GLR es una red ViT que procesa un recorte facial de 448 × 448 y regresa directamente 729 landmarks 2D densos junto con una varianza isotrópica por punto en espacio de píxeles. El recorte se define en el `metadata.json` con `expansion_factor` de 0,2 y padding constante; el mismo fichero incluye los índices de vértices GNM v4.0 correspondientes a los 729 puntos y 637 aristas de conectividad. La variante Small usa un backbone ViT Edge XXS entrenado desde cero; la variante Large usa un ViT-L preentrenado con TIPSv2.

El entrenamiento combina capturas de estudio multivista sincronizadas de participantes con consentimiento, de grupos demográficos diversos y con expresiones y rotaciones de cabeza variadas, junto con renders sintéticos fotorrealistas de cabezas que cubren identidades, peinados, ropa, accesorios (gafas, sombreros), expresiones, rotaciones e iluminación diversas. La evaluación se realizó sobre un conjunto balanceado multivista de 7.282 secuencias de vídeo de 149 sujetos (75 mujeres, 74 hombres), con verdad terreno 3D reconstruida multivista y proyectada a 2D. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un regresor de visión).

## Capacidades

- Regresión densa de 729 landmarks faciales 2D (663 de rostro y 66 de lengua) desde una imagen RGB recortada de 448 × 448.
- Estimación de incertidumbre espacial por punto (varianza isotrópica en píxeles^2), útil para filtrar keypoints ocluidos, borrosos o ambiguos.
- Predicción sobre imagen completa mediante `predict_from_image`, con extracción de ROI (`roi_from_box`) y predicción sobre múltiples ROIs (`predict_from_rois`), devolviendo coordenadas e incertidumbres en el espacio de la imagen completa.
- Integración con el modelo de cabeza GNM v4.0 para ajuste de malla 3D y seguimiento facial.
- Uso en vídeo: procesamiento fotograma a fotograma para seguimiento facial.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente de visión.

## Casos de uso

- Captura de movimiento facial para avatares en telepresencia: el modelo predice 729 landmarks con incertidumbre por punto sobre cada fotograma, lo que permite alimentar el ajuste de malla GNM v4.0 y reconstruir la expresión facial en tiempo real con la variante Small en CPU.
- Animación facial para VFX y postproducción: la variante Large (ViT-L TIPSv2) ofrece mayor fidelidad (MPPE 2D medio de 1,79-1,81 px frente a 2,36-2,40 px de la Small) y se usa en ajuste offline sobre secuencias de vídeo.
- Anotación automática de datasets de visión por computador: el modelo permite etiquetado por lotes de landmarks faciales 2D en investigación, con la incertidumbre como criterio de control de calidad.
- Filtrado consciente de la incertidumbre: en pipelines de seguimiento, las varianzas predichas permiten descartar o ponderar a la baja keypoints ocluidos (por ejemplo, por gafas, pelo o manos) antes del ajuste 3D.
- Seguimiento de lengua en aplicaciones de habla y rehabilitación: los 66 puntos de lengua incluidos en la variante `dense_663_with_tongue` permiten analizar articulación lingual en vídeo.
- Investigación en equidad y sesgo en visión artificial: el modelo publica métricas MPPE 2D desglosadas por género, edad, etnia y tono de piel Monk (MST 1-10) sobre 52.283 fotogramas, lo que facilita estudios comparativos.
- Integración en aplicaciones móviles o embebidas: el formato TFLite fp32 con batch estático 1 y la variante Small (~33 MB) permiten despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Evaluación con Mean Per-Point Error (MPPE 2D, en píxeles) a nivel de fotograma sobre 52.283 fotogramas de 7.282 secuencias (149 sujetos):

| Slice | GLR-Small (ViT Edge XXS) | GLR-Large (ViT-L TIPSv2) |
|---|---|---|
| Género (femenino vs. masculino) | 2,36 vs. 2,40 px | 1,79 vs. 1,81 px |
| Etnia × género (16 combinaciones) | datos truncados en la información disponible | datos truncados en la información disponible |
| Edad (13-19, 20-35, 36-55, 56+) | no disponible | no disponible |
| Etnia (8 categorías) | no disponible | no disponible |
| Monk Skin Tone (MST 1-10) | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) ni comparativas numéricas con otros regresores de landmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, GLR-Small (~33 MB en fp32) requiere menos de 1 GB y GLR-Large (~1,59 GB en fp32) aproximadamente 2-3 GB incluyendo activaciones a 448 × 448.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, GLR-Large es viable en GPUs consumer como RTX 4090 o RTX 3090, y GLR-Small está pensada para CPU y dispositivos con recursos limitados.
- Cabe en GPU consumer: sí, ambas variantes; GLR-Small incluso en CPU.
- Opciones de despliegue: TFLite (formato nativo exportado), con el paquete Python `gnm` (`LandmarkModel.from_remote`, `from_custom_dir`); descarga desde mirror HTTP, Hugging Face o Kaggle. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TFLite de visión).
- Latencia y throughput estimados: no disponible; la variante Small se describe como de baja latencia en CPU, sin cifras concretas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (por ejemplo, otros regresores de landmarks faciales densos como MediaPipe Face Mesh o redes de landmarks 2D/3D). La única comparativa interna disponible es entre las dos variantes del propio modelo:

| Variante | Backbone | Formato y tamaño aprox. | MPPE 2D (género F/M) | Uso recomendado |
|---|---|---|---|---|
| GLR-Small (`glr_head_small_v4_0`) | ViT Edge XXS (desde cero) | TFLite fp32 (~33 MB) | 2,36 / 2,40 px | Inferencia en CPU de baja latencia y recursos limitados |
| GLR-Large (`glr_head_large_v4_0`) | ViT-L (TIPSv2 preentrenado) | TFLite fp32 (~1,59 GB) | 1,79 / 1,81 px | Seguimiento de alta fidelidad y ajuste offline |

## Limitaciones y advertencias

- Espera un recorte de bounding box alrededor de un único rostro humano; no es un detector multi-persona ni funciona bien en escenas sin recorte.
- Uso fuera de alcance: reconocimiento facial, perfilado biométrico de identidad y vigilancia no están soportados; tampoco diagnóstico médico ni evaluación clínica.
- Riesgo de alucinación en el sentido de predicciones erróneas: los puntos fuera del encuadre pueden caer fuera del recorte; la incertidumbre por punto debe usarse para filtrar keypoints ocluidos o ambiguos.
- Solo se exporta en fp32 y batch estático 1; no hay versiones cuantizadas (int8/fp16) en la información disponible, lo que limita optimizaciones de despliegue.
- La evaluación de equidad está truncada en la información disponible: solo se publican métricas por género; los desgloses por edad, etnia y tono de piel Monk no están completos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales específicas del modelo.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo; cualquier uso en esos ámbitos queda fuera de su diseño.

## Enlaces

- Hugging Face: https://huggingface.co/google/glr-v4
- Repositorio GitHub de GNM: https://github.com/google/GNM
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
