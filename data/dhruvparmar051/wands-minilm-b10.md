# DhruvParmar051/wands-minilm-b10

## Resumen

wands-minilm-b10 es un modelo de embeddings de frases (bi-encoder) obtenido al afinar `sentence-transformers/all-MiniLM-L6-v2` sobre el conjunto de datos WANDS (Wayfair ANnotation Dataset), un corpus de busqueda de productos de muebles y articulos para el hogar. Lo desarrolla Dhruv Parmar como parte de un proyecto de curso (IT594, junto a Khushali Mandalia) sobre busqueda en comercio electronico con preservacion de restricciones. El modelo actua como primera etapa densa de un recuperador hibrido BM25 + denso, seguido de un cross-encoder.

Su relevancia es acotada y muy especifica: demuestra como un modelo pequeno de 22,7 millones de parametros, afinado con solo 192 consultas y una estrategia cuidadosa de negativos duros, mejora de forma medible la recuperacion densa en un dominio vertical concreto (nDCG@10 de 0,693 a 0,731 en test). No es un modelo de proposito general ni compite con embeddings multilingues de gran escala; es una pieza de un pipeline de busqueda de producto.

La arquitectura es un transformer BERT de tipo MiniLM con 6 capas y 384 dimensiones de embedding, con una longitud maxima de secuencia de 256 tokens. La licencia es Apache 2.0 y el modelo solo esta entrenado y evaluado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT MiniLM (bi-encoder), 6 capas, dimension de embedding 384 |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en fp32; compatible con text-embeddings-inference) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Tamano del repositorio | 0,5 GB |
| Pipeline | sentence-similarity / feature-extraction |
| Fecha de creacion | 2026-11-24 |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un transformer BERT de 6 capas y 384 dimensiones disenado para generar embeddings de frases mediante similitud coseno. Se trata de un bi-encoder: consultas y productos se codifican de forma independiente y se comparan por producto escalar de embeddings normalizados.

El afinado se realizo exclusivamente sobre el split de desarrollo de WANDS (192 consultas); el split de test (288 consultas) no se uso ni para entrenar ni para elegir hiperparametros. Los positivos son productos etiquetados como Exact y los negativos duros son productos etiquetados como Irrelevant dentro del top 100 del modelo zero-shot; los productos Partial no se utilizan. La funcion de perdida es multiple-negatives ranking loss con similitud coseno y escala 20, un ejemplo por consulta en lotes de 32 y 32 pares (positivo, negativo duro) por consulta y epoca. Los ajustes fueron 3 epocas, learning rate 2e-5, weight decay 0,01, warm-up del 10 %, longitud maxima de secuencia 256, gradient clipping 1,0 y semilla 42, fijados antes del entrenamiento y no ajustados sobre los folds. El entrenamiento se ejecuto en GPU de Apple (PyTorch MPS) en fp32. El repositorio incluye ademas cinco modelos de fold (`folds/fold0` a `folds/fold4`) para validacion cruzada de 5 folds, cada uno con su `training.json` con ajustes, ids de consultas e historial de perdida.

## Capacidades

- Generacion de embeddings de frases y productos para busqueda semantica y similitud coseno.
- Recuperacion densa de primera etapa en pipelines hibridos BM25 + denso.
- Representacion de productos combinando `product_name`, `product_class` y jerarquia de categoria unidos por `" . "`.
- Similitud consulta-producto afinada para el dominio de muebles y articulos para el hogar.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face.
- Soporte de normalizacion de embeddings para comparacion por producto escalar.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Busqueda de producto en catalogo de muebles: codificar el catalogo completo con el modelo y servir consultas de usuario por similitud coseno, aprovechando el afinado sobre WANDS para mejorar la relevancia frente al modelo base zero-shot.
- Primera etapa de un recuperador hibrido: combinar las puntuaciones densas con BM25 mediante Reciprocal Rank Fusion (k = 60) y reordenar con un cross-encoder, configuracion que en el proyecto alcanzo 0,769 nDCG@10 en test.
- Filtrado semantico previo a un re-ranker de atributos: usar el bi-encoder para reducir el conjunto candidato y delegar las restricciones duras (color, material, tamano) a un re-ranker separado, tal como plantea el proyecto.
- Prototipado rapido de motores de busqueda vertical: al ser un modelo de 22,7 millones de parametros y 0,5 GB de repositorio, se puede desplegar en infraestructura modesta para validar una idea de producto antes de invertir en modelos mayores.
- Deduplicacion y agrupacion de fichas de producto: calcular embeddings de descripciones y agrupar por similitud para detectar productos duplicados o variantes en un catalogo.
- Evaluacion de estrategias de negativos duros: los cinco modelos de fold permiten reproducir la validacion cruzada y comparar configuraciones de entrenamiento sin tocar el split de test.
- Sistemas de recomendacion por similitud de item: usar los embeddings de producto como representacion para recuperar articulos similares a uno dado.

## Benchmarks y rendimiento

Resultados en WANDS medidos con nDCG@10. Los valores de dev son out-of-fold (cada consulta la responde el fold que no la entreno); los de test usan el modelo raiz en una unica ejecucion sobre 288 consultas.

| Sistema | Dev, zero-shot | Dev, este modelo | Test, zero-shot | Test, este modelo |
|---|---|---|---|---|
| Denso solo | 0,689 | 0,720 | 0,693 | 0,731 |
| Hibrido BM25 + denso (RRF, k = 60) | 0,740 | 0,742 | 0,729 | 0,743 |
| Hibrido + cross-encoder (ms-marco-MiniLM-L-6-v2) | 0,755 | 0,765 | 0,766 | 0,769 |

El afinado mejora claramente al recuperador denso aislado, pero detras del cross-encoder la ganancia en test es pequena (+0,003, IC 95 % [−0,004, +0,010]). Los numeros de test proceden de una ejecucion en GPU NVIDIA; una repeticion en Apple MPS coincidio dentro de 0,0005 nDCG@10.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (22,7 millones de parametros, unos 91 MB), mas el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple MPS o cualquier GPU NVIDIA modesta (GTX 1650, RTX 3060 en adelante). El autor entreno en Apple GPU con PyTorch MPS en fp32.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face; para CPU, exportacion a ONNX u otros runtimes de sentence-transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Almacenamiento: repositorio de 0,5 GB, incluyendo el modelo raiz y los cinco folds.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 en WANDS (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wands-minilm-b10 | 22,7 M | 256 | 0,731 (denso solo) | Apache 2.0 | Hugging Face |
| all-MiniLM-L6-v2 (base, zero-shot) | 22,7 M | 256 | 0,693 (denso solo) | Apache 2.0 | Hugging Face |
| ms-marco-MiniLM-L-6-v2 (cross-encoder) | no disponible | no disponible | 0,766 en pipeline hibrido (no comparable en solitario) | Apache 2.0 | Hugging Face |

La comparacion con el modelo base es la mas directa: mismo tamano y arquitectura, con una mejora de +0,038 nDCG@10 en test al usarse como recuperador denso aislado. El cross-encoder solo aparece como componente del pipeline del proyecto, no como alternativa de recuperacion de primera etapa.

## Limitaciones y advertencias

- Entrenado con solo 192 consultas de un unico catalogo de muebles de un minorista; no se espera que transfiera a otros dominios.
- El afinado mejora la relevancia pero no resuelve restricciones duras de atributos (color, material, tamano); eso lo cubre un re-ranker separado en el proyecto.
- Solo ingles; no hay soporte multilingue.
- Ventana de contexto de 256 tokens, suficiente para nombres y categorias de producto pero no para documentos largos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos de similitud fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de WANDS, hereda los sesgos del catalogo y las anotaciones de Wayfair.
- Licencia Apache 2.0 permite uso comercial, pero el conjunto de datos WANDS se distribuye bajo MIT License y conviene verificar las condiciones de atribucion al publicar resultados.
- El modelo esta pensado como componente de un pipeline, no como solucion de busqueda completa; los numeros de test provienen de una unica ejecucion y la ganancia sobre el pipeline con cross-encoder no es estadisticamente concluyente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhruvParmar051/wands-minilm-b10
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset WANDS (Wayfair): https://github.com/wayfair/WANDS
- Paper WANDS: Chen, Liu, Liu, Sun, Baltrunas y Schroeder, "WANDS: Dataset for Product Search Relevance Assessment", ECIR 2022.
- Cross-encoder usado en el pipeline: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Libreria sentence-transformers: https://www.sbert.net/
