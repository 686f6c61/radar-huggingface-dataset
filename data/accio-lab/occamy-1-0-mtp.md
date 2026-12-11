# Accio-Lab/occamy-1.0-MTP

## Resumen

Occamy-1.0-MTP es una cabeza MTP (multi-token prediction) de tipo draft head en BF16, publicada por Accio-Lab como complemento del modelo base Occamy-1.0. No es un modelo independiente ni un adaptador PEFT: es un componente de decodificacion especulativa que se acopla al checkpoint base para proponer varios tokens por paso de decodificacion y acelerar la inferencia con SGLang. El repositorio ocupa 1,7 GB y solo contiene los pesos de la cabeza junto con utilidades de ensamblaje y parches de runtime.

La cabeza se inicializo a partir de `Qwen/Qwen3.6-35B-A3B`, un transformer MoE con atencion hibrida (recurrente y completa), y se adapto sobre el dataset Occamy durante 512 pasos usando las predicciones congeladas de Occamy 1.0 como objetivo. De los 844.640.768 parametros de la cabeza, solo se entrenaron 8.392.704 (fusion y normalizacion); el resto permanecio congelado. La licencia es Apache 2.0 y la libreria de referencia es SGLang.

Su relevancia es practica: valida que una cabeza MTP ligera puede mantener paridad exacta de tokens y logprobs frente a la decodificacion sin MTP en BF16 y NVFP4, con tasas de aceptacion del 87,60% y 85,86% respectivamente en las pruebas publicadas. Aun asi, el propio autor advierte que estas cifras no demuestran una mejora de velocidad significativa y que la validacion esta acotada a una configuracion concreta (greedy, una peticion, contexto 2048).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (draft head) para transformer MoE con atencion hibrida; inicializada desde Qwen3.6-35B-A3B |
| Parametros totales | 844.640.768 (solo la cabeza); el modelo base se descarga aparte |
| Parametros activos | 8.392.704 entrenados (fusion y normalizacion); el resto congelado |
| Longitud de contexto | 2048 en la validacion publicada; ventanas de entrenamiento de hasta 128 tokens de contexto y 382 de asistente |
| Tipos de cuantizacion | BF16 (cabeza) y NVFP4 (variante del base Occamy-1.0-NVFP4); FP8 y GGUF no validados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp-trained.safetensors`) |

## Arquitectura y entrenamiento

La cabeza MTP se acopla al modelo base Occamy-1.0, que emplea una arquitectura MoE con atencion hibrida: capas de atencion recurrente (estado mamba) combinadas con atencion completa. La cabeza propone tokens candidatos que el modelo base verifica, siguiendo el algoritmo NEXTN de SGLang con `speculative-num-steps 1`, `speculative-eagle-topk 1` y `speculative-num-draft-tokens 2` en la configuracion validada. Los hooks de runtime (`canonical_attention:install`) evitan la inicializacion obsoleta del estado de prefill durante la verificacion y reutilizan kernels de decodificacion para atencion recurrente y completa; las formas de batch o arbol no soportadas fallan de forma cerrada.

El entrenamiento uso 256 ejemplos de texto durante dos epocas, con 32 ejemplos reservados y perdida solo sobre el turno del asistente. Se excluyeron imagenes y roles de tool-call sin normalizar. La concordancia top-1 del objetivo de la cabeza exportada subio del 73,57% al 74,66%, mientras que la NLL sobre las respuestas del dataset empeoro de 2,2850 a 2,6034: replicar las elecciones greedy del modelo objetivo no equivale a predecir las respuestas registradas. No se uso profesor externo. La validacion MTP1 reporta aceptacion de 1130/1290 (87,60%) en BF16 y 1178/1372 (85,86%) en NVFP4, con paridad exacta en 36/36 secuencias de tokens y 36/36 logprobs en cada variante. La validacion MTP3 nativa supera las comprobaciones de correccion en H200 TP1 con 4/4 comparaciones en frio/caliente y 20/20 con prompts fijos, pero el rendimiento tras el arreglo final no se ha medido.

## Capacidades

- Decodificacion especulativa multi-token: propone tokens candidatos que el modelo base verifica, reduciendo potencialmente el numero de pasos de decodificacion.
- Paridad determinista: en la configuracion validada, los tokens y logprobs de salida son identicos a los de la decodificacion sin MTP.
- Compatibilidad con BF16 y NVFP4: la misma cabeza funciona con el base en BF16 y con la variante cuantizada NVFP4 de Occamy-1.0.
- Soporte MTP1 y MTP3 nativo: la validacion principal cubre un paso especulativo; el modo de tres pasos pasa las comprobaciones de correccion con el parche de SGLang incluido.
- Integracion con SGLang: runtime probado con SGLang 0.5.13.post1 y PyTorch 2.11.0+cu130.
- Inferencia determinista: soporta `--enable-deterministic-inference` con semilla fija.
- Sin capacidades generativas propias: no genera texto de forma autonoma, no soporta tool calling ni agentes por si misma; hereda las capacidades del modelo base.

## Casos de uso

- Aceleracion de inferencia en produccion con SGLang: desplegar Occamy-1.0 con la cabeza MTP para reducir pasos de decodificacion en cargas greedy de una sola peticion, siempre que se validen las tasas de aceptacion en el dominio propio.
- Servicio de texto con latencia ajustada: usar la cabeza como draft head en entornos donde el coste por token es critico y se dispone de GPU H200 o similar con el stack SGLang parcheado.
- Despliegue cuantizado en NVFP4: combinar la cabeza con Occamy-1.0-NVFP4 para servir el modelo con menor huella de memoria manteniendo paridad de salida en las pruebas publicadas.
- Investigacion en decodificacion especulativa: servir como referencia reproducible para estudiar el equilibrio entre tasa de aceptacion, paridad exacta y coste de verificacion en arquitecturas MoE hibridas.
- Evaluacion de cabezas draft en pipelines internos: comparar la aceptacion de esta cabeza frente a cabezas donantes originales usando el protocolo de prompts autoreados y prefijos reservados del autor.
- Pruebas de regresion de motores de inferencia: emplear la paridad exacta de tokens y logprobs como criterio de aceptacion al actualizar SGLang, PyTorch o los kernels de atencion.
- Experimentacion con MTP3 nativo: validar el modo de tres pasos en hardware H200 TP1 antes de medir rendimiento, ya que la correccion esta comprobada pero la velocidad no.

## Benchmarks y rendimiento

| Combinacion | Aceptados / propuestos (heldout) | Aceptacion | Secuencias exactas | Logprobs exactos |
|---|---:|---:|---:|---:|
| BF16 + cabeza donante original | 1128 / 1292 | 87,31% | 36/36 | 36/36 |
| BF16 + cabeza publicada | 1130 / 1290 | 87,60% | 36/36 | 36/36 |
| NVFP4 + cabeza publicada | 1178 / 1372 | 85,86% | 36/36 | 36/36 |

Agregando prompts autoreados y reservados: 1470/1668 (88,13%) en BF16 y 1506/1756 (85,76%) en NVFP4. La ganancia de aceptacion en BF16 no establece una mejora de velocidad significativa; las mediciones de tiempo se tomaron con actividad concurrente y son solo diagnosticas. Algunas generaciones reservadas alcanzaron el limite de 160 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: la cabeza sola ocupa aproximadamente 1,7 GB en BF16; el modelo base Occamy-1.0 (arquitectura de 35B con 3B activos segun el identificador de inicializacion) requiere memoria adicional no especificada en la informacion disponible.
- GPU validadas: H200 en TP1 para las comprobaciones de correccion BF16 y MTP3.
- GPU de consumo: no disponible; no se documenta validacion en RTX 4090 u otras GPU consumer.
- Despliegue: SGLang 0.5.13.post1 con PyTorch 2.11.0+cu130, backend de atencion Triton, backend mamba Triton, `moe-runner-backend triton` y `--quantization modelopt_fp4` para NVFP4. Para vLLM existe una guia comunitaria (VLLM-COMMUNITY.md) con exclusiones de cuantizacion para la cabeza BF16, pero la paridad de salida en vLLM no esta verificada.
- Configuracion de referencia: contexto 2048, `max-running-requests 1`, `max-total-tokens 2048`, `max-mamba-cache-size 4`, `mem-fraction-static 0.50`, CUDA graphs, overlap y radix cache deshabilitados.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento tras el arreglo final no se ha medido y que los tiempos existentes son diagnosticos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Occamy-1.0-MTP | 844,6 M (cabeza); 8,4 M entrenados | 2048 validado | Draft head MTP para Occamy-1.0 | Apache 2.0 | Hugging Face |
| Cabeza donante original (Qwen3.6-35B-A3B) | no disponible | no disponible | Draft head de referencia | no disponible | Incluida en el base de inicializacion |
| Occamy-1.0 | no disponible en la informacion | no disponible | Modelo base MoE hibrido | Apache 2.0 | Hugging Face |
| Occamy-1.0-NVFP4 | no disponible en la informacion | no disponible | Variante cuantizada del base | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo ni un adaptador PEFT: requiere descargar y ensamblar el checkpoint base por separado con `assemble_head.py`.
- La validacion cubre solo decodificacion greedy de una sola peticion con contexto 2048, dos nodos de verificacion y hooks especificos; no se validaron sampling, concurrencia, FP8, GGUF, MTP2 ni MTP multimodal.
- La paridad exacta es evidencia acotada a la configuracion probada, no una garantia universal ni una afirmacion sobre SGLang sin parchear.
- La NLL sobre respuestas del dataset empeoro tras el entrenamiento (de 2,2850 a 2,6034): la cabeza imita las elecciones greedy del objetivo, no las respuestas registradas.
- El entrenamiento fue acotado (256 ejemplos, dos epocas, solo texto, sin tool-calls sin normalizar); no es adaptacion de cabeza completa ni de conversacion completa.
- La ganancia de aceptacion en BF16 es pequena y no demuestra mejora de velocidad; el rendimiento tras el arreglo MTP3 no se ha medido.
- La paridad en vLLM no esta verificada; los resultados publicados aplican a SGLang.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; dependen del modelo base.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Accio-Lab/occamy-1.0-MTP
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Variante NVFP4: https://huggingface.co/Accio-Lab/occamy-1.0-NVFP4
- Dataset: https://huggingface.co/datasets/Accio-Lab/occamy-data-1.0
- Paper: https://arxiv.org/abs/2609.11977
- Proyecto: https://accio-lab.github.io/occamy/
- Coleccion de modelos: https://huggingface.co/collections/Accio-Lab/occamy-10-6ac00729659e8a86ec11e216
- Explorador de checkpoints: https://huggingface.co/spaces/Accio-Lab/Occamy-Explorer
