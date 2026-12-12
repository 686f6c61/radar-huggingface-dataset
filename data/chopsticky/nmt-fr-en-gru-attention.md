# chopsticky/nmt-fr-en-gru-attention

## Resumen

`chopsticky/nmt-fr-en-gru-attention` es un modelo de traduccion automatica frances-ingles desarrollado por Marc Bradley como proyecto final del curso CSCI E-89B de la Harvard Extension School (otono de 2026). Se trata de un sistema seq2seq clasico con encoder y decoder basados en celdas GRU y un mecanismo de atencion, implementado con Keras 3.13.2. No es un transformer ni un modelo de lenguaje generativo: es un traductor neuronal especializado y de dominio reducido, entrenado sobre el corpus Tatoeba (via ManyThings fra-eng).

El modelo resuelve una tarea acotada: traducir frases cortas del frances al ingles con calidad alta dentro del dominio conversacional de Tatoeba. Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo reproducible de una arquitectura encoder-decoder con atencion en Keras 3, con pesos de solo 60 MB y una puntuacion declarada de BLEU 58,0 y chrF 69,4 en el conjunto de test (sacreBLEU 2.6.0, minusculas, multi-referencia). No compite con los sistemas de traduccion neuronales modernos basados en transformers, pero es ligero, inspeccionable y facil de desplegar.

El repositorio incluye los pesos (`nmt.weights.h5`), los vocabularios y ajustes del modelo (`nmt_vocab.json`) y un fichero de comprobacion con 64 frases de validacion y sus traducciones (`nmt_check.json`). El codigo del modelo vive en el cuaderno del proyecto y en la demo Space asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq encoder-decoder con celdas GRU y atencion (Keras 3) |
| Parametros totales | no disponible (pesos de 60 MB en `nmt.weights.h5`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado sobre frases de Tatoeba) |
| Tipos de cuantizacion | no disponible (pesos HDF5 de Keras; no se documentan variantes GGUF u otras) |
| Idiomas soportados | frances (entrada) e ingles (salida) |
| Licencia | CC BY 4.0 |
| Formato de pesos | HDF5 de Keras (`nmt.weights.h5`), mas vocabularios en JSON |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de traduccion neuronal secuencia a secuencia: un encoder GRU procesa la frase en frances y un decoder GRU, condicionado por un mecanismo de atencion sobre los estados del encoder, genera la traduccion en ingles token a token. La implementacion usa Keras 3.13.2 y el repositorio contiene unicamente los pesos (sin estado del optimizador), los vocabularios de ambos idiomas, los ajustes del modelo y la semilla de entrenamiento, lo que permite reconstruir y reentrenar el sistema de forma determinista.

Los datos de entrenamiento proceden de Tatoeba a traves del conjunto ManyThings fra-eng (CC BY 2.0), el mismo material que el dataset de Kaggle `chopsticky/nmt-fr-en-gru-attention`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de este tipo). La innovacion tecnica destacable es la reproducibilidad: pesos, vocabularios, ajustes y semilla en un unico paquete pequeno y auditable.

## Capacidades

- Traduccion de texto frances a ingles, limitada a frases del estilo y longitud del corpus Tatoeba.
- Generacion secuencia a secuencia con atencion sobre la frase de entrada.
- Reproducibilidad completa: vocabularios, ajustes y semilla incluidos en `nmt_vocab.json`.
- Verificacion rapida: `nmt_check.json` contiene 64 frases de validacion con sus traducciones de referencia generadas por el cuaderno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo pares fr-en en la direccion entrenada.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Traduccion de frases cortas en prototipos educativos: util para demostrar el funcionamiento de un encoder-decoder con atencion en Keras, con un coste computacional minimo y pesos de 60 MB.
- Referencia base (baseline) en investigacion: sirve como punto de comparacion clasico frente a modelos transformer en experimentos de traduccion fr-en sobre Tatoeba.
- Docencia y cuadernos interactivos: el paquete completo (pesos, vocabularios y comprobaciones) permite reproducir el entrenamiento y la evaluacion en un aula sin infraestructura pesada.
- Despliegue en entornos con recursos muy limitados: al ser un modelo pequeno en Keras, puede ejecutarse en CPU o en GPUs de gama baja para tareas de traduccion puntuales.
- Validacion de pipelines de evaluacion: el fichero `nmt_check.json` facilita comprobar que un entorno de inferencia reproduce las traducciones esperadas antes de integrar el modelo.
- Traduccion de contenido conversacional acotado: adecuado para frases cotidianas similares a las de Tatoeba, siempre que no se requiera dominio tecnico ni textos largos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| BLEU | 58,0 | sacreBLEU 2.6.0, minusculas, multi-referencia, conjunto de test |
| chrF | 69,4 | sacreBLEU 2.6.0, minusculas, multi-referencia, conjunto de test |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 60 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU moderna (por ejemplo, RTX 3060 o superior) sin problemas de memoria.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria disponible.
- Opciones de despliegue: Keras 3 (TensorFlow, JAX o PyTorch como backend); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a transformers y formatos GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia de milisegundos por frase en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chopsticky/nmt-fr-en-gru-attention | GRU seq2seq con atencion | no disponible (60 MB de pesos) | no disponible | CC BY 4.0 | Hugging Face, Keras |
| Helsinki-NLP/opus-mt-fr-en | Transformer seq2seq | no disponible en la informacion disponible | no disponible | CC BY 4.0 (segun el proyecto OPUS-MT) | Hugging Face, transformers |
| Facebook/M2M-100 (418M) | Transformer multilingue | 418 M | no disponible en la informacion disponible | MIT (segun la model card original) | Hugging Face, transformers |

La comparativa se limita a la categoria de traduccion fr-en; los datos de los modelos alternativos no se han verificado en esta ficha y deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre Tatoeba, con frases cortas y conversacionales; el rendimiento caera en textos tecnicos, legales o de formato largo.
- Direccion unica: solo traduce de frances a ingles; no soporta la direccion inversa ni otros pares de idiomas.
- Riesgo de alucinacion y de traducciones plausibles pero incorrectas fuera del dominio de entrenamiento.
- Longitud de contexto no documentada; probablemente limitada a frases cortas, sin gestion de documentos largos.
- Sesgos heredados del corpus Tatoeba, que no es un conjunto equilibrado ni representativo de todos los registros.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- No es un modelo de lenguaje general: no admite instrucciones, tool calling ni conversacion multi-turno.
- Para produccion se recomienda validar con el fichero `nmt_check.json` y considerar modelos transformer si se requiere calidad en dominios abiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chopsticky/nmt-fr-en-gru-attention
- Demo Space: https://huggingface.co/spaces/chopsticky/nmt-fr-en-demo
- Dataset en Kaggle: https://www.kaggle.com/datasets/chopsticky/nmt-fr-en-gru-attention
- Corpus Tatoeba via ManyThings fra-eng: https://www.manythings.org/anki/
- sacreBLEU: https://github.com/mjpost/sacrebleu
- Keras 3: https://keras.io/
