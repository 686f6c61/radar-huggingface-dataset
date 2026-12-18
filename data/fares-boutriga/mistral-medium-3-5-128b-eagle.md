# fares-boutriga/Mistral-Medium-3.5-128B-EAGLE

## Resumen

Mistral-Medium-3.5-128B-EAGLE es la cabeza de decodificacion especulativa (draft head) del modelo Mistral Medium 3.5 128B, publicada por el usuario fares-boutriga en Hugging Face. No es un modelo autonomo: se utiliza junto con los pesos completos de `mistralai/Mistral-Medium-3.5-128B` para acelerar la inferencia mediante decodificacion especulativa con el algoritmo EAGLE, reduciendo la latencia sin degradar la calidad de las respuestas.

El modelo base es un transformer denso de 128.000 millones de parametros con una ventana de contexto de 256.000 tokens, entrenado para unificar instrucciones, razonamiento y generacion de codigo en un unico conjunto de pesos, con capacidad multimodal de entrada (texto e imagen). La cabeza EAGLE ocupa aproximadamente 3,1 GB en el repositorio y esta pensada para desplegarse en produccion con vLLM o SGLang, ambos con soporte nativo para el algoritmo EAGLE.

Su relevancia radica en que permite servir un modelo de 128B con latencias sensiblemente menores en entornos de alta concurrencia, algo critico para aplicaciones agenticas y de razonamiento donde el coste por token es elevado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion especulativa EAGLE sobre transformer denso (modelo base) |
| Parametros totales | No disponible para la cabeza EAGLE (modelo base: 128B densos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256k tokens (modelo base); 65.536 tokens configurados en el ejemplo de vLLM |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | other (Modified MIT License en el modelo base, con excepciones para empresas de gran facturacion) |
| Formato de pesos | No disponible (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

La cabeza EAGLE es un modulo auxiliar que predice tokens futuros a partir de las representaciones internas del modelo objetivo, permitiendo que el modelo base verifique varias propuestas en un solo paso de decodificacion. Se integra en vLLM mediante `speculative_config` con `method: "eagle"` y `num_speculative_tokens: 3`, y en SGLang con `--speculative-algorithm EAGLE` y `--speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`.

El modelo base Mistral Medium 3.5 es un transformer denso de 128B con ventana de 256k tokens, entrenado para unificar instrucciones, razonamiento y codigo. Incluye un codificador de vision entrenado desde cero para manejar imagenes de tamano y relacion de aspecto variables, y un modo de razonamiento configurable por peticion (`reasoning_effort` con valores `none` y `high`). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa para acelerar la inferencia del modelo base Mistral Medium 3.5 128B.
- Integracion con vLLM (servidor compatible con la API de OpenAI) y SGLang.
- El modelo base soporta generacion de texto, razonamiento configurable por peticion, generacion de codigo y matematicas.
- Capacidad multimodal de entrada: acepta texto e imagen, con salida en texto.
- Soporte de function calling nativo y salida en JSON.
- Capacidades agenticas con razonamiento multi-paso.
- Soporte multilingue en mas de 20 idiomas, incluyendo espanol, frances, aleman, italiano, portugues, chino, japones, coreano y arabe.
- Adherencia fuerte a system prompts.

## Casos de uso

- Servicio de inferencia en produccion con vLLM: la cabeza EAGLE se configura en `speculative_config` junto al modelo base para reducir la latencia por token en entornos de alta concurrencia, manteniendo la calidad del modelo de 128B.
- Despliegue con SGLang en clusters Hopper o Blackwell: se usan las imagenes Docker dedicadas (`lmsysorg/sglang:dev-mistral-medium-3.5` para H100/H200 y `dev-cu13-mistral-medium-3.5` para B200/B300) con la cabeza EAGLE como draft model.
- Agentes de codigo automatizados: el modelo base reemplaza a Devstral 2 en el agente Vibe de Mistral, y la cabeza EAGLE acelera las ejecuciones agenticas multi-paso donde el modelo genera codigo y llama a herramientas.
- Atencion al cliente multi-turno: la ventana de 256k tokens permite mantener conversaciones largas con historial extenso, y la decodificacion especulativa reduce el coste por respuesta.
- Analisis de documentos e imagenes: el modelo base acepta imagenes de tamano y relacion de aspecto variables, util para extraccion de informacion de capturas, formularios o diagramas.
- Razonamiento con esfuerzo configurable: en peticiones complejas se activa `reasoning_effort="high"` con temperatura 0,7; en respuestas rapidas se usa `reasoning_effort="none"` con temperatura entre 0,0 y 0,7.
- Generacion de JSON estructurado para pipelines de datos: el soporte nativo de function calling y salida JSON facilita la integracion en flujos de extraccion y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La cabeza EAGLE ocupa aproximadamente 3,1 GB en disco; su VRAM en inferencia es reducida en comparacion con el modelo base.
- El modelo base de 128B en bfloat16 requiere aproximadamente 256 GB de VRAM, por lo que se recomienda tensor parallelism de 8 GPUs.
- GPUs recomendadas: H100/H200 (Hopper, CUDA 12.9) o B200/B300 (Blackwell, CUDA 13.0) para SGLang; el ejemplo de vLLM usa `--tensor-parallel-size 8` con `--gpu_memory_utilization 0.8`.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en su configuracion completa; solo seria viable con cuantizaciones agresivas no documentadas en la informacion disponible.
- Opciones de despliegue: vLLM nightly (con `mistral_common >= 1.11.1` y `transformers >= 5.4.0`) y SGLang con imagenes Docker dedicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabeza EAGLE esta disenada para reducir la latencia mediante decodificacion especulativa con 3 tokens propuestos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Medium-3.5-128B-EAGLE (esta ficha) | Cabeza EAGLE sobre base 128B | 256k (base) | other (Modified MIT) | Hugging Face, vLLM, SGLang |
| mistralai/Mistral-Medium-3.5-128B | 128B densos | 256k | Modified MIT | Hugging Face |
| Mistral Medium 3.1 (predecesor) | No disponible | No disponible | No disponible | Reemplazado en Le Chat |
| Magistral (predecesor de razonamiento) | No disponible | No disponible | No disponible | Reemplazado en Le Chat |
| Devstral 2 (predecesor en codigo) | No disponible | No disponible | No disponible | Reemplazado en Vibe |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza EAGLE no es un modelo autonomo: requiere los pesos de `mistralai/Mistral-Medium-3.5-128B` para funcionar.
- La licencia es "other" (Modified MIT License en el modelo base), con excepciones para empresas de gran facturacion; es necesario revisar los terminos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicacion reciente o de terceros sin validacion comunitaria amplia.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El despliegue requiere versiones muy recientes de dependencias: vLLM nightly, `mistral_common >= 1.11.1` y `transformers >= 5.4.0`.
- El ejemplo de vLLM limita `max_model_len` a 65.536 tokens en la configuracion especulativa, por debajo de la ventana maxima de 256k del modelo base.
- No se dispone de datos sobre cuantizacion ni sobre rendimiento en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/fares-boutriga/Mistral-Medium-3.5-128B-EAGLE
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Blog de Mistral: https://mistral.ai/news/vibe-remote-agents-mistral-medium-3-5
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Guia de instalacion de SGLang: https://docs.sglang.io/docs/get-started/install
- Cookbook de SGLang para Mistral Medium 3.5: https://docs.sglang.io/cookbook/autoregressive/Mistral/Mistral-Medium-3.5
- mistral-common: https://github.com/mistralai/mistral-common/releases/tag/v1.11.1
