# kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw es una cuantizacion EXL3 de tercera generacion del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario kryat. Se trata de una version comprimida a una media de 2,92 bits por peso (bpw) que reduce el peso de los pesos principales a unos 199 GiB en RAM, pensada para ejecutarse en configuraciones de 2x NVIDIA DGX Spark con 256 GB de memoria unificada. El modelo base es un transformer MoE multimodal (image-text-to-text) con atencion MLA dispersa y capacidad de tool calling, orientado a generacion de codigo, matematicas, agentes y conversacion multilingue en ingles y chino.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de gran tamano (73.397.635.410 parametros totales segun metadatos del Hub) puede servirse en hardware de escritorio de gama alta mediante cuantizacion agresiva EXL3, manteniendo una fidelidad muy alta respecto a los pesos originales en FP8/MXFP4: 97,13% de acuerdo top-1 y KL de 0,01014 nats sobre 123 conversaciones de evaluacion. La licencia es MIT, lo que facilita su uso comercial, aunque el despliegue exige gestionar tablas Engram externas de aproximadamente 189 GiB en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion MLA dispersa, torre de vision y drafter DSpark MTP |
| Parametros totales | 73.397.635.410 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 4.096 tokens en la model card) |
| Tipos de cuantizacion | EXL3 `mul1` a 2,9 bpw (media 2,92 bpw); expertos enrutados a 3,0/2,5 bpw, atencion MLA y expertos compartidos a 5,0 bpw, indexadores y `lm_head` a 6,0 bpw, drafter a 4,0 bpw, torre de vision en BF16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion MLA (Multi-head Latent Attention) dispersa y un componente multimodal de vision (torre de 32 bloques mas aligner). Incluye un drafter DSpark MTP de 3 capas para decodificacion especulativa y tablas Engram en las capas 1 y 14, que en esta cuantizacion se mantienen externas en FP8 (shards 47 y 48 del repositorio base, unos 189 GiB) para no duplicar el almacenamiento.

La cuantizacion se genero con ExLlamaV3 v1.7.1 usando el codebook `mul1` y una calibracion coherente `cal_v3.1` de 4K (283 filas x 4.096, 452.299 tokens validos, sin empaquetado entre conversaciones). La receta de bits es desigual por componente: los expertos enrutados de las capas 0-17 y 26-39 usan 3,0 bpw, los de las capas 18-25 usan 2,5 bpw, la atencion MLA y los expertos compartidos usan 5,0 bpw, y los indexadores sensibles y el `lm_head` usan 6,0 bpw. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Generacion de codigo, edicion de codigo y matematicas (evaluado especificamente en dominios de Code Generation, Mathematics y Code Editing).
- Capacidad multimodal image-text-to-text mediante torre de vision en BF16.
- Soporte de tool calling en llamadas simples y paralelas (evaluado en Single Tool Calls, Parallel Tool Calls, Multi-Step Tools y Tool Abstention).
- Razonamiento agente y multi-paso (evaluado en Agentic Coding y Multi-Step Tools).
- Conversacion multi-turno y chat corto.
- Decodificacion especulativa mediante drafter DSpark MTP de 3 capas.
- No se menciona modo de razonamiento explicito con etiquetas think ni capacidades de audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene un 97,89% de acuerdo top-1 en Code Generation tras la cuantizacion, por lo que es adecuado para asistentes de codigo integrados en IDE o pipelines de CI/CD con soporte de tool calling.
- Edicion de codigo asistida: el dominio Code Editing muestra 98,59% de top-1, util para tareas de refactorizacion y parcheo automatico sobre repositorios existentes.
- Agentes de codigo multi-paso: el dominio Agentic Coding (98,61% top-1) y Multi-Step Tools (95,12% top-1) permiten construir agentes que encadenan llamadas a herramientas en tareas de desarrollo.
- Atencion al cliente automatizada: soporta conversaciones multi-turno (95,58% top-1 en Multi-Turn Chat) y puede gestionar dialogos con contexto de hasta 4.096 tokens evaluados, con capacidad de abstenerse de llamar herramientas cuando no procede (Tool Abstention, 95,99% top-1).
- Asistencia matematica y resolucion de problemas: el dominio Mathematics alcanza 98,24% de top-1, adecuado para tutores o validadores de ejercicios.
- Procesamiento de documentos con imagen: al ser image-text-to-text con torre de vision en BF16, puede extraer informacion de capturas, diagramas o documentos escaneados en flujos de ingesta.
- Despliegue local en estaciones de trabajo de investigacion: con 199 GiB de pesos principales en 2x DGX Spark, permite experimentar con un MoE de 73B en memoria unificada sin depender de la nube.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantizacion frente a los pesos originales FP8/MXFP4 del modelo base, no benchmarks estandar como MMLU o HumanEval.

| Metrica | EXL3 2,9 bpw (INT8) | EXL3 2,9 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01014 | 0,00985 |
| Acuerdo top-1 global | 97,13% | 97,14% |
| Perplejidad cuantizada (fuente 2,3318) | 2,3252 (-0,28%) | 2,3265 (-0,23%) |
| KL contexto largo pos 2049-4096 | 0,00636 | 0,00614 |
| Tamano de pesos principales en RAM | 199 GiB (41 shards, 2,92 bpw medio) | 199 GiB |

Desglose por dominio (INT8 / FP16, KL y top-1):

| Dominio | Tokens evaluados | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| Code Generation | 22.724 | 0,00369 | 0,00354 | 97,89% | 97,91% |
| Mathematics | 25.883 | 0,00392 | 0,00383 | 98,24% | 98,23% |
| Parallel Tool Calls | 6.797 | 0,00774 | 0,00769 | 99,01% | 99,01% |
| Single Tool Calls | 5.610 | 0,00820 | 0,00656 | 98,73% | 98,77% |
| Agentic Coding | 5.602 | 0,01270 | 0,01357 | 98,61% | 98,61% |
| General Chat | 10.943 | 0,01313 | 0,01282 | 96,03% | 96,11% |
| Tool Abstention | 18.475 | 0,01363 | 0,01287 | 95,99% | 96,03% |
| Multi-Step Tools | 14.387 | 0,01495 | 0,01494 | 95,12% | 95,20% |
| Code Editing | 2.703 | 0,01532 | 0,01642 | 98,59% | 98,63% |
| Short Chat | 6.690 | 0,01667 | 0,01614 | 96,50% | 96,38% |
| Multi-Turn Chat | 8.960 | 0,02083 | 0,01989 | 95,58% | 95,51% |
| Global (11 dominios) | 128.774 | 0,01014 | 0,00985 | 97,13% | 97,14% |

Fidelidad por rango de posicion (INT8 / FP16):

| Rango de posicion | Tokens | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| 1-512 | 17.389 | 0,01950 | 0,01900 | 96,26% | 96,30% |
| 513-2.048 | 61.754 | 0,01052 | 0,01026 | 97,29% | 97,28% |
| 2.049-4.096 | 49.631 | 0,00636 | 0,00614 | 97,23% | 97,27% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 199 GiB para los pesos principales cuantizados (41 shards) mas aproximadamente 189 GiB de tablas Engram externas en FP8, que se mapean desde SSD con `mmap` y no necesitan residir completas en RAM.
- Hardware objetivo declarado: 2x NVIDIA DGX Spark (256 GB de memoria unificada) con almacenamiento SSD para las tablas Engram.
- No cabe en GPUs de consumo individuales tipo RTX 4090 (24 GB) ni en configuraciones de 1-2 GPUs de 48-80 GB; requiere memoria unificada o multi-GPU de gran capacidad.
- Opciones de despliegue: exclusivamente ExLlamaV3 (libreria `exllamav3`, formato EXL3); no es compatible con llama.cpp, Ollama, vLLM ni TGI en el estado actual.
- Variables de entorno relevantes: `EXL3_SKIP_ENGRAM_COPY=1` para omitir la copia de tablas Engram y `EXL3_ENGRAM_DIR` / `engram_table_dir` para apuntar a los shards 47 y 48 del modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL vs fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw | 73,4B totales | no disponible (evaluado a 4K) | 0,01014 KL, 97,13% top-1 | MIT | Hugging Face, 199 GiB + Engram externo |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | 73,4B totales | no disponible | 0,01014 KL, 97,13% top-1 | MIT | Hugging Face, 2x DGX Spark |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 | 73,4B totales | no disponible | 0,01529 KL, 96,40% top-1 | MIT | Hugging Face, 172 GiB, 2x RTX PRO 6000 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 73,4B totales | no disponible | referencia FP8/MXFP4 | MIT | Hugging Face, pesos completos |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 2,9 bpw introduce una deriva medible: KL global de 0,01014 nats y perdida de aproximadamente 2,87 puntos porcentuales de acuerdo top-1 frente a los pesos fuente, con mayor degradacion en chat multi-turno (KL 0,02083) y posiciones iniciales 1-512 (KL 0,01950).
- Requiere tablas Engram externas de unos 189 GiB en SSD; sin ellas el modelo no funciona correctamente y el despliegue depende de la latencia de `mmap` sobre almacenamiento.
- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano.
- La licencia MIT del repositorio de cuantizacion no exime de verificar la licencia del modelo base y de los pesos originales antes de uso comercial.
- El modelo es multimodal image-text-to-text, pero la torre de vision se mantiene en BF16 sin cuantizar, lo que anade requisitos de memoria no incluidos en los 199 GiB de pesos principales.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no se han publicado evaluaciones de seguridad, sesgos o toxicidad en la informacion disponible.
- Compatibilidad limitada a ExLlamaV3; no hay soporte para ecosistemas de inferencia alternativos, lo que restringe las opciones de produccion.
- La evaluacion de fidelidad se realizo con `max_len=4096` y `stride=4`; el comportamiento mas alla de 4.096 tokens no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Variante 2,9 bpw de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Variante 2,5 bpw para 2x RTX PRO 6000: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
