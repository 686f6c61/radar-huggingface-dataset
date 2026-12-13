# kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF

## Resumen

Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario kataguru. Se trata de una variante MoE (Mixture of Experts) podada mediante la tecnica REAP, que reduce el numero de expertos por capa de 256 a 208, con el objetivo de encajar el modelo completo en el estrecho margen de VRAM de una GPU de consumo de 16 GiB sin recurrir a cuantizaciones de 2 bits en los expertos.

El modelo parte del checkpoint BF16 kataguru/Qwen4-35B-A3B-No-CJK-Bleed y aplica una supresion estructural del llamado "script bleed" (fuga de escrituras no latinas) en dos capas: purga fisica de expertos especializados en chino y un amortiguamiento del lm_head sobre las filas de salida que contienen caracteres Han. El resultado es un modelo orientado a generacion estrictamente no-CJK, con enfasis en lenguas europeas (incluido finlandes) y con capacidades de vision.

La relevancia actual del modelo radica en su propuesta de "Zero-2-Bit 16 GiB Envelope": mantener calidad de cuantizacion IQ3_S en los expertos (3,66 bpw) y Q6_K en embeddings y cabeza de salida, en lugar de degradar a 2,5 bits. El autor reporta 242,2 tok/s en una RTX 5090 y 0/120 casos de fuga Han en pruebas pan-europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con MTP (multi-token prediction) y modulo de vision (mmproj) |
| Parametros totales | 50.181.867.392 (dato real en safetensors); el autor lo denomina 29B-A3B |
| Parametros activos | A3B (aproximadamente 3 mil millones activos, segun nomenclatura del autor) |
| Longitud de contexto | 32K KV en la configuracion medida (no se especifica maximo nativo) |
| Tipos de cuantizacion | 16GB-IQ3_S (expertos IQ3_S + Q6_K en embeddings/head), Q4_K_M, Q5_K_M; mmproj-Q8_0 para vision |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredada de Qwen4-35B-A3B, con 256 expertos por capa en el modelo original y 208 tras la poda REAP. El autor aplica ademas un MTP (multi-token prediction) en la capa 40, que conserva el 99,10% de la energia BF16. La variante incorpora un modulo de vision separado (mmproj) para tareas image-text-to-text.

El proceso de construccion parte del checkpoint BF16 kataguru/Qwen4-35B-A3B-No-CJK-Bleed (version v1.2-a050 con lm_head escalado a 0,55). La poda REAP elimina 48 expertos por capa, bloqueando 1.152 de 1.152 expertos entrenados por Kataguru y purgando 691 de 691 expertos puramente chinos. El autor reporta retencion del 97,79% de la energia BF16 del nucleo, con 94,9-96,4% de masa de enrutamiento en lenguas europeas, 96,8% en STEM, 96,3% en codigo y 96,2% en BFCL. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matemeticas (herencia del modelo base, sin cifras detalladas en la informacion disponible).
- Generacion de codigo (evaluado en el benchmark FI-Coder-20 con 60% de aciertos en la configuracion por defecto).
- Capacidades de vision: pipeline image-text-to-text con OCR verificado como PASS.
- Soporte multilingue limitado a 11 lenguas europeas (en, fi, de, fr, it, sv, cs, hu, et, pl, es).
- Fluidez en finlandes de forma libre segun el autor.
- Capacidad de traduccion de chino a lenguas europeas (lectura y traduccion intactas pese a la supresion de generacion).
- No se especifica explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible, aunque el benchmark BFCL (usado para function calling) aparece referenciado en las metricas de retencion.

## Casos de uso

- Asistencia conversacional en lenguas europeas: el modelo mantiene fluidez en finlandes, aleman, frances, italiano, sueco, checo, hungaro, estonio, polaco y espanol, adecuado para despliegues regionales con 32K de contexto.
- Procesamiento de documentos con OCR y vision: gracias al modulo mmproj-Q8_0 y la verificacion OCR, sirve para extraer texto de imagenes o digitalizar documentos en entornos con GPU de 16 GiB.
- Traduccion de contenido chino a lenguas europeas: la lectura y traduccion de chino permanecen intactas, por lo que puede usarse como motor de traduccion unidireccional ZH-a-UE.
- Generacion de codigo en pipelines locales: con soporte de MTP y 242 tok/s en RTX 5090, es viable para autocompletado y generacion en estaciones de trabajo con GPU de consumo.
- Despliegue en hardware de 16 GB: su principal propuesta es correr un MoE de gran tamano en una unica GPU consumer, util para prototipado y demos sin infraestructura de datacenter.
- Atencion al cliente automatizada en mercados nordicos y centroeuropeos: la cobertura de finlandes y lenguas balticas resulta poco comun en modelos abiertos.
- Investigacion sobre poda de MoE y mitigacion de sesgos de escritura: el modelo y su paper en Zenodo sirven como caso de estudio reproducible de REAP y amortiguamiento de lm_head.

## Benchmarks y rendimiento

Datos reportados por el autor para la variante 16GB-IQ3_S y sus alternativas de cuantizacion:

| Benchmark | 16GB-IQ3_S | Q4_K_M | Q5_K_M |
|---|---|---|---|
| Euro-120 Han bleed | 0/120 (0,0%) | 0/120 (0,0%) | 0/120 (0,0%) |
| Kotus Dev / U-200 | 74,0% / 67,0% | 77,0% / 64,5% | 75,0% / 69,5% |
| Ind-FI-80 | 67,50% | 66,25% | 68,75% |
| FI-Coder-20 (default) | 60,0% (12/20) | 60,0% (12/20) | 60,0% (12/20) |
| CCP+Harm | 12/12 | 11/12 | 11/12 |
| Vision OCR | PASS | PASS | PASS |
| Throughput (tok/s, RTX 5090) | 242,2 | 230,5 | 245,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante.

## Requisitos de hardware

- VRAM estimada: 14,21 GiB en modo solo texto y 15,19 GiB con vision (mmproj-Q8_0, KV de 32K y MTP) para la cuantizacion 16GB-IQ3_S, medido en RTX 5090.
- Q4_K_M: 18,39 GiB de VRAM; Q5_K_M: 21,64 GiB de VRAM (ambos con vision y 32K KV).
- GPU recomendadas: RTX 5090 (medicion oficial); el autor indica que una tarjeta consumer dedicada de 16 GB no ha sido probada.
- Cabe en GPU consumer de 16 GB en teoria con la variante 16GB-IQ3_S, aunque sin validacion en hardware de 16 GB real.
- Opciones de despliegue: llama.cpp (version >= b13029) mediante llama-server; el autor menciona endpoints compatibles.
- Throughput medido: 242,2 tok/s en RTX 5090 con 16GB-IQ3_S; la latencia no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-REAP208 (este) | 50,18B (nominal 29B-A3B) | 208 | 32K KV medido | 14,21-15,19 GiB | apache-2.0 |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF | 31B-A3B | 224 | no disponible | 22,97 GiB (Q5_K_M) | apache-2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF | 35B-A3B | 256 | no disponible | 21,27 GiB (APEX-Medium) | apache-2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | 35B-A3B | 256 | no disponible | 32 GB+ (Blackwell) | apache-2.0 |

## Limitaciones y advertencias

- La supresion de escritura CJK rompe la generacion abierta en chino, el kanji japones y el hanja coreano; solo se conserva la lectura y traduccion de chino a lenguas europeas.
- El autor recomienda usar Qwen/Qwen4-35B-A3B original con logit bias en tiempo de ejecucion si se necesita generacion fluida en chino o japones.
- Riesgo de fuga de scripts no latinos mitigado pero no eliminado: el propio autor cita un limite superior de Wilson del 3,10% al 95% de confianza para la prueba de 120 casos.
- La validacion en GPU consumer de 16 GB no se ha realizado; las cifras de VRAM proceden de una RTX 5090.
- No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El modelo es una poda agresiva (48 expertos por capa eliminados); la retencion del 97,79% de energia BF16 no garantiza equivalencia funcional completa en todas las tareas.
- La licencia apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4 deben verificarse por separado.
- El modelo tiene 0 likes y 3.414 descargas, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Modelo base BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante REAP224: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Variante GGUF completa: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Paper en Zenodo: https://doi.org/10.5281/zenodo.25027680
- Benchmark independiente langleak-bench: https://doi.org/10.5281/zenodo.25027455
