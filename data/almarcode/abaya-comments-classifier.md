# AlmarCode/abaya-comments-classifier

## Resumen

El modelo `abaya-comments-classifier`, publicado por AlmarCode, es un clasificador de texto que etiqueta comentarios de clientes de tiendas de abayas (en arabe o ingles) en cuatro clases: positivo (`Positive`), negativo (`Negative`), neutro (`Neutral`) e inapropiado (`Inappropriate`). Se entrenó sobre el conjunto `AlmarCode/abaya-comments` y se distribuye como capa de clasificación en Keras sobre características congeladas de `cardiffnlp/twitter-xlm-roberta-base-sentiment`.

Resuelve un problema concreto de comercio electronico: moderar opiniones y detectar insultos o lenguaje ofensivo en una mezcla de arabe dialectal e ingles, sin necesidad de reentrenar un transformer completo. La cabeza entrenada tiene 435.012 pesos y se usa junto a un encoder XLM-RoBERTa con dimension de representacion 768, con segmentos de hasta 32 tokens y troceado por ventanas solapadas para comentarios largos.

Su relevancia es limitada pero practica: el autor declara una precision del 91,9% en 160 comentarios de prueba escritos a mano y del 80% en 80 casos mas dificiles, con la advertencia de que la mayor parte de los datos de entrenamiento fue generada automaticamente. Es un modelo pequeno, de licencia Apache 2.0 para los archivos de la pagina, pero con una dependencia del modelo base cuya licencia deberia verificarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder `cardiffnlp/twitter-xlm-roberta-base-sentiment` congelado (XLM-RoBERTa) + cabeza Keras: `Dropout(0.3)`, `Bidirectional(LSTM(64))`, `GlobalMaxPooling1D`, `Dense(64)`, `Dropout(0.5)`, `Dense(4, softmax)` |
| Parametros totales | 435.012 pesos en las capas entrenadas (la cabeza); el encoder XLM-RoBERTa se descarga aparte y no se cuantifica en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el entrenamiento y la inferencia usan segmentos de hasta 32 tokens, con division en trozos solapados para comentarios largos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`) e ingles (`en`) |
| Licencia | Apache 2.0 para los archivos de esta pagina (capa entrenada, codigo y cuaderno); el modelo base `cardiffnlp/twitter-xlm-roberta-base-sentiment` no queda cubierto y hay que verificar su licencia |
| Formato de pesos | `.keras` (`abaya_comments_model.keras`), Keras; el encoder base se gestiona via `transformers` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia con encoder congelado. Cada token se representa con un vector de 768 dimensiones generado por `cardiffnlp/twitter-xlm-roberta-base-sentiment`, que no se afina. Sobre esas representaciones se entrena una cabeza Keras compuesta por `Dropout(0.3)`, una capa `Bidirectional(LSTM(64))`, un `GlobalMaxPooling1D`, una capa `Dense(64)`, `Dropout(0.5)` y una capa de salida `Dense(4, softmax)` para las cuatro clases. El preprocesado de `predict.py` elimina enlaces, menciones y diacriticos, y reduce letras repetidas. Para comentarios largos se divide el texto en segmentos solapados: si aparece un insulto en cualquier segmento, todo el comentario se marca como inapropiado.

El entrenamiento uso 25.444 comentarios; de la version publicada se eliminaron 652 comentarios ofensivos que contenian nombres o simbolos. El reparto fue 90% entrenamiento y 10% prueba interna, con velocidad de aprendizaje controlada por el optimizador Adam, tamano de lote 128 y hasta 6 epocas con `EarlyStopping`. La model card no detalla el numero de tokens totales por epoca ni si hubo ajuste fino con RLHF o DPO, fases que no parecen aplicarse a una cabeza supervisada de cuatro clases.

## Capacidades

- Clasificacion de texto en cuatro clases: `Positive`, `Negative`, `Neutral` e `Inappropriate`.
- Deteccion de lenguaje ofensivo frente a criticas negativas: una opinion dura del producto sin insultar cuenta como negativa; los insultos dirigidos a una persona o a la tienda se clasifican como inapropiados.
- Soporte de consultas multiclase con confianza: el ejemplo de la model card devuelve un diccionario con `sentiment` y `confidence`.
- Procesamiento de comentarios largos mediante division en segmentos solapados y agregacion por regla: cualquier segmento ofensivo convierte la clasificacion final en inapropiada.
- Clasificacion de comentarios mixtos en arabe e ingles, ya que el encoder base es multilingue.
- Funciones de utilidad listas para usar en `predict.py` con limpieza previa de texto (enlaces, menciones, diacriticos y repeticiones de letras).
- No tiene capacidad de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: el pipeline es unicamente `text-classification`.

## Casos de uso

- Moderacion de opiniones en una tienda online: `predict.py` permite pasar cada comentario y bloquear o derivar a revision manual los marcados como `Inappropriate`; la deteccion por segmentos cubre comentarios extensos con insultos intercalados.
- Escucha activa de resenas en arabe e ingles: sirve para agregar los comentarios en positivos, negativos, neutros e inapropiados y monitorizar la salud de la tienda sin necesidad de un modelo mucho mayor.
- Revision humana con umbral de confianza: los umbrales bajos (por ejemplo, por debajo del 60%) pueden enrutarse a una persona para revisar el comentario, como recomienda el autor.
- Analisis de campanas o nuevas lineas de producto: clasificar las respuestas de clientes a un lanzamiento de abayas para medir si las opiniones negativas pesan mas que las positivas.
- Filtrado previo de encuestas o formularios: descartar o priorizar las respuestas con insultos antes de procesarlas en cuadros de mando analiticos.
- Pruebas de relaciones publicas en mercados arabigo-parlantes: seguir conversaciones de tiendas pequeñas en arabe dialectal e ingles con un modelo ligero que puede ejecutarse en un cuaderno local.

## Benchmarks y rendimiento

| Dataset | Tamano | Metrica | Resultado |
|---|---|---|---|
| Abaya Store Comments (`test`) | 160 comentarios | Accuracy | 91,9% |
| Abaya Store Comments (`test_hard`) | 80 comentarios | Accuracy | 80,0% |

Los resultados no estan verificados (`verified: false` en el model-index).

Datos adicionales declarados por el autor: en ambos conjuntos se detectaron 58 de 60 comentarios inapropiados, y se marcaron por error como inapropiados 4 de 180 comentarios normales. Los comentarios de prueba estan escritos a mano, no provienen de clientes reales. La model card no proporciona F1, precision o recall por clase, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero el conjunto es pequeno (encoder XLM-RoBERTa base mas 435.012 pesos de cabeza), por lo que cabe en GPU de consumo media; el unico dato publicado es la dimension de representacion (768) y la ausencia de cuantizacion documentada.
- GPU recomendadas: no disponible; por tamano del encoder, deberia poder ejecutarse en RTX 4090, RTX 3090 y porteriores, sin que el autor lo haya declarado.
- Encaje en GPU de consumo: si, segun la arquitectura y el tamano del encoder; no hay medida oficial de VRAM consumida.
- Opciones de despliegue: uso previsto via Keras y `transformers` con `predict.py` (se recomienda cargar el modelo mediante `snapshot_download` de `huggingface_hub`). El autor no documenta vLLM, llama.cpp, Ollama ni TGI, y no se ofrece formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Clases | Licencia | Evaluacion declarada |
|---|---|---|---|---|---|
| `AlmarCode/abaya-comments-classifier` | Encoder XLM-RoBERTa congelado + BiLSTM y capas densas en Keras | 435.012 pesos entrenados + encoder base | 4 clases | Apache 2.0 para los archivos de la pagina, encoder con licencia a verificar | 91,9% (`test`) y 80% (`test_hard`) |
| `cardiffnlp/twitter-xlm-roberta-base-sentiment` | Modelo base usado para generar las características, sin afinar | no disponible en la model card | Sentimiento (clases del modelo base) | no disponible en la model card | no disponible |
| `Eng-Ali/arabic-sentiment-analysis` | Modelo anterior del mismo equipo | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas con otros clasificadores; solo se documenta la relacion de dependencia con `cardiffnlp/twitter-xlm-roberta-base-sentiment` y con el modelo anterior `Eng-Ali/arabic-sentiment-analysis`.

## Limitaciones y advertencias

- La mayor parte de los datos de entrenamiento fue generada automaticamente; los comentarios de prueba estan escritos a mano, no son de clientes reales.
- El autor reconoce errores en expresiones coloquiales y en negaciones como "no me arrepiento"; los ejemplos de fallo incluyen un comentario positivo mal clasificado como negativo y uno negativo como positivo.
- Comentarios ironicos o mixtos pueden caer en `Neutral` o en la clase equivocada, segun los ejemplos de error de la model card.
- Los resultados de benchmark son los declarados por el autor y no estan verificados.
- Las licencias son distintas: la pagina concede Apache 2.0 para sus archivos, pero `cardiffnlp/twitter-xlm-roberta-base-sentiment` no entra en esa licencia y hay que comprobar la suya antes de un uso comercial.
- El autor recomienda revisar manualmente los comentarios cuando la confianza sea inferior al 60%.
- El alcance es el dominio de tiendas de abayas y comentarios de comercio electronico, con dos idiomas; no hay evidencia de rendimiento en otros dominios, textos muy largos, arabe dialectal fuera de los ejemplos o idiomas adicionales.
- El modelo solo clasifica, no explica la decision; para agentes, tool calling o generacion hace falta un modelo complementario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmarCode/abaya-comments-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/AlmarCode/abaya-comments
- Cuaderno de entrenamiento: https://huggingface.co/AlmarCode/abaya-comments-classifier/blob/main/training_notebook.ipynb
- Demo de prueba: https://huggingface.co/spaces/Eng-Ali/arabic-sentiment-analysis
- Modelo anterior del equipo: https://huggingface.co/Eng-Ali/arabic-sentiment-analysis
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
