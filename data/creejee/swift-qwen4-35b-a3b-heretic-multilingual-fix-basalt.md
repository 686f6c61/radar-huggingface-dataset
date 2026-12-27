# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un modelo derivado de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) publicado por CreeJee. Se trata de un merge en una sola pasada en FP32 de cinco modelos base: las variantes Swift-Qwen4-35B-A3B y Swift-Qwen4-35B-A3B-Basalt de ukisai, la version "Uncensored-Heretic" de OS-Software (con 44 tensores de proyeccion ortogonalizados en las capas 18 a 39), el LoRA langleak-fix de Baguvics y el LoRA Multilingual-Fix v3.2 de LPFchan. El resultado es un modelo multimodal (image-text-to-text) con vision, correccion multilingue y correccion de fugas de contexto, distribuido en formato Basalt para GPUs NVIDIA Blackwell (sm_120).

La relevancia actual del modelo radica en su empaquetado: ofrece cinco niveles de cuantizacion especificos para Blackwell (GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8) con decodificacion especulativa integrada (DFlash2 y MTP 1207) y un modulo de vision (mmproj), todo en un unico archivo .basalt. Esto permite ejecutar un MoE de 35B en GPUs consumer de 12 a 16 GB de VRAM mediante offload de los expertos PLE a RAM del host. El modelo esta orientado a investigacion en alineacion, escritura creativa y experimentacion local controlada, ya que las negativas de seguridad estandar se han reducido o eliminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision y MTP (multi-token prediction) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 65.536 tokens (flag `--max-context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4 (GPTQ calibrado), NVFP4-Q8PLE, MXFP8 (8 bits nativo Blackwell); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (el nombre indica correccion multilingue y se menciona coreano en las etiquetas, pero no hay lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con secciones GGUF internas (Q8_0, IQ4_NL, dense_i8) |

## Arquitectura y entrenamiento

El modelo es un merge de cinco derivados de Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE con 35B de parametros totales y 3B activos por token, e incluye un modulo de vision (pipeline image-text-to-text) y cabezas de prediccion multi-token (MTP 1207) para decodificacion especulativa. El proceso de merge se realizo en una sola pasada en FP32 a partir de pesos BF16 puros, combinando:

- Heretic v3 de OS-Software: ortogonalizacion de 44 tensores de proyeccion en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados.
- langleak-fix de Baguvics: escala 1.0, orientado a corregir fugas de contexto.
- Multilingual-Fix v3.2 de LPFchan: rango 37, escala 0.80, aplicado sobre `lm_head`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las etapas base. Como innovaciones tecnicas destacables, el paquete Basalt integra DFlash2 y MTP 1207 como drafters para decodificacion especulativa, y las variantes NVFP4 y MXFP8 usan calibracion GPTQ y cuantizacion nativa de 8 bits para Blackwell (sm_120). El sistema de verificacion incluido reporta 18/18, 19/19 o 20/20 secciones PASS segun la variante, con similitudes coseno T1 entre 0,993792 y 0,999457.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think segun la model card).
- Generacion de codigo y matematicas (capacidades heredadas de la familia Qwen4, no cuantificadas en la informacion disponible).
- Vision: entrada de imagen y texto (pipeline image-text-to-text) mediante el modulo mmproj integrado.
- Soporte multilingue con correccion especifica (Multilingual-Fix v3.2), con mencion explicita al coreano en las etiquetas.
- Decodificacion especulativa integrada mediante DFlash2 y MTP 1207.
- Modo sin censura (Heretic v3): las negativas de seguridad estandar estan sustancialmente reducidas o eliminadas.
- Correccion de fugas de contexto (langleak-fix).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo permite evaluar como se comporta un MoE de 35B tras ortogonalizar 44 tensores de proyeccion en las capas 18 a 39, comparando con las variantes base no modificadas.
- Escritura creativa sin restricciones: para experimentacion local controlada con contenido que los modelos alineados rechazan, gracias a la reduccion de negativas de seguridad.
- Procesamiento multimodal en local: analisis de imagenes y texto combinados con el modulo de vision integrado, en GPUs Blackwell de 16 GB o superiores.
- Evaluacion de cuantizacion en Blackwell: comparar las cinco variantes (IQ3_XXS, IQ3_S, NVFP4, NVFP4-Q8PLE, MXFP8) para medir el impacto de la precision en calidad y velocidad sobre hardware sm_120.
- Despliegue multilingue con contexto largo: conversaciones o analisis de documentos de hasta 65.536 tokens con correccion multilingue, usando `--kv int8` para reducir el consumo de memoria de la cache KV.
- Pruebas de decodificacion especulativa: validar el rendimiento de DFlash2 y MTP 1207 como drafters en un MoE de 35B con 3B activos, donde la especulacion puede aportar ganancias notables de throughput.
- Desarrollo de pipelines de vision-lenguaje: prototipado de aplicaciones image-text-to-text en entornos con GPU consumer (RTX 5070/5070 Ti/5080 con 12-16 GB) gracias al offload de los expertos PLE a RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de graficas (`Qwen4-35B-A3B-benchmarks_bars.png`) sin valores numericos extraidos, y los unicos datos de verificacion son las similitudes coseno del proceso de merge (T1 `pre_cos_min = 0.993792` en NVFP4/NVFP4-Q8PLE; T1 `0.997054–0.999457` en MXFP8), que miden fidelidad del merge, no calidad del modelo.

## Requisitos de hardware

- VRAM estimada segun variante:
  - GSQ-RCO-IQ3_XXS: 12-16 GB VRAM (PLE en IQ4_NL, 10,73 GiB).
  - GSQ-RCO-IQ3_S: 16-24 GB VRAM (PLE en IQ4_NL, 10,73 GiB).
  - NVFP4: 24-32 GB VRAM (PLE en IQ4_NL, 10,73 GiB).
  - NVFP4-Q8PLE: 24-32 GB VRAM + 64 GB RAM (PLE en Q8_0, 20,27 GiB en host).
  - MXFP8: 48 GB+ VRAM o multi-GPU / offload a host (PLE en Q8_0, 20,27 GiB).
- GPUs recomendadas: RTX 5070, 5070 Ti y 5080 (12-16 GB) para IQ3_XXS e IQ3_S; RTX 5090 (24-32 GB + 64 GB RAM) para NVFP4 y NVFP4-Q8PLE; RTX PRO 6000 o Blackwell de 96 GB para MXFP8.
- Compatibilidad consumer: si, en GPUs Blackwell sm_120 desde 12 GB de VRAM con las variantes IQ3.
- Opciones de despliegue: exclusivamente el runtime Basalt (`bin/basalt serve`), con flags `--kv int8`, `--ple-io ram`, `--drafter dflash` o `--drafter mtp`, `--spec 4` y `--checkpoint-pool-mib 512`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt (este) | 35B totales / 3B activos | 65.536 tokens | Apache 2.0 | Basalt (sm_120) | Merge de 5 derivados, sin censura, vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Hugging Face | Base del merge, sin modificaciones Heretic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | No disponible | Hugging Face | Solo la parte Heretic v3, sin correccion multilingue |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B / 3B | No disponible | No disponible | Basalt | Variante Basalt sin Heretic ni correcciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: las negativas de seguridad estandar estan sustancialmente reducidas o eliminadas; el autor lo restringe a investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada, con responsabilidad total del usuario sobre las salidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimarla.
- Idiomas: la lista oficial de idiomas soportados no esta disponible; la correccion multilingue se menciona por nombre y las etiquetas citan coreano, pero no hay cobertura documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor limita el proposito declarado a investigacion y experimentacion controlada; conviene revisar las licencias de los cinco modelos base antes de un uso comercial.
- Hardware: el formato Basalt y las cuantizaciones NVFP4/MXFP8 estan orientados a NVIDIA Blackwell (sm_120); no hay soporte documentado en GPUs anteriores ni en Apple Silicon dentro de este repositorio (existen otros repositorios MLX del mismo autor).
- Runtime: depende exclusivamente del runtime Basalt, con menor ecosistema que vLLM o llama.cpp.
- Merge de cinco fuentes: aunque la verificacion reporta PASS en todas las secciones, no hay evaluaciones independientes de calidad tras el merge.
- Contexto: el ejemplo de despliegue usa 65.536 tokens, pero no se confirma la longitud maxima oficial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base ukisai/Swift-Qwen4-35B-A3B-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- LoRA Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante MLX oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
