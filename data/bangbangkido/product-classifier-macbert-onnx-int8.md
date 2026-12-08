# bangbangkido/Product-Classifier-MacBERT-ONNX-INT8

## Resumen
Product-Classifier-MacBERT-ONNX-INT8 es un clasificador de texto en chino para titulos de productos, distribuido como grafo ONNX cuantizado a INT8 para inferencia en CPU. Lo desarrolla el usuario bangbangkido y deriva por cuantizacion dinamica del modelo PyTorch Product-Classifier-MacBERT, a su vez un fine-tuning de hfl/chinese-macbert-base. Resuelve la asignacion de un titulo de producto a una de 27 categorias predefinidas, con una ventana de entrada fija de 32 tokens.

El modelo esta pensado para despliegues de bajo coste sin GPU: solo requiere ONNX Runtime, Tokenizers y NumPy, y el artefacto principal ocupa 152.770.306 bytes (unos 146 MB) frente a los 406.993.961 bytes del ONNX FP32, una reduccion del 62,46%. La precision medida en una submuestra de validacion de 2.000 ejemplos es del 93,20% en INT8 frente al 93,45% en FP32, con una tasa de coincidencia top-1 del 98,55%.

Es relevante por su perfil de eficiencia y por su empaquetado autocontenido: tokenizer, etiquetas y configuracion de inferencia viajan en el mismo repositorio, de modo que el reemplazo del grafo FP32 por el INT8 no exige cambios en el pipeline. Su alcance es deliberadamente estrecho: taxonomia cerrada de 27 clases, idioma chino y titulos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MacBERT-base), cabeza de clasificacion lineal |
| Parametros totales | no disponible (base MacBERT-base; el grafo INT8 pesa 152.770.306 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens fijos, incluidos tokens especiales; truncamiento de titulos mas largos |
| Tipos de cuantizacion | INT8 dinamica (dynamic U8S8), per-channel, reduce_range; cabeza de clasificacion en FP32 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 para los pesos fine-tuned y el artefacto cuantizado; la licencia del modelo base hfl/chinese-macbert-base se rige por su propia pagina |
| Formato de pesos | ONNX (`model.int8.onnx`); tokenizer en `tokenizer.json`, `tokenizer_config.json` y `vocab.txt` |
| Numero de clases | 27 |
| Entradas | `input_ids` int64 [batch, 32], `attention_mask` int64 [batch, 32] |
| Salida | `logits` float32 [batch, 27] |
| Tamano del repositorio | 0,2 GB |
| Version del artefacto | `20261028-170527-431825_seq32_bs512_lr2e-05_ep60_seed42_samplesall` |
| Dependencias de inferencia | ONNX Runtime, Tokenizers, NumPy (sin PyTorch ni CUDA) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un encoder Transformer estilo BERT en su variante MacBERT-base, con atencion bidireccional completa y una cabeza de clasificacion sobre la representacion del token especial de clasificacion. Sobre esa base se aplico un fine-tuning supervisado de clasificacion de 27 clases; los hiperparametros quedan reflejados en el identificador de version: secuencia de 32 tokens, batch de 512, learning rate 2e-05, 60 epocas y semilla 42. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que se emplearon todos los ejemplos disponibles (`samplesall`).

El artefacto publicado no es el modelo entrenado, sino su grafo ONNX FP32 sometido a cuantizacion dinamica U8S8 con granularidad per-channel y `reduce_range`, sin necesidad de muestras de calibracion. La cabeza de clasificacion se mantiene en FP32. La validacion de la cuantizacion se hizo con 2.000 ejemplos del conjunto de validacion (semilla 42) sobre ONNX Runtime con `CPUExecutionProvider` y batch de 1. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa, lo cual es coherente con una tarea discriminativa.

## Capacidades
- Clasificacion de texto multietiqueta unica: asigna un titulo de producto en chino a una de 27 categorias mediante argmax sobre los logits.
- Inferencia en CPU pura: no requiere GPU, CUDA ni PyTorch; funciona con ONNX Runtime y es apta para entornos aislados u offline una vez descargado el repositorio.
- Procesamiento por lotes: el eje de batch es variable, aunque la longitud de secuencia esta fijada en 32 tokens.
- Despliegue sin friccion respecto al FP32: comparte tokenizer, `labels.json` y `max_length` con el modelo original, por lo que basta sustituir el fichero del grafo.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al chino; no se documenta rendimiento en otros idiomas.

## Casos de uso
- Clasificacion automatica de catalogos de e-commerce: cada titulo de producto se envia al modelo en lotes de 512 y se obtiene la categoria para el arbol de navegacion, con un coste de computo minimo al ejecutarse en CPU.
- Enrutamiento de tickets o incidencias por tipo de producto: el texto libre se trunca a 32 tokens y la categoria predicha determina el equipo o la cola de atencion correspondiente.
- Etiquetado previo de inventarios historicos: procesamiento masivo de millones de titulos en servidores sin GPU, usando el INT8 para reducir el consumo de memoria y el tiempo de ejecucion frente al FP32.
- Moderacion y control de calidad de listados: deteccion de titulos cuya categoria declarada no coincide con la predicha, con umbral de confianza para derivar los casos dudosos a revision humana.
- Extraccion de caracteristicas para busqueda y recomendacion: la categoria predicha se usa como filtro o señal adicional en el ranking de resultados, ya que el modelo es determinista y de baja latencia.
- Servicio de clasificacion en el borde o en contenedores ligeros: al no depender de PyTorch ni CUDA, el paquete se integra en imagenes Docker pequenas y en entornos con recursos restringidos.
- Preprocesado en pipelines de analitica: agregacion de ventas o tendencias por categoria a partir de titulos sin estructura, alimentando cuadros de mando.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a la validacion de la cuantizacion sobre una submuestra de 2.000 ejemplos del conjunto de validacion (semilla 42), con ONNX Runtime CPUExecutionProvider y batch de 1:

| Metrica | ONNX FP32 | ONNX INT8 |
|---|---:|---:|
| Accuracy | 93,45% | 93,20% |
| Coincidencia top-1 con FP32 | - | 98,55% |
| Tamano del fichero | 406.993.961 bytes | 152.770.306 bytes |

La caida de precision es de 0,25 puntos porcentuales, por debajo del umbral de 2 puntos fijado como criterio de aceptacion. El autor advierte que estas cifras proceden de una submuestra de 2.000 ejemplos y que no son directamente comparables con las metricas PyTorch sobre el conjunto de validacion completo (11.059 ejemplos). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de latencia o throughput en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica; la inferencia esta disenada para CPU. El fichero INT8 ocupa unos 146 MB en disco y su huella en memoria es del mismo orden.
- GPU: no necesaria. Puede ejecutarse en GPU via ONNX Runtime con proveedores CUDA o TensorRT, pero el artefacto esta optimizado para `CPUExecutionProvider`.
- CPU: cualquier procesador x86-64 moderno es suficiente; el modelo cabe holgadamente en cache y memoria de servidores modestos. No se especifican requisitos minimos de nucleos.
- Despliegue: ONNX Runtime (Python, C++, C# o Java), con soporte declarado para Text Embeddings Inference y endpoints compatibles. No se distribuye en GGUF, por lo que llama.cpp u Ollama no son vias directas de uso.
- Latencia y throughput: no se han publicado mediciones; el autor indica explicitamente que no se realizaron pruebas de carga ni de latencia en el servidor objetivo y que los tiempos de evaluacion no constituyen una promesa de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Product-Classifier-MacBERT-ONNX-INT8 | MacBERT-base (no disponible en detalle) | 32 tokens | zh | ONNX INT8 | Apache-2.0 (fine-tuning) | 27 clases, CPU, 93,20% accuracy en submuestra de 2.000 |
| Product-Classifier-MacBERT | MacBERT-base (no disponible en detalle) | 32 tokens | zh | PyTorch | Apache-2.0 (fine-tuning) | Version FP32 de referencia, mismo etiquetado |
| product-title-classifier-chinese-macbert-base (ModelScope) | MacBERT-base | 32 tokens | zh | FP32 / INT8 / INT4 | no disponible | Variante completa con INT4, alojada en ModelScope |
| product-title-classifier-minirbt-h288 (ModelScope) | MiniRBT (no disponible en detalle) | no disponible | zh | no disponible | no disponible | Version ligera orientada a menor coste |
| product-title-classifier-bert-base-chinese-v2 (ModelScope) | BERT-base-chinese | no disponible | zh | no disponible | no disponible | Linea base con BERT-base-chinese |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Taxonomia cerrada de 27 clases que no incluye `书籍`, `鲜花绿植` ni `钟表配饰`, y carece de categoria `其他/无法分类`: cualquier texto fuera de alcance se asigna igualmente a una de las clases existentes, generando falsos positivos.
- Desequilibrio de clases: las categorias de cola (`汽车用品`, `运动`, `礼品`, `餐饮`) presentan confianza baja; se recomienda umbral de confianza con derivacion a revision humana.
- Ventana de 32 tokens: los titulos mas largos se truncan, de modo que la informacion relevante situada al final del texto se pierde.
- Solo chino: no hay evidencia de comportamiento en otros idiomas y el tokenizer esta ajustado a vocabulario chino.
- Validacion limitada: las metricas proceden de 2.000 ejemplos y no de un conjunto de test independiente; no se han publicado pruebas de robustez ante ruido, errores ortograficos o texto adversario.
- Sin mediciones de latencia ni throughput: no debe asumirse un rendimiento concreto en produccion sin pruebas propias.
- Licencia: los pesos fine-tuned y el artefacto cuantizado se publican bajo Apache-2.0, pero el uso comercial debe verificar tambien la licencia del modelo base hfl/chinese-macbert-base.
- Riesgo de deriva si el catalogo de productos o la taxonomia cambian: el modelo no admite clases nuevas sin reentrenamiento.
- Nomenclatura en migracion: el autor anuncia la integracion futura de este repositorio en `product-title-classifier-chinese-macbert-base` (carpeta `onnx/`), lo que puede afectar a rutas de descarga automatizadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/bangbangkido/Product-Classifier-MacBERT-ONNX-INT8
- Modelo base PyTorch (27 clases): https://huggingface.co/bangbangkido/Product-Classifier-MacBERT
- Modelo base de MacBERT: https://huggingface.co/hfl/chinese-macbert-base
- Variante completa en ModelScope (FP32 / INT8 / INT4): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-chinese-macbert-base
- Linea base BERT-base-chinese (ModelScope): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-bert-base-chinese-v2
- Version ligera MiniRBT (ModelScope): https://www.modelscope.cn/models/bangbangkido/product-title-classifier-minirbt-h288
- Informe de cuantizacion (en el repositorio): `quantization_report.json`
