# AGmind/strizh-uz-retriever

## Resumen

strizh-uz-retriever es un modelo de embeddings de frases orientado a recuperacion de informacion (retrieval) y RAG en uzbeko, desarrollado por AGmind. Se obtiene por destilacion de conocimiento a partir de `intfloat/multilingual-e5-small` como estudiante y `BAAI/bge-m3` como profesor, y genera un vector normalizado de 384 dimensiones por texto.

Su rasgo diferencial es que entiende uzbeko escrito tanto en alfabeto latino como en cirilico, una situacion frecuente en el uso real del idioma. Con 32,0 millones de parametros (18 veces menos que bge-m3), esta pensado para busqueda sobre corpus propios en servidores sin GPU, donde alcanza 166,7 pasajes por segundo en ocho hilos de CPU.

La relevancia actual radica en que cubre un nicho poco atendido, el uzbeko, con licencia MIT y una calidad competitiva frente a multilingual-e5-small, aunque por debajo de bge-m3 en textos limpios del idioma y claramente inferior en consultas en ruso o ingles sobre pasajes en uzbeko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) recortado a 6 capas sobre multilingual-e5-small |
| Parametros totales | 32,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF; Q8_0 disponible (36 MB, coseno de 0,9998 frente a los pesos originales) |
| Idiomas soportados | uz (latino y cirilico), ru |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`: se conservaron unicamente los tokenizadores necesarios para uzbeko (en sus dos grafias) y ruso, y 6 de las 12 capas del encoder. La salida es una unica vector de 384 dimensiones, y se recomienda normalizar los embeddings. Emplea los prefijos `query: ` y `passage: ` con espacio, que `encode_query` y `encode_document` aplican automaticamente en sentence-transformers.

El entrenamiento se hizo por destilacion desde `BAAI/bge-m3` sobre 200.000 pares pregunta-parrafo generados de forma automatica a partir de Wikipedia en uzbeko (datos `wikimedia/wikipedia`, CC BY-SA), sin anotacion manual. El estudiante aprendio a ordenar los parrafos de un lote como lo hace el profesor: 6 epocas, 24 minutos en una RTX 5070 Ti de portatil. En cada pregunta habia un 35 % de probabilidad de aparecer en la grafia usada por la gente (cirilico, o latin sin apostrofes), y algunos pasajes tambien se pasaron a cirilico. No se menciona uso de RLHF ni DPO. El codigo de entrenamiento es generico para cualquier idioma.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud textual y recuperacion.
- Retrieval monografo (texto uzbeko-ruso) y recuperacion para pipelines RAG.
- Manejo de consultas y pasajes en uzbeko latin, uzbeko cirilico y ruso, con resistencia a la falta de apostrofes en latin.
- Aplicacion automatica de prefijos `query: ` y `passage: ` via sentence-transformers.
- Integracion con llama.cpp (`llama-server --embedding`) para despliegue en CPU.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda interna en corpus uzbeko sin GPU: el modelo corre en CPU a 166,7 pasajes/s en un Ryzen 9 9955HX, lo que lo hace adecuado para servidores modestos con documentos propios de hasta 512 tokens por pasaje.
- RAG en asistentes en uzbeko: integra un retriever ligero para FAQ o base de conocimiento, con soporte nativo de consultas tanto en latin como en cirilico, evitando problemas si el usuario escribe con otra grafia.
- Digitalizacion de archivos historicos en cirilico: permite buscar en corpus digitalizados en diccionario cirilico usando consultas en latin (o viceversa) gracias al entrenamiento mixto de grafias.
- Sistemas de recomendacion por similitud de documentos: el embedding de 384 dimensiones hace viable el almacenamiento en bases vectoriales en produccion (por ejemplo FAISS o pgvector) con bajo coste de memoria.
- Normalizacion de consultas: convertir a latin una pregunta en cirilico (la model card menciona una regla corta) y usar el modelo como re-ranking o recuperador en un pipeline híbrido.
- Evaluacion y filtrado de datasets multilingues: calcular similitudes para deduplicar o seleccionar pares en uzbeko y ruso mediante coseno.

## Benchmarks y rendimiento

Proporcion de preguntas con el pasaje correcto en primera posicion (%), en Belebele: 900 preguntas y 488 pasajes no usados en entrenamiento.

| Escenario | strizh-uz-retriever | multilingual-e5-small | bge-m3 |
|---|---:|---:|---:|
| Pregunta uz, pasaje uz | 76,2 | 58,7 | 84,8 |
| Misma pregunta escrita en cirilico | 67,0 | 20,6 | 70,6 |
| Pregunta latin, pasaje cirilico | 67,7 | 37,0 | 75,6 |
| Pregunta cirilico, pasaje cirilico | 68,7 | 27,2 | 76,7 |
| Pregunta ruso, pasaje uz | 46,2 | 65,8 | 80,6 |
| Pregunta ruso, pasaje ruso | 66,8 | 87,1 | 90,0 |
| Pregunta ingles, pasaje ingles | 63,4 | 90,9 | 91,6 |
| Parametros (M) | 32,0 | 118 | 568 |
| Pasajes/s, 8 hilos Ryzen 9 9955HX | 166,7 | 86,1 | 7,3 |

La model card indica ademas que con una conversion previa de cirilico a latin la precision del modelo sobre preguntas en cirilico sube a 75,9 %, frente a 84,9 % de bge-m3.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en memoria de CPU; con 32,0 M de parametros en FP32 ocupa unos 128 MB. La version GGUF Q8_0 pesa 36 MB.
- GPU recomendadas: no requiere GPU; en caso de usarla, cualquier GPU consumer es suficiente. El entrenamiento se hizo en una RTX 5070 Ti.
- Cabe en cualquier GPU consumer y en Raspberry Pi/CPU de servidor (compatible con llama.cpp).
- Opciones de despliegue: sentence-transformers (Python), llama.cpp (`llama-server --embedding`), text-embeddings-inference y endpoints compatibles.
- Rendimiento: 166,7 pasajes/s en CPU de 8 hilos (Ryzen 9 9955HX). Latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uzbek / cirilico | Licencia | Despliegue CPU |
|---|---|---:|---|---|---|
| strizh-uz-retriever | 32,0 M | 512 | 76,2 % / 67,0 % | MIT | 166,7 p/s |
| multilingual-e5-small | 118 M | 512 | 58,7 % / 20,6 % | MIT | 86,1 p/s |
| bge-m3 | 568 M | 8192 | 84,8 % / 70,6 % | MIT | 7,3 p/s |
| topqir-uzbek-embedding | 71 M | no disponible | mejor en ambas grafias segun la card | solo prueba gratuita | no disponible |

jina-embeddings-v3 u otros modelos multilingues generalistas no estan evaluados en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo con texto enciclopedico de Wikipedia en uzbeko; contratos, medicina y catalogos no fueron evaluados. Probar con al menos 50 preguntas propias antes de usarlo en produccion.
- La imitacion de la forma real de escribir (grafias mixtas, erratas) se hizo por reglas, no con mensajes reales.
- Los autoreconocen que no hablan uzbeko con fluidez para validar a ojo y confian solo en el test.
- Debil en consultas en ruso o ingles sobre pasajes en uzbeko (46,2 % y 63,4 %), por entrenamiento solo con pares en uzbeko; para busqueda entre idiomas recomiendan bge-m3.
- Ingles claramente inferior al modelo original (63,4 % frente a 90,9 %).
- Contexto de solo 512 tokens: los textos largos deben dividirse en pasajes, y llama.cpp rechaza entradas que excedan el limite mientras sentence-transformers las recorta silenciosamente.
- Licencia MIT: uso comercial permitido; el modelo base y el profesor son tambien MIT, pero los datos de Wikipedia son CC BY-SA, lo que puede condicionar derivados del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/AGmind/strizh-uz-retriever
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor: https://huggingface.co/BAAI/bge-m3
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluacion: https://huggingface.co/datasets/facebook/belebele
- Informe en ingles: https://agmind.ai/reports/uzbek-embedding-model/
- Informe en ruso: https://agmind.ai/ru/reports/uzbek-embedding-model/
- Codigo de entrenamiento: https://github.com/botAGI/AGmind-ML/tree/main/strizh-any-language
- Experimentos y scripts: https://github.com/botAGI/agmind-lab/tree/main/experiments
- Informe del entrenamiento generico: https://agmind.ai/reports/train-search-model-any-language/
- Regla de conversion de grafias: https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/typed.py
- Modelo alternativo: https://huggingface.co/rustam1221/topqir-uzbek-embedding
- llama.cpp: https://github.com/ggml-org/llama.cpp
