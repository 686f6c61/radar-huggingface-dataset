# ahrazzle/aletheia-operator-fingerprint

## Resumen

Aletheia Operator Fingerprint (release `Aletheia-OperatorFingerprint-INT8-mlabs`) es un micro-modelo de embeddings de 502.764 parámetros desarrollado por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`) que convierte descripciones de ideas matemáticas o algorítmicas en vectores unitarios de 64 dimensiones, de modo que dos descripciones puedan compararse midiendo el ángulo entre ellas. El objetivo no es generar texto, sino detectar equivalencias de operadores entre disciplinas distintas ignorando la terminología superficial, un problema que la propia model card denomina "vocabulary smuggling".

El modelo se construye desde cero sin pesos de terceros: un fingerprint textual de 3.072 dimensiones (n-gramas de caracteres de longitud 3 a 5 hasheados más cubos de tokens filtrados) se proyecta mediante un MLP de dos capas (`3072 -> 160 -> 64`) sobre la esfera unitaria. Se distribuye en INT8 con una carga binaria de 0,6366 MiB (0,8199 MiB en JSON base64 sin pickle) y se ejecuta íntegramente en CPU, sin GPU.

Su relevancia ahora es la de un componente auxiliar barato y local: sirve como indicio rápido y orientativo de que un puente entre dominios merece comprobarse. No es un motor de demostración matemática y la model card recuerda que cualquier equivalencia afirmada requiere una prueba formal exacta. Las cifras de descarga y popularidad son muy bajas (74 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas (`3072 -> 160 -> 64`) con ReLU; embedding contrastivo sobre la esfera unitaria `S^63` con adversario de dominio |
| Parametros totales | 502.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding por descripción, no generativo) |
| Tipos de cuantizacion | INT8 simétrico por fila de salida de pesos; deriva máxima FP32↔INT8 de 0,000861 en coseno |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON base64 con carga sin pickle (0,8199 MiB); carga binaria INT8 (0,6366 MiB); librería `custom` |

## Arquitectura y entrenamiento

El pipeline parte de una representación log-TF-IDF normalizada L2 de 3.072 dimensiones compuesta por 2.048 n-gramas de caracteres (3 a 5) hasheados y 1.024 cubos de tokens filtrados de artefactos de dominio. Sobre esa entrada se aplica un MLP de dos capas con activaciones ReLU que proyecta a un vector de 64 componentes normalizado a longitud 1, de forma que la similitud entre dos ideas equivale a medir el ángulo entre ambos vectores. El entrenamiento es contrastivo y se complementa con una cabeza adicional de clasificación adversaria de dominio con gradient reversal: mientras el dominio intenta predecir el campo científico del texto, el embedding principal recibe el gradiente invertido y aprende a no retener esa información de tema.

La model card concreta 12 dominios científicos (`astro_cosmo`, `bio_neuro`, `formal_proof`, `fractal_scale`, `general_math`, `geometry_optics`, `hardware_gpu`, `heritage_medieval`, `info_code`, `ml_quant`, `network_graph`, `quantum_physics`) y 16 clases estructurales de operador (`OP01` a `OP16`, desde `OP01_MINIMAX_LP_DUALITY` hasta `OP16_FORM`), seleccionados estrictamente por puntuación de validación (1,9096 de AUROC de validación combinada) frente a alternativas lineales y residuales más profundas. El detalle novedoso es el uso de negativos duros anti-smuggling: pares que comparten vocabulario pero no operador, tratados explícitamente como pares a separar. La cuantización asigna un factor de escala por fila de salida de pesos, lo que mantiene el fichero por debajo de un mebibyte con una deriva de coseno de 0,000861. El número total de tokens de entrenamiento, la composición exacta del dataset y el uso de RLHF/DPO no están disponibles.

## Capacidades

- Generación de embeddings de 64 dimensiones para descripciones de ideas matemáticas y algorítmicas, con similitud por ángulo en la esfera unitaria.
- Detección de equivalencia de operadores entre dominios distintos (por ejemplo, física y biología) con detección de smuggling léxico.
- Discriminación anti-smuggling en pares que comparten superficie pero no operador subyacente.
- Clasificación auxiliar de dominios y de clases de operador (`OP01`–`OP16`) en la fase de entrenamiento y validación.
- Inferencia en CPU pura con Python, `torch` y `numpy`, sin requisito de GPU (`CUDA_VISIBLE_DEVICES=""`).
- Carga de pesos sin pickle, lo que elimina la ejecución de código arbitrario durante la carga.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Búsqueda de analogías entre campos: indexar descripciones de operadores matemáticos de distintas disciplinas como vectores de 64 dimensiones y recuperar los más cercanos por similitud coseno para que un investigador compruebe posibles puentes entre áreas.
- Filtrado previo de literatura o notas técnicas: puntuar pares de resúmenes y descartar candidatos con solapamiento léxico alto pero operador distinto antes de dedicar tiempo a demostraciones manuales.
- Recomendación de referencias cruzadas en una base documental científica: usar el modelo como reranker barato (p50 de 0,6170 ms por par) sobre un conjunto inicial recuperado por BM25, aprovechando su AUROC de 0,9693 en negativos duros.
- Agrupación temática invariante a jerga: agrupar fragmentos de código, especificaciones de hardware o notas de laboratorio por estructura algorítmica en lugar de por tema declarado, gracias al adversario de dominio.
- Servicio de apoyo en entornos sin GPU: desplegar el modelo en contenedores CPU ligeros (payload INT8 de 0,6366 MiB) como señal orientativa en un panel de revisión matemática o en un asistente de estudio.
- Validación de pipelines de embeddings: usar la deriva de coseno de 0,000861 entre FP32 e INT8 como referencia de tolerancia al cuantizar otros modelos de la colección Aletheia.
- Filtrado de corpus para curación de datasets: separar pares de descripciones que comparten palabras clave pero no operador, reduciendo falsos positivos en etiquetados automáticos de equivalencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| AUROC en negativos duros anti-smuggling | 0,9693 | Baseline léxico BM25/TF-IDF: 0,3148 |
| Correlación de Pearson con solapamiento léxico en negativos duros | -0,6007 | Baseline léxico: +0,7887 |
| AUROC global de ranking | 0,9229 | Modelo lineal más simple: 0,9562 |
| Latencia CPU p50 por par | 0,6170 ms | Intel Core i9-11900H |
| Latencia CPU p99 por par | 1,5390 ms | Intel Core i9-11900H |
| Deriva máxima de coseno FP32↔INT8 | 0,000861 | — |
| AUROC de validación combinada (selección) | 1,9096 | Frente a alternativas lineales y residuales más profundas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB en GPU; el modelo corre en CPU con 0,6366 MiB de pesos INT8 (0,8199 MiB en JSON base64) más el fingerprint de 3.072 dimensiones por entrada.
- GPU recomendadas: no se requiere ninguna; la model card indica CPU pura con `CUDA_VISIBLE_DEVICES=""`.
- Cabe en cualquier CPU consumer, incluido un Intel Core i9-11900H de referencia; no hay mínimo de GPU, memoria de sistema ni CUDA documentados.
- Opciones de despliegue: Python con `torch` y `numpy` y la librería `custom` del repositorio; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es generativo ni usa pesos GGUF o safetensors.
- Latencia y throughput: p50 de 0,6170 ms y p99 de 1,5390 ms por par en un i9-11900H; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia Operator Fingerprint (este) | 502.764 | no disponible (embedding) | AUROC duro 0,9693; global 0,9229 | Apache 2.0 | Hugging Face (librería `custom`) |
| Baseline léxico BM25/TF-IDF citado en la model card | no disponible | no disponible | AUROC duro 0,3148; correlación léxica +0,7887 | no disponible | Baseline de comparación interna |
| Modelo lineal de la model card | no disponible | no disponible | AUROC global 0,9562 | no disponible | Baseline de comparación interna |
| Modelos comparables de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | No se citan alternativas externas en la información disponible |

No se dispone de modelos comparables de terceros con datos verificados en la información proporcionada; las únicas referencias cuantitativas son los baselines internos de la propio model card.

## Limitaciones y advertencias

- El AUROC global (0,9229) es inferior al de un modelo lineal más simple (0,9562); la ventaja del modelo se concentra en los negativos duros anti-smuggling.
- Es un indicio orientativo, no un motor de prueba: la model card exige una demostración matemática exacta para cualquier equivalencia afirmada.
- Solo soporta inglés (`en`); no hay datos de rendimiento en castellano ni en otros idiomas.
- Longitud de contexto, composición del dataset y número de tokens de entrenamiento no están disponibles, lo que dificulta evaluar cobertura y sesgos.
- El tag y la librería son `custom` y el formato de pesos es JSON base64 propio: no encaja directamente en ecosistemas estándar de inferencia.
- Se desconocen sesgos por dominio o idioma; el diseño adversario reduce la señal de dominio, pero no se documentan evaluaciones de equidad.
- Licencia Apache 2.0: uso comercial y modificación permitidos con atribución, sin restricciones adicionales documentadas.
- Los números de uso son muy bajos (74 descargas, 0 likes) y la versión fue actualizada el 2026-12-21, por lo que el modelo es joven y poco probado fuera del contexto del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-operator-fingerprint
- Referencia a la variante INT8: https://huggingface.co/ahrazzle/Aletheia-OperatorFingerprint-INT8-mlabs
- Colección de especialistas Aletheia: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub (harness de verificación): https://github.com/Foundation-0/aletheia
- Estándares de cuantización: https://github.com/Moissanite-Labs/quant
- Licencia: https://huggingface.co/ahrazzle/Aletheia-OperatorFingerprint-INT8-mlabs/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
