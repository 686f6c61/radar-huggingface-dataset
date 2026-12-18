# cliecy/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek, publicado en Hugging Face como `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Esta ficha corresponde a la cuantizacion GGUF dinamica con imatrix preparada por el usuario `cliecy`, pensada para ejecutarse directamente en LM Studio y en `llama.cpp` mainline sin binarios personalizados. El repositorio incluye el proyector de vision en BF16 (`mmproj-BF16.gguf`) y un drafter opcional de decodificacion especulativa (`dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf`).

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano (40 capas MoE, con pesos de expertos enrutados liberados originalmente en MXFP4) en hardware de estacion de trabajo: dos RTX PRO 6000 (192 GB de VRAM) o un Mac Studio de 256 GB de memoria unificada. La cuantizacion aplica una receta de sensibilidad por capas (Smart-YAQA) y una correccion de sesgo de signo en los pesos exactamente nulos, manteniendo compatibilidad bit a bit con el runtime estandar.

El contexto declarado en la documentacion del cuantizador es de hasta 1M de tokens en configuraciones de servidor (vLLM + EXL3), aunque la model card no detalla la arquitectura completa ni el numero exacto de parametros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas MoE; arquitectura nativa `deepseek41` en llama.cpp |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (segun documentacion del cuantizador para configuracion vLLM/EXL3) |
| Tipos de cuantizacion | GGUF dinamico con imatrix: `UD-IQ2_S` (3.12 bpw medio), `UD-IQ2_XS` (2.50 bpw medio); mezcla de IQ3_XXS, IQ2_S, IQ2_XS, Q2_K, Q4_0, Q2_K y Q8_0 segun tensor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard), con `mmproj-BF16.gguf` para vision y drafter Q8_0 opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de expertos enrutados. Los pesos de los expertos se publicaron originalmente en formato MXFP4, con aproximadamente un 12% de pesos exactamente nulos (`0.0f`). La cuantizacion GGUF de este repositorio emplea una receta de sensibilidad por capas derivada de 320 mediciones de MSE de salida SwiGLU en 4.096 dominios (Neutral, Code, Agentic), que clasifica las 40 capas en tres niveles: 12 capas ancla o spike (L00-03, L11-13, L32, L36-39) con mayor precision, 7 capas de alta sensibilidad (L04-07, L09, L17, L19) y 21 capas resilientes. Ademas, incorpora un parche de cuantizacion que aplica un desempate determinista de ±1e-20f a los ceros exactos antes de la cuantizacion IQ, eliminando el sesgo de signo positivo sistematico que produce el mapeo por defecto de `ggml-quants.c`.

La carga de los embeddings Engram (`per_layer_token_embd.weight`) se gestiona mediante prefetch perezoso en CPU/mmap (PLE lazy Engram) en `llama.cpp` mainline, de modo que esos pesos no ocupan VRAM. El repositorio incluye la plantilla de chat Jinja oficial de DeepSeek-V4.1 (16.969 bytes). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 1M de tokens en configuracion de servidor).
- Comprension de imagenes (pipeline `image-text-to-text`) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento y resolucion de tareas de codigo y agenticas, segun los dominios empleados en la receta de sensibilidad (Neutral, Code, Agentic).
- Decodificacion especulativa opcional mediante el drafter DSpark (`dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf`), que acelera la generacion en `llama-server`.
- Soporte de cuantizacion KV cache en Q8_0 o F16 y Flash Attention en LM Studio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en estacion de trabajo con 2x RTX PRO 6000 (192 GB VRAM): cargando `UD-IQ2_S` con todas las capas MoE en VRAM y el Engram en CPU/mmap, se obtiene un asistente conversacional con vision integrado en LM Studio.
- Despliegue en Mac Studio de 256 GB de memoria unificada: la variante `UD-IQ2_XS` (217,91 GiB totales) deja unos 38 GB de margen para macOS, KV cache y vision, permitiendo ejecutar el modelo completamente en memoria.
- Servicio de chat con contexto muy largo: con la variante `UD-IQ2_XS` en 2x RTX PRO 6000 quedan unos 34 GiB libres de VRAM para KV cache, lo que permite ventanas de contexto extensas en tareas de analisis de documentos o conversaciones multi-turno.
- Aceleracion de generacion en produccion: usando el drafter DSpark Q8_0 con `llama-server -md`, se aplica decodificacion especulativa para reducir la latencia por token en cargas de inferencia interactivas.
- Analisis de imagenes en local: el proyector BF16 se autodetecta en LM Studio y habilita tareas de descripcion de imagenes, extraccion de informacion visual y preguntas sobre imagenes sin enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: las dos variantes (`UD-IQ2_S` y `UD-IQ2_XS`) permiten medir el impacto de la precision en tareas de codigo y agenticas frente a la version EXL3 de vLLM, util para decidir el compromiso calidad/VRAM.
- Prototipado de agentes con codigo: el modelo puede integrarse en pipelines locales de generacion y revision de codigo, aprovechando el contexto largo y la ejecucion sin dependencias de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son del cuantizador para la configuracion vLLM + EXL3 en 2x RTX PRO 6000: 143 tok/s en un solo stream y 280 tok/s con concurrencia 16 a 1M de contexto. No se aportan cifras equivalentes para las variantes GGUF de este repositorio.

## Requisitos de hardware

- VRAM para `UD-IQ2_S`: 168,61 GiB no-Engram (todas las 40 capas MoE en VRAM) mas 103,00 GiB de Engram en CPU/mmap (`Q4_0`); total en disco 271,61 GiB en 8 shards.
- VRAM para `UD-IQ2_XS`: 157,83 GiB no-Engram mas 60,08 GiB de Engram en CPU/mmap (`Q2_K`); total en disco 217,91 GiB en 7 shards.
- Proyector de vision: 0,91 GiB (BF16).
- Drafter DSpark: 8,00 GiB (Q8_0).
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 (192 GB VRAM) con al menos 192-256 GB de RAM de sistema; alternativa en Apple Silicon: Mac Studio con 256 GB de memoria unificada.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta convencional; el modelo requiere el perfil de memoria descrito.
- En configuraciones de 2 GPU se recomienda `-ts 48,52` para colocar la capa 20 (fuente de KV comprimido leida por las capas 21-39) en la GPU1 y evitar copias de KV por PCIe.
- Opciones de despliegue: LM Studio (runtime `llama.cpp` actualizado), `llama.cpp` mainline (`e13eac1` o posterior) y `llama-server` con `-md` para el drafter; para maximo throughput en servidor, el cuantizador remite a su pack vLLM + Smart-YAQA EXL3.
- Throughput estimado: no disponible para las variantes GGUF; 143 tok/s single-stream y 280 tok/s con c=16 en la configuracion vLLM + EXL3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (GGUF `UD-IQ2_S` / `UD-IQ2_XS`, este repo) | no disponible (MoE, 40 capas) | hasta 1M (config. servidor) | GGUF dinamico imatrix, 2,50-3,12 bpw | MIT | Hugging Face, LM Studio, llama.cpp |
| DeepSeek-V4.1-Flash-1214 EXL3 2.73bpw (mismo cuantizador) | no disponible | hasta 1M | EXL3 para vLLM | MIT | Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otros modelos.

## Limitaciones y advertencias

- Las cuantizaciones de 2,50-3,12 bpw implican una perdida de precision significativa frente a los pesos originales en MXFP4; el impacto real en calidad no esta cuantificado con benchmarks en la informacion disponible.
- El sesgo de signo en los pesos nulos se corrige con un parche de cuantizacion, pero no se aportan evaluaciones que midan la mejora resultante.
- El modelo requiere hardware de gama muy alta (2x RTX PRO 6000 o Mac Studio de 256 GB); no es viable en GPUs de consumo.
- La carga del Engram en CPU/mmap depende del prefetch perezoso de `llama.cpp` mainline; forzarlo a VRAM puede agotar la memoria.
- En configuraciones de 2 GPU, una division de tensor incorrecta provoca copias de KV por PCIe y degrada el rendimiento.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni restricciones adicionales de uso; la licencia MIT permite uso comercial sin restricciones declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.
- El contexto de 1M de tokens se documenta para la configuracion vLLM/EXL3; no se confirma el contexto maximo efectivo en las variantes GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub del cuantizador (scripts, parches, guia LM Studio y pack EXL3): https://github.com/cliecy/DeepSeek-V4.1-Flash-2xRTXPRO6000
- Pack vLLM + Smart-YAQA EXL3: https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000
- `llama.cpp` mainline: https://github.com/ggml-org/llama.cpp
