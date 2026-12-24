# chengli-thu/zhihuman-AI-text-detect-0.7

## Resumen

ZhiHuman AI Text Detector 0.7 es un modelo de clasificación de texto especializado en detectar contenido generado por IA, desarrollado por el usuario chengli-thu. Se construye mediante fine-tuning del encoder multilingüe Laya (convaiinnovations/laya-multilingual) y se distribuye en FP16 para inferencia, con versiones en safetensors orientadas a la detección de texto humano frente a texto sintético en chino y en inglés.

El modelo adopta una arquitectura de "tres cabezas" (three-head) que devuelve simultáneamente una probabilidad de documento, probabilidades y offsets por token y una máscara de segmentación que permite localizar tramos generados por IA dentro de textos mixtos. Está pensado para escenarios de moderación, verificación editorial y detección de contenido sintético, e incluye un modo específico para subtítulos de Bilibili y otro para texto estándar en chino.

La versión 0.7 corresponde al checkpoint denominado "026 epoch 3", seleccionado entre tres candidatos con una puntuación de validación congelada de 0,9828. Su relevancia radica en que reporta métricas muy altas (AUROC de 0,9977 a 1,0 en varios conjuntos de prueba) y ofrece una API de inferencia (ThreeHeadDetector) con umbrales calibrados y preempaquetados, aunque con varias advertencias explícitas sobre el alcance de la evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: convaiinnovations/laya-multilingual) con cabeza triple de detección |
| Parámetros totales | no disponible (el autor no publica el recuento; alcance no verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (almacenamiento e inferencia CUDA por defecto); FP32 en CPU |
| Idiomas soportados | Chino (zh) e inglés (en); modo específico de subtítulos en chino (zh_subtitle) |
| Licencia | no disponible en la model card; hereda Apache-2.0 del modelo base Laya cuando está disponible (no se establecen derechos sobre el código o los datos del proyecto) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder Laya multilingüe (convaiinnovations/laya-multilingual) y le añade una cabeza triple que produce: probabilidad de que el documento sea generado por IA, probabilidad y offset por token, y una máscara de segmentación que identifica qué tokens pertenecen a tramos sintéticos. Los offsets se ofrecen tanto en puntos de código Unicode como en UTF-16, y cada token analizado se etiqueta con 1 (por encima del umbral de segmentación), 0 (por debajo) o null (no analizado).

El entrenamiento se realizó con la denominada receta "026", de la que se libera el epoch 3 por ser el mejor candidato en validación congelada (puntuación 0,9828). La división de entrenamiento excluyó explícitamente 615 grupos con solapamiento exacto de texto de los conjuntos de entrenamiento, validación y calibración. No se detallan en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Se fijan umbrales congelados: probabilidad de documento 0,0724, segmentación por token 0,71, presencia de IA en texto mixto 0,05 y umbral de visualización 0,71.

## Capacidades

- Clasificación de documentos de texto generado por IA frente a humano, con probabilidad de documento y decisión binaria.
- Localización por token de los tramos generados por IA (segmentación y offsets Unicode/UTF-16).
- Detección de contenido sintético en textos mixtos (mezcla humano/IA) mediante el umbral de presencia de IA.
- Modos de inferencia diferenciados: texto chino estándar (zh), subtítulos chinos incluyendo Bilibili (zh_subtitle) y texto en inglés (en).
- Cálculo de proporción estimada de IA y cobertura de entrada analizada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni comportamiento agéntico: es un modelo discriminativo.

## Casos de uso

- Moderación de contenido en plataformas: clasificar automáticamente entradas de usuarios y priorizar las que presenten alta probabilidad de generación por IA gracias a la decisión binaria con umbral calibrado.
- Detección de artículos generados por IA en medios y editoriales: el modelo puede analizar piezas en chino e inglés y devolver una probabilidad de documento, útil como filtro previo en revisión editorial.
- Análisis de subtítulos en Bilibili: el modo zh_subtitle específico procesa subtítulos chinos y permite estimar la proporción de texto sintético en transcripciones de vídeo.
- Enforcement de normas en comunidades tipo Zhihu: la aplicación de umbrales con FPR baja (0,0023 en Bilibili según el modelo) reduce falsos positivos al marcar contenido sospechoso.
- Investigación en detección de texto sintético: la salida por token con máscara y offsets permite construir evaluaciones a nivel de token y estudiar fenómenos de texto mixto.
- Auditoría de contenido en producto: la API `ThreeHeadDetector` devuelve cobertura de entrada y offsets en Unicode y UTF-16, facilitando resaltar fragmentos sospechosos en interfaces de revisión.
- Monitorización de reseñas y comentarios en inglés y chino: el modelo puede integrarse como servicio de clasificación de texto para detectar spam generado automáticamente.

## Benchmarks y rendimiento

Evaluación del paquete FP16 liberado sobre las vistas de test congeladas "025-v1-20261215":

| Conjunto de prueba | Muestras (humano / IA) | AUROC | AP |
|---|---:|---:|---:|
| Zhihu split 0, texto puro | 9.997 (5.000 / 4.997) | 0,9977 | 0,9981 |
| Zhihu hard-negative v1 | 8.000 (4.000 / 4.000) | 0,9991 | 0,9986 |
| Novel hard-negative v1 | 6.000 (3.000 / 3.000) | 1,0000 | 1,0000 |
| Subtítulos chinos Bilibili | 10.338 (3.000 / 7.338) | 0,9998 | 0,9998 |

Métricas adicionales al umbral de documento 0,0724: FPR humano en Bilibili 0,0023 y recall de IA 0,9969.

Sobre la vista congelada del proyecto C-HAT (60.018 filas, 43.984 textos únicos, 11 condiciones):

| Métrica | Valor |
|---|---|
| AUROC macro (ponderación igual) | 0,9399 |
| AP macro | 0,9670 |
| Accuracy | 0,9191 |
| F1 de IA | 0,9479 |
| Macro-F1 | 0,8830 |
| FPR humano | 0,0187 |
| Recall de IA | 0,9049 |

El autor advierte de que C-HAT no es un holdout plenamente independiente: los resultados C-HAT del 026 existían antes de confirmar el epoch 3 para publicación, por lo que la selección del checkpoint pudo estar informada por ellos. No se informan métricas a nivel de oración ni matrices de transferencia entre condiciones.

## Requisitos de hardware

- No disponible: el autor no publica el número de parámetros, y el tamaño del repositorio es de 1,9 GB (incluye pesos, configuración, tokenizador y código de inferencia).
- Inferencia CUDA en FP16 por defecto; en CPU el modelo usa FP32 por defecto.
- GPU recomendadas: no disponibles de forma explícita; por tamaño del repositorio (1,9 GB en FP16) cabe previsiblemente en GPU consumer (p. ej. RTX 4090), pero esto no está confirmado por el autor.
- Opciones de despliegue: el paquete incluye `predict.py` con la clase `ThreeHeadDetector.from_pretrained(".")` y un CLI de ejemplo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Evaluación | Licencia |
|---|---|---|---|---|
| ZhiHuman AI Text Detector 0.7 | Detector IA texto (encoder Laya + triple cabeza) | zh, en | AUROC 0,94–1,00 según conjunto | no disponible (base Apache-2.0) |
| convaiinnovations/laya-multilingual | Encoder multilingüe base | multilingüe | no disponible en esta ficha | Apache-2.0 |
| Otros detectores de texto IA (p. ej. clasificadores tipo RoBERTa) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas numéricas frente a otros detectores; la única referencia directa es el modelo base Laya.

## Limitaciones y advertencias

- Los resultados C-HAT no deben tratarse como holdout independiente: la selección del checkpoint pudo estar informada por métricas C-HAT previas.
- Un audit previo registra exposición histórica de 1.013 de 1.015 grupos fuente C-HAT en el linaje 023 Laya; no se pudieron recalcular resultados en dos grupos por falta de IDs.
- No se informan métricas a nivel de oración ni matrices de transferencia entre condiciones porque faltaban etiquetas verificadas y modelos por condición entrenados por separado.
- No se ha verificado que la división C-HAT usada coincida con la del paper original (no estaban disponibles los IDs de miembros de test de los autores).
- Sesgos concretos no documentados; el modelo se centra en chino e inglés y no cubre otros idiomas.
- Riesgo de alucinación no aplica por ser un modelo discriminativo, pero sí el riesgo de falsos positivos/negativos en estilos de escritura no representados en el entrenamiento.
- Licencia del proyecto no disponible en la model card; la licencia Apache-2.0 del modelo Laya no establece por sí sola derechos sobre el código o los datos del proyecto.
- En producción conviene recalibrar los umbrales (documento 0,0724, token 0,71) para el dominio concreto de cada aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/zhihuman-AI-text-detect-0.7
- ModelScope: https://modelscope.cn/models/LuoTuo2023/zhihuman-AI-text-detect-0.7
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
