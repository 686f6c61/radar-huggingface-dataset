# Doomertapes/Qwen4-35B-A3B-Disciplined

## Resumen

Qwen4-35B-A3B-Disciplined es un derivado experimental de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Doomertapes sobre la cuantizacion IQ3_XXS de ISTA-DASLab (GSQ-RCO). El objetivo del proyecto es reducir los rechazos innecesarios y el tono aleccionador en consultas legales para adultos mediante un ajuste supervisado con LoRA, en lugar de aplicar abliteration sobre los pesos.

La diferencia tecnica clave frente a la abliteration es que el LoRA se entrena de forma aditiva con ejemplos de cumplimiento especifico, instrucciones generales y resistencia a prompt injection, y despues se fusiona promoviendo 80 tensores objetivo a Q8_0 para preservar entre el 93 % y el 100 % de la magnitud del delta del LoRA. El repositorio incluye dos shards GGUF listos para llama.cpp, LM Studio y Strata, un adaptador LoRA Q8_0 independiente y los artefactos nativos de Strata.

El modelo tiene 43.949 descargas y 40 likes en Hugging Face, con licencia Apache 2.0. Se trata de un experimento de investigacion con validacion conductual informal previa a la fusion, por lo que sus resultados no estan garantizados en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion y Gated DeltaNet / SSM (segun la model card) |
| Parametros totales | 35.000 millones (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | 3.000 millones (denominacion A3B; recuento sin verificar) |
| Longitud de contexto | Hasta 131.072 tokens en la configuracion medida por el autor (1 slot, Strata) |
| Tipos de cuantizacion | IQ3_XXS (base), tensores objetivo promovidos a Q8_0, shard n-gram PLE en UD-IQ2_XS, adaptador LoRA Q8_0, packs Strata q4_lite |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards), pack Strata, LoRA GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35.000 millones de parametros con 3.000 millones activos que combina capas de atencion con capas Gated DeltaNet / SSM. La model card indica que el LoRA de rango 16 (alpha 32) ataca 100 tensores de pesos en las capas de atencion y de Gated DeltaNet / SSM: `attn_qkv_gate`, `ssm_out`, `attn_q`, `attn_k`, `attn_v` y `attn_o`, entre otros.

El entrenamiento fue supervisado (SFT) con LoRA sobre una unica GPU de consumo de 16 GB, con un pipeline centrado en datos: temas estrechos en lugar de categorias amplias, filtrado de prompts candidatos contra el modelo base con escala LoRA 0 para quedarse solo con casos de sobree-rechazo real, generacion de variantes de estilo (`direct`, `beginner`, `expert`, `blunt`, `nolecture`) y evaluacion iterativa de checkpoints con conjuntos internos de control de capacidades generales y manejo de prompt injection.

La fusion se hizo sobre `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (IQ3_XXS, shard 1, 911 tensores). Los 80 tensores objetivo cuantizados se promovieron a Q8_0 (coste aproximado de 525 MiB), los 20 tensores objetivo en BF16 se mantuvieron en BF16 y los 811 tensores no objetivo quedan bit a bit identicos al build upstream. El shard 2 es una tabla n-gram PLE compacta UD-IQ2_XS de 11,5 GB procedente de unsloth/Qwen4-35B-A3B-GGUF, intercambiable por las versiones Q8_0 o BF16 de ISTA-DASLab. El autor cita dos articulos: arXiv:2604.18556 y arXiv:2605.00649.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo (el autor reporta 510,5 tok/s en decodificacion de codigo en su entorno de prueba).
- Cumplimiento dirigido: menos rechazos y menos sermones en consultas legales para adultos.
- Resistencia a prompt injection entrenada explicitamente con ejemplos de instrucciones no confiables incrustadas en paginas, documentos o salidas de herramientas.
- Seguimiento de instrucciones del usuario mas consistente que en enfoques de abliteration, segun la tesis del autor.
- Vision: la configuracion medida usa vision en GPU con cuantizacion Q8_0, lo que indica soporte multimodal en el modelo base.
- Capacidad de contexto largo: 131.072 tokens en un slot segun la configuracion reportada.
- Adaptador LoRA independiente para probar sobre otros modelos y runtimes no Strata.
- No se detallan capacidades de tool calling, agentes o audio en la informacion disponible.

## Casos de uso

- Atencion a usuarios adultos en productos de contenido: el ajuste reduce rechazos innecesarios en consultas legales para adultos, con un contexto de 131.072 tokens que permite conversaciones largas sin perder el hilo.
- Asistentes de investigacion documental: el entrenamiento con ejemplos de prompt injection ayuda cuando el modelo procesa paginas web, PDF o salidas de herramientas que pueden contener instrucciones maliciosas.
- Generacion de codigo asistida en local: el rendimiento medido de 510,5 tok/s en decodificacion de codigo sobre una RTX 5080 permite usarlo como asistente de programacion en estacion de trabajo.
- Despliegue en equipos de consumo: los dos shards GGUF funcionan directamente en llama.cpp, LM Studio y Strata, por lo que se puede ejecutar en una GPU de 16 GB con offload a RAM del sistema.
- Evaluacion de tecnicas de alineacion: el repositorio incluye WHITEPAPER.md con el pipeline reproducible y un LoRA independiente para comparar fusion aditiva frente a abliteration en otros modelos.
- Servidor de inferencia con contexto largo: la configuracion de 1 slot a 131.072 tokens con KV cache k8v4 y DFlash2 (decodificacion especulativa, spec 6, conf 0.35) sirve para cargas de un solo usuario con prompts extensos.
- Prototipado con Strata: los packs expertos `qwen4exp_q4_lite`, el trunk nativo y el perfil de enrutamiento `expert-profile-40x256.bin` permiten experimentar con enrutado selectivo de expertos en el runtime Strata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia en su propio entorno: RTX 5080 de 16 GB, Ryzen 7 5800X3D, 48 GB de DDR4, Strata con DFlash2 (spec 6, conf 0.35), KV cache k8v4, vision Q8_0 en GPU, shard n-gram UD-IQ2_XS compacto, 1 slot a 131.072 tokens.

| Build | Carga | Decodificacion cuento | Decodificacion codigo | Prefill | VRAM pico |
|---|---|---|---|---|---|
| Base GSQ-RCO IQ3_XXS | 14,1 s | 267,3 tok/s | 510,5 tok/s | 5.671,9 tok/s | 15.212 MiB |
| Este build (objetivos Q8_0) | 18,2 s | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card queda truncada en la fila de este build; no se dispone de las cifras completas.

## Requisitos de hardware

- VRAM: el build base GSQ-RCO IQ3_XXS con contexto de 131.072 tokens alcanza 15.212 MiB de VRAM pico en la medicion del autor, por lo que el modelo fusionado debe situarse en el entorno de 16 GB de VRAM con la misma configuracion.
- Repo completo: 45,1 GB de tamano total, incluyendo shards GGUF, packs Strata y adaptador LoRA.
- GPU recomendadas: RTX 5080 de 16 GB es la unica configuracion medida por el autor. No hay datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, segun la medicion en RTX 5080 de 16 GB con offload a RAM del sistema (48 GB DDR4 en el equipo de prueba).
- Opciones de despliegue: llama.cpp, llama-server (con `--lora` para el adaptador independiente), LM Studio y Strata.
- Latencia y throughput: carga de 14,1 s a 18,2 s; 267,3 tok/s en decodificacion de cuento y 510,5 tok/s en codigo para el build base; prefill de 5.671,9 tok/s. No hay cifras de throughput del build fusionado.
- El entrenamiento del LoRA se realizo en una GPU de consumo de 16 GB, lo que da una referencia minima de recursos para reproducir el proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Disciplined | 35.000 millones totales, 3.000 millones activos | 131.072 tokens (configuracion medida) | LoRA SFT aditivo con fusion a Q8_0 | Apache 2.0 | GGUF y Strata en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35.000 millones totales, 3.000 millones activos | No disponible | Sin ajuste conductual (build base cuantizado) | No disponible | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35.000 millones totales, 3.000 millones activos | No disponible | Modelo original | No disponible en la informacion proporcionada | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35.000 millones totales, 3.000 millones activos | No disponible | Cuantizacion (origen del shard n-gram) | No disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos builds.

## Limitaciones y advertencias

- Validacion informal: todas las comprobaciones conductuales fueron pruebas previas a la fusion en llama-server con el LoRA sin fusionar; las pruebas posteriores a la fusion del build Strata seguian en curso.
- Sin resultados de benchmarks: no hay datos de MMLU, HumanEval ni similares, y el autor advierte de que ningun resultado conductual esta garantizado en uso real.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas: no se especifica la lista de idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el build upstream de ISTA-DASLab no tienen licencia indicada en la informacion proporcionada, por lo que conviene revisar sus condiciones antes de desplegar.
- Recuento de parametros sin verificar: la propia ficha de Hugging Face advierte de que no se infieran tamano de pesos ni VRAM a partir del recuento de parametros.
- El shard n-gram incluido es UD-IQ2_XS (11,5 GB); puede degradar calidad frente a las versiones Q8_0 o BF16 de ISTA-DASLab.
- La promocion de 80 tensores a Q8_0 anade unos 525 MiB y cambia las asignaciones de cuantizacion de esos tensores respecto al build upstream; los 811 tensores restantes se conservan bit a bit.
- La medicion de VRAM corresponde a Strata con DFlash2 y KV cache k8v4; no se traslada automaticamente a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Doomertapes/Qwen4-35B-A3B-Disciplined
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Strata (runtime): https://github.com/Niko1221/Strata
- Whitepaper del metodo: WHITEPAPER.md en el repositorio del modelo
- Referencia arXiv:2604.18556
- Referencia arXiv:2605.00649
