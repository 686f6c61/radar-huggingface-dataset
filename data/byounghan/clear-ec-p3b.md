# Byounghan/clear-ec-p3b

## Resumen

CLEAR-EC Phase II (tier p3b) es un conjunto de checkpoints de un modelo de visión por computador orientado a imagen médica oftalmológica, concretamente a la microscopía especular del endotelio corneal. Lo desarrolla el equipo Lamda&Kim (autor del repositorio: Byounghan) para la competición CLEAR-EC Grand Challenge, Fase II. El modelo resuelve un problema de regresión múltiple: a partir de una única imagen de microscopía especular de 972 x 1296 píxeles y 8 bits, predice tres biomarcadores clínicos del endotelio corneal: la densidad celular (CD), el coeficiente de variación del área celular (CV) y la hexagonalidad (HEX).

El repositorio no contiene un modelo único con una arquitectura documentada de forma explícita, sino un árbol de 443 ficheros y 16,25 GB con checkpoints en los rutas relativas que espera el contenedor de evaluación de la competición. La información disponible menciona componentes tipo SAM (ficheros bajo `cpsam_models/`) y un backbone DINOv3 (ruta `experiments/lane_cd_20261108/arms/dinov3_b16_f99_s47`), aunque la model card no detalla la arquitectura completa ni el pipeline de inferencia, que reside en un repositorio privado de GitHub.

Es relevante ahora porque documenta resultados en un conjunto de test oculto de 1.000 imágenes con un error porcentual absoluto medio de 8,935, y porque ejemplifica un patrón habitual en investigación médica: pesos públicos, código privado y licencia restrictiva. No es un modelo de lenguaje ni un asistente conversacional; es un modelo de regresión sobre imágenes para un dominio clínico muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona componentes SAM en `cpsam_models/` y un backbone DINOv3 en una ruta de experimentos; no se documenta la arquitectura completa) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 972 x 1296 px, 8 bits) |
| Tipos de cuantizacion | No disponible; algunos checkpoints de regresión se almacenan en fp16 y se convierten a fp32 al cargar |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | other (uso exclusivamente de investigación; no apto para uso clínico) |
| Formato de pesos | No disponible de forma explícita; el repositorio contiene 443 ficheros de checkpoints y una lista `checkpoint_sha256.txt` con sha256, tamano y ruta de cada fichero |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma completa. Los indicios disponibles apuntan a una combinación de un segmentador basado en SAM (directorio `cpsam_models/`) y un backbone de extracción de características DINOv3 (variante `dinov3_b16_f99_s47`), sobre los que se añadirían cabezas de regresión para CD, CV y HEX. El repositorio contiene 443 ficheros y 16,25 GB, con checkpoints organizados en `cpsam_models/` y `experiments/`, y una lista de hashes sha256 para verificación de integridad.

En cuanto a datos, el modelo se entrenó con los datos de entrenamiento del reto CLEAR-EC y con el conjunto público de microscopía especular Topcon. La validación se realizó con cinco folds agrupados por donante (donor-grouped folds), lo que evita fuga de información entre imágenes del mismo donante. No se documenta el número de tokens ni el volumen exacto de imágenes, ni si hubo etapas de ajuste fino específicas más allá de los checkpoints de regresión. Algunos checkpoints de regresión se guardan en fp16 y se convierten a fp32 en tiempo de carga. Cinco ficheros de la ruta `experiments/lane_cd_20261108/arms/dinov3_b16_f99_s47` no son leídos por el modelo p3b y se conservan solo para que el árbol coincida con el archivo probado.

## Capacidades

- Regresión de densidad celular endotelial (CD) a partir de una imagen de microscopía especular.
- Regresión del coeficiente de variación del área celular (CV).
- Regresión de hexagonalidad (HEX).
- Procesamiento de imágenes de 972 x 1296 píxeles en 8 bits.
- Segmentación celular implícita mediante componentes tipo SAM (no documentada como salida explícita).
- Extracción de características con backbone DINOv3.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generación de texto ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del dominio de imagen especular corneal.

## Casos de uso

- Investigación en oftalmología: cálculo automatizado de CD, CV y HEX sobre imágenes de microscopía especular para estudios poblacionales o ensayos clínicos, con la ventaja de un error medio del 8,9 % en el test oculto.
- Validación de pipelines de análisis endotelial: comparar las predicciones del modelo con mediciones manuales o de otros software comerciales para auditar la concordancia.
- Cribado en investigación de banco de córneas: estimar parámetros endoteliales de forma rápida sobre lotes de imágenes antes de la evaluación por especialistas.
- Reproducibilidad de resultados: los checkpoints públicos con hashes sha256 permiten reproducir exactamente las métricas publicadas en el reto, útil para comparaciones metodológicas.
- Docencia y formación: generar estimaciones de referencia sobre casos de ejemplo para ilustrar la variabilidad de CV y HEX en imágenes reales.
- Desarrollo de herramientas de preprocesado: usar el backbone DINOv3 y los componentes SAM como extractores de características en nuevas tareas de imagen corneal, siempre bajo uso de investigación.
- Benchmarking interno: servir como línea base en competiciones o evaluaciones de modelos de análisis endotelial, dado que sus resultados en el test oculto están publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card (error porcentual absoluto medio, MAPE):

| Conjunto | Media | CD | CV | HEX |
|---|---:|---:|---:|---:|
| Out-of-fold, cinco folds agrupados por donante | 8,660 | 6,148 | 10,112 | 9,719 |
| Test oculto Fase II (1.000 imágenes) | 8,935 | 6,162 | 10,290 | 10,353 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 16,25 GB en disco, pero no se especifica el consumo de memoria en inferencia ni el tamano del modelo cargado.
- GPU recomendadas: no disponibles. El uso de un backbone DINOv3 y componentes SAM sugiere GPU con memoria suficiente para modelos de visión de tamano medio, pero no hay datos concretos.
- Compatibilidad con GPU de consumo: no confirmada; depende del pipeline del repositorio privado, no documentado.
- Opciones de despliegue: el contenedor de evaluación monta la carpeta en `/opt/ml/model` en modo solo lectura; el código y las instrucciones de ejecución están en el repositorio privado `leebyounghan/clear-ec-research`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de regresión endotelial corneal ni datos de rendimiento de alternativas. Como referencia cualitativa, existen soluciones comerciales de análisis de microscopía especular y modelos de segmentación celular de propósito general, pero no se dispone de métricas comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la licencia es "other" y la model card indica explícitamente que no es apta para uso clínico.
- Código de inferencia no público: el pipeline, el contenedor y las instrucciones residen en un repositorio privado de GitHub compartido solo con el equipo de evaluación del reto, lo que limita la reproducibilidad por terceros.
- Arquitectura y detalles de entrenamiento no documentados: no se especifican parámetros, composición exacta del dataset ni estrategia de ajuste, lo que dificulta evaluar sesgos y generalización.
- Dominio muy restringido: solo procesa imágenes de microscopía especular del endotelio corneal de 972 x 1296 px y 8 bits; no admite otras modalidades ni resoluciones sin adaptación.
- Riesgo de error en casos límite: un MAPE medio del 8,9 % implica errores individuales potencialmente mayores en imágenes de baja calidad, córneas patológicas o recuentos celulares extremos.
- Sesgo de datos: entrenado con los datos del reto CLEAR-EC y el conjunto público Topcon, por lo que puede no generalizar a otros equipos, poblaciones o protocolos de captura.
- Sin garantías de calibración clínica: las predicciones de CD, CV y HEX no han sido validadas frente a criterios diagnósticos y no deben usarse para decisiones médicas.
- Dependencia de conversión fp16 a fp32: algunos checkpoints se almacenan en fp16 y se convierten al cargar, lo que puede introducir diferencias numéricas menores si no se sigue el procedimiento documentado en el repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/Byounghan/clear-ec-p3b
- Repositorio de código (privado, solo equipo de evaluación): `leebyounghan/clear-ec-research`
- Lista de verificación de checkpoints: `checkpoint_sha256.txt` dentro del repositorio de Hugging Face
- CLEAR-EC Grand Challenge: no se proporciona URL en la información disponible.
