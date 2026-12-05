# bioformers/Bioformer-8L-RetroMAE

## Resumen

Bioformer-8L-RetroMAE es un codificador BERT compacto de dominio biomédico desarrollado por el colectivo bioformers, pensado específicamente como punto de partida para construir recuperadores densos (bi-encoders) sobre literatura científica. Se obtiene continuando el preentrenamiento del checkpoint Bioformer-8L mediante el objetivo RetroMAE, diseñado para alinear el vector [CLS] con la representación semántica del texto completo, algo que el enmascaramiento clásico (MLM) no hace de forma explícita. El resultado es un encoder de 42,5 millones de parámetros, 8 capas, dimensión oculta 512 y ventana máxima de 512 tokens, con vocabulario WordPiece biomédico de 32.768 tokens.

El entrenamiento se realizó sobre aproximadamente 32 millones de títulos y abstracts de PubMed publicados hasta agosto de 2026, concatenando título y abstract en una única instancia de hasta 512 tokens. La innovación clave es el decodificador ligero de una capa que, durante el preentrenamiento, debe reconstruir una versión fuertemente enmascarada del texto a partir únicamente del vector [CLS]; ese decodificador se descarta después, por lo que el encoder liberado mantiene el tamaño y la velocidad del modelo base.

Es relevante ahora porque ofrece una alternativa de bajo coste computacional a PubMedBERT o BioBERT para inicializar sistemas de búsqueda semántica biomédica. Conviene subrayar que este checkpoint no está afinado para recuperación: sus embeddings [CLS] en crudo no sirven para búsqueda zero-shot, sino como inicialización para un ajuste contrastivo posterior (por ejemplo, con InfoNCE y negativos duros de BM25).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (transformer denso), 8 capas, 8 cabezas de atención, hidden size 512 |
| Parametros totales | 42.556.928 (aprox. 43 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (literatura biomédica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | WordPiece biomédico con distinción de mayúsculas, 32.768 tokens |
| Dimensión de embedding | 512 ([CLS]) |
| Tarea (pipeline) | feature-extraction |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT de 8 capas con hidden size 512 y 8 cabezas de atención, heredado de Bioformer-8L. Sobre ese backbone se aplica el objetivo RetroMAE: el encoder procesa una entrada con enmascaramiento whole-word al 25 %, y su vector [CLS] alimenta un decodificador de una sola capa transformer que debe reconstruir una versión del mismo texto enmascarada al 50 %. La función de pérdida combina a partes iguales la pérdida MLM del encoder y la pérdida de reconstrucción del decodificador (0,5 × MLM + 0,5 × reconstrucción). El decodificador se elimina tras el preentrenamiento, de modo que el checkpoint final conserva el tamaño del modelo base.

Los datos de entrenamiento son registros de PubMed publicados hasta agosto de 2026, excluyendo los que carecen de abstract y los que, sumando título y abstract, no alcanzan los 200 caracteres; quedaron unos 32 millones de registros. Título y abstract se concatenan en una única instancia de hasta 512 tokens, de forma que cada representación [CLS] corresponde a un registro PubMed completo. En el conjunto de validación, la pérdida de reconstrucción del decodificador bajó de 6,11 (paso 10.000) a 2,97 (paso 600.000), mientras la pérdida MLM del encoder se mantuvo estable (de 1,43 a 1,41; perplejidad sobre tokens enmascarados de 4,18 a 4,10). No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de texto biomédico: produce un vector [CLS] de 512 dimensiones por registro (título + abstract) para tareas de representación y recuperación.
- Inicialización para bi-encoders de recuperación densa: pensado para ajuste contrastivo con InfoNCE y negativos duros.
- Extracción de características (feature-extraction): representaciones intermedias utilizables para clasificación, clustering o reranking tras el ajuste correspondiente.
- Enmascaramiento y modelado de lenguaje (fill-mask) heredado del backbone BERT, aunque el pipeline declarado es feature-extraction.
- Capacidad multilingüe: limitada al inglés biomédico; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda semántica de literatura biomédica: inicializar un bi-encoder con este checkpoint y afinarlo con pares pregunta–artículo de BioASQ para recuperar abstracts relevantes de PubMed mediante un índice FAISS de producto interno exacto.
- Recuperación híbrida léxico-densa: combinar las puntuaciones del recuperador denso afinado con BM25 mediante fusión de rangos recíproca (RRF, k = 60), aprovechando que BM25 obtiene MAP 0,280 y el denso aporta señal semántica complementaria.
- Sistemas de revisión sistemática y síntesis de evidencia: indexar grandes corpus de abstracts y recuperar candidatos por similitud semántica para cribado posterior por revisores humanos.
- Asistencia a la búsqueda clínica: responder consultas formuladas en lenguaje natural sobre literatura médica usando el encoder afinado como primer estadio de recuperación antes de un reranker.
- Clasificación y agrupamiento de documentos científicos: usar los embeddings de 512 dimensiones para clustering temático o clasificación de registros PubMed tras un ajuste ligero con cabecera supervisada.
- Reranking de resultados: emplear las representaciones del encoder como señal adicional en una etapa de reordenación sobre los candidatos devueltos por BM25.
- Investigación en recuperación de información: banco de pruebas de bajo coste (43 M de parámetros) para experimentar con objetivos contrastivos, minería de negativos duros y estrategias de pooling.

## Benchmarks y rendimiento

Los resultados corresponden a bi-encoders afinados desde cada backbone con las mismas preguntas de entrenamiento de BioASQ Task 12B, los mismos negativos duros de BM25 y los mismos hiperparámetros; evalúan el recuperador resultante, no este checkpoint en zero-shot. Recuperación con índice FAISS IndexFlatIP sobre todos los abstracts de PubMed, 340 preguntas de los cuatro lotes de test oficiales de BioASQ Task 12B, top 1.000 artículos por pregunta.

| Backbone | MAP | MAP@10 | NDCG@10 | Hit@1 | Hit@10 | Hit@100 | Recall@1 | Recall@10 | Recall@100 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| BioBERT | 0,021 | 0,021 | 0,039 | 4,7 % | 16,5 % | 31,8 % | 0,8 % | 2,4 % | 7,1 % |
| PubMedBERT | 0,039 | 0,046 | 0,082 | 13,2 % | 29,7 % | 50,3 % | 1,5 % | 4,7 % | 10,9 % |
| Bioformer-8L | 0,035 | 0,040 | 0,071 | 10,0 % | 27,1 % | 51,5 % | 1,3 % | 4,2 % | 10,6 % |
| Bioformer-RetroMAE | 0,053 | 0,058 | 0,100 | 13,5 % | 35,0 % | 57,9 % | 2,3 % | 5,7 % | 14,1 % |

Recuperación léxica e híbrida (fusión RRF con k = 60; pesos BM25/denso por fila):

| Configuración | Modelo | MAP | MAP@10 | NDCG@10 | Hit@1 | Hit@10 | Hit@100 | Recall@1 | Recall@10 | Recall@100 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Léxica | BM25 | 0,280 | 0,276 | 0,391 | 43,2 % | 80,6 % | 92,1 % | 6,6 % | 24,8 % | 57,9 % |

No se han publicado en la información disponible más resultados de recuperación híbrida que la fila de BM25.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (43 M de parámetros, unos 170 MB de pesos) más el espacio de activaciones para lotes de hasta 512 tokens; en fp16 o bf16 baja a unos 85 MB.
- GPU recomendadas: cualquier GPU moderna sirve; para indexación a gran escala se recomiendan A100, H100 o L4 por throughput, y RTX 4090 o RTX 3090 para experimentación.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers, Text Embeddings Inference (el modelo está etiquetado como compatible con endpoints), vLLM para extracción de embeddings, y exportación a ONNX; no se han publicado variantes GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste por documento muy inferior al de PubMedBERT (110 M de parámetros) o BioBERT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de embedding | MAP en recuperación biomédica (tras ajuste) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bioformer-8L-RetroMAE | 43 M | 512 | 512 | 0,053 | Apache 2.0 | Hugging Face |
| Bioformer-8L | 43 M | 512 | 512 | 0,035 | Apache 2.0 (según modelo base) | Hugging Face |
| PubMedBERT | 110 M | 512 | 768 | 0,039 | no disponible en esta ficha | Hugging Face |
| BioBERT | 110 M | 512 | 768 | 0,021 | no disponible en esta ficha | Hugging Face |

Bioformer-8L-RetroMAE obtiene el mejor MAP de la comparativa con el menor número de parámetros, lo que reduce el coste de indexación y de entrenamiento contrastivo frente a PubMedBERT y BioBERT.

## Limitaciones y advertencias

- No está afinado para recuperación: los embeddings [CLS] en crudo no están diseñados para búsqueda semántica zero-shot; hay que ajustarlo con un objetivo contrastivo antes de usarlo en producción.
- Solo inglés: el vocabulario y los datos son de literatura biomédica en inglés; el rendimiento en otros idiomas no está documentado.
- Ventana de 512 tokens: los documentos más largos que un título más un abstract deben truncarse, con la consiguiente pérdida de información.
- Dominio restringido: entrenado exclusivamente con PubMed; su comportamiento fuera del ámbito biomédico no está evaluado.
- Riesgo de sesgo: al derivar de literatura publicada, puede heredar sesgos de cobertura, idioma y temática de PubMed.
- Riesgo de alucinación: no aplica directamente, ya que es un encoder de representación y no genera texto; el riesgo reside en recuperaciones irrelevantes si el ajuste es deficiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de PubMed y de BioASQ empleados en el ajuste.
- Cifras de benchmarks condicionadas: los resultados dependen del protocolo de ajuste (InfoNCE, τ = 0,05, 100 negativos BM25, 10 épocas); cambios en estos hiperparámetros alteran el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bioformers/Bioformer-8L-RetroMAE
- Modelo base Bioformer-8L: https://huggingface.co/bioformers/bioformer-8L
- Paper de RetroMAE (EMNLP 2022): https://aclanthology.org/2022.emnlp-main.35/
