# chengli-thu/zhihuman-AI-text-detect-0.7

## Resumen

ZhiHuman AI Text Detector 0.7 es un modelo de clasificacion de texto orientado a la deteccion de contenido generado por IA en chino y en ingles. Lo publica el usuario `chengli-thu` en Hugging Face y se construye mediante fine-tuning del encoder multilingue `convaiinnovations/laya-multilingual`, un modelo base con licencia Apache-2.0. El paquete corresponde al checkpoint "026 epoch 3" de una arquitectura de tres cabezas almacenada en FP16, seleccionado por obtener la mejor puntuacion de validacion congelada (0,9827995) entre tres candidatos.

La relevancia del modelo radica en su granularidad: no solo devuelve una probabilidad global de que un documento sea IA, sino tambien una proporcion estimada de texto IA, probabilidades y offsets por token, una mascara de segmentacion (`ai_mask`) y cobertura de la entrada. Esto permite detectar texto mixto (humano e IA en el mismo documento), algo poco habitual en clasificadores binarios de documento completo. Soporta tres tipos de entrada: texto chino ordinario (`zh`), subtitulos chinos (`zh_subtitle`, incluidos los de Bilibili) e ingles (`en`).

El modelo se distribuye con pesos, configuracion, tokenizer y codigo de inferencia, y su tamano de repositorio es de 1,9 GB. No se ha publicado evaluacion del paquete 0.7 sobre los conjuntos de prueba "027"; el propio autor indica que los resultados y limitaciones se anadiran tras esa evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingue (Laya) con cabeza de tres salidas para deteccion de texto IA |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere el tamano a partir de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 para almacenamiento y computo en CUDA; FP32 por defecto en CPU |
| Idiomas soportados | chino (zh, zh_subtitle) e ingles (en) |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base Laya es Apache-2.0 y se incluye su NOTICE cuando esta disponible |
| Formato de pesos | safetensors (repositorio de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingue `convaiinnovations/laya-multilingual` y anade una cabeza de tres salidas ("three-head") para la tarea de deteccion de texto generado por IA. El checkpoint liberado es el "026 epoch 3", entrenado con la receta "026" y almacenado en FP16. Entre tres candidatos de la misma receta, fue el que obtuvo la mayor puntuacion de seleccion sobre validacion congelada: 0,9827995. El SHA-256 del checkpoint fuente es `54943f7411a676d6361593c393d86587a78ae90c9d975c6a737fc8c2dbe26992`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probable en un clasificador de este tipo). El paquete excluye los ejemplos de entrenamiento y las predicciones de evaluacion, e incluye pesos, configuracion, tokenizer y codigo de inferencia. Los umbrales congelados son: probabilidad de documento IA 0,07237402349710464, segmentacion por token 0,71, presencia de IA en texto mixto 0,05 y umbral de visualizacion 0,71.

## Capacidades

- Clasificacion de documentos completos: devuelve probabilidad de IA (`probability_ai`) y decision binaria humano/IA tras aplicar el umbral congelado.
- Deteccion a nivel de token: probabilidades por token, offsets en puntos de codigo Unicode y en UTF-16, y mascara `ai_mask` alineada con `token_probabilities` (1 si el token supera el umbral de segmentacion, 0 si no, `null` si no se analizo).
- Estimacion de proporcion de IA (`ai_proportion`) para documentos con contenido mixto humano e IA.
- Cobertura de entrada (`input_coverage`) para saber que parte del texto fue efectivamente analizada.
- Tres modos de entrada: `zh` (chino ordinario, por defecto), `zh_subtitle` (subtitulos chinos, incluidos los de Bilibili) y `en` (ingles).
- Inferencia en CUDA en FP16 por defecto y en CPU en FP32 por defecto.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de contenido en plataformas chinas: el modelo permite marcar articulos, comentarios o respuestas generadas por IA con un umbral de documento bajo (0,0724) y, ademas, localizar los fragmentos concretos sospechosos mediante la mascara de tokens.
- Analisis de subtitulos de video (Bilibili y similares): el modo `zh_subtitle` esta disenado especificamente para este tipo de entrada, lo que permite auditar subtitulos generados o asistidos por IA en plataformas de video.
- Deteccion de texto mixto en trabajos academicos o periodisticos: la combinacion de `ai_proportion` y `ai_mask` permite senalar que parrafos o frases de un documento son probablemente IA aunque el resto sea humano, algo que un clasificador binario no puede hacer.
- Verificacion de resenas y opiniones en comercio electronico: con el umbral de presencia de IA en texto mixto (0,05) se pueden filtrar resenas generadas automaticamente en chino o ingles antes de publicarlas.
- Filtrado de datasets para entrenamiento: al devolver probabilidades por token y cobertura de entrada, el modelo sirve para limpiar corpus que puedan contener texto sintetico antes de usarlos en el entrenamiento de otros modelos.
- Auditoria de contenido editorial en ingles: el modo `en` permite aplicar el mismo detector a articulos o documentacion tecnica en ingles, con offsets en UTF-16 utiles para integrarse con editores o interfaces web.
- Integracion en pipelines de publicacion: el paquete incluye `predict.py` con la clase `ThreeHeadDetector` y un metodo `predict` que devuelve un diccionario con todos los campos, lo que facilita el despliegue como paso previo a la publicacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de seleccion es la puntuacion de validacion congelada del checkpoint (0,9827995), que no es un benchmark publico comparable. El propio autor indica que el paquete 0.7 aun no se ha evaluado sobre los conjuntos de prueba "027".

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 1,9 GB en FP16, pero el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de los pesos.
- GPU recomendadas: no disponible. El modelo ejecuta inferencia en CUDA con computo FP16 por defecto y en CPU con FP32.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; dado que el paquete es un encoder de ~1,9 GB en FP16, es plausible que quepa en GPUs de consumo con 8-16 GB de VRAM, pero no hay dato oficial que lo confirme.
- Opciones de despliegue: el paquete incluye codigo de inferencia propio (`predict.py`, clase `ThreeHeadDetector`) y un `requirements.txt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros detectores de texto IA en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este modelo se diferencia de clasificadores binarios tipicos por su salida a nivel de token y su soporte de texto mixto, pero no hay cifras publicadas que permitan compararlo con alternativas como detectores multilingues genericos.

| Modelo | Parametros | Contexto | Salida por token | Idiomas | Licencia |
|---|---|---|---|---|---|
| ZhiHuman AI Text Detector 0.7 | no disponible | no disponible | si (`ai_mask`, probabilidades por token) | zh, en | no disponible (base Apache-2.0) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion incompleta: el paquete 0.7 no se ha evaluado sobre los conjuntos de prueba "027"; el autor pospone resultados y limitaciones a esa evaluacion.
- Licencia ambigua: la ficha de Hugging Face no declara licencia. El modelo base Laya es Apache-2.0 y se incluye su NOTICE cuando esta disponible, pero el autor advierte explicitamente de que la licencia upstream no establece por si sola derechos sobre el codigo del proyecto ni sobre los datos de entrenamiento. Antes de un uso comercial conviene aclarar la licencia con el autor.
- Cobertura linguistica limitada a chino e ingles; no hay soporte declarado para otros idiomas.
- Riesgo de falsos positivos y negativos inherente a la deteccion de texto IA, agravado por la ausencia de benchmarks publicos que permitan calibrar el comportamiento real.
- Los umbrales congelados (0,0724 para documento, 0,71 para segmentacion, 0,05 para presencia en texto mixto) estan fijados en el paquete; cambiarlos puede alterar drasticamente la tasa de falsos positivos.
- El paquete excluye los ejemplos de entrenamiento y las predicciones de evaluacion, lo que dificulta reproducir el entrenamiento o auditar el dataset.
- El recuento de parametros no esta verificado; no deben hacerse estimaciones de VRAM a partir del tamano de los pesos.
- Es un clasificador, no un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/zhihuman-AI-text-detect-0.7
- ModelScope: https://modelscope.cn/models/LuoTuo2023/zhihuman-AI-text-detect-0.7
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
