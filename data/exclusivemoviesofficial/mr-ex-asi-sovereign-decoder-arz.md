# ExclusiveMoviesOfficial/MR-EX-ASI-Sovereign-Decoder-arz

## Resumen

MR-EX-ASI-Sovereign-Decoder-arz es un modelo de lenguaje de nivel byte (byte-level LM) orientado al arabe, desarrollado por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) bajo la arquitectura interna MR-EX-ASI. Se trata de un transformer decoder-only de escala de referencia con 116.552 parametros, disenado como ejercicio de validacion tecnica mas que como modelo de produccion, segun indica su propia model card.

El modelo opera sobre bytes crudos (vocabulario de 256 tokens) en lugar de subpalabras, lo que elimina la dependencia de un tokenizer y permite medir el rendimiento directamente en bits por byte (BPB). Su relevancia actual es metodologica: la model card documenta de forma inusualmente rigurosa la reproducibilidad bit a bit del entrenamiento y compara el efecto de la codificacion posicional (RoPE + sinusoidal aditiva) frente a una linea base sin posiciones, mostrando una mejora media de 0,1233 BPB en cinco semillas.

Con 116.552 parametros y una ventana de 2048 posiciones, no compite con modelos de produccion; su utilidad reside en servir como referencia reproducible para estudiar arquitecturas y protocolos de evaluacion en modelos byte-level para arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, RoPE (interleaved base 10000) + posiciones sinusoidales aditivas, FFN GELU, embeddings atados |
| Parametros totales | 116.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (entrenado sobre Tatoeba Arabic); no se declaran otros idiomas |
| Licencia | Proprietary-Exclusive-Movies-Ltd (license: other) |
| Formato de pesos | No disponible (tamano del repo: 0,0 GB) |

Otros campos de configuracion documentados: vocab_size 256 (bytes crudos), hidden_size 64, num_hidden_layers 2, num_attention_heads 4, intermediate_size 256, num_dialects 1 (embedding presente pero sin uso en esta ejecucion), dialect_embedding_size 8, layer_norm_epsilon 1e-5.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con bloques pre-norm, atencion con cache KV, embeddings de entrada y salida atados y una combinacion de codificacion posicional: RoPE con politica interleaved base 10000 mas posiciones sinusoidales aditivas. Incluye un embedding opcional de dialecto (dimension 8) que no se utilizo en este entrenamiento. La inicializacion fija LayerNorm a peso 1 y sesgo 0, el resto de sesgos a 0 y las matrices con N(0, 0,02) mediante generador con semilla.

El entrenamiento se realizo sobre Tatoeba Arabic (ara_sentences.tsv.bz2, sha256 875c7a34...55d9, licencia CC-BY-2.0-FR), con una regla de particion determinista basada en el hash SHA-256 del identificador de frase (modulo 10 igual a 0 para el conjunto de validacion). El conjunto de entrenamiento contiene 2.723.676 bytes (62.099 frases) y el de validacion 305.557 bytes (6.921 frases), de los que se puntuaron 305.152 bytes. Se entrenaron 40.000 pasos con batch 1 y secuencia 2048, equivalentes a 81.920.000 bytes vistos, con optimizador Adam, learning rate 5e-3, warmup de 1.000 pasos y recorte de norma de gradiente a 1,0, en una Tesla T4 con torch 2.11.0+cu130, en 618,6 segundos.

La innovacion destacable es metodologica: la model card demuestra reproducibilidad bit a bit (mismo BPB hasta el ultimo decimal en una repeticion en sesion separada) y separa el efecto de la informacion posicional del efecto de la arquitectura mediante un brazo intermedio con posiciones sinusoidales sin parametros adicionales.

## Capacidades

- Generacion de texto a nivel de byte en arabe, con modelado de la distribucion del siguiente byte.
- Modelado de lenguaje autoregresivo con ventana de 2048 bytes.
- Evaluacion directa en bits por byte (BPB) sin tokenizer intermedio.
- Soporte de cache KV para generacion incremental.
- Embedding de dialecto presente en la arquitectura (no entrenado en esta ejecucion).
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente; es un modelo de referencia de escala minima.
- Capacidad multilingue: no documentada; el entrenamiento se limita a arabe.

## Casos de uso

- Investigacion de arquitecturas byte-level: el modelo sirve como linea base reproducible para comparar codificaciones posicionales (sin posiciones, sinusoidales, RoPE) bajo un protocolo fijo de semillas, presupuesto de tokens y metrica BPB.
- Validacion de pipelines de entrenamiento: al ser bit-reproducible en una T4 con una version concreta de torch, permite verificar que un entorno de entrenamiento reproduce resultados hasta el ultimo decimal antes de escalar a modelos mayores.
- Estudio de tokenizacion alternativa: permite medir el coste y beneficio de operar sobre bytes crudos frente a tokenizadores de subpalabras en arabe, usando BPB como unidad comparable entre enfoques.
- Docencia y formacion en transformers: con 116.552 parametros y dos capas, el modelo se puede inspeccionar, entrenar y analizar en una GPU consumer o incluso en CPU en tiempos razonables.
- Analisis de varianza entre semillas: la documentacion de cinco semillas con margenes entre 0,000005 y 0,294953 BPB lo convierte en un caso de estudio sobre la fragilidad de las comparaciones de un solo seed.
- Evaluacion de tecnicas de regularizacion o inicializacion: su configuracion pequena y su protocolo de evaluacion fijo permiten probar cambios de inicializacion (matrices N(0, 0,02), sesgos a cero) y medir su efecto en BPB con bajo coste computacional.
- Prototipado de modelos especializados en arabe a escala de juguete: util como punto de partida para experimentar con el embedding de dialecto o con datos adicionales antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Metrica: bits por byte (BPB) en conjunto de validacion retenido, con precision de siguiente byte. Presupuesto comun: 81.920.000 bytes vistos, secuencia 2048, batch 1.

| Modelo / brazo | Parametros | BPB retenido | Precision siguiente byte | Tiempo |
|---|---|---|---|---|
| Inicializacion seed-0 (sin entrenar) | 116.552 | 7,99751 | 0,78% | — |
| Transformer sin posiciones | 115.328 | 2,41524 | 38,91% | 669,7 s |
| Transformer con posiciones sinusoidales | 115.328 | 1,67399 | 57,29% | 670,4 s |
| Sovereign decoder (este modelo, seed 0) | 116.552 | 1,49167 | 62,08% | 618,6 s |

Variacion entre semillas (decoder frente a transformer con posiciones, mismo presupuesto y contexto):

| Semilla | Decoder BPB | Transformer con posiciones BPB | Margen (bits/byte) |
|---|---|---|---|
| 0 | 1,49167 | 1,67399 | 0,18232 |
| 1 | 1,484505 | 1,779458 | 0,294953 |
| 2 | 1,636952 | 1,682183 | 0,045231 |
| 3 | 1,59575 | 1,689938 | 0,094188 |
| 4 | 1,689511 | 1,689516 | 0,000005 |

Media del decoder: 1,5797 BPB; media del transformer con posiciones: 1,7030 BPB; diferencia media: 0,1233 BPB. La direccion es consistente en las cinco semillas, pero el tamano del margen varia en un factor de aproximadamente 62.000. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (116.552 parametros, aproximadamente 0,45 MB de pesos) mas la cache KV para 2048 posiciones; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento documentado se ejecuto en una Tesla T4 (Kaggle).
- Cabe en GPU consumer: si, en cualquier RTX o equivalente, y tambien en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de referencia con codigo propio (language_models/arabic_specialized/sovereign_generation_architecture.py), el despliegue requeriria cargar los pesos en el codigo del autor. El formato de pesos no esta disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 40.000 pasos con secuencia 2048 y batch 1 en una T4 tardaron 618,6 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB retenido (mismo protocolo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-Sovereign-Decoder-arz (este modelo) | 116.552 | 2048 | 1,49167 (seed 0); media 1,5797 en 5 semillas | Proprietary-Exclusive-Movies-Ltd | Hugging Face, repo de 0,0 GB |
| MR-EX-ASI reference transformer (fila 1) | 115.328 | 64 en la comparacion original | 1,73915 a secuencia 64; 1,67399 con posiciones sinusoidales a 2048 | No disponible | Referencia interna del mismo autor |
| Transformer sin posiciones (brazo de control) | 115.328 | 2048 | 2,41524 | No disponible | Brazo experimental del mismo autor |

No se dispone de comparacion con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Escala de referencia: el propio autor indica que no es un modelo de produccion; con 116.552 parametros y 2 capas no ofrece calidad utilizable en aplicaciones reales.
- Entrenamiento limitado: 81,92 millones de bytes vistos sobre Tatoeba Arabic, un corpus de frases, no de documentos largos; el modelo no ha visto datos suficientes para generalizar mas alla de ese dominio.
- Cobertura linguistica restringida: solo arabe; no hay evidencia de capacidades en otros idiomas.
- Riesgo de alucinacion: alto en cualquier uso generativo, dado el tamano y la ausencia de ajuste por instrucciones (no se documenta RLHF, DPO ni fine-tuning instructivo).
- Margen arquitectonico no concluyente: la ventaja frente al transformer con posiciones varia entre 0,000005 y 0,294953 BPB segun la semilla, y las distribuciones de ambos brazos se solapan (el mejor transformer, 1,67399, supera al peor decoder, 1,689511); no debe citarse el margen de una sola semilla como propiedad de la arquitectura.
- Reproducibilidad condicionada: la reproducibilidad bit a bit se verifico en una Tesla T4 con torch 2.11.0+cu130 y semilla fija; no garantiza identidad en otro hardware o version de framework.
- Restricciones de licencia: licencia propietaria (proprietary-exclusive-movies-ltd, license: other); el uso comercial requiere autorizacion expresa del titular, y no se detallan condiciones en la informacion disponible.
- Disponibilidad del checkpoint: el repositorio tiene un tamano de 0,0 GB y no se especifica el formato de pesos; la carga puede requerir el codigo de arquitectura del autor.
- Embedding de dialecto sin entrenar: presente en la arquitectura pero no utilizado en esta ejecucion, por lo que no debe asumirse soporte de variantes dialectales.
- Sesgos: no documentados; el corpus Tatoeba Arabic puede introducir sesgos de dominio y de estilo de frases cortas.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Sovereign-Decoder-arz
- Kernel de entrenamiento citado en la model card: midom80802000/row2-sovereign-decoder (version 1)
- Dataset: Tatoeba Arabic (ara_sentences.tsv.bz2, sha256 875c7a34...55d9, CC-BY-2.0-FR)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
