# makoomaky/prh-text-109m-b

## Resumen

`prh-text-109m-b` es un codificador de texto BERT de 109 millones de parámetros desarrollado por Alexander Sukhochev (usuario `makoomaky`), entrenado desde cero como reproducción independiente del text encoder de 109M descrito por Balestriero y LeCun en el paper arXiv:2610.39302. Su propósito no es la generación de texto, sino la extracción de representaciones (pipeline `feature-extraction`): produce embeddings de frases y subtítulos destinados a tareas de alineamiento y recuperación multimodal.

La variante «B» corresponde a un régimen de entrenamiento en el que las ocho vistas de una misma fila proceden de un único subtítulo muestreado, de modo que los recortes y máscaras pueden diferir pero el texto no. La pérdida combina acuerdo entre vistas con SIGReg local (λ = 0,01). Fue entrenado durante 439.380 actualizaciones sobre 899.850.240 presentaciones de filas del conjunto Recap-DataComp-1B.

El modelo es relevante como referencia reproducible y ligera (108.891.648 parámetros, FP32, licencia Apache 2.0) para quienes necesitan un encoder de texto pequeño que comparta estructura de vecindad con encoders visuales congelados como DINOv2-B, y como punto de comparación frente a las variantes «G» y «N» del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, `BertModel`, `is_decoder == False`, sin pooler) |
| Parámetros totales | 108.891.648 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de la model card trunca a 64 tokens y el tokenizador base es BERT uncased (máximo habitual de 512 tokens, no confirmado en la ficha) |
| Tipos de cuantización | No se publican pesos cuantizados; el repo contiene pesos en FP32 y la arquitectura BERT admite cuantización estándar con herramientas externas |
| Idiomas soportados | No disponible (tokenizador BERT uncased; el entrenamiento usa subtítulos web, presumiblemente en inglés, sin dato confirmado) |
| Licencia | Apache 2.0 (pesos y tokenizador; subtítulos de entrenamiento CC BY 4.0) |
| Formato de pesos | `safetensors` (FP32), config y tokenizador en la raíz y checkpoints por época en `epochs/NN/model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un BERT encoder estándar de 109M parámetros, con representación por defecto tomada del token CLS (la variante WIT usa la media enmascarada). No incluye pooler, optimizador ni cabezal de tarea en los ficheros publicados. El entrenamiento se realizó desde cero durante 439.380 actualizaciones, exponiendo 899.850.240 presentaciones de filas del pool Recap-DataComp-1B; las filas pueden repetirse y cada fila dispone de dos subtítulos generados por un modelo de visión-lenguaje.

La innovación entrenable es la función de pérdida: acuerdo entre las ocho vistas de una fila (que comparten subtítulo pero difieren en recorte y máscara) más una regularización SIGReg local con peso λ = 0,01. El checkpoint de la raíz corresponde a la época 90 (FP32); también se publican las épocas 1, 2, 3, 5, 10, 25, 50 y 75, lo que permite estudiar la dinámica de entrenamiento. Se incluye `SHA256SUMS` para verificar pesos, configuración y tokenizador.

## Capacidades

- Extracción de embeddings de texto por token y por secuencia (`last_hidden_state`, pooling CLS o media enmascarada).
- Correspondencia texto-imagen indirecta: alineamiento de vecindad con representaciones visuales congeladas tipo DINOv2-B, medido con mutual 10-NN.
- Similitud semántica entre frases (evaluada en STS-B test con coseno centrado).
- Procesamiento por lotes con `padding` y `truncation` vía `AutoTokenizer`.
- Ejecución en CPU y GPU con PyTorch 2.11 y Transformers 5.27.1 (versiones probadas según la model card).
- Compatible con `text-embeddings-inference` y endpoints compatibles, según los tags del Hub.
- No tiene capacidades generativas, de tool calling, de agentes ni multimodales propias.

## Casos de uso

- Recuperación de imágenes por descripción textual: usar el embedding del encoder como consulta frente a índices vectoriales de representaciones de imagen; encaja por su alineamiento de vecindad con DINOv2-B y su bajo coste computacional.
- Indexación de catálogos de subtítulos a gran escala: 109M parámetros en FP32 permiten embeber millones de frases en CPU o con una única GPU consumer, con el modelo ejecutándose en modo `eval()` sin pooler.
- Filtrado de calidad y deduplicación semántica de datasets de captions: comparar embeddings de subtítulos para detectar duplicados o casi-duplicados en corpus web como el de Recap-DataComp-1B.
- Búsqueda semántica en bases documentales cortas: la evaluación STS-B (Spearman 0,4653 con pooling nativo) indica una señal utilizable para ranking aproximado en dominios con vocabulario cercano al de entrenamiento.
- Investigación en representación multimodal: punto de partida reproducible (con checkpoints intermedios por época y semillas) para estudiar el efecto de la pérdida de acuerdo entre vistas y SIGReg.
- Clasificación con cabezal propio: al exponerse `last_hidden_state` sin pooler, se puede añadir una capa lineal o un clasificador ligero sobre el token CLS para tareas de etiquetado de texto.
- Comparación de variantes de entrenamiento: enfrentar las variantes B, G y N para decidir el régimen de muestreo de subtítulos adecuado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación centrada en estructura de vecindad, no en rendimiento general de tareas):

| Benchmark | Métrica | Resultado |
|---|---|---|
| WIT-1024 | Mutual 10-NN frente a DINOv2-B congelado (mejor par de capas) | 0,08633 |
| WIT-1024 | Mutual 10-NN usando las dos últimas capas | 0,07354 |
| WIT-1024 | CKA lineal máximo | 0,29385 |
| STS-B test | Spearman ρ con coseno centrado y pooling nativo (CLS) | 0,4653 |
| STS-B test | Spearman ρ con coseno centrado y media enmascarada | 0,4037 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de recuperación general de frases en la información disponible. Los autores advierten de que la selección de capas se hizo sobre WIT y de que el rendimiento en recuperación general y tareas downstream requiere evaluación separada.

## Requisitos de hardware

- Modelo pequeño: 108.891.648 parámetros en FP32 equivalen a unos 0,44 GB de peso; el repo ocupa 3,9 GB por los múltiples checkpoints por época.
- VRAM estimada para inferencia en FP32: inferior a 1 GB para lotes cortos (secuencias de 64 tokens); en FP16/BF16, alrededor de 0,25–0,35 GB de pesos.
- Cabe sin problemas en cualquier GPU consumer (RTX 3060, RTX 4090) y en CPU; la model card incluye un ejemplo explícito de uso en CPU.
- GPU de datacenter (A100, H100) innecesarias salvo para embeber corpus muy grandes en paralelo.
- Opciones de despliegue: `transformers` (probado con 2.11 / 5.27.1), `text-embeddings-inference` (tag del Hub), endpoints compatibles; al ser BERT estándar en `safetensors` es convertible a GGUF o utilizable en servidores de embeddings genéricos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prh-text-109m-b (este) | 108,9M | No disponible | Alineamiento de vecindad con DINOv2-B (0,08633 mutual 10-NN en WIT-1024) | Apache 2.0 | Hugging Face |
| prh-text-109m-g | 109M (según el autor) | No disponible | Variante de régimen de subtítulos del mismo autor | Apache 2.0 (según el repo) | Hugging Face |
| prh-text-109m-n | 109M (según el autor) | No disponible | Variante de régimen de subtítulos del mismo autor | Apache 2.0 (según el repo) | Hugging Face |
| BERT-base-uncased (tokenizador de origen, no equivalente funcional) | 110M | 512 tokens | Representaciones generales de texto | Apache 2.0 | Hugging Face |

No hay disponibles comparativas publicadas frente a otros encoders de texto multimodal de tamaño similar.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni llamadas a herramientas.
- El rendimiento en recuperación general de frases y en tareas downstream no está evaluado; los números de STS-B (ρ = 0,4653) son modestos.
- La selección de capas se hizo sobre el mismo conjunto WIT usado para reportar, lo que introduce sesgo de optimización en las métricas.
- Entrenado sobre subtítulos web generados por un modelo de visión-lenguaje: pueden contener errores, información sensible y sesgos sociales, según admite la model card.
- Idiomas soportados no declarados; no usar en producción multilingüe sin validación previa.
- No evaluado para usos de alto riesgo.
- La longitud de contexto no está documentada más allá del ejemplo con truncado a 64 tokens.
- El repo incluye nueve checkpoints (raíz + 8 épocas); verificar qué fichero se carga para evitar usar una época intermedia sin querer.
- Sin descargas ni «likes» en el Hub en el momento de la consulta: proyecto de investigación, sin pruebas de producción de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/makoomaky/prh-text-109m-b
- Variante G: https://huggingface.co/makoomaky/prh-text-109m-g
- Variante N: https://huggingface.co/makoomaky/prh-text-109m-n
- Código y resultados: https://github.com/alex27594/prh-text-109m
- Directorio de entrenamiento: https://github.com/alex27594/prh-text-109m/tree/main/training
- Paper de referencia: https://arxiv.org/abs/2610.39302
- Dataset Recap-DataComp-1B (revisión): https://huggingface.co/datasets/UCSC-VLAA/Recap-DataComp-1B/tree/457c44d98651bcfdfb3cc8695f5e60a0d2705e78
- Tokenizador original: https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594
- Licencia de captions CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Perfil del autor (OpenReview): https://openreview.net/profile?id=%7EAlexander_Sukhochev1
- ORCID del autor: https://orcid.org/0009-0009-5254-3465
- LinkedIn del autor: https://www.linkedin.com/in/alexander-sukhochev-46a74a154/
