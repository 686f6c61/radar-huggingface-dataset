# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B GSQ-RCO Multilingual-Fix (GGUF) es una compilación cuantizada del modelo base ukisai/Swift-Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) de la familia Qwen4 con capacidades multimodales (image-text-to-text) y un bloque de decodificación especulativa MTP (Multi-Token Prediction). El autor de esta compilación es CreeJee, que publica una familia de variantes para distintos motores de inferencia (llama.cpp, LM Studio, Ollama, Strata, Basalt, MLX).

El modelo incorpora dos LoRAs fusionadas en una sola pasada en FP32 desde pesos BF16 puros: la corrección langleak-fix de Baguvics (190 módulos del tronco, scale=1.0) y la Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80, aplicada sobre lm_head). Los tensores modificados se almacenan uniformemente en Q8_0 para evitar el ruido de doble cuantización que se produce al aplicar LoRAs sobre GGUF ya cuantizados.

La relevancia de esta ficha está en su orientación a entornos de baja VRAM y alto throughput: los expertos se cuantizan a 3.25 bpw (IQ3_XXS) o 3.50 bpw (IQ3_S), y la tabla de embeddings por capa (PLE/Engram) se sustituye por una versión IQ4_NL, reduciendo el bundle completo de 53.6 GiB a aproximadamente 25.8-26.8 GiB. El resultado es un MoE de 56.376 millones de parámetros totales que puede ejecutarse en GPUs de 16 GB con la PLE en host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, qwen4exp) con MTP (Multi-Token Prediction) y vision projector |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | No disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de llama-server (`-c 65536`) |
| Tipos de cuantizacion | IQ3_XXS (3.25 bpw), IQ3_S (3.50 bpw), Q8_0 (tronco y head), IQ4_NL (PLE), BF16 (mmproj de vision) |
| Idiomas soportados | No disponibles (incluye correccion multilingual-fix y tag korean) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards + mmproj opcional) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con variante arquitectonica qwen4exp, que incluye modulos GDN (Gated Delta Network) en el tronco ademas de atencion convencional, y un bloque MTP en `blk.40` (version 1207) para decodificacion especulativa. Dispone de un proyector de vision BF16 separado (mmproj) que habilita la pipeline image-text-to-text, y de una tabla de embeddings por capa (PLE/Engram) que en esta compilacion se sustituye por una version IQ4_NL de 10.73 GiB frente a los 38.15 GiB BF16 originales.

El proceso de fusion es el punto tecnico central: los 190 modulos del tronco modificados por las LoRAs se descargan en BF16 puro desde el modelo base, se les suman los deltas de Baguvics v1.0 y LPFchan v3.2 en FP32 con el layout HF, se mapean al layout GGUF GDN/atencion de qwen4exp (PERM32 / gdn_index) y se cuantizan una sola vez a Q8_0, generando 131 tensores Q8_0 (130 del tronco mas output.weight). El informe de fidelidad reporta un coseno de pesos medio de 0.999977 (minimo 0.999943) frente al objetivo FP32 y una diferencia absoluta maxima de 3.98e-7 frente a LoRAs GGUF F16 nativas. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision BF16 opcional.
- Capacidades multilingues reforzadas por la LoRA Multilingual-Fix v3.2, con mencion explicita al coreano en los tags.
- Decodificacion especulativa mediante el bloque MTP (`blk.40`) para acelerar la generacion.
- Compatibilidad con tool calling y function calling: no confirmada explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Ejecucion en llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- Etiquetas think: la model card no las menciona de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 16 GB: la variante IQ3_XXS (25.81 GiB totales, con la PLE en host) permite ejecutar un MoE de 56B en tarjetas consumer de gama alta, manteniendo el tronco y el head en Q8_0 para preservar la fidelidad de las LoRAs fusionadas.
- Asistentes conversacionales de contexto largo: con ventana de hasta 65.536 tokens y cache K/V en q8_0, el modelo puede gestionar dialogos multi-turno extensos o documentos largos sin agotar la VRAM.
- Analisis de documentos con imagen: el proyector de vision BF16 (0.84 GiB) permite procesar capturas, diagramas o formularios escaneados junto con instrucciones de texto en pipelines image-text-to-text.
- Servicio de inferencia local con llama-server: el ejemplo de la model card (`-ngl 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0`) sirve como configuracion de referencia para exponer el modelo como API compatible con endpoints.
- Aplicaciones multilingues: la correccion Multilingual-Fix v3.2 sobre lm_head esta pensada para mejorar la coherencia en idiomas distintos del ingles, incluyendo coreano, en tareas de traduccion o atencion al cliente internacional.
- Generacion acelerada por MTP: el bloque de decodificacion especulativa `1207` reduce la latencia por token en cargas de generacion larga, adecuado para resumenes o redaccion asistida en tiempo real.
- Integracion en entornos de escritorio: al ser compatible con LM Studio, Ollama y Unsloth Desktop, el modelo puede distribuirse como aplicacion local para desarrolladores que necesitan un asistente sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta metricas de fidelidad de la fusion de LoRAs, que se recogen a continuacion:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco GGUF | Coseno de pesos (vs objetivo FP32) | Media 0.999977 / minimo 0.999943 |
| 130 tensores del tronco GGUF | Razon de proyeccion direccional | Media 1.000207 / minimo 0.985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno del subespacio de entrada LoRA | Minimo 0.970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / razon de proyeccion | 0.999984 / 0.999999 |
| `output.weight` filas activas (223.789) | Coseno del delta por fila | Media 0.999490 |
| Comparacion con LoRAs GGUF F16 nativas | Diferencia absoluta maxima (`blk.0, blk.3`) | <= 3.98e-7 |

## Requisitos de hardware

- VRAM estimada: la variante IQ3_XXS ocupa 25.81 GiB en disco y la IQ3_S 26.75 GiB; con la PLE en host, la model card apunta a un objetivo de GPU de 16 GB para velocidad y ajuste, mas memoria de sistema para la shard 2.
- GPU recomendadas: el modelo esta pensado para GPUs de 16 GB (por ejemplo, RTX 4080 o 4090 en configuracion ajustada) y escala a A100 o H100 si se carga el bundle completo en VRAM.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con la PLE en host, segun la model card; en 24 GB (RTX 4090) se puede mantener mas contenido en VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt; existe una variante MLX para Apple Silicon en otro repositorio de la misma familia.
- Parametros de inferencia de referencia: `-ngl 99 -c 65536 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B GSQ-RCO Multilingual-Fix (este) | 56.376.690.560 | Hasta 65.536 tokens | IQ3_XXS / IQ3_S + Q8_0 tronco + IQ4_NL PLE | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 original | No disponible | Hugging Face |
| Swift-Qwen4-35B-A3B UD Multilingual-Fix | No disponible | No disponible | UD-IQ4_XS / UD-Q4_K_XL | Apache 2.0 (segun familia) | GGUF en Hugging Face |
| Swift-Qwen4-35B-A3B Multilingual-Fix Strata | No disponible | No disponible | Compact-v3 / Balanced-v3 + Q4 PLE | Apache 2.0 (segun familia) | Packs .strata |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estos u otros modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta compilacion concreta.
- La fusion de LoRAs introduce una desviacion residual frente al objetivo FP32 (coseno minimo 0.999943 en el tronco, minimo 0.970685 en el subespacio de entrada LoRA de las capas muestreadas); en aplicaciones sensibles conviene validar contra el modelo base.
- La ejecucion con la PLE en host depende del soporte del motor de inferencia; no todos los backends gestionan igual la shard 2.
- El bloque MTP requiere motores que soporten decodificacion especulativa; en caso contrario se pierde la ventaja de latencia.
- No se detallan los sesgos, la composicion del dataset ni el riesgo de alucinacion del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las LoRAs fusionadas (Baguvics, LPFchan) podrian tener condiciones adicionales no reflejadas en la model card; conviene revisar sus repositorios originales.
- El soporte de tool calling y de agentes multi-paso no esta confirmado, por lo que no deberia asumirse en disenos de produccion sin pruebas previas.
- El contexto maximo de 65.536 tokens aparece como parametro de ejemplo en llama-server, no como especificacion oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante MLX para Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
