# HSHAModels/comment-toxicity-multilingual-onnx

## Resumen

`comment-toxicity-multilingual-onnx` es una version ONNX cuantizada a 8 bits del clasificador de toxicidad multilingue `textdetox/bert-multilingual-toxicity-classifier`, publicada por HSHAModels. El modelo original, desarrollado por el equipo TextDetox, es un clasificador binario basado en BERT cased que asigna a cada texto una probabilidad de ser toxico (salida de dos logits: neutral y toxic). Esta variante reduce el peso de 711 MB a 179 MB y permite ejecutar la inferencia en CPU con ONNX Runtime sin dependencias de Python.

La relevancia practica de esta ficha radica en que el modelo esta pensado para moderacion de comentarios en produccion: el autor lo utiliza en la web de Habsite para puntuar comentarios antes de que los revise el equipo de moderacion. Al ser una conversion reproducible (con hashes sha256 publicados y un script de validacion), resulta util para equipos que necesitan un filtro de toxicidad ligero, multilingue y desplegable en entornos sin GPU.

El modelo cubre 14 idiomas (espanol, ingles, frances, italiano, aleman, ruso, ucraniano, arabe, hindi, japones, chino, hebreo, amharico y tataro) y se distribuye bajo licencia OpenRAIL++, con las restricciones de uso que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT cased (transformer encoder) exportado a ONNX y cuantizado dinamicamente a 8 bits |
| Parametros totales | no disponible (el modelo base es un BERT multilingue; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (limitada por la ventana del BERT base; el autor no la especifica) |
| Tipos de cuantizacion | int8 dinamica (QUInt8, per_channel, operadores MatMul y Gather) |
| Idiomas soportados | es, en, fr, it, de, ru, uk, ar, hi, ja, zh, he, am, tt |
| Licencia | openrail++ |
| Formato de pesos | ONNX (`comment_toxicity.onnx`) + vocabulario WordPiece (`comment_toxicity.vocab.txt`) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del clasificador `textdetox/bert-multilingual-toxicity-classifier` (revision `8fe5526e9c6b69cf1a615104a2ad037fb266c670`), un BERT cased multilingue con cabeza de clasificacion binaria. La entrada son `input_ids`, `attention_mask` y `token_type_ids` (int64, forma `[1, n]`); la salida son dos logits `[1, 2]` correspondientes a las clases neutral y toxic. La probabilidad de toxicidad se obtiene aplicando softmax sobre el indice 1.

La conversion se realizo con `optimum-cli export onnx --task text-classification` seguida de cuantizacion dinamica con ONNX Runtime (`op_types_to_quantize=["MatMul", "Gather"]`, `per_channel=True`, `weight_type=QUInt8`). El autor documenta que la cuantizacion int8 por defecto (QInt8, per tensor) rompe el modelo, ya que todas las entradas producen una probabilidad cercana a 0,45. La version publicada se valida contra el modelo original con `validate.py` y `reference.json`: la diferencia maxima de probabilidad es de 0,022, por debajo del umbral de 0,05 exigido, y la clase predicha coincide en todos los casos de referencia. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Clasificacion binaria de toxicidad en texto: devuelve dos logits (neutral, toxic) y la probabilidad derivada mediante softmax.
- Cobertura multilingue en 14 idiomas, incluidos espanol, ingles, frances, italiano, aleman, ruso, ucraniano, arabe, hindi, japones, chino, hebreo, amharico y tataro.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de Python ni de GPU.
- Tokenizacion WordPiece cased: distingue mayusculas y conserva acentos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion previa de comentarios en un sitio web: el modelo puntua cada comentario y el equipo de moderacion revisa solo los que superan un umbral de toxicidad, tal como se describe en la model card para el caso de Habsite.
- Filtrado en tiempo real de foros y comunidades multilingues: al ejecutarse en CPU con un peso de 179 MB, puede desplegarse en el mismo servidor de aplicaciones sin GPU dedicada y procesar comentarios en varios idiomas con un unico modelo.
- Pre-filtrado en pipelines de moderacion de contenido generado por usuarios (UGC): se usa como primera capa para descartar o marcar textos toxicos antes de enviarlos a un modelo mas grande o a revision humana.
- Analisis de toxicidad en redes sociales y estudios de opinion: permite clasificar grandes volumenes de texto historico en 14 idiomas para medir la prevalencia de comentarios toxicos por idioma o comunidad.
- Proteccion de chats y sistemas de atencion al cliente: el clasificador puede integrarse como paso previo al enrutamiento de conversaciones, derivando los mensajes toxicos a un flujo de escalado.
- Evaluacion de calidad de datasets: sirve para auditar corpus de entrenamiento o de evaluacion y detectar ejemplos toxicos antes de usarlos en otros modelos.
- Despliegue en entornos sin Python: al distribuirse como ONNX con vocabulario WordPiece, puede integrarse en servicios escritos en C++, Rust, Java o Go mediante las librerias de ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la validacion de la cuantizacion frente al modelo original: diferencia maxima de probabilidad de 0,022 sobre el conjunto de `reference.json`, con coincidencia de clase en todos los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (CPU); en GPU el modelo ocupa aproximadamente 179 MB en disco, con un consumo de memoria adicional para activaciones dependiente de la longitud de la secuencia.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU de servidor o portatil, dado su tamano reducido.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion directa en servicios no-Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador BERT.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| comment-toxicity-multilingual-onnx | no disponible (BERT multilingue) | no disponible | 14 | openrail++ | ONNX int8 (179 MB) |
| textdetox/bert-multilingual-toxicity-classifier | no disponible (BERT multilingue) | no disponible | 14 | openrail++ | safetensors/PyTorch (711 MB) |
| Otros clasificadores de toxicidad multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base: misma arquitectura y mismos idiomas, pero el modelo base pesa 711 MB y requiere Python, mientras que esta version ONNX pesa 179 MB y se ejecuta en CPU con una diferencia maxima de 0,022 en la probabilidad de toxicidad.

## Limitaciones y advertencias

- El modelo es un clasificador binario de toxicidad; no genera texto ni explica sus decisiones, por lo que los falsos positivos y negativos deben gestionarse con umbrales y revision humana.
- La cuantizacion int8 introduce una desviacion de hasta 0,022 respecto al modelo original en las pruebas de referencia; en textos fuera de ese conjunto la desviacion podria ser mayor.
- La cuantizacion por defecto de ONNX Runtime (QInt8, per tensor) invalida el modelo segun el autor; cualquier re-cuantizacion debe seguir los parametros documentados en `convert.sh`.
- La licencia OpenRAIL++ impone restricciones de uso que hereda del modelo base; es necesario revisar sus condiciones antes de un uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a un clasificador) ni comportamiento en dominios especificos como jerga, sarcasmo o dialectos.
- La longitud maxima de contexto no esta documentada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion mas alla del caso declarado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/HSHAModels/comment-toxicity-multilingual-onnx
- Modelo base: https://huggingface.co/textdetox/bert-multilingual-toxicity-classifier
- Licencia OpenRAIL++: https://huggingface.co/textdetox/bert-multilingual-toxicity-classifier (referencia de licencia en la model card del modelo base)
