# markitantov/TOMAR

## Resumen

TOMAR (Text-Oriented Multimodal Ambivalence Recognition Approach) es un sistema multimodal de reconocimiento de ambivalencia y hesitación (AH) desarrollado por Maxim Markitantov y colaboradores, presentado en el taller 11th ABAW de ECCV 2026. El modelo clasifica vídeos en dos clases (ausencia o presencia de AH) combinando cuatro modalidades: texto, audio, rostro y escena, con el texto como modalidad ancla y el resto aportando residuos ponderados mediante puertas aprendidas (Text Residual Fusion).

La arquitectura no es un transformer generativo, sino un pipeline discriminativo compuesto por varios backbones especializados: RoBERTa ajustado para texto, Wav2Vec2-Large-Robust con un modelo temporal BiMamba para audio, YOLOv8-Face más Emo-AffectNet con un transformer temporal para rostro, y VideoMAEv2-Base con Mamba para escena. El repositorio ocupa 0,6 GB y se distribuye bajo licencia MIT en formato PyTorch (checkpoints .pt/.pth y pesos safetensors para RoBERTa).

Es relevante porque aborda una tarea afectiva poco cubierta (detección de ambivalencia/hesitación en vídeo) con un enfoque de fusión ligero y eficiente, y porque su combinación de Mamba/SSM con backbones preentrenados ofrece una alternativa de bajo coste computacional frente a modelos multimodales de gran escala. Quedó en segundo puesto en la Private Test del 11th ABAW Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal discriminativo: RoBERTa (texto) + Wav2Vec2-Large-Robust/BiMamba (audio) + YOLOv8-Face/Emo-AffectNet/Transformer (rostro) + VideoMAEv2-Base/Mamba (escena) + Text Residual Fusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision original; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, .pth) y safetensors (solo RoBERTa de texto) |

## Arquitectura y entrenamiento

TOMAR es un sistema de clasificación binaria vídeo-nivel construido sobre cuatro ramas de extracción de características con modelos temporales específicos. La rama de audio usa características Wav2Vec2-Large-Robust procesadas por un BiMamba; la de rostro detecta caras con YOLOv8-Face, extrae características con Emo-AffectNet y las pasa por un transformer secuencia-a-uno; la de escena usa VideoMAEv2-Base seguido de un Mamba SSM; y la de texto emplea un RoBERTa ajustado (con capas congeladas, layers=4, según la tabla de ablación). La fusión final, Text Residual Fusion, toma el texto como ancla y suma contribuciones residuales con puertas aprendidas de audio, rostro y escena; el autor advierte que las magnitudes de las puertas no deben interpretarse como puntuaciones directas de importancia de modalidad.

El entrenamiento se realizó sobre el corpus BAH (Behavioural Ambivalence/Hesitancy) del 11th ABAW Challenge: 1.427 vídeos de 300 participantes, 10,60 horas totales, con anotaciones a nivel de vídeo y de fotograma, límites temporales de episodios AH, regiones faciales alineadas, transcripciones de habla con marcas de tiempo y metadatos de participantes. La evaluación usa Macro F1-score a nivel de vídeo. En la tabla de ablación se emplean regularizaciones como flow matching (FM), label smoothing (LS) y temporal smoothing (TS). No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO, algo esperable en un modelo discriminativo.

## Capacidades

- Clasificación binaria vídeo-nivel de presencia o ausencia de ambivalencia/hesitación (AH).
- Procesamiento conjunto de cuatro modalidades: texto (transcripción), audio, rostro y escena.
- Extracción de características temporales sobre secuencias de vídeo mediante BiMamba, Mamba SSM y transformer.
- Detección y alineación facial con YOLOv8-Face y extracción de rasgos afectivos con Emo-AffectNet.
- Fusión multimodal con el texto como ancla y residuos ponderados por puertas aprendidas.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo discriminativo, no un LLM.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de entrevistas y declaraciones: detectar automáticamente episodios de hesitación o ambivalencia en vídeos de entrevistas o testimonios, usando la transcripción y el audio para localizar momentos de duda.
- Investigación en computación afectiva: servir como línea base reproducible (licencia MIT, pesos abiertos) para experimentos de reconocimiento de ambivalencia sobre el corpus BAH u otros similares.
- Moderación y análisis de contenido en plataformas: identificar patrones de hesitación en vídeos de usuarios para estudios de comportamiento o calidad de contenido.
- Evaluación de interacciones en atención al cliente grabadas: analizar llamadas o videollamadas para medir indicadores de duda del cliente en estudios de experiencia.
- Sistemas de apoyo a la decisión en psicología o recursos humanos: señalizar fragmentos de vídeo con posible ambivalencia para revisión humana, nunca como diagnóstico automático.
- Investigación en fusión multimodal: reutilizar el esquema Text Residual Fusion y los checkpoints por modalidad para comparar estrategias de fusión (ancla textual frente a fusión temprana/tardía).
- Detección de rostro y emoción en pipelines de vídeo: reutilizar YOLOv8-Face y Emo-AffectNet como componentes independientes en otros sistemas afectivos.

## Benchmarks y rendimiento

Resultados de Macro F1-score (%) del modelo y de sus ablaciones por modalidad, según la model card:

| ID | Modalidad | Características | Modelo temporal | Regularización | Dev | Public Test | Media Dev/Public | Private Test |
|---:|---|---|---|---|---:|---:|---:|---:|
| 1 | Audio | Wav2Vec2 | Bi-Mamba | TS | 70,19 | 69,28 | 69,74 | — |
| 2 | Rostro | EmoAffectNet | Transformer | FM | 64,07 | 61,27 | 62,67 | — |
| 3 | Escena | VideoMAE-v2 base | MambaSSM | LS | 61,07 | 61,18 | 61,12 | — |
| 4 | Texto | RoBERTa-GoEmotions (freeze layers=4) | — | — | 72,55 | 72,10 | 72,33 | 74,21 |
| 5 | Texto, Audio, Rostro, Escena | IDs 1, 2, 3 y 4 | Text Residual Fusion | LS | 76,13 | 74,14 | 75,14 | 78,24 |

Comparativa interna texto solo frente a modelo completo:

| Enfoque | Dev | Public Test | Media | Private Test |
|---|---:|---:|---:|---:|
| TOMAR text-only | 72,55 | 72,10 | 72,33 | 74,21 |
| TOMAR full | 76,13 | 74,14 | 75,14 | 78,24 |

El enfoque quedó en segundo puesto en la Private Test del 11th ABAW Challenge.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,6 GB, por lo que la inferencia cabe con holgura en GPUs de consumo (estimación orientativa: menos de 8 GB en FP32 para los checkpoints, aunque la carga simultánea de Wav2Vec2-Large-Robust, VideoMAEv2-Base y RoBERTa puede requerir varios GB adicionales según el batch y la longitud de secuencia).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM (RTX 3060/4070/4090) para inferencia; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 o superiores; no hay datos oficiales de VRAM mínima.
- Opciones de despliegue: PyTorch nativo (los checkpoints son .pt/.pth y safetensors); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. La model card solo incluye la comparación interna entre TOMAR text-only y TOMAR full, y la posición (segundo puesto) en la Private Test del 11th ABAW Challenge frente al resto de participantes del challenge, cuyos nombres y resultados no se detallan.

| Modelo | Parámetros | Contexto | Rendimiento (Private Test MF1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TOMAR full | no disponible | no disponible | 78,24 | MIT | Hugging Face (abierto) |
| TOMAR text-only | no disponible | no disponible | 74,21 | MIT | Hugging Face (abierto) |
| Otros participantes ABAW 11th | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador binario específico de la tarea AH; no sirve para generación de texto ni para tareas generales de lenguaje.
- Entrenado y evaluado únicamente sobre el corpus BAH (1.427 vídeos, 300 participantes, 10,60 horas); la generalización a otros dominios, idiomas o culturas no está validada.
- Idiomas soportados no disponibles: el RoBERTa ajustado probablemente está orientado al inglés del corpus, pero no se confirma.
- Riesgo de sesgo por los datos de entrenamiento (participantes y contexto del challenge); no se documentan análisis de sesgo demográfico.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación de ambivalencia.
- Las puertas y magnitudes residuales de la fusión son cantidades internas y no deben interpretarse como importancia directa de cada modalidad.
- Licencia MIT: permite uso comercial, pero el modelo se presenta como herramienta de investigación; no debe usarse para diagnósticos psicológicos ni decisiones automatizadas de alto impacto sin validación adicional.
- Requiere el pipeline completo (detección facial, transcripción con marcas de tiempo, extracción de características de audio y vídeo) para funcionar como se describe; no hay pipeline de inferencia empaquetado en el repositorio.
- Sin cuantizaciones ni formatos optimizados publicados (no hay GGUF, ONNX ni TensorRT).

## Enlaces

- Hugging Face: https://huggingface.co/markitantov/TOMAR
- Paper (OpenReview, ECCV 2026 Workshops, 11th ABAW): https://openreview.net/pdf?id=mdHET3onT2
- Repositorio de checkpoints: https://huggingface.co/markitantov/TOMAR/tree/main
