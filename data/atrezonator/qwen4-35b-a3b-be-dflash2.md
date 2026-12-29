# atrezonator/Qwen4-35B-A3B-BE-DFlash2

## Resumen

Qwen4-35B-A3B-BE-DFlash2 es un modelo borrador (drafter) de decodificacion especulativa DFlash2 publicado por el usuario atrezonator en Hugging Face. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Qwen4-35B-A3B BE (en cuantizacion NVFP4 o en el paquete Basalt Spark) verifica uno a uno, de modo que la calidad de las respuestas depende exclusivamente del modelo objetivo y lo que cambia es la velocidad de inferencia.

Tecnicamente es un transformer de 5 capas, 395.158.784 parametros en BF16 y unos 790 MB en disco, con bloque de especulacion de tamano 8 (7 borradores por paso). Se ha afinado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 manteniendo exactamente la misma arquitectura, nombres y formas de tensores y config.json, por lo que es un reemplazo directo en Hibana, SGLang y vLLM.

Su relevancia actual es practica: en pruebas con pesos BE NVFP4 sobre una DGX Spark, mejora el rendimiento de generacion de codigo de 129 a 148 tok/s (+5 % en tokens aceptados por ronda) con 1 usuario y eleva el total a 580 frente a 552 tok/s con 16 usuarios en vLLM con paralelismo de tensores en dos DGX Spark. Es un ejemplo de como un borrador pequeno y barato de entrenar (1.400 pasos en una sola DGX Spark) ajusta la latencia de un modelo MoE de 35B sin comprometer la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DFlash2 (borrador de decodificacion especulativa), 5 capas, bloque de especulacion de tamano 8 (7 borradores) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un modelo MoE en si mismo; el MoE es el modelo objetivo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 0,8 GB (790 MB) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 y BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4 |
| Libreria / motores | sglang; compatible con Hibana, SGLang y vLLM |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DFlash2 de RadixArk: un borrador de 5 capas con bloque de especulacion de 8 posiciones (7 tokens propuestos por paso de verificacion), que consume los estados ocultos del modelo objetivo y propone tokens que el verificador acepta o descarta. Al mantener los 81 tensores y el config.json del borrador original, puede intercambiarse sin cambios de configuracion en cualquier motor donde cargue DFlash2.

El entrenamiento parte de los pesos de RadixArk/Qwen4-35B-A3B-Dflash2 y afina los 81 tensores con 19.875 respuestas generadas por el propio modelo BE (on-policy), 23 millones de tokens de prosa, chat y codigo, con un 30 % de respuestas que incluyen etiquetas think. Usa los estados ocultos del objetivo capturados desde la version NVFP4. La funcion de perdida combina una LK-lambda token loss (mezcla de divergencia KL y variacion total, calculada sobre el top-64 de tokens del objetivo y orientada directamente a la tasa de aceptacion), una perdida de selector de candidatos top-16 y pesos de posicion iguales a la raiz cuadrada de la probabilidad de que el verificador alcance cada posicion. Se usaron 256 anclas por respuesta, batch efectivo de 32 respuestas, AdamW con lr 1.5e-4, decaimiento coseno y 5 % de warmup, gradiente recortado a 1.0 y pesos EMA. El entrenamiento duro 1.400 pasos (unas 2,25 epocas) en una DGX Spark; los pesos publicados corresponden al mejor checkpoint EMA (paso ~1.340), con aceptacion en validacion plana a partir del paso ~420.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por paso de verificacion para acelerar la generacion del modelo objetivo Qwen4-35B-A3B BE.
- Compatibilidad directa con Qwen4-35B-A3B BE en NVFP4, con el paquete Basalt Spark y con Qwen4-35B-A3B estandar.
- No genera calidad propia: no es un modelo para uso autonomo en generacion de texto, razonamiento, codigo, matematicas ni vision; todas esas capacidades residen en el modelo objetivo.
- Soporte multilingue: heredado del objetivo, no documentado en esta ficha.
- Soporte de tool calling, agentes y modo thinking: no propio del borrador; depende del modelo objetivo y del motor.
- Integracion con Hibana (`--fast` y `--exact`), SGLang (`--speculative-algorithm DFLASH`) y vLLM con paralelismo de tensores.

## Casos de uso

- Servir Qwen4-35B-A3B BE en produccion con menor latencia: se configura como borrador en SGLang, vLLM o Hibana y se obtiene entre un 2 % y un 5 % de mejora en codigo con un solo usuario, sin cambiar la calidad de salida.
- Despliegue en hardware de gama workstation (DGX Spark): el borrador de 790 MB en BF16 cabe holgadamente junto al objetivo NVFP4 en una sola DGX Spark, con picos de 148 tok/s en codigo con Hibana `--fast`.
- Servicio multi-usuario con paralelismo de tensores en vLLM: con 16 usuarios sobre dos DGX Spark, el rendimiento total sube a 580 tok/s frente a 552 del borrador original, un uso adecuado para endpoints compartidos de generacion de codigo.
- Generacion asistida de codigo en entornos de desarrollo: al aceptar bloques mas largos en codigo (4,632 tokens/step en codigo frente a 4,504 del original en validacion offline), reduce la latencia percibida en autocompletado y completado de funciones.
- Comparacion de motores y evaluacion de decodificacion especulativa: sirve como referencia para medir tasa de aceptacion y tokens por ronda de variantes DFlash2 en pipelines de investigacion.
- Despliegue en entornos con requisito de licencia permisiva: Apache-2.0 permite redistribucion y modificacion dentro de stacks internos o comerciales, siempre que se respeten los terminos del modelo objetivo y de los modelos base.
- Pruebas de regresion de infraestructura: con un borrador fijo, la salida de Hibana es deterministica, lo que permite validar cambios de entorno aparte del ruido de kernel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible; dichos resultados corresponden al modelo objetivo y no al borrador. El autor publica metricas de aceptacion y throughput:

| Motor | Tipo | Este borrador (tok/s) | Borrador original (tok/s) | Tokens/ronda (este vs original) |
|---|---|---:|---:|---|
| Hibana `--fast` | codigo | 148 | 129 | 5,16 vs 4,90 (+5 %) |
| Hibana `--fast` | prosa | 74 | 71 | 2,40 vs 2,35 (+2 %) |
| Hibana `--exact` | codigo | 109 | 104 | 4,88 vs 4,71 (+4 %) |
| Hibana `--exact` | prosa | 58 | 56 | 2,40 vs 2,39 (+0,5 %) |
| Basalt (BE-Spark) | codigo | 199 | 197 | igualado |
| Basalt (BE-Spark) | prosa | 124 | 122 | igualado |

| Usuarios | Este borrador (tok/s) | Original (tok/s) |
|---:|---:|---:|
| 1 | 167-173 | 167-172 |
| 4 | 320 | 290 |
| 16 | 580 | 552 |

Metricas adicionales: aceptacion offline sobre 260 respuestas retenidas, 2,865 tokens/step (original 2,845); prosa 2,034 (2,001), chat 2,422 (2,381), codigo 4,632 (4,504). En Basalt la tasa de aceptacion sube (0,78 vs 0,75 en codigo; 0,61 vs 0,56 en prosa) pero los tokens por ronda no cambian. Con Basalt y decodificacion greedy, la salida es identica byte a byte con cualquiera de los dos borradores (48/48). Las cifras de Hibana son medianas de 24 respuestas por fila, con un usuario, decodificacion greedy, thinking desactivado y respuestas de 400 tokens, sobre 8 prompts de codigo y 8 de prosa x 3 rondas.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 790 MB en BF16 (el repo completo pesa 0,8 GB); el consumo total depende del modelo objetivo Qwen4-35B-A3B BE NVFP4 y del KV cache del borrador (el comando de SGLang usa `--speculative-draft-kv-cache-dtype bf16`).
- GPU recomendadas: el autor reporta medidas en DGX Spark (una para un usuario y dos con vLLM y paralelismo de tensores para varios usuarios). No hay datos de A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no disponible; el tamano del borrador es pequeno, pero el requisito dominante es el modelo objetivo de 35B (MoE) en NVFP4.
- Opciones de despliegue: Hibana (`hibana serve qwen4 --fast --draft ...`), SGLang (`--speculative-algorithm DFLASH`, `--speculative-draft-kv-cache-dtype bf16`, `--speculative-dflash-block-size 8`, `--speculative-use-block-verification`) y vLLM con paralelismo de tensores; compatible ademas con el paquete Basalt BE-Spark.
- Latencia y throughput estimados: 148 tok/s en codigo y 74 tok/s en prosa con Hibana `--fast` y un usuario; 109 y 58 tok/s con `--exact`; 580 tok/s agregados con 16 usuarios en vLLM sobre dos DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de especulacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-DFlash2 (este) | 395.158.784 (borrador, 5 capas) | no disponible | +5 % tok/s en codigo, +2 % en prosa, +5 % a 16 usuarios | Apache-2.0 | Hugging Face, safetensors BF16 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (arquitectura identica, 81 tensores) | no disponible | referencia base (129 tok/s codigo, 4,90 tokens/ronda) | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | no disponible | no disponible | no disponible (es la receta seguida, no el mismo objetivo) | no disponible | Hugging Face |

El borrador esta especificamente emparejado con Qwen4-35B-A3B BE y con Basalt BE-Spark; el original de RadixArk es el candidato mas directo y se mantiene como parte del paquete Basalt publicado por su adaptabilidad de numero de borradores.

## Limitaciones y advertencias

- No es un modelo autonomo: solo propone tokens; la calidad de las respuestas es responsabilidad del modelo objetivo. No debe desplegarse como generador independiente.
- En prosa la mejora es muy pequena (+0,5 % a +2 %) porque un borrador de 5 capas tiene poca capacidad para predecir texto libre mas alla de pocos tokens.
- En Hibana, el texto greedy cambia si cambia el borrador (o si no se usa borrador), porque sus kernels de verificacion no son invariantes al batch y los empates cercanos pueden invertirse; con un borrador fijo la salida es deterministica. En Basalt la salida greedy es identica byte a byte (48/48).
- El numero de tokens aceptados y el pico de velocidad se reportan con configuraciones muy concretas (un usuario, greedy, thinking desactivado, 400 tokens, 8+8 prompts); el rendimiento puede variar con otros motores, precisiones o esquemas de muestreo.
- La compatibilidad con versiones futuras de Hibana, SGLang o vLLM no esta garantizada; el config.json esta fijado al formato DFlash2 de RadixArk.
- La licencia Apache-2.0 cubre este borrador; los modelos base (Qwen4-35B-A3B y sus derivados) tienen sus propios terminos que deben revisarse antes de uso comercial.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados, contexto, cuantizaciones ni benchmarks de calidad en la informacion disponible; corresponden al modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-BE-DFlash2
- Modelo base (borrador original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Receta de entrenamiento de referencia: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
