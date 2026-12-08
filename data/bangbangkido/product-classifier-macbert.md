# bangbangkido/Product-Classifier-MacBERT

## Resumen

Product-Classifier-MacBERT es un modelo de clasificación de texto en chino para títulos de productos de comercio electrónico, desarrollado por el usuario bangbangkido. Se trata de un ajuste fino completo del encoder `hfl/chinese-macbert-base` (arquitectura BERT con corrección de errores tipográficos tipo MacBERT) sobre un corpus de 88.448 títulos de producto etiquetados en 27 categorías. El modelo recibe un título y devuelve una distribución de probabilidad sobre las 27 clases, lo que permite enrutar automáticamente productos a taxonomías de catálogo.

El modelo resuelve un problema muy concreto de ingeniería de datos: la clasificación taxonómica a gran escala de listados de marketplace, donde la asignación manual de categorías es costosa y propensa a errores. Su ventana de entrada es muy corta (32 tokens, incluyendo tokens especiales), lo que refleja que el dominio de uso son títulos breves y no documentos largos. La relevancia actual radica en su tamaño contenido (aproximadamente 102 millones de parámetros, 409 MB en FP32), su licencia Apache-2.0 y la existencia de variantes cuantizadas (INT8 e INT4) que lo hacen desplegable en CPU.

No es un modelo generativo ni conversacional: es un clasificador discriminativo de un solo paso, sin capacidad de tool calling, razonamiento multi-paso ni generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MacBERT), con cabeza lineal de clasificación |
| Parametros totales | no disponible de forma explícita; el state_dict FP32 de 409.222.415 bytes corresponde a ~102 M parámetros (BERT-base chino) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens incluyendo tokens especiales; truncamiento del resto |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX), INT4 (ONNX, solo en ModelScope) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (pesos de ajuste fino y productos cuantizados); la del modelo base se rige por su propia página |
| Formato de pesos | `model.pt` (state_dict PyTorch), ONNX FP32/INT8/INT4 en repos hermanos |
| Numero de clases | 27 |
| Tamano del repositorio | 0,4 GB |
| Version | `20261028-170527-431825_seq32_bs512_lr2e-05_ep60_seed42_samplesall` |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-base con vocabulario chino y preentrenamiento MacBERT (MLM como corrección de errores, sustituyendo tokens por sinónimos similares en lugar de `[MASK]`). Sobre el encoder se añade una cabeza lineal de 27 salidas implementada en `modeling.py` como `BertTitleClassifier`. El modelo no se puede cargar con `AutoModelForSequenceClassification.from_pretrained()` ni con `pipeline()`, ya que usa una estructura personalizada; hay que instanciar la clase y cargar el `state_dict` manualmente.

El ajuste fino es de todos los parámetros, sobre 88.448 títulos de entrenamiento y 11.059 de validación en 27 clases. Se entrenó con AdamW (sin weight decay en bias y LayerNorm), AMP fp16, warmup del 10 % con decaimiento lineal, gradient clipping 1.0, label smoothing 0.05, ruido de tokens 0.05, dropout 0.2 en BERT y en la cabeza, y R-Drop con coeficiente 0.5. Se planificaron 60 épocas con early stopping de paciencia 8, seleccionando la mejor época (la 30) por Macro-F1 de validación. El entrenamiento se ejecutó en una RTX 4090 de 24 GB con torch 2.13.0+cu130. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación multietiqueta en sentido probabilístico: devuelve las 27 probabilidades por título, permitiendo umbrales de confianza y top-k.
- Clasificación de títulos de producto en chino con granularidad fina (27 categorías de comercio electrónico).
- Robustez ante errores tipográficos y variaciones léxicas gracias al preentrenamiento MacBERT.
- Inferencia en CPU o CUDA automática (usa CUDA si está disponible, si no CPU).
- Ejecución offline una vez descargado el repositorio completo.
- Calibración razonablemente buena: ECE de 0,0079 con 10 bins en validación, lo que permite usar las probabilidades como señal de confianza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.
- No es multilingüe: solo chino.

## Casos de uso

- Enrutamiento automático de catálogo en marketplaces: cada título nuevo se clasifica en una de las 27 categorías antes de la revisión humana, reduciendo el trabajo manual de etiquetado. El modelo es adecuado por su alta accuracy (95,37 %) y su bajo coste de inferencia.
- Detección de errores de categorización existentes: se reclasifican títulos ya publicados y se marcan discrepancias entre la categoría asignada y la predicha, usando el top-1 con umbral de confianza.
- Moderación y control de calidad de listados: títulos con confianza máxima por debajo de 0,5 se derivan a revisión manual, aprovechando la calibración del modelo (ECE 0,0079).
- Análisis de surtido y reporting: agregación de la distribución de categorías predichas sobre grandes volúmenes de títulos para informes de tendencias de producto.
- Preetiquetado para anotación humana: el modelo genera etiquetas iniciales que los anotadores corrigen, acelerando la construcción de datasets de catálogo.
- Despliegue en entornos con recursos limitados: la variante ONNX INT8 (152,8 MB) o INT4 (77,4 MB) permite servir el clasificador en CPU en servicios de bajo coste o en el borde, con pérdidas de accuracy de solo 0,21 y 0,05 puntos respectivamente.
- Filtrado previo en pipelines de búsqueda: clasificar títulos para restringir la búsqueda a la categoría correcta antes de aplicar un motor de recuperación.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación completo (11.059 ejemplos). El autor advierte que la validación se usó para early stopping y selección de modelo, por lo que no es un test independiente.

| Metrica | PT FP32 | ONNX INT8 | ONNX INT4 |
|---|---:|---:|---:|
| Accuracy | 0,9537 | 0,9516 | 0,9533 |
| Macro Precision | 0,9351 | no disponible | no disponible |
| Macro Recall | 0,9162 | no disponible | no disponible |
| Macro F1 | 0,9237 | 0,9172 | 0,9190 |
| Weighted F1 | 0,9536 | no disponible | no disponible |
| Loss | 0,2129 | no disponible | no disponible |
| ECE (10 bins) | 0,0079 | no disponible | no disponible |

Rendimiento por clase: las clases con más datos superan habitualmente F1 0,95; las de cola son peores (`汽车用品` F1 0,710, `运动` 0,812, `礼品` 0,819, `餐饮` 0,829). La validación está fuertemente desbalanceada: la clase menor tiene 127 ejemplos y la mayor 14.217. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia FP32: aproximadamente 0,5-1 GB incluyendo activaciones para lotes pequeños; el state_dict ocupa 409 MB.
- VRAM estimada para ONNX INT8: en torno a 150-300 MB; para INT4, en torno a 80-200 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090, A100 o H100 están sobredimensionadas para este modelo y solo se justifican por volumen de peticiones.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Despliegue: PyTorch nativo (script de ejemplo con `transformers` para el tokenizador y carga manual del `state_dict`), ONNX Runtime para las variantes cuantizadas. No se documenta soporte para vLLM, TGI ni llama.cpp, que no aplican a este tipo de clasificador.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (encoder de ~102 M de parámetros y secuencia de 32 tokens), se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (validacion propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Product-Classifier-MacBERT (este) | ~102 M | 32 tokens | 0,9537 | Apache-2.0 | Hugging Face, ModelScope |
| product-title-classifier-bert-base-chinese-v2 | ~102 M (BERT-base chino) | no disponible | no disponible | no disponible | ModelScope |
| product-title-classifier-minirbt-h288 | no disponible (MiniRBT, mas pequeno) | no disponible | no disponible | no disponible | ModelScope |

Las alternativas listadas son variantes del mismo autor con distinta base (BERT-base-chino y MiniRBT), por lo que la comparación de rendimiento entre ellas no está publicada en la información disponible. No se conocen clasificadores públicos comparables de terceros con métricas verificables en este dominio.

## Limitaciones y advertencias

- El modelo solo cubre 27 clases; las categorías `书籍`, `鲜花绿植` y `钟表配饰` se excluyeron por tener menos de 100 muestras y no se pueden predecir.
- No existe clase `其他` ni `desconocido`: cualquier entrada fuera de distribución se asignará a una de las 27 clases con total seguridad aparente. Es imprescindible aplicar un umbral de confianza (por ejemplo 0,5) y derivar a revisión humana.
- Rendimiento notablemente inferior en clases de cola (F1 0,710 en `汽车用品`), que requieren monitorización específica o reentrenamiento con más datos.
- Las métricas provienen del conjunto de validación usado para early stopping y selección de modelo, no de un test independiente; el rendimiento real en producción puede ser inferior.
- Solo admite chino y solo títulos de producto; no es adecuado para textos largos, descripciones, opiniones, otros idiomas ni entradas vacías.
- Ventana de 32 tokens: los títulos más largos se truncan y pueden perder información discriminativa.
- La licencia Apache-2.0 cubre los pesos de ajuste fino y las cuantizaciones, pero el uso del modelo base `hfl/chinese-macbert-base` queda sujeto a su propia licencia.
- El modelo requiere código personalizado (`modeling.py`) y no funciona con la API estándar de `transformers`; esto complica la integración y el mantenimiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de sobreconfianza en clasificaciones erróneas; la calibración medida (ECE 0,0079) mitiga pero no elimina este riesgo.
- El repositorio tiene muy poca tracción (28 descargas, 0 likes) y una única versión publicada, sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bangbangkido/Product-Classifier-MacBERT
- Variante ONNX INT8: https://huggingface.co/bangbangkido/Product-Classifier-MacBERT-ONNX-INT8
- ModelScope (FP32/INT8/INT4): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-chinese-macbert-base
- Baseline BERT-base-chinese v2 (ModelScope): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-bert-base-chinese-v2
- Version ligera MiniRBT h288 (ModelScope): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-minirbt-h288
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
