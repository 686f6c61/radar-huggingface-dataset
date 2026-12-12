# hilmau/face-id-mbf-softmax

## Resumen

MobileFaceNet con cabeza Softmax es un modelo de verificación y reconocimiento facial desarrollado por el autor hilmau (usuario de Hugging Face) como trabajo práctico final del proyecto académico face-id. Se trata de una red convolucional ligera basada en la arquitectura MobileFaceNet, pensada para extraer embeddings faciales de 512 dimensiones a partir de recortes alineados de 112 × 112 píxeles. El modelo se entrenó sobre el conjunto CASIA-WebFace con semilla 0 y se seleccionó por el menor EER (Equal Error Rate) en la partición de validación por identidad.

El modelo no es un modelo generativo ni un LLM: es un extractor de embeddings para comparación de identidades faciales mediante similitud coseno tras normalización L2. Su relevancia es limitada y de carácter académico: se comparte como demostración para investigación, sin pipeline declarado en Hugging Face, sin licencia especificada y con cero descargas en el momento de la consulta. El repositorio tiene un tamaño de 0.0 GB y no incluye información sobre idiomas ni contexto (no aplica a esta tipología de modelo).

Por su tamaño reducido y su diseño para dispositivos con recursos limitados, encaja en escenarios de verificación facial en el borde (edge), pero su uso en producción requeriría validar la licencia, la procedencia de los datos y el cumplimiento normativo en materia de biometría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (CNN ligera para reconocimiento facial) con cabeza Softmax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Dimension de embedding | 512 |
| Tamano de entrada | 112 × 112 píxeles, RGB, alineado a 5 puntos, normalizado a [−1, 1] |
| Dataset de entrenamiento | CASIA-WebFace (train/validación por identidad); LFW como test reportado |
| Metrica de seleccion | Menor EER en validación por identidad de CASIA |
| SHA-256 del artefacto | `0a4b26bee9fd6093775d1529c47506062060b8a482c776b968c4285495ab3d02` |

## Arquitectura y entrenamiento

La arquitectura es MobileFaceNet, una red convolucional compacta diseñada especificamente para reconocimiento facial en dispositivos con recursos limitados. El modelo produce un vector de 512 dimensiones por cara; la verificación de un par se realiza aplicando normalización L2 a ambos embeddings y calculando la similitud coseno. La entrada debe ser una cara RGB alineada a cinco puntos y recortada a 112 × 112 píxeles, con píxeles normalizados al rango [−1, 1].

El entrenamiento se realizó sobre CASIA-WebFace con semilla 0, empleando una cabeza Softmax (según el nombre del modelo, `mbf-softmax`). La selección del checkpoint se hizo por el menor EER en la partición de validación por identidad de CASIA. Las evaluaciones reportadas usan LFW como conjunto de prueba. El autor indica que, para esta arquitectura, debe configurarse la variable `FR_ARCFACE_TORCH` tal como se describe en el README del proyecto, lo que sugiere que la configuración de inferencia depende de ese repositorio. No se especifican en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de recortes alineados de 112 × 112.
- Verificación facial 1:1 mediante similitud coseno tras normalización L2.
- Reconocimiento facial 1:N por comparación contra una galería de embeddings (implícito en la tarea, aunque no documentado explicitamente).
- Funciona como backbone de visión; no genera texto, no razona y no soporta tool calling ni agentes.
- No dispone de capacidades multilingües, de audio ni de modo thinking.
- No se documentan capacidades de detección o alineación facial: el modelo asume que la cara ya viene alineada y recortada.

## Casos de uso

- Verificación de identidad en control de acceso: comparar el embedding de una cara capturada en el momento con el embedding registrado previamente, aceptando o rechazando según un umbral de similitud coseno calibrado.
- Autenticación en aplicaciones móviles o embebidas: al ser una MobileFaceNet, el coste computacional es bajo y puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace apto para dispositivos con recursos limitados.
- Deduplicación de identidades en bases de datos de imágenes: generar embeddings de un conjunto de caras y agrupar por similitud coseno para detectar registros duplicados.
- Búsqueda de personas en galerías controladas: indexar embeddings y recuperar los más cercanos a una consulta para tareas de búsqueda 1:N en entornos con iluminación y pose acotadas.
- Prototipos de investigación en reconocimiento facial: servir como línea base reproducible (semilla 0, CASIA-WebFace, EER en validación) para comparar pérdidas o cabezas alternativas en trabajos académicos.
- Sistemas de asistencia en entornos de acceso restringido: integrar el extractor en un pipeline de captura-alineación-embedding-comparación para validar credenciales biométricas en instalaciones con conectividad limitada.
- Evaluación comparativa de pérdidas: el autor lo publica junto a resultados de pérdidas del proyecto, por lo que puede reutilizarse como referencia en experimentos que comparen Softmax frente a ArcFace u otras cabezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el modelo se seleccionó por el menor EER en la partición de validación por identidad de CASIA y que LFW se usó como conjunto de prueba en las evaluaciones reportadas, pero no se incluyen los valores concretos de EER, accuracy ni de otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tratarse de una MobileFaceNet, el consumo esperado es muy bajo (del orden de cientos de MB o menos, incluyendo overhead de framework).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada quedan sobredimensionadas para esta carga.
- Cabe en GPU de consumo: sí, con amplio margen; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (`best.pt`) con la función `load_backbone` del repositorio del proyecto. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hilmau/face-id-mbf-softmax | MobileFaceNet + Softmax | 512 | 112 × 112 | no disponible | Hugging Face (repo vacio en descargas) |
| InsightFace (ArcFace, buffalo_l) | ResNet/ MobileFaceNet + ArcFace | 512 | 112 × 112 | MIT (segun distribucion habitual) | ONNX, ampliamente desplegado |
| Facenet-PyTorch (InceptionResnetV1) | Inception-ResNet + Softmax/Triplet | 512 | 160 × 160 | MIT | PyTorch, muy extendido |

No se dispone de datos de benchmarks de este modelo para una comparacion cuantitativa con las alternativas. La comparacion se limita a caracteristicas estructurales y de disponibilidad; los datos de licencia y rendimiento de los modelos alternativos deben verificarse en sus fuentes oficiales.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial; el autor indica que los pesos se comparten para demostración académica e investigación.
- Entrenado exclusivamente con CASIA-WebFace, un dataset con sesgos demograficos conocidos; el rendimiento puede degradarse en grupos subrepresentados.
- Requiere preprocesado estricto: cara alineada a cinco puntos, recorte 112 × 112 y normalización a [−1, 1]; desviaciones de este pipeline degradan los embeddings.
- No se documentan umbrales de decisión ni curvas ROC/DET, por lo que la calibración del umbral de similitud coseno queda a cargo del usuario.
- Riesgo de falsos positivos y negativos en condiciones de pose, iluminación u oclusiones no representadas en el entrenamiento.
- La dependencia de `FR_ARCFACE_TORCH` y del repositorio del proyecto para cargar los pesos complica la reproducibilidad fuera de ese entorno.
- Uso biométrico sujeto a normativa de protección de datos (RGPD en la UE): requiere base legal, evaluación de impacto y consentimiento segun el caso.
- El repositorio aparece con 0 descargas y 0 likes; no hay evidencia de validacion externa ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hilmau/face-id-mbf-softmax
- Codigo y preprocesado del proyecto: https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d
- Resultados del proyecto (perdidas): https://github.com/hilelmshalom/face-id/tree/4135a1838cbbe1f3996537e7b4d64c87c26d546d/docs/resultados_perdidas.md
- Artefacto de W&B: https://wandb.ai/watch-wizards/face-recognition/artifacts/model/mbf-softmax-afin-s0/v0
- Dataset CASIA-WebFace en Hugging Face: https://huggingface.co/datasets/SaffalPoosh/casia_web_face
