# adityaogresto/Qwen4-35B-A3B-Hybrid

## Resumen

Qwen4-35B-A3B-Hybrid es una cuantizacion hibrida del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta variante concreta la publica el usuario adityaogresto bajo licencia Apache-2.0 y esta optimizada especificamente para su ejecucion en Apple Silicon mediante el motor de inferencia Synapse, un fork de Splash v1.8.0.

El modelo resuelve un problema muy concreto: hacer que un MoE de gran tamano quepa integramente en la memoria unificada de un Mac con 24 GB sin recurrir a lectura desde SSD durante la decodificacion. Para ello combina cuantizaciones IQ2_M y Q4_K_M de forma selectiva, manteniendo las primeras capas de expertos (blk.0-3) en Q4_K_M por su mayor impacto en la calidad y el resto en IQ2_M. El resultado es un artefacto de aproximadamente 26 GB (15 GB de pesos principales mas 11 GB de embeddings PLE) que alcanza 107,2 tok/s de reloj de pared y 120,4 tok/s de decodificacion en un M4 Pro.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion heterogenea poco habitual, y por otro advierte de que el rendimiento publicado depende de un motor de inferencia especifico (Synapse) y no se reproduce con Splash estandar ni con otros runners. El modelo base declara 56.376.690.560 parametros totales en safetensors, con 35B nominales y aproximadamente 3B activos por token segun la nomenclatura A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con PLE (Per-Layer Token Embedding) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo) |
| Parametros activos | aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | hasta 1M tokens con SSD KV spilling; 32.768 tokens en configuracion de maxima velocidad |
| Tipos de cuantizacion | Hibrida: IQ2_M (capas no-expertas y expertos blk.4+), Q4_K_M (expertos blk.0-3 y PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 27,4 GB; 26 GB desplegados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos, donde cada token activa un subconjunto reducido de parametros (del orden de 3B de los 35B nominales). Incluye ademas una capa PLE (Per-Layer Token Embedding) que en esta variante se cuantiza a Q4_K_M y se sirve con una cache de 203 MiB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se detallan en la model card de esta variante.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la construccion del GGUF: un script (`scripts/build_hybrid_gguf.py`) empalma tensores de dos cuantizaciones distintas (UD-IQ2_M y UD-Q4_K_M) segun el bloque de capas. La hipotesis es que las primeras capas de expertos tienen mayor impacto en la calidad final, de modo que se les asigna mas bits. La validacion reportada es un 93,75% de acuerdo top-1 frente a UD-Q4_K_M y una divergencia KL mediana de 6,45e-4, medida sobre 96 prefijos mediante comparacion de logits. El motor Synapse anade calibracion de ancho de banda para Apple Silicon, planificacion de ExpertStore y decodificacion especulativa con el draft model incoai/Qwen4-35B-A3B-DFlash2.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con la API de OpenAI.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Servido mediante endpoints compatibles con OpenAI (`/v1/chat/completions`) a traves de Synapse.
- Decodificacion especulativa con draft model separado (DFlash2) para acelerar la generacion.
- Gestion de contexto largo mediante KV spilling a SSD, hasta 1M tokens declarados.
- Soporte de KV cache en formato int8 para mayor precision en contextos largos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito para esta variante.

## Casos de uso

- Inferencia local en Mac con 24 GB: el caso de diseno principal. Un M4 Pro con memoria unificada puede servir el modelo con el 100% de los expertos residentes en RAM y cero lecturas de SSD durante la decodificacion, lo que lo hace apto para prototipado y desarrollo sin GPU dedicada.
- Asistente de codigo en estacion de trabajo: con 120 tok/s de decodificacion sostenida, el modelo es util para autocompletado y refactorizacion en editores, siempre que se acepte la dependencia del motor Synapse.
- Procesamiento de documentos largos: la ventana de hasta 1M tokens con KV spilling permite analizar contratos, expedientes o bases de codigo extensas en una sola pasada, a costa de latencia adicional por acceso a disco.
- Chatbot de atencion al cliente autoalojado: los endpoints compatibles con OpenAI permiten integrarlo en backends existentes sin reescribir la capa de aplicacion, manteniendo los datos en local.
- Investigacion en cuantizacion: el artefacto sirve como referencia reproducible para estudiar el impacto de cuantizaciones heterogeneas por bloque, con metricas de acuerdo top-1 y KL frente a Q4_K_M.
- Evaluacion de motores de inferencia: util para comparar Synapse frente a Splash estandar u otros runners en hardware Apple, dado que la model card publica cifras de linea base y de la variante optimizada.
- Despliegue de bajo coste en flotas de Mac: para equipos con 32 GB o mas, la configuracion `MEM=auto EXPERT_MEM=auto` permite servir el modelo sin ajustes manuales de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados son de velocidad de inferencia en un MacBook Pro M4 Pro (24 GB, GPU de 16 nucleos), comparando Splash estandar con Q4_K_M frente a Synapse con esta cuantizacion hibrida:

| Metrica | Base Q4_K_M (Splash estandar) | Synapse + Hibrido | Mejora |
|---|---|---|---|
| Reloj de pared | 37,4 tok/s | 107,2 tok/s | 2,9x |
| Decodificacion media | 50,6 tok/s | 120,4 tok/s | 2,4x |
| Pico de decodificacion | 55,2 tok/s | 159,5 tok/s | 2,9x |
| Residencia de expertos | 43% | 100% | completa |
| Lecturas de SSD en decodificacion | 236 GB | 0 GB | eliminadas |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas de calidad son el acuerdo top-1 del 93,75% y la KL mediana de 6,45e-4 frente a UD-Q4_K_M.

## Requisitos de hardware

- VRAM o memoria unificada: 24 GB recomendados (18 GB utilizables para el modelo); 32 GB o mas permiten configuracion automatica sin limites manuales.
- Hardware objetivo: Apple Silicon (probado en M4 Pro con GPU de 16 nucleos). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Sistema operativo: macOS 26.4 o superior con Xcode Metal Toolchain.
- Ajuste del sistema: en Macs de 24 GB puede requerirse `sudo sysctl iogpu.wired_limit_mb=20480` para superar los 16 GiB de memoria wired.
- Cabe en GPU de consumo: si, en el sentido de que cabe en la memoria unificada de un Mac de gama alta; no aplica a GPUs discretas de consumo convencionales.
- Opciones de despliegue: Synapse (recomendado y unico que reproduce las cifras publicadas); Splash v1.8.0 carga el modelo pero no alcanza el rendimiento declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 107,2 tok/s de reloj de pared y 120,4 tok/s de decodificacion media en M4 Pro; el contexto largo con KV spilling introduce latencia adicional no cuantificada.
- Modelo auxiliar: requiere descargar incoai/Qwen4-35B-A3B-DFlash2 para la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hybrid (esta ficha) | 56,4B totales, ~3B activos | hasta 1M con spilling | GGUF hibrido | Apache-2.0 | Optimizado para Synapse en Apple Silicon |
| unsloth/Qwen4-35B-A3B-GGUF (base) | mismos | no disponible | GGUF (UD-IQ2_M, UD-Q4_K_M) | Apache-2.0 | Cuantizaciones estandar sin mezcla por bloque |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Draft model para decodificacion especulativa |

No se dispone de datos de rendimiento de calidad comparables entre estas variantes mas alla del acuerdo top-1 y la KL reportados frente a UD-Q4_K_M.

## Limitaciones y advertencias

- Dependencia estricta del motor Synapse: las cifras de rendimiento no se reproducen con Splash estandar ni con otros runners, lo que limita la portabilidad.
- Plataforma unica: solo Apple Silicon con macOS 26.4 o superior; no hay soporte documentado para NVIDIA, AMD, CPU x86 ni entornos cloud convencionales.
- Perdida de calidad por cuantizacion: el 93,75% de acuerdo top-1 implica que aproximadamente 1 de cada 16 tokens difiere del modelo Q4_K_M completo; en tareas de razonamiento o codigo sensible esto puede acumular errores.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la model card; la cuantizacion agresiva en IQ2_M puede agravarlo.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingue de esta variante.
- Contexto largo dependiente de SSD: la ventana de 1M tokens requiere KV spilling a disco, con latencia y desgaste de almacenamiento no medidos.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la ficha, sin validacion independiente de las metricas publicadas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el motor Synapse y el modelo base tienen sus propias condiciones que conviene revisar por separado.
- Ajustes de sistema requeridos: en Macs de 24 GB hay que modificar `iogpu.wired_limit_mb`, lo que puede afectar a la estabilidad del sistema si se configura mal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityaogresto/Qwen4-35B-A3B-Hybrid
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Draft model: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Synapse: https://github.com/adityasinghborana/synapse
- Splash v1.8.0 (motor original): https://github.com/incoai/splash
