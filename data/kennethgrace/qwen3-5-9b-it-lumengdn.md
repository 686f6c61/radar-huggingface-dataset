# kennethgrace/Qwen3.5-9B-IT-LumenGDN

## Resumen

Qwen3.5-9B-IT-LumenGDN es un experimento de cirugía de modelos publicado por el usuario kennethgrace sobre el modelo post-entrenado Qwen/Qwen3.5-9B. La intervención sustituye las ocho capas de atención del donante por capas Gated DeltaNet, de modo que las 32 capas del transformer pasan a ser recurrentes y el modelo deja de necesitar caché KV: mantiene un estado asociativo de tamano fijo (84,50 MiB en fp32) con actualización O(1) por token, independientemente de la longitud de contexto. Parte de una arquitectura híbrida 3:1 de Qwen (24 capas ya eran DeltaNet y solo 8 eran atención), por lo que el trabajo consiste en plegar esas 8 capas restantes.

El autor advierte de forma explícita que el modelo "no ha sido curado": las 24 capas DeltaNet conservan los pesos del donante, pero las 8 capas plegadas son trasplantes que nunca han recibido un paso de gradiente y pierden la posición rotatoria en el plegado. Por tanto, la salida esperada es degradada y el repositorio se publica como punto de partida para un entrenamiento posterior y como registro verificable del trasplante, no como modelo desplegable. Se anuncia una versión curada bajo el nombre Qwen3.5-9B-IT-LumenGDN-Healed.

El interés técnico reside en la ingeniería del plegado: verificación capa a capa frente al decodificador original de Qwen en fp64, tratamiento de convenciones divergentes entre librerías (RMSNorm centrada, escala de query, escala de decaimiento por cabeza, agrupación de cabezas q/k) y la novedad de que a este tamano el `lm_head` está destado (1.017B parámetros propios), lo que obliga al loader a reconstruirlo desde `qwen35.json` para no leer logits a través del embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente puro: 32 capas Gated DeltaNet (linear attention), sin atención softmax ni caché KV |
| Parametros totales | 9.559.617.152 (9.560B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado recurrente es constante en T; el límite práctico lo fija el entrenamiento del donante, no se documenta) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles (hereda tokenizer y chat template de Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con loader propio `modeling_qwen35_lumen.py` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un híbrido con patrón `lllA` repetido ocho veces: 24 de sus 32 capas ya son Gated DeltaNet y 8 son atención. La cirugía pliega esas 8 capas de atención en DeltaNet conservando la geometría de cabezas de la atención original (16 cabezas a 256), con convoluciones cortas de identidad causal para que la capa calcule exactamente las proyecciones trasplantadas y gane la convolución durante el entrenamiento. Las 24 capas DeltaNet originales se trasplantan exactamente: verificadas a escala completa contra la capa decodificadora de Qwen en fp64 sobre una sonda de 64 tokens, todas coinciden con coseno 1 − 1,7e-9 o mejor, y la peor con 4,6e-4 relativo; el residuo proviene de que Lumen normaliza L2 queries y claves con `F.normalize` mientras Qwen suma 1e-6 dentro de la raíz, y con el epsilon de Qwen todas coinciden a 3,0e-7, el suelo de fp32 de los casts.

El trasplante maneja cuatro convenciones divergentes entre librerías (tres silenciosas): una RMSNorm centrada que almacena `scale - 1`, una escala de query `1/sqrt(d_k)` que la norma de salida no absorbe y una escala de decaimiento por cabeza fuera del softplus. Una quinta aparece por encima de 0,8B: el donante ata cada par q/k a dos cabezas de valor (16 sirviendo a 32) y Qwen deshace el atado con un `repeat_interleave` antes de su kernel, de modo que el escaneo es diagonal y la agrupación es compartición de pesos solo en la proyección; aquí las filas atadas se duplican. Cada capa plegada se calibra contra lo que el donante alimentaba a `o_proj` en 2.048 tokens (rms de 0,038 a 0,844 creciendo con la profundidad) y escribe a la mitad de esa amplitud. No hay entrenamiento posterior: el propio autor indica que las 8 capas plegadas nunca han tomado un gradiente y que el modelo debe considerarse un punto de partida.

El recuento de parámetros sube en 606M respecto al camino de texto del donante (8.954B): 403M son las filas q/k atadas duplicadas (copias exactas en la inicialización) y la mayor parte del resto es la ampliación de 4 a 16 cabezas clave-valor en el plegado. Se excluyen la torre de visión (456,0M) y la cabeza de predicción multi-token (243,3M); la amputación es idéntica en logits al camino de texto del donante (max |logit diff| = 0,000e+00 sobre 512 tokens).

## Capacidades

- Generación de texto autoregresiva con decodificación paralela sobre toda la secuencia o en streaming token a token con estado recurrente.
- Inferencia con memoria constante: el estado asociativo ocupa 84,50 MiB en fp32 sea cual sea la longitud de secuencia, sin caché KV.
- Conserva el tokenizer y el chat template de Qwen3.5-9B, incluida la apertura de un bloque think salvo que se renderice con `enable_thinking=False`.
- Razonamiento e instrucciones: procede de un donante post-entrenado (instruct), aunque la calidad se ve degradada por las capas sin entrenar.
- Tool calling y capacidades de agente: no verificadas en esta versión; el chat template del donante las contempla, pero el autor no las garantiza tras la cirugía.
- Multilingüismo: heredado del tokenizer de Qwen3.5-9B, sin evaluación publicada para este modelo.
- Visión y audio: no soportados (torre de visión amputada).

## Casos de uso

- Investigación en atención lineal y modelos recurrentes: sirve como banco de pruebas verificable para estudiar cómo se comporta un transformer híbrido convertido a recurrente puro, con el registro del trasplante incluido en el repositorio.
- Punto de partida para entrenamiento de curación: el caso de uso declarado por el autor es iniciar el ajuste que convierta las 8 capas plegadas en capas DeltaNet funcionales y publique la versión Healed.
- Validación de portabilidad entre librerías: las comprobaciones en fp64 capa a capa permiten auditar la equivalencia numérica entre la implementación de Qwen y la de Lumen, útil para quien integre kernels de atención lineal.
- Inferencia de secuencias muy largas en entornos con memoria acotada: al no existir caché KV, el consumo de memoria no crece con el contexto, lo que resulta atractivo para prototipos de streaming continuo una vez curado el modelo.
- Estudio de plegado de GQA: el tratamiento de la compartición de pesos q/k (16 cabezas sirviendo a 32) documentado aquí es reusable para otras cirugías sobre modelos con grouped-query attention.
- Docencia y divulgación: el repositorio documenta convenciones sutiles (RMSNorm centrada, escalas de query y decaimiento) con verificación numérica, material útil para explicar cirugía de modelos con rigor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad; solo cifras de verificación numérica del trasplante (coseno ≥ 1 − 1,7e-9 en las 24 capas exactas, 4,6e-4 relativo en la peor, 3,0e-7 con el epsilon de Qwen) y la equivalencia de logits del camino de texto amputado (0,000e+00 sobre 512 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 38,3 GB en safetensors; en fp16/bf16 los 9.560B parámetros ocupan aproximadamente 19,1 GB, más el estado recurrente de 84,50 MiB en fp32 por secuencia y los buffers de activación.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con margen; una RTX 4090 (24 GB) queda muy justa para bf16 y exigiría cuantización, no documentada.
- Cabe en GPU de consumo: solo con cuantización, y no se publican pesos GGUF ni recetas de cuantización; el loader propio dificulta además el uso de herramientas estándar.
- Opciones de despliegue: no es una arquitectura de `transformers` (`AutoModel` no lo carga). Requiere la librería Lumen (`pip install git+https://github.com/latticedynamics/lumen.git@v0.8.1`) y el `modeling_qwen35_lumen.py` del repositorio, con las funciones `load_creature`, `model(...)` para decodificación paralela y `model.prefill`/`model.step` para streaming. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Por diseño, el coste por token es O(1) en el estado recurrente, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado recurrente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-IT-LumenGDN | 9.560B | no disponible | 84,50 MiB constante | Apache 2.0 | Hugging Face, requiere Lumen |
| Qwen/Qwen3.5-9B (donante) | 9.653B | no disponible | caché KV que crece con T | Apache 2.0 | Hugging Face, transformers |
| Qwen3.5-4B-LumenGDN | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, requiere Lumen |
| Qwen3.5-0.8B-LumenGDN | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face, requiere Lumen |

Las dos variantes menores del mismo autor (0,8B y 4B) aplican el mismo procedimiento sobre donantes base; esta es la primera aplicación sobre un donante instruct y la primera con `lm_head` destado. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Salida degradada por diseño: las 8 capas plegadas nunca han recibido un paso de gradiente y pierden la posición rotatoria en el plegado; el autor desaconseja explícitamente su despliegue.
- No es una arquitectura de `transformers`: `AutoModel` falla; se necesita Lumen v0.8.1 y el loader del repositorio. Además, `pip install lumen` instala una librería de visualización distinta, no la arquitectura requerida.
- Riesgo de logits incorrectos si se ignora `"tie_word_embeddings": false` en `qwen35.json`: un loader que leyera los logits a través del embedding no fallaría, pero produciría logits erróneos en todas las posiciones.
- Sin benchmarks: no hay ninguna evaluación de calidad, seguridad ni sesgos publicada; se desconoce el impacto real de la cirugía más allá de la degradación advertida.
- Idiomas no documentados: aunque hereda el tokenizer multilingüe del donante, no se especifica qué idiomas mantiene tras la intervención.
- Sin soporte de visión ni de predicción multi-token: ambas cabezas fueron amputadas.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de entrenamiento de curación hace inviable un uso en producción con las garantías habituales.
- Ecosistema limitado: sin pesos GGUF, sin integración en vLLM, llama.cpp, Ollama o TGI, y sin métricas de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kennethgrace/Qwen3.5-9B-IT-LumenGDN
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del donante: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Variante 0,8B: https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN
- Variante 4B: https://huggingface.co/kennethgrace/Qwen3.5-4B-LumenGDN
- Librería Lumen: https://github.com/latticedynamics/lumen
- Release fijada de Lumen: https://github.com/latticedynamics/lumen.git@v0.8.1
