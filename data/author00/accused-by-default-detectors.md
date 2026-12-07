# author00/accused-by-default-detectors

## Resumen

`author00/accused-by-default-detectors` es un paquete de investigación que reúne cuatro detectores de texto generado por IA evaluados en el artículo "Accused by Default: Choosing AI-Text Detectors When False Accusations, Cost and Explanations Matter". No es un modelo generativo ni un detector listo para producción: es un artefacto reproducible para estudiar el compromiso entre exactitud, coste computacional, explicabilidad y tasa de falsas acusaciones. El autor lo publica bajo licencia MIT y lo etiqueta explícitamente como uso exclusivo de investigación.

El paquete contiene tres clasificadores clásicos sobre características TF-IDF (regresión logística, SVM lineal y XGBoost), una variante de regresión logística sin palabras funcionales del inglés ("content-only") y un `distilbert-base-uncased` afinado para detección de texto IA en formato safetensors. La regresión logística sobre TF-IDF es la que el artículo selecciona mediante TOPSIS, mientras que DistilBERT, pese a ser el más sensible, queda último en el ranking multicriterio.

La relevancia del recurso es metodológica: demuestra que la tasa de falsas acusaciones depende del umbral elegido y no tanto del modelo, que los detectores se degradan drásticamente en dominios no vistos (hasta un 77 % de falsas acusaciones sobre abstracts de arXiv) y que reajustar el umbral con tan solo 20 textos humanos del nuevo dominio devuelve la tasa al 5 % aproximadamente. Los datos de entrenamiento no se distribuyen; deben reconstruirse con el código del repositorio de GitHub a partir del benchmark RAID.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cuatro detectores: regresión logística, SVM lineal y XGBoost sobre TF-IDF; DistilBERT afinado (transformer encoder de 6 capas) |
| Parámetros totales | DistilBERT: aproximadamente 66 millones (no confirmado en la información disponible); los modelos TF-IDF no son neuronales |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 200 palabras por texto en el entrenamiento (límite práctico del estudio); DistilBERT admite hasta 512 tokens |
| Tipos de cuantización | No disponible (los `.joblib` no se cuantizan; safetensors de DistilBERT en precisión original) |
| Idiomas soportados | Inglés (textos de RAID en inglés; no se declaran otros idiomas) |
| Licencia | MIT (pesos y código); los datos RAID tienen sus propios términos |
| Formato de pesos | `.joblib` (pickles de scikit-learn) y `.safetensors` (DistilBERT) |

## Arquitectura y entrenamiento

El componente neuronal es un `distilbert-base-uncased` afinado como clasificador binario de secuencias (texto humano frente a texto IA), con pesos en safetensors y sin riesgo de ejecución de código al cargarse. Los otros tres detectores son pipelines de scikit-learn que vectorizan con TF-IDF y aplican regresión logística, SVM lineal o XGBoost; la variante "content-only" elimina las stop words inglesas para forzar que las explicaciones apunten a palabras de contenido. El artículo mide también la fidelidad y estabilidad de explicaciones LIME, donde DistilBERT resulta el menos fiable.

El entrenamiento usa 3.000 textos muestreados del split de train de RAID (sin ataques): un texto humano y una generación IA por documento fuente, con 6 generadores de chat y 8 dominios, normalizados y recortados a 200 palabras. La partición es 1.920/480/600 agrupada por documento fuente. DistilBERT corresponde a la semilla 42; las semillas 43 y 44 se entrenaron solo para medir ruido de semilla y no se incluyen. El entorno de referencia es scikit-learn 1.6.1, xgboost 2.1.4 y transformers 4.57.6.

## Capacidades

- Clasificación binaria de texto: devuelve la probabilidad de que un texto de aproximadamente 200 palabras esté escrito por IA.
- Detección multigenerador: entrenado con 6 generadores de chat distintos sobre 8 dominios de RAID.
- Explicabilidad: los modelos TF-IDF permiten inspeccionar pesos por término; el artículo evalúa explicaciones LIME para todos.
- Selección multicriterio reproducible: incluye `selected.json` con el detector elegido y los pesos de criterios (TOPSIS y fuzzy TOPSIS, con análisis SMAA-2).
- Ajuste de umbral: los pipelines aceptan umbrales personalizados sobre texto humano del dominio de destino.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible (entrenado solo con textos en inglés).

## Casos de uso

- Estudio académico de detección de texto IA: replicar los experimentos del artículo con la partición y el código publicados, comparando exactitud, coste y explicabilidad entre detectores.
- Análisis de falsas acusaciones: calibrar umbrales sobre texto humano propio y medir la tasa de falsos positivos antes de cualquier uso, tal como recomienda el autor.
- Evaluación de explicabilidad: comparar la fidelidad y estabilidad de explicaciones LIME entre un transformer y modelos lineales sobre TF-IDF.
- Adaptación a dominio: reajustar el umbral con 20 textos humanos del nuevo dominio (por ejemplo, abstracts científicos) y verificar la recuperación de la tasa de falsas acusaciones al 5 %.
- Docencia en ética de IA: ilustrar por qué la exactitud global no basta y cómo un criterio multicriterio (coste, latencia, explicabilidad) cambia la elección del modelo.
- Referencia de línea base: usar la regresión logística TF-IDF como baseline ligera y rápida frente a alternativas neuronales en experimentos de detección.

## Benchmarks y rendimiento

Resultados del artículo sobre RAID (textos de 200 palabras), según la model card:

| Métrica | DistilBERT | Modelos clásicos (rango) |
|---|---|---|
| Detección de texto IA con umbral 0,5 | 98,3 % | No disponible |
| Falsas acusaciones con umbral 0,5 | 18,0 % | 4,7–6,7 % |
| Sensibilidad con umbral fijado al 5 % de falsas acusaciones | 92,7 % | 61–85 % |
| AUROC (umbral ajustado al 5 %) | 0,987 | No disponible |
| Falsas acusaciones en dominio no visto (arXiv) | Hasta 77 % (todos los detectores) | Hasta 77 % |
| Falsas acusaciones tras reajustar umbral con 20 textos | Aproximadamente 5 % | Aproximadamente 5 % |
| Latencia relativa | Aproximadamente 80× más lento | Línea base |
| Tamaño relativo | 288× mayor | Línea base |
| Latencia de explicación | 220× más lenta | Línea base |

El ranking TOPSIS y fuzzy TOPSIS sitúa a DistilBERT en último lugar; la regresión logística queda primera en el 85 % de las extracciones SMAA-2.

## Requisitos de hardware

- Los pipelines `.joblib` (TF-IDF) se ejecutan en CPU sin GPU, con huella de memoria muy inferior a 1 GB.
- DistilBERT (aproximadamente 66 millones de parámetros) requiere del orden de 250-300 MB en FP32 y cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso en CPU para inferencia por lotes.
- Despliegue de los clásicos: scikit-learn 1.6.1 y joblib; conviene fijar versiones porque otras pueden no cargar los pickles.
- Despliegue de DistilBERT: transformers 4.57.6, con opciones como PyTorch nativo, TGI o vLLM; también es viable exportarlo a ONNX.
- Latencia y throughput: no disponibles en cifras absolutas; el artículo solo publica ratios relativos (80× y 220× frente a los clásicos).
- Advertencia de seguridad: los `.joblib` son pickles de Python y pueden ejecutar código al cargarse; los safetensors no presentan ese riesgo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regresión logística TF-IDF (este paquete) | No neuronal | 200 palabras de entrenamiento | Clásico, explicable | MIT | Hugging Face |
| DistilBERT afinado (este paquete) | Aproximadamente 66 M | 512 tokens | Transformer encoder | MIT | Hugging Face |
| Detectores RAID de referencia (Dugan et al., 2024) | Variable | Variable | Benchmark comparativo | Términos propios de RAID | Benchmark público |
| Detectores comerciales de texto IA | No disponible | No disponible | Caja negra | Propietaria | APIs comerciales |

No se dispone de comparaciones numéricas con otros detectores concretos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "no usar para juzgar a personas reales"; con el umbral por defecto el detector más exacto acusa falsamente al 18 % de autores humanos.
- Datos de entrenamiento pequeños (3.000 textos) y textos cortos (200 palabras); los resultados pueden no transferirse a otras longitudes, generadores o idiomas.
- Degradación severa en dominios no vistos: hasta un 77 % de falsas acusaciones sobre abstracts de arXiv sin reajuste de umbral.
- Construido para un estudio de decisión multicriterio, no como detector de producción.
- Solo inglés; no se declaran otros idiomas.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de clasificación errónea sistemática por dominio, longitud o generador.
- Sesgos: el entrenamiento con 6 generadores y 8 dominios de RAID puede no representar otros estilos de escritura humana.
- Licencia MIT para código y pesos, pero los datos RAID tienen términos propios y requieren citar a Dugan et al. (2024).
- Los `.joblib` son pickles ejecutables: cargarlos solo desde fuentes de confianza.
- Fijar versiones de scikit-learn, xgboost y transformers; otras versiones pueden no cargar los pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/author00/accused-by-default-detectors
- Repositorio del artículo (código, datos, PDFs ACM e IEEE): https://github.com/Sejuty/accused-by-default
- Benchmark RAID (Dugan et al., ACL 2024): https://arxiv.org/abs/2405.07940
- DistilBERT base: https://huggingface.co/distilbert/distilbert-base-uncased
