# Alialrikabi313/multilingual-minilm-arabic-retrieval

## Resumen

`multilingual-minilm-arabic-retrieval` es un modelo de embeddings de frases derivado de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (117,6 millones de parametros, 384 dimensiones de embedding) y ajustado especificamente para recuperacion de pasajes en arabe sobre el corpus MIRACL-ar. Lo publica el usuario Alialrikabi313 como artefacto de investigacion del proyecto `arabic-retrieval-finetune`, que incluye el codigo completo de evaluacion y las ablaciones realizadas.

El modelo resuelve una tarea concreta: dado un conjunto de consultas en arabe, generar representaciones densas que permitan recuperar pasajes relevantes de un corpus grande. La relevancia practica es acotada: parte de un modelo base pequeno y multilingue, y el ajuste fino se realizo con apenas 5.267 tripletas y una sola epoca de entrenamiento (unos 30 segundos de computo), por lo que las cifras finales quedan muy por debajo de recuperadores especializados como multilingual-e5-small o bge-m3.

Su interes real es doble: por un lado, sirve como punto de partida ligero y rapido para sistemas de busqueda en arabe con recursos limitados; por otro, funciona como ejemplo documentado y reproducible de cuanto mejora un ajuste fino en dominio sobre un modelo base generico (de nDCG@10 de 0,145 a 0,402 en MIRACL-ar dev). La arquitectura es un transformer BERT de 12 capas con 384 dimensiones de salida, contexto de 256 tokens y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12), encoder de 12 capas |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (max_seq_length usado en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (entrenado y evaluado en arabe); el modelo base es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso de la familia MiniLM, heredado de `paraphrase-multilingual-MiniLM-L12-v2`: 12 capas, 384 dimensiones ocultas y 117,6 millones de parametros. Produce embeddings de frases de 384 dimensiones que se normalizan para similitud coseno. No emplea arquitecturas MoE, SSM ni hibridas; es un bi-encoder clasico de recuperacion densa, sin necesidad de prefijos en las consultas ni en los pasajes.

El ajuste fino se realizo sobre 5.267 tripletas (consulta, positivo, negativo duro) extraidas del split de entrenamiento de MIRACL-ar, donde los negativos son pasajes explicitamente juzgados como no relevantes. Se uso la perdida MultipleNegativesRankingLoss, batch de 64, tasa de aprendizaje 2e-5, una epoca, precision fp16 y longitud maxima de secuencia de 256. El codigo aborta si detecta solapamiento entre consultas de train y dev, garantizando que no se filtre informacion de evaluacion. Las ablaciones reportadas muestran que con negativos aleatorios el resultado es practicamente identico (0,406) y que con 3 epocas sube a 0,459.

## Capacidades

- Generacion de embeddings de frases y pasajes para recuperacion densa (bi-encoder).
- Similitud semantica entre consultas y documentos en arabe.
- Recuperacion de pasajes a escala de corpus (evaluado sobre 2,06 millones de pasajes).
- Busqueda semantica monolingue en arabe, sin necesidad de prefijos de tarea.
- Integracion nativa con la libreria sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al comportamiento heredado del modelo base; el ajuste fino se realizo unicamente en arabe.

## Casos de uso

- Busqueda semantica en corpus arabes: indexar pasajes con el modelo y recuperar los mas similares a una consulta mediante similitud coseno; adecuado por su tamano reducido y su velocidad de codificacion.
- Deduplicacion y agrupacion de documentos arabes: generar embeddings de cada documento y aplicar clustering o umbrales de similitud para detectar duplicados o near-duplicates.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador de primera etapa sobre un corpus amplio y delegar el reordenamiento en un cross-encoder o en un recuperador mas potente como bge-m3.
- Clasificacion y enrutado por similitud: comparar la consulta del usuario con embeddings de ejemplos etiquetados para asignar intenciones o categorias sin entrenar un clasificador adicional.
- Prototipado rapido de sistemas de recuperacion en arabe: al ser un artefacto pequeno y con licencia permisiva, permite validar la viabilidad de un producto antes de invertir en modelos mayores.
- Reproduccion y docencia: el repositorio asociado incluye codigo de evaluacion y ablaciones, lo que lo convierte en un ejemplo practico para estudiar el impacto del ajuste fino en dominio.
- Sistemas con recursos de computo limitados: su tamano permite ejecucion en CPU o en GPU de gama baja, util para entornos embebidos o de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MIRACL-ar dev con el corpus completo (2.896 consultas x 2,06 millones de pasajes). No estan verificados de forma independiente.

| Modelo | nDCG@10 (IC 95%) | Recall@100 |
|---|---|---|
| MiniLM base (sin ajuste) | 0,145 (0,135-0,156) | 0,371 |
| **Este modelo** | **0,402 (0,388-0,416)** | **0,733** |
| multilingual-e5-small (referencia) | 0,724 | 0,965 |
| bge-m3 (referencia) | 0,785 | 0,976 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (117,6 millones de parametros); en torno a 0,5 GB con cuantizacion a 8 bits, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Funciona bien en RTX 3060, RTX 4090 o incluso en GPU integradas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (endpoints compatibles), y frameworks de embeddings que soporten safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera codificacion rapida en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 en MIRACL-ar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 117,6 M | 256 | 0,402 | Apache-2.0 | Hugging Face |
| multilingual-e5-small | no disponible | 512 (tipico) | 0,724 | MIT (segun el modelo original) | Hugging Face |
| bge-m3 | no disponible | 8.192 | 0,785 | MIT (segun el modelo original) | Hugging Face |

El modelo es claramente inferior en calidad de recuperacion a los recuperadores especializados de referencia, pero su ventaja esta en el tamano reducido, la velocidad y la simplicidad de despliegue. Para produccion con requisitos de calidad altos, multilingual-e5-small o bge-m3 son opciones preferibles.

## Limitaciones y advertencias

- Evaluado unicamente en dominio Wikipedia en arabe; el rendimiento en otros dominios (legal, medico, conversacional) no esta probado.
- Entrenado con una sola semilla; no hay estimacion de varianza entre ejecuciones.
- Las etiquetas de test de MIRACL no son publicas, por lo que todas las cifras son sobre dev.
- Hereda los sesgos y limitaciones del modelo base y del corpus MIRACL.
- Calidad de recuperacion muy por debajo de recuperadores especializados; no recomendado como unico recuperador en produccion de alta exigencia.
- Contexto limitado a 256 tokens, insuficiente para pasajes largos sin truncado.
- Ajuste fino realizado con solo 5.267 tripletas y una epoca; el autor reconoce que es un artefacto de investigacion, no un modelo de produccion.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y del dataset MIRACL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alialrikabi313/multilingual-minilm-arabic-retrieval
- Repositorio del proyecto: https://github.com/alialrikabi313/arabic-retrieval-finetune
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
