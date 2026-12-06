# Ar4ikov/Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen-fast

## Resumen

Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen-fast es una cuantizacion optimizada del modelo Qwen3.8-27B, un transformer hibrido de 27.356 millones de parametros desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta, publicada por el usuario Ar4ikov, aplica cuantizacion AWQ int4 asimetrica con grupo de 128 y puntos cero sobre el cuerpo del modelo, manteniendo en bf16 la torre de vision y las proyecciones de compuerta SSM, y anade un conjunto de transformaciones especificas del pipeline HyperQwen para habilitar decodificacion especulativa en tarjetas de 24 GB.

El objetivo de esta variante es hacer viable el despliegue del modelo completo, incluyendo vision, en una unica GPU de consumo con 24 GB de VRAM, reservando espacio para la cache KV y para el modulo de decodificacion especulativa MTP (multi-token prediction). Para ello reduce el `lm_head` a int4 GPTQ, el `embed_tokens` y el modulo MTP a int8, y anade una cabeza drafter de 40.960 filas derivada del `lm_head` cuantizado.

El modelo base emplea una arquitectura hibrida que combina capas Gated-DeltaNet (SSM) con atencion clasica, lo que reduce el coste de la cache KV en contextos largos. La licencia Apache-2.0 y la integracion con vLLM 0.29.0 lo hacen relevante para equipos que necesitan servir un modelo multimodal de ~27B en infraestructura modesta sin renunciar a vision ni a tecnicas de aceleracion por especulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated-DeltaNet (SSM) + atencion, con torre de vision y modulo MTP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (perfil `CTX=fast`); hasta 49.152 en decodificacion especulativa dflash2 |
| Tipos de cuantizacion | AWQ int4 asimetrica W4A16, grupo 128, con puntos cero; `lm_head` int4 GPTQ simetrico g128; `embed_tokens` y modulo MTP int8 simetrico g128; torre de vision y proyecciones SSM en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que intercala capas Gated-DeltaNet, un mecanismo de espacio de estados con compuertas, con capas de atencion tradicionales. Esta combinacion reduce el crecimiento de la cache KV en secuencias largas, lo que resulta especialmente relevante para contextos de 64k tokens. El modelo incorpora ademas una torre de vision para entrada image-text-to-text y un modulo MTP (multi-token prediction) que actua como cabeza drafter para decodificacion especulativa.

Sobre el checkpoint original en bf16, esta variante aplica cuantizacion AWQ con `llm-compressor`, usando calibracion sobre un conjunto propio del modelo y mapeos AWQ especificos para las capas hibridas Gated-DeltaNet/atencion. El pipeline HyperQwen transforma ademas el `lm_head` a int4 GPTQ calibrado sobre 400.000 estados ocultos finales del propio modelo (KL de 0,0070 con RTN frente a 0,0024 con GPTQ respecto a la cabeza bf16), el `embed_tokens` a int8 con error de ida y vuelta del 0,65 %, y el modulo MTP a int8. Se anade una cabeza drafter de 40.960 filas derivada del `lm_head` int4 junto con la lista de identificadores de vocabulario del drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional e instructiva en formato multi-turno.
- Razonamiento y respuesta a instrucciones complejas.
- Comprension de imagenes y respuesta image-text-to-text: descripcion de contenido visual, incluidos formas geometricas y texto en imagenes.
- Decodificacion especulativa mediante el modulo MTP y la cabeza drafter, con aceptacion de hasta 3,17-3,44 tokens por paso forward.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Asistente multimodal en una unica GPU de 24 GB: el modelo completo, con torre de vision, cabe en una RTX 3090 o RTX 4090 gracias a la cuantizacion W4A16 y al `lm_head` int4, lo que permite desplegar un asistente que responde sobre imagenes sin infraestructura multi-GPU.
- Descripcion y analisis de imagenes en produccion: con `VISION=1`, el modelo describe correctamente formas, colores y texto en imagenes, adecuado para moderacion de contenido visual, alt-text automatico o inspeccion de capturas.
- Servicio de chat con contexto largo: los 65.536 tokens de ventana y la arquitectura hibrida SSM reducen el coste de cache KV, lo que lo hace apto para conversaciones multi-turno con documentos extensos adjuntos.
- Inferencia de baja latencia con decodificacion especulativa: el perfil `SPEC=dflash2` alcanza 130,7 tok/s en una RTX 3090 con prompts reales y respuestas de 1.024 tokens, util para asistentes interactivos donde la latencia percibida importa.
- Despliegue en contenedor reproducible: el repositorio TurboQwen incluye Docker Compose con descarga, verificacion y servicio, lo que simplifica el despliegue en entornos de staging o produccion con GPU unica.
- Prototipado e investigacion en vision-lenguaje: al ser Apache-2.0 y cargar en vLLM estandar, sirve como base para experimentos de cuantizacion, especulacion o evaluacion multimodal sin coste de licencia.
- Batch de alta concurrencia moderada: con `C8` alcanza 449 tok/s en la misma GPU, adecuado para procesamiento por lotes de descripciones de imagenes o resumenes.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre RTX 3090 (350 W), vLLM 0.29.0, HyperQwen `bench/run_benchmarks.sh single`, segunda ejecucion tras el arranque, `VISION=1` (torre de vision transmitida desde RAM del host por imagen). C1 = un flujo de prompts reales con respuestas de 1.024 tokens; tok/step = tokens aceptados por paso forward.

| Perfil | C1 T=default | C1 T=0 | tok/step | C8 T=default | Pool KV |
|---|---|---|---|---|---|
| `SPEC=dflash2 CTX=fast KV_MEM=4600000000 DFLASH_MAX_LEN=49152` | 130,7 tok/s | 144,9 tok/s | 3,17 / 3,44 | 449 tok/s | 53.233 |
| `SPEC=mtp CTX=fast` (64k) | no ejecutado por separado; el hermano con cabeza int8 mide 111,4 / 116,0 y esta variante rapida gana +5 % / +9 % sobre el | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,1 GB de pesos en disco; en inferencia cabe en 24 GB con cache KV de 53.233 tokens en el perfil medido y margen para la cabeza drafter.
- GPU recomendadas: RTX 3090 (medida oficial), RTX 4090, y por capacidad A100 40 GB, H100 y L40S.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 4090) con el perfil `CTX=fast`; en 16 GB no hay datos publicados.
- Opciones de despliegue: vLLM 0.29.0 (carga estandar sin especulacion, `vllm serve ... --max-model-len 65536`), fork `Ar4ikov/HyperQwen@awq-asym` con vLLM 0.29.0 y kernel `marlin-int8-asym-zp` para especulacion y ruta int8 Marlin, y contenedor Docker de TurboQwen (`docker compose --profile single up -d`).
- Latencia y throughput: 130,7 tok/s en C1 con temperatura por defecto y 449 tok/s en C8 sobre RTX 3090; 144,9 tok/s en C1 con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen-fast | 27,36B | 65.536 | AWQ int4 asim. + int4/int8 selectivos | Apache-2.0 | Variante optimizada para 24 GB con especulacion |
| Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen | 27,36B | 65.536 | AWQ int4 asim. con `lm_head` int8 | Apache-2.0 | +0,6 % menos de perplejidad, unos tok/s menos |
| Qwen3.8-27B-AWQ-W4A16-ASYM | 27,36B | no disponible | AWQ int4 asim. g128 | Apache-2.0 | Export base sin transformaciones HyperQwen |
| Qwen/Qwen3.8-27B | 27,36B | no disponible | bf16 | Apache-2.0 | Modelo raiz sin cuantizar |

## Limitaciones y advertencias

- El modelo es una cuantizacion: la perdida de precision frente al bf16 es medible (KL de 0,0024 en el `lm_head` y 0,65 % de error en `embed_tokens`), con impacto esperado en tareas de razonamiento fino.
- La decodificacion especulativa, la cabeza drafter y la ruta int8 Marlin requieren el fork `Ar4ikov/HyperQwen@awq-asym`; con vLLM estandar se pierden esas aceleraciones.
- El modelo base deriva de una variante "Uncensored" (`orcarouter/Qwen3.8-27B-Uncensored`), lo que puede reducir los filtros de seguridad y aumentar el riesgo de contenido inapropiado; conviene evaluar salvaguardas externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede generar afirmaciones incorrectas, especialmente en descripcion de imagenes ambiguas.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles y el chino sin evaluacion propia.
- El rendimiento medido corresponde a una unica RTX 3090 con vLLM 0.29.0 y un fork concreto; los numeros pueden variar en otro hardware o version de vLLM.
- El autor reporta 84 descargas y 0 likes, por lo que se trata de una publicacion reciente y poco validada por la comunidad; conviene verificar los pesos y el proceso de cuantizacion antes de usarla en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la variante uncensored pueden tener implicaciones legales o de cumplimiento que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/Ar4ikov/Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen-fast
- Modelo base cuantizado: https://huggingface.co/Ar4ikov/Qwen3.8-27B-AWQ-W4A16-ASYM
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo raiz: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermano con cabeza int8: https://huggingface.co/Ar4ikov/Qwen3.8-27B-AWQ-W4A16-ASYM-HyperQwen
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Fork con soporte AWQ asimetrico: https://github.com/Ar4ikov/HyperQwen/tree/awq-asym
- Repositorio TurboQwen (contenedor y benchmarks): https://github.com/Ar4ikov/TurboQwen
