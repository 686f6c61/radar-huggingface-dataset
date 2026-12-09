# anasrz/keras-bio-molformer-xl-both-10pct

## Resumen

El modelo `anasrz/keras-bio-molformer-xl-both-10pct` es una conversion a Keras 3 nativo del modelo fundacional molecular IBM MoLFormer-XL (identificador original `ibm/MoLFormer-XL-both-10pct`). Lo publica el usuario anasrz bajo la libreria `keras-bio`, y su proposito es ofrecer la misma arquitectura en un formato multi-backend (TensorFlow, PyTorch y JAX) que se pueda cargar directamente desde Keras 3 sin depender del ecosistema original de Hugging Face Transformers.

MoLFormer-XL es un transformer con atencion lineal y codificacion posicional rotatoria (RoPE) entrenado sobre representaciones SMILES de moleculas, con un objetivo de modelado de lenguaje enmascarado (masked language modeling). El sufijo "both-10pct" hace referencia a la variante de preentrenamiento de IBM sobre un subconjunto del corpus, y "XL" a la configuracion de mayor tamano dentro de la familia MoLFormer.

La relevancia de esta ficha es acotada: se trata de una conversion de pesos, no de un modelo nuevo, y el repositorio no incluye informacion sobre benchmarks, datos de entrenamiento detallados ni resultados empiricos. Su interes practico esta en poder usar el modelo dentro de pipelines de Keras 3 con distintos backends, lo que simplifica la integracion en entornos de quimioinformatica ya basados en Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y RoPE (MoLFormer-XL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo molecular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras 3 nativo (multi-backend: TensorFlow, PyTorch, JAX); repo de 0.2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a MoLFormer-XL de IBM: un transformer que sustituye la atencion cuadratica estandar por atencion lineal, lo que reduce el coste computacional en secuencias largas de tokens SMILES. Incorpora codificacion posicional rotatoria (RoPE) en lugar de embeddings posicionales absolutos, y se entrena con un objetivo de masked language modeling sobre cadenas SMILES. El modelo original se distribuye como modelo fundacional molecular, pensado para extraer representaciones o hacer fine-tuning en tareas downstream de quimioinformatica.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si se aplicaron etapas de RLHF o DPO (lo cual es poco habitual en modelos moleculares). La model card de esta conversion no detalla hiperparametros ni el proceso de conversion mas alla de indicar que se ha portado a Keras 3 multi-backend. Cualquier afirmacion sobre innovaciones adicionales (decodificacion especulativa, atencion lineal concreta, etc.) requeriria consultar la documentacion del modelo original de IBM, que no se incluye aqui.

## Capacidades

- Generacion de representaciones de moleculas a partir de cadenas SMILES.
- Masked language modeling sobre secuencias SMILES (prediccion de tokens enmascarados).
- Extraccion de embeddings moleculares para tareas downstream (clasificacion, regresion de propiedades, similitud).
- Carga multi-backend: el mismo modelo puede ejecutarse sobre TensorFlow, PyTorch o JAX mediante Keras 3.
- Integracion con la API `keras_bio.hub.pull` para carga directa sin importar la clase del modelo.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (modelo de dominio molecular).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prediccion de propiedades moleculares: usar los embeddings del modelo como entrada a un clasificador o regresor para predecir solubilidad, toxicidad o actividad biologica, aprovechando que MoLFormer-XL fue entrenado sobre un corpus amplio de SMILES.
- Filtrado virtual en descubrimiento de farmacos: generar representaciones de grandes librerias de compuestos y aplicar busqueda por similitud o clustering para priorizar candidatos antes de sintesis.
- Fine-tuning para tareas de quimioinformatica especificas: adaptar el modelo con un cabezal de clasificacion sobre datasets etiquetados (por ejemplo, prediccion de union a dianas) usando Keras 3 como framework de entrenamiento.
- Integracion en pipelines de Keras existentes: al ser un modelo Keras 3 nativo, se puede insertar como capa o submódulo en arquitecturas mayores sin salir del ecosistema Keras.
- Despliegue multi-backend en produccion: elegir TensorFlow, PyTorch o JAX segun la infraestructura disponible sin cambiar el codigo de carga del modelo.
- Investigacion en representaciones moleculares: comparar embeddings de MoLFormer-XL con otros modelos fundacionales moleculares dentro de un mismo entorno Keras para estudios de ablation.
- Docencia y prototipado rapido: cargar el modelo con una sola llamada (`keras_bio.hub.pull`) para experimentar con SMILES en notebooks o entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas moleculares (MoleculeNet, etc.), y no se dispone de datos de rendimiento del modelo original en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 0.2 GB, lo que sugiere que el modelo en precision completa ocupa un orden de magnitud similar, aunque el numero de parametros no se especifica.
- GPU recomendadas: no disponible. Dado el tamano reducido del repo, es probable que quepa en GPUs consumer, pero no hay confirmacion en la informacion proporcionada.
- Cabe en GPU consumer: probablemente si, pero no confirmado.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo molecular de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-molformer-xl-both-10pct | no disponible | no disponible | Apache 2.0 | Keras 3 multi-backend | Hugging Face |
| ibm/MoLFormer-XL-both-10pct (original) | no disponible en esta ficha | no disponible | no disponible en esta ficha | PyTorch (Transformers) | Hugging Face |
| Otros modelos fundacionales moleculares (ChemBERTa, MolBERT) | no disponible | no disponible | no disponible | PyTorch | Hugging Face |

La comparativa detallada con alternativas no esta disponible en la informacion proporcionada. El unico punto de comparacion directo es el modelo original de IBM, del que esta publicacion es una conversion de formato.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: el rendimiento depende integramente del modelo original de IBM, cuyas metricas no se reproducen aqui.
- No hay informacion sobre sesgos del modelo; en el dominio molecular, los sesgos pueden manifestarse como infrarepresentacion de ciertas clases de compuestos en el corpus de entrenamiento.
- Riesgo de alucinacion: en el contexto de generacion de SMILES, el modelo puede producir cadenas quimicamente invalidas; se recomienda validacion con herramientas de quimioinformatica (RDKit, etc.).
- Limitaciones de contexto e idioma: no se especifica la longitud maxima de secuencia SMILES soportada; el modelo no procesa lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo original de IBM por si impone condiciones adicionales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad del repositorio antes de usarlo.
- No se documenta el proceso de conversion ni se ofrecen tests de equivalencia con el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-molformer-xl-both-10pct
- Modelo original de IBM: https://huggingface.co/ibm/MoLFormer-XL-both-10pct
- Libreria keras-bio: no disponible en la informacion proporcionada
- Paper de MoLFormer: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
