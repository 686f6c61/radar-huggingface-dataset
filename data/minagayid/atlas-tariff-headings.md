# minagayid/atlas-tariff-headings

## Resumen

`atlas-tariff-headings` es un clasificador de texto multilingue desarrollado por el usuario de Hugging Face minagayid. Su funcion es mapear una descripcion de producto a una partida arancelaria de cuatro digitos (HS4) del sistema armonizado de aduanas. Se trata de un fine-tuning de `distilbert-base-multilingual-cased` orientado a un dominio muy especifico: la clasificacion aduanera en descripciones procedentes de los aranceles de Estados Unidos y Egipto.

El modelo se entrena con 17.539 pares de descripcion y partida extraidos de dos calendarios arancelarios nacionales (10.137 filas y 678 partidas de EE. UU.; 7.402 filas y 631 partidas de Egipto), cubriendo 771 partidas distintas. El autor lo presenta explicitamente como un artefacto de linea base para comparar contra el clasificador de listas de palabras y naive-Bayes que su sitio pone en produccion, no como sustituto de este.

Es relevante por su caracter de experimento reproducible en un nicho poco cubierto (clasificacion arancelaria multilingue arabe-ingles) y porque el autor publica los scripts de construccion del dataset y de entrenamiento, ademas de advertir con claridad sobre las limitaciones de su evaluacion. Con 135,9 millones de parametros y un repositorio de 0,5 GB, es un modelo pequeno, entrenable en minutos en una GPU gratuita de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (fine-tuning de `distilbert-base-multilingual-cased`) |
| Parametros totales | 135.917.571 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | Arabe e ingles (segun etiquetas de la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (text-classification) |
| Numero de etiquetas | 771 partidas HS4 (indice en `labels.json`) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased`, un encoder transformer destilado con atencion bidireccional, y se adapta como cabecera de clasificacion sobre 771 clases correspondientes a partidas arancelarias de cuatro digitos. El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 3e-5 y una longitud maxima de secuencia de 64 tokens, lo que limita la entrada a descripciones cortas.

Los datos proceden de los calendarios arancelarios publicados de Estados Unidos (10.137 filas, 678 partidas) y Egipto (7.402 filas, 631 partidas), sumando 17.539 filas sobre 771 partidas. El particionado de evaluacion es un 20% aleatorio del mismo corpus (3.508 filas, semilla 7). El autor indica que el entrenamiento completo llevo 3,5 minutos en una GPU gratuita de Kaggle y 4,5 minutos el proceso total incluyendo la construccion de pares desde los calendarios del repositorio; los scripts estan en `tools/tariff-train/build_dataset.py` y `tools/tariff-train/train_kaggle.py`. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Clasificacion de descripciones de producto en una de 771 partidas arancelarias HS4.
- Procesamiento de texto en ingles y en arabe gracias al modelo base multilingue.
- Salida de probabilidades sobre las 771 clases, utilizable para top-1 y top-5.
- Entradas cortas (hasta 64 tokens), adecuadas para titulos y descripciones breves de catalogo.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.
- No devuelve tipos impositivos ni una clasificacion legal; solo nombra una partida.

## Casos de uso

- Linea base de investigacion en clasificacion arancelaria: sirve para medir cuanto mejora un clasificador de listas de palabras o naive-Bayes frente a un encoder neuronal en el mismo corpus, tal como plantea el autor.
- Prototipado de asistentes de despacho aduanero: dado un titulo de producto en ingles o arabe, devuelve las 5 partidas candidatas para que un operador humano valide.
- Normalizacion de catalogos de comercio internacional: mapear descripciones heterogeneas de proveedores a codigos HS4 para analitica de comercio exterior, aceptando la tasa de acierto baja y usando el top-5.
- Filtrado previo en pipelines de documentacion aduanera: reducir el espacio de 771 partidas a un subconjunto de candidatas antes de aplicar reglas expertas o revision humana.
- Experimentos de clasificacion multilingue de bajo coste: con 135,9 M de parametros y entrenamiento en minutos, sirve para validar rapidamente hipotesis de etiquetado arabe-ingles en entornos sin GPU dedicada.
- Evaluacion de transferencia de dominio: el propio autor menciona un benchmark del repositorio para medir el rendimiento sobre titulos reales de proveedores frente a la redaccion de los calendarios arancelarios.
- Docencia y reproduccion: los scripts de construccion de pares y de entrenamiento permiten reproducir el pipeline completo en una GPU gratuita de Kaggle.

## Benchmarks y rendimiento

| Metrica | `atlas-tariff-headings` | Clasificador en produccion del sitio (listas de palabras / naive-Bayes) |
|---|---|---|
| Top-1 a nivel de partida | 0,3150 | 0,855 |
| Top-5 a nivel de partida | 0,4843 | 0,969 |
| Conjunto de evaluacion | 3.508 filas (20% aleatorio del corpus, semilla 7), incluye filas en arabe | Descripciones publicadas de EE. UU. en held-out |
| Cobertura linguistica | Ingles y arabe | Solo ingles (las listas no leen arabe) |

El autor advierte de que las dos cifras no son comparables directamente, porque el conjunto de evaluacion del modelo incluye las filas en arabe egipcio que el clasificador de produccion no puede procesar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,55 GB solo para pesos (135,9 M de parametros), mas activaciones y tokenizador; en la practica cabe con holgura en cualquier GPU con 2 GB o mas.
- En fp16 el peso ronda los 0,27 GB; en int8, unos 0,14 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequenos. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer y en entornos sin GPU (CPU, Apple Silicon).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, servidores de inferencia estandar para clasificacion; no hay conversiones publicadas a GGUF, ONNX ni TensorRT, ni ficheros para Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con secuencias de 64 tokens el coste por inferencia es bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `atlas-tariff-headings` | 135,9 M | 64 tokens | Clasificacion HS4 (771 clases, ingles/arabe) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `distilbert-base-multilingual-cased` | ~135 M | 512 tokens | Modelo base multilingue (no clasificador arancelario) | Apache 2.0 | Hugging Face, ampliamente usado |
| Clasificador de listas de palabras / naive-Bayes del sitio del autor | No disponible | No disponible | Clasificacion HS4 sobre descripciones de EE. UU. | No disponible | No publico como modelo en el Hub |

No se conocen otros modelos publicados especificamente para clasificacion de partidas arancelarias HS4 en la informacion disponible; la comparativa se limita a su modelo base y al clasificador de produccion mencionado en la model card.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: top-1 de 0,3150 y top-5 de 0,4843, muy por debajo del clasificador de produccion (0,855 y 0,969 en descripciones estadounidenses).
- Entrenado sobre la redaccion de los calendarios arancelarios; el rendimiento cae previsiblemente sobre titulos de producto de proveedores, que usan otro vocabulario.
- El split de test es aleatorio sobre el mismo corpus, por lo que mide memorizacion del corpus y no transferencia a palabras de un usuario real.
- Longitud maxima de 64 tokens: descripciones mas largas se truncan.
- Solo nombra una partida arancelaria; nunca un tipo impositivo ni una clasificacion legal, que requiere validacion experta.
- Los idiomas declarados en la model card (arabe e ingles) no figuran en el campo de idiomas del Hub, que esta vacio.
- Cobertura limitada a los aranceles de EE. UU. y Egipto; no es generalizable a otros paises sin reentrenamiento.
- Sesgos potenciales derivados de los datos: no se ha auditado el sesgo del corpus ni su composicion por sector; no hay informacion disponible al respecto.
- Riesgo de alucinacion de etiqueta: al ser un clasificador cerrado sobre 771 clases, siempre devuelve una de ellas aunque la descripcion no corresponda claramente a ninguna.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja implicitamente usarlo en produccion por su calidad inferior al clasificador actual.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/atlas-tariff-headings
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Scripts de entrenamiento citados en la model card: `tools/tariff-train/build_dataset.py` y `tools/tariff-train/train_kaggle.py` (dentro del repositorio del proyecto del autor; no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
