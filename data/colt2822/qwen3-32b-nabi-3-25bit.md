# colt2822/Qwen3-32B-NABI-3.25bit

## Resumen

Qwen3-32B-NABI-3.25bit es una cuantización de precisión mixta del modelo Qwen/Qwen3-32B, publicada por el usuario colt2822 el 28 de diciembre de 2026. No es un GGUF ni un safetensors estándar: emplea el formato propietario NABI versión 3, diseñado para el motor de inferencia NABI del mismo autor, y solo puede cargarse con ese motor. Reduce las matrices de proyección a 3,25 bits por peso mediante GPTQ basado en Hessian, seguido de un ajuste por destilación KL contra el modelo original.

El archivo pesa 13,94 GB y declara 40.960 posiciones de contexto, con 64 capas, 5.120 de dimensión oculta, 25.600 en la capa intermedia y 8 cabezas KV sobre 64 cabezas de atención (GQA). Su relevancia práctica es acotada pero clara: permite ejecutar un modelo de 32.000 millones de parámetros en una GPU de 24 GB, incluidas tarjetas de generación anterior como la Tesla P40 (sm_61), algo inviable con los pesos en FP16 o BF16.

La ficha debe leerse con cautela: el autor no ha comparado la calidad contra el modelo original en FP16, la evaluación se basa en un conjunto pequeño (29 respuestas) y el motor no soporta todavía decodificación especulativa con modelo auxiliar ni se ha medido el rendimiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (64 capas, 5.120 hidden, 25.600 intermediate, 64 cabezas, 8 KV heads) |
| Parametros totales | 31,21 mil millones de pesos en proyecciones (base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones declaradas; el motor admite hasta 8x con YaRN (no medido) |
| Tipos de cuantizacion | Proyecciones 3,25 bits; embedding Q4_0; head Q8_0; normas F32; activaciones INT8 con una escala por 128 entradas; KV cache FP16, Q8 o Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | NABI v3, little-endian, lectura con mmap (no compatible con GGUF ni safetensors) |

Datos adicionales del archivo: `qwen3-32b-3.25bit-kl.nabi`, 13.944.189.568 bytes (13,94 GB), SHA-256 `b44af15f7e4e76ca6057eae36c01142e408b68df491d17b418af4b43cbd1cfb2`, 3,41 bits por peso para el conjunto del archivo.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso con atención por grupos de consultas (GQA) y 64 capas. Sobre esa base, el autor aplica una cuantización GPTQ guiada por información de segundo orden (Hessian) que fija las matrices de proyección en 3,25 bits por peso, dejando las normas en F32 y el embedding y la cabeza en Q4_0 y Q8_0 respectivamente. El archivo se lee en su sitio mediante mmap, sin descomprimir a memoria, y el motor usa activaciones INT8 con una escala compartida por cada bloque de 128 entradas.

Tras el ajuste GPTQ, el autor aplica una destilación por divergencia KL contra el modelo original, de la que deriva el sufijo `kl` del archivo. No se publica el número de tokens de destilación, la composición del corpus ni si hubo fases adicionales de RLHF o DPO (el modelo base Qwen3 incorpora su propio entrenamiento post-entrenamiento, pero los detalles no aparecen en la información proporcionada). No se documentan innovaciones como atención lineal ni decodificación especulativa con modelo borrador: el motor implementa una forma de decodificación especulativa basada en copiar n-gramas coincidentes del prompt y de la salida, sin segundo modelo.

## Capacidades

- Generación de texto en general, con comportamiento de razonamiento heredado de Qwen3 (modo de pensamiento con etiquetas think).
- Generación de código: las pruebas objetivas incluyen 8 de 8 fragmentos de código ejecutable en el conjunto de evaluación del autor.
- Razonamiento matemático y algebraico: las pruebas objetivas incluyen 18 de 18 respuestas exactas.
- Seguimiento de instrucciones evaluado con 3 sondas de rúbrica por palabras clave, de las que supera 2.
- Capacidades multilingües: heredadas de Qwen3, aunque no se declaran idiomas en la ficha y no se han medido.
- No se documenta soporte de tool calling, function calling, uso de agentes ni multimodalidad en la información disponible.

## Casos de uso

- Inferencia local de un modelo de 32B en una GPU de 24 GB: el archivo ocupa 13,94 GB y el autor reporta 17.175 MiB de tarjeta con KV cache FP16 y 14.219 MiB con KV Q4, por lo que cabe en una Tesla P40, una L4 o una RTX 4090 sin offload a CPU. Es el caso de uso principal.
- Despliegue en hardware de datacenter antiguo: la Tesla P40 (sm_61, 24 GB) rinde 15,9 tok/s en greedy y hasta 37,6 tok/s con decodificación especulativa en prompts de edición, lo que permite reutilizar tarjetas fuera de soporte con modelos de 32B.
- Generación de código en entornos con restricciones de memoria: con `--spec` los prompts de código y de tests alcanzan 17,7 y 30,6 tok/s respectivamente en P40 (aceleraciones de 1,11x y 1,92x), adecuado para autocompletado interactivo en un portátil o estación con una única GPU.
- Asistente interactivo con modo de pensamiento: el CLI y el servidor del motor usan por defecto los ajustes recomendados de Qwen3 (temperature 0,6, top_p 0,95, top_k 20) para evitar bucles de repetición, lo que encaja con diálogos de varias vueltas.
- Evaluación de técnicas de cuantización agresiva: el proyecto publica perplexity (5,9437 en 128 pasajes, 20.245 tokens), sondas objetivas (26/26) y sondas de rúbrica (2/3), lo que lo hace útil como referencia para estudiar el impacto de 3,25 bits en modelos de 32B.
- Procesamiento de prompts largos en una sola GPU: el archivo declara 40.960 posiciones y el motor soporta extensión YaRN hasta 8x, aunque el autor advierte de que no hay mediciones de velocidad ni de recall en contexto largo, por lo que requiere validación propia antes de usarlo en producción.
- Entornos aislados (air-gapped): el autor ofrece cuantizaciones personalizadas y soporte de inferencia local sin conexión, según indica en la model card.

## Benchmarks y rendimiento

Evaluación de calidad publicada por el autor (conjunto propio, 29 respuestas):

| Metrica | Resultado |
|---|---|
| Perplexity (128 pasajes, 20.245 tokens) | 5,9437 |
| Perplexity WikiText-2 (test crudo, ctx=2048, KV Q8) | 8,27 (296.815 tokens) |
| Sondas objetivas | 26/26 |
| De estas, codigo ejecutable | 8/8 |
| De estas, respuestas exactas | 18/18 |
| Sondas de rubrica (palabras clave) | 2/3 |
| Respuestas degeneradas | 0/29 |

Rendimiento en Tesla P40 (24 GB), greedy, sin especulación, medido sobre el archivo previo al ajuste KL (mismo tamano y disposicion):

| Tokens en contexto | KV cache | Decode tok/s | Prefill tok/s | Memoria de tarjeta (MiB) |
|---:|---|---:|---:|---:|
| 64 | FP16 | 14,9 | 57 | 17.175 |
| 4K | FP16 | 12,7 | 137 | 17.175 |
| 16K | FP16 | 9,6 | 77 | 17.175 |
| 64 | Q8 | 14,8 | 107 | 15.247 |
| 4K | Q8 | 12,9 | 146 | 15.247 |
| 16K | Q8 | 9,6 | 91 | 15.247 |
| 64 | Q4 | 14,8 | 107 | 14.219 |
| 4K | Q4 | 13,0 | 147 | 14.219 |
| 16K | Q4 | 9,6 | 92 | 14.219 |

Decodificación especulativa en Tesla P40 (`--spec`, borradores por n-gramas):

| Prompt | Greedy tok/s | Especulativa tok/s | Aceleracion | Borradores aceptados |
|---|---:|---:|---:|---|
| code | 15,9 | 17,7 | 1,11x | 12/47 (26 %) |
| reasoning | 15,9 | 18,8 | 1,18x | 17/53 (32 %) |
| edit | 15,9 | 37,6 | 2,36x | 59/71 (83 %) |
| tests | 15,9 | 30,6 | 1,92x | 50/82 (61 %) |
| algebra | 15,9 | 20,1 | 1,26x | 23/70 (33 %) |
| Todos | 15,9 | 22,8 | 1,44x | — |

Rendimiento multi-GPU verificado (NaBi v3, KV Q8):

| GPU | Greedy tok/s | Con `--spec` tok/s | Prefill tok/s |
|---|---:|---:|---:|
| RTX 4090 (24 GB) | 60,0 | 64,1–71,9 | 518 |
| NVIDIA L4 (24 GB, 72 W) | 16,7 | 18,3–20,9 | 157 |
| Tesla P40 (24 GB, sm_61) | 15,9 | 17,7–37,6 | no disponible |

No hay comparación con el modelo base en FP16 ni con otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM mínima: algo más de 14 GB libres según el autor; la medición más baja es de 14.219 MiB con KV cache Q4.
- VRAM recomendada según contexto: 17.175 MiB con KV FP16, 15.247 MiB con KV Q8, 14.219 MiB con KV Q4.
- GPU verificadas: RTX 4090 (24 GB), NVIDIA L4 (24 GB, 72 W) y Tesla P40 (24 GB, sm_61). Cabe en tarjetas de consumo de 24 GB; no se han publicado pruebas en tarjetas de 16 GB ni en GPU AMD.
- Despliegue: exclusivamente con el motor NABI (`make -j2 cuda-engine`, requiere nvcc y GPU NVIDIA). Transformers, llama.cpp, vLLM, Ollama y TGI no pueden cargar el archivo.
- Latencia y throughput: 60,0 tok/s greedy y 518 tok/s de prefill en RTX 4090; 16,7 tok/s y 157 tok/s en L4; 15,9 tok/s horas en P40 con hasta 37,6 tok/s con especulación en prompts de edición.
- Dependencias: colocar `tokenizer.json` del modelo base junto al archivo NABI.

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Contexto | Motor | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen3-32B-NABI-3.25bit | NABI v3 | 13,94 GB | 40.960 posiciones (no medido en largo) | NABI (solo CUDA) | Apache 2.0 | 60 tok/s en RTX 4090; PPL propia 5,9437 |
| Qwen/Qwen3-32B (original, BF16) | safetensors | no disponible en la informacion | 40.960 posiciones | Transformers, vLLM, TGI, llama.cpp (GGUF) | Apache 2.0 | no disponible |
| Cuantizaciones GGUF de Qwen3-32B (p. ej. Q4_K_M) | GGUF | no disponible en la informacion | 40.960 posiciones | llama.cpp, Ollama, vLLM (GGUF) | Apache 2.0 | no disponible |

La ventaja diferencial de esta cuantización es el tamano (13,94 GB frente a las decenas de GB del BF16 y al tamano tipico de un GGUF Q4) y el soporte de GPU antiguas como sm_61. La desventaja es la dependencia de un único motor propietario y la ausencia de comparativas de calidad frente al original o frente a cuantizaciones GGUF de referencia.

## Limitaciones y advertencias

- Formato incompatible: no es GGUF ni safetensors; solo lo carga el motor NABI. Cualquier pipeline basado en Transformers, vLLM, llama.cpp, Ollama o TGI queda excluido.
- Cuantización con pérdida a 3,25 bits: el autor declara que el conjunto de evaluación es pequeno (29 respuestas), que una de las respuestas se cortó en el límite de 512 tokens y que 2 de 3 sondas de rúbrica fallaron.
- No se ha medido la pérdida de calidad frente al modelo en FP16: el autor lo indica explícitamente. La perplexity de 5,9437 usa pasajes privados y solo es comparable con otras mediciones del mismo proyecto.
- Contexto largo sin verificar: las 40.960 posiciones son declarativas y la extensión YaRN 8x no tiene resultados de velocidad ni de recall.
- Evaluación con conjunto pequeño y mayoritariamente objetiva: 26 sondas objetivas y 3 de rúbrica no sustituyen un benchmark completo como MMLU, HumanEval o GSM8K.
- Sesgos: no hay información sobre sesgos conocidos; al heredar el entrenamiento de Qwen3-32B, arrastra los sesgos del modelo base, que tampoco se documentan en la información disponible.
- Riesgo de alucinación: inherente a un modelo generativo de 32B y agravado por la cuantización; no hay una evaluación específica de fidelidad factual.
- Idioma: la ficha no declara idiomas soportados; el soporte multilingüe se asume heredado de Qwen3, pero no está verificado tras la cuantización.
- Licencia Apache 2.0, permisiva para uso comercial, igual que el modelo base.
- Documentación escasa y proyecto muy reciente: 0 descargas y 2 likes en el momento de la consulta, creado el 28 de diciembre de 2026.
- Los resultados de velocidad se midieron sobre el archivo previo al ajuste KL, no sobre el archivo publicado con el ajuste KL (el autor afirma que tienen el mismo tamano y disposicion).
- El uso greedy se recomienda solo para pruebas reproducibles; para uso interactivo el autor indica usar temperature 0,6, top_p 0,95 y top_k 20.

## Enlaces

- Hugging Face: https://huggingface.co/colt2822/Qwen3-32B-NABI-3.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio del motor NABI: https://github.com/colt2822/nabi
- Contacto del autor para cuantizaciones personalizadas: Colt@elyraon.com.co
