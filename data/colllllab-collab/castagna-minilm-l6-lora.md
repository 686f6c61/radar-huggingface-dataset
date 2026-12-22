# colllllab-collab/castagna-minilm-l6-lora

## Resumen

castagna-minilm-l6-lora es un adaptador LoRA publicado por colllllab-collab que se monta sobre el modelo de embeddings sentence-transformers/all-MiniLM-L6-v2. Su objetivo es mejorar la sensibilidad del encoder a cambios minimos de significado en pares de frases: una negacion, un numero incorrecto o dos roles intercambiados. El adaptador se entreno exclusivamente con las filas en ingles del dataset abierto Castagna, compuesto por pares minimos con negativos duros en 21 idiomas.

El modelo base all-MiniLM-L6-v2 es un transformer de tipo encoder con 6 capas y 384 dimensiones de embedding, ampliamente usado en tareas de recuperacion y similitud semantica por su bajo coste computacional. El adaptador no modifica la arquitectura ni el pooling: mantiene la longitud de contexto del modelo base y anade un ajuste de bajo rango (LoRA rank 32, alpha 64) sobre todas las capas.

Es relevante como demostracion reproducible del impacto medido de Castagna: los resultados publicados muestran mejoras en tareas de inferencia de lenguaje natural y en el propio conjunto de prueba de Castagna, aunque el autor advierte explicitamente de que se trata de un modelo de demostracion, entrenado con una sola semilla y no optimizado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: all-MiniLM-L6-v2, 6 capas) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA rank 32, alpha 64, dropout 0.05 sobre todas las capas; el base tiene aproximadamente 22,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento; el base soporta hasta 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre sentence-transformers/all-MiniLM-L6-v2, un encoder transformer de 6 capas con embeddings de 384 dimensiones y pooling medio. La adaptacion LoRA usa rango 32, alpha 64 y dropout 0.05 en todas las capas, dejando intactos el pooling, los prompts y el resto de componentes del modelo base. Para cargarlo es necesario instanciar primero el modelo base y despues llamar a `load_adapter`.

El entrenamiento utilizo 11.337 filas en ingles del dataset Castagna (version previa a la limpieza final; la publica tiene un 1,6 % menos de filas de entrenamiento), mezcladas con 48 pares de texto web general de FineWeb-Edu (licencia ODC-By 1.0) por cada lote de 128, sobre los que el modelo debia preservar las similitudes del base. La funcion de perdida combina una contrastiva in-batch entre ancla y positivo (temperatura 0.05), un margen acotado entre el positivo y el negativo propio de cada fila, y terminos que mantienen los embeddings cercanos a los del modelo base. Se entrenaron 12 epocas (846 pasos) con learning rate 3e-4, weight decay 0.03 y media exponencial de pesos (EMA 0.99), en una unica RTX 3060 durante 13 minutos. El parametro alpha permite escalar la magnitud de la actualizacion LoRA (0.5 = mitad, 1.0 = completa).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Deteccion de cambios minimos de significado: negaciones, cifras alteradas y roles intercambiados, con mejora medida frente al modelo base en el conjunto de prueba de Castagna.
- Recuperacion de informacion y ranking de documentos mediante similitud coseno entre embeddings.
- Inferencia de lenguaje natural (NLI) y parafraseo, con mejoras en XNLI, PAWS-X y NanoFEVER.
- Escalado ajustable de la actualizacion mediante alpha, para equilibrar rendimiento general y sensibilidad a matices.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un encoder, no un modelo generativo.
- Solo ingles; no hay capacidades multilingues en este adaptador.

## Casos de uso

- Busqueda semantica en corpus en ingles: el modelo genera embeddings de consultas y documentos para ranking por similitud coseno, con mejor capacidad que el base para distinguir documentos que difieren en una negacion o una cifra.
- Sistemas de preguntas y respuestas sobre documentacion: al codificar pregunta y fragmentos candidatos, el adaptador reduce falsos positivos cuando dos pasajes son casi identicos pero uno contiene un numero o una negacion distinta.
- Deduplicacion y deteccion de parafrasis: permite agrupar frases equivalentes y separar las que solo comparten estructura superficial, util en curación de datasets y control de calidad de textos.
- Filtrado de contenido en pipelines de datos: al comparar una frase de referencia con candidatos, ayuda a descartar variantes con significado invertido (por ejemplo, "mas diverso" frente a "menos diverso").
- Clasificacion por similitud zero-shot: comparar embeddings de textos con descripciones de etiquetas para tareas de categorizacion sin entrenamiento adicional.
- Evaluacion de calidad de traducciones o resumenes: medir si la salida preserva el significado de la fuente con mayor sensibilidad a cambios pequenos que el modelo base.
- Recuperacion aumentada (RAG) en ingles: como encoder de recuperacion en pipelines donde el coste de inferencia debe ser minimo (modelo de 6 capas, ejecutable en CPU).

## Benchmarks y rendimiento

Resultados publicados por el autor (puntuaciones MTEB main x 100; subconjunto en ingles para XNLI y PAWS-X). "Castagna test" es el porcentaje de triples reservados en los que la parafrasis queda mas cerca del ancla que la frase modificada; `gold_hard` es su nivel mas dificil.

| Benchmark | Base | alpha = 0.5 | alpha = 1 |
|---|---:|---:|---:|
| NevIR | 6.58 | 7.81 | 11.86 |
| XNLI | 67.50 | 70.38 | 71.64 |
| PAWS-X | 59.13 | 59.46 | 59.72 |
| STS-B | 82.03 | 82.39 | 82.26 |
| AskUbuntu | 63.48 | 63.16 | 63.56 |
| SciFact | 65.56 | 64.59 | 63.84 |
| NFCorpus | 30.95 | 31.11 | 30.80 |
| ArguAna | 48.43 | 48.64 | 48.67 |
| NanoFEVER | 73.95 | 75.33 | 75.97 |
| Castagna test (706 triples en ingles), % | 42.2 | 52.0 | 61.5 |
| Castagna test, solo `gold_hard`, % | 11.6 | 22.2 | 36.4 |

El autor advierte de que los benchmarks guiaron la eleccion de la mezcla de datos y la receta, por lo que deben leerse como resultados de desarrollo; diferencias de 1-2 puntos estan dentro del ruido. Con alpha = 1 la perdida en SciFact es de -1.7 puntos; con alpha = 0.5 ninguna tarea pierde mas de un punto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo base mas el adaptador (aproximadamente 22,7 M de parametros en el base); ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060, usada en el entrenamiento) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: sentence-transformers (con PEFT para cargar el adaptador), transformers, y exportacion a ONNX o integracion en frameworks de recuperacion como FAISS o Elasticsearch mediante los embeddings generados.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU y muy alta en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| castagna-minilm-l6-lora (adaptador sobre all-MiniLM-L6-v2) | Base ~22,7 M + LoRA rank 32 | 256 tokens (entrenamiento) | Apache 2.0 | Hugging Face (PEFT) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 512 tokens | Apache 2.0 | Hugging Face |
| Modelos de embeddings tipo BGE-small o E5-small | Del orden de decenas de millones (no disponible en detalle) | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos detallados con otros adaptadores o encoders en la informacion proporcionada; la comparativa directa disponible es la del propio adaptador frente a su modelo base en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Modelo de demostracion: una sola semilla, sin busqueda del mejor checkpoint ni de alpha; no esta ajustado para produccion.
- Sigue por debajo del azar en NevIR (11,86 frente a 25 de azar con alpha = 1): no debe usarse para detectar negaciones de forma fiable.
- Solo ingles, igual que el modelo base.
- Las puntuaciones de distintos modelos en el test de Castagna no constituyen un ranking: el test se diseno para ser dificil para algunos encoders.
- No se comprobo solapamiento entre los nueve benchmarks y los datos de entrenamiento, salvo en NevIR (sin frases ni secuencias de 8 palabras compartidas).
- Con alpha = 1 se pierde 1,7 puntos en SciFact; si importa la recuperacion general, el autor recomienda partir de alpha = 0.5.
- Licencia Apache 2.0, pero el entrenamiento uso un dataset ODC-By: debe conservarse el aviso de atribucion a Castagna.
- Riesgo de alucinacion no aplica directamente por ser un encoder; el riesgo principal es de recuperacion erronea cuando los textos difieren en matices sutiles que el modelo aun no distingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colllllab-collab/castagna-minilm-l6-lora
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset Castagna: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives
- Seccion de impacto medido del dataset: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives#measured-impact
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
