# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp es un checkpoint cuantizado y fusionado de la familia Qwen4 MoE, publicado por el usuario CreeJee en Hugging Face el 19 de diciembre de 2026. Parte de `ukisai/Swift-Qwen4-35B-A3B` (variante de razonamiento de Qwen4) y le aplica dos LoRA de correccion multilingue (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` en el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` en `lm_head`) sobre el esqueleto MLX `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp`.

La arquitectura es un transformer MoE de tipo `qwen4_moe` con 35B de parametros totales y 3B activos por token (segun el nombre del modelo), con atencion hibrida DeltaNet/self-attention, "hyper-connections", "sparse indexer", expertos compartidos y un modulo MTP (multi-token prediction) nativo. El pipeline declarado es `image-text-to-text`, por lo que incluye vision codificada en BF16. Todo el reparto de pesos esta orientado a Apple Silicon: cuantizacion 5-bit de los expertos enrutados y PLE, 8-bit en el tronco no-experto y en `lm_head`, con Soporte de N-gram PLE y "SSD N-gram Offload" para reducir la memoria residente a unos 24,7 GiB.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B en Macs con 36-48 GB de memoria unificada sin perder el comportamiento de razonamiento del modelo base ni el multilingue. No se dispone de informacion sobre resultados de benchmarks ni sobre la composicion del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atencion hibrida (DeltaNet y self-attention), hyper-connections, sparse indexer, shared expert y modulo MTP nativo |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5-bit affine (`group_size=64`) en expertos MoE enrutados; 5-bit (`group_size=32`) en N-gram PLE; 8-bit (`group_size=64` en QSA/GDN/`lm_head`, `group_size=128` en `shared_expert`); vision y MTP `1207` en BF16/8-bit; checkpoint de aproximadamente 39,1 GiB |
| Idiomas soportados | No disponible (etiquetado como multilingue, con correccion especifica etiquetada como korean) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`), 9 shards, con tensor `quantization` y `quantization_config` sincronizados |

## Arquitectura y entrenamiento

El modelo es un merge de cuantizacion heuristica sin entrenamiento adicional, construido sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp`. Del checkpoint `ukisai/Swift-Qwen4-35B-A3B` en BF16 se transplantan directamente 190 proyecciones del tronco (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}` y `self_attn.{q,k,v,o}_proj`) junto con `lm_head`: en total, 191 tensores cargados en BF16 sin cuantizar antes de las fusiones. La LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (`r=16`, `alpha=16`) se fusiona en float32 con `trunk_scale=1.0` y se cuantiza una sola vez a 8-bit affine (`group_size=64`, escalas y sesgos en bfloat16). La LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (version v3.2, `r=37`, `alpha=37`) se aplica a `lm_head` con `head_scale=0.80` y se cuantiza tambien a 8-bit. El resultado no contiene tensores `float16` (según el autor: 2381 tensores BF16, 876 U32 y 3 I64), y los 31 tensores `conv1d.weight` estan alineados a `(8192, 4, 1)` en BF16.

El autor declara fidelidad del merge en `merged-hybrid.json`: para los 190 modulos del tronco, la razon de proyeccion direccional (`<DW, DW_eff> / ||DW||_F^2`) tiene una media de 0,993436 con un minimo de 0,951279; el coseno del subespacio activo de la LoRA (16 dimensiones) tiene media 0,982399 y minimo 0,917876; y el coseno del peso completo (merge FP32 frente a 8-bit) tiene media 0,999946 y minimo 0,999883. Para los expertos MoE en 5-bit el autor indica un coseno aproximado de 0,9989-0,9990. No hay datos sobre el entrenamiento original de Qwen4 (tokens, composicion del dataset, RLHF o DPO), ni sobre como se entrenaron las LoRA de correccion multilingue. Tampoco se detalla la naturaleza exacta del componente "Splash", mas alla de aparecer como assets de runtime verificados con `oMLX 0.8.6rc1` y `Splash 1.7.6`, ni el mecanismo de "SSD N-gram Offload" que reduce la memoria residente de 39,1 GiB a 24,7 GiB.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`).
- Procesamiento de imagenes junto a texto (`image-text-to-text`): el checkpoint conserva la parte de vision en BF16, lo que permite inferencia multimodal si el runtime MLX la soporta.
- Razonamiento "Swift": el tronco y `lm_head` provienen de la variante `Swift-Qwen4-35B-A3B`, pensada para razonamiento; la descripcion no detalla si usa etiquetas think internas.
- Prediccion multi-token (MTP) nativa integrada como draft para decodificacion especulativa (tensor MTP `1207` en 8-bit).
- Correccion de fugas y calidad multilingue: fusion de dos LoRA (tronco y `lm_head`) para mitigar degradacion en idiomas, con enfasis etiquetado en coreano.
- Atencion hibrida DeltaNet/self-attention con "sparse indexer" y hyper-connections, enfocada a eficiencia en contexto largo (longitud exacta no disponible).
- No se documenta soporte de tool calling, function calling, agentes o audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede servir un chat multi-turno en una Mac con 36-48 GB de memoria unificada gracias al offload del N-gram PLE, que deja la memoria residente en aproximadamente 24,7 GiB; el checkpoint en disco ocupa unos 39,1 GiB.
- Analisis de imagenes con instrucciones en texto: al mantener la torre de vision en BF16, permite describir capturas, leer diagramas o extraer datos de imagenes dentro de una conversacion, siempre que el runtime MLX cargue la parte multimodal.
- Traduccion y generacion multilingue con calidad corregida: las LoRA de correccion sustituyen al tronco y a `lm_head` del modelo base para reducir fugas de idioma, por lo que encaja en aplicaciones donde el multilingue sea critico (con especial atencion a coreano).
- Razonamiento asistido en local con decodificacion especulativa: el modulo MTP nativo permite usar el propio modelo como draft, lo que en MLX reduce la latencia de generacion en tareas de razonamiento paso a paso sin depender de un modelo borrador externo.
- Prototipado de agentes multi-paso en estaciones de trabajo Mac: la combinacion de un MoE de 3B activos por token con cuantizacion 5/8-bit permite iterar en prompts de razonamiento y planificacion con coste de memoria acotado, aunque el soporte de tool calling no esta documentado.
- Evaluacion de tecnicas de cuantizacion y merge de LoRA: el repositorio incluye metricas de fidelidad (`merged-hybrid.json`) y un script de compatibilidad de tokenizer, lo que lo convierte en un caso de estudio reproducible para investigadores interesados en merges sin doble cuantizacion.
- Despliegue offline en entornos con privacidad de datos: al ejecutarse integramente en local con MLX, encaja en escenarios donde no se pueden enviar consultas ni imagenes a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta metricas de fidelidad del proceso de merge y cuantizacion, no de calidad de tarea:

| Metrica (190 modulos del tronco, LoRA `r=16`) | Media | Minimo |
|---|---|---|
| Razon de proyeccion direccional | 0,993436 | 0,951279 |
| Coseno del subespacio activo (16-D) | 0,982399 | 0,917876 |
| Coseno del peso completo (FP32 vs 8-bit) | 0,999946 | 0,999883 |

| Metrica (expertos MoE enrutados, 5-bit) | Valor |
|---|---|
| Coseno declarado frente a BF16 | 0,9989-0,9990 |

No se informa del resultado para `lm_head` mas alla de la metodologia (las filas de vocabulario activas se truncan en el texto disponible).

## Requisitos de hardware

- Memoria en disco: aproximadamente 39,1 GiB por el checkpoint completo en 9 shards en safetensors (MLX).
- Memoria residente con SSD N-gram Offload activado: aproximadamente 24,7 GiB, segun el autor.
- Objetivo de memoria unificada del autor: Macs Apple Silicon con 36-48 GB.
- Sin offload, el checkpoint completo requiere unos 39,1 GiB de memoria, lo que exige equipos Apple Silicon de 48 GB o superiores; la variante `oQ8e` (8-bit en expertos) sube a unos 57,8 GiB en disco y 36,3 GiB residentes.
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada de 36 GB o mas; no hay informacion sobre su ejecucion en GPU NVIDIA o AMD con este formato, aunque el autor enlaza builds GGUF y ROCm (Radiance) en otros repositorios.
- Cabe en GPU de consumo tipo RTX 4090 solo si se convierte a un formato equivalente (por ejemplo, GGUF) o se usa la version ROCm; con el formato MLX, no es aplicable.
- Opciones de despliegue: MLX (`mlx` / `mlx-lm`), runtime oMLX 0.8.6rc1 con Splash 1.7.6; el autor enlaza repositorios hermanos con pesos GGUF (GSQ-RCO, Unsloth UD, Strata, Basalt) y ROCm (Radiance IQR-V4) para otros entornos.
- Latencia y throughput estimados: no disponible.
- El checkpoint incluye `tokenizer-compat/` y `chat_template.jinja` para compatibilidad con runtimes de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| Este repo (`oQ5e-mtp`) | 35B totales / 3B activos | No disponible | 5-bit expertos, 8-bit tronco | MLX safetensors | Apache 2.0 |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp` | 35B / 3B activos | No disponible | 8-bit expertos y tronco | MLX safetensors | Apache 2.0 |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` | 35B / 3B activos estimados | No disponible | 5-bit expertos, 8-bit tronco | MLX safetensors | No disponible |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B activos estimados | No disponible | BF16 | Safetensors | No disponible |

No hay datos de benchmarks para comparar el rendimiento entre estas variantes; la diferencia documentada es de tamano en disco y memoria residente (39,1 GiB / 24,7 GiB en `oQ5e` frente a 57,8 GiB / 36,3 GiB en `oQ8e`) y de presencia de las correcciones multilingues (solo en las variantes de CreeJee).

## Limitaciones y advertencias

- El recuento de 35B totales y 3B activos proviene solo del nombre del modelo; no esta verificado en la informacion disponible.
- El checkpoint es un merge de cuantizacion y LoRA sin entrenamiento posterior; errores del modelo base y de las LoRA se acumulan, y la fidelidad medida no garantiza calidad funcional.
- Riesgo de alucinacion no cuantificado: al ser un merge sin benchmarks publicados, no hay datos sobre tasa de alucinacion ni comportamiento en tareas de codigo, matematicas o razonamiento.
- No se documenta la longitud de contexto efectiva ni si la atencion hibrida DeltaNet degrada el recuerdo a largo plazo.
- El idioma de la correccion se etiqueta como korean; para otros idiomas, incluido el espanol, no hay informacion sobre el efecto de las LoRA.
- El soporte de vision depende de que el runtime MLX cargue la torre de vision en BF16; el pipeline `image-text-to-text` esta declarado, pero no se documenta su validacion.
- Uso comercial permitido por la licencia Apache 2.0, aunque conviene verificar las licencias de los modelos base y de las LoRA fusionadas (`Baguvics`, `LPFchan`, `ukisai`, `mlx-community`), que no se enumeran con detalle en la informacion disponible.
- El modelo esta empaquetado solo para Apple Silicon (MLX); otros entornos requieren usar los repositorios GGUF o ROCm del mismo autor.
- El offload por servidor (SSD N-gram Offload) depende de runtime oMLX y de un SSD rapido; el rendimiento puede variar.
- Se menciona un script de tokenizer de compatibilidad; el modelo puede fallar en runtimes sin ese script o sin el `chat_template.jinja` incluido.
- El repositorio tiene 425 descargas y 1 like en la fecha consultada, por lo que existe poca validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante 8-bit del mismo autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Portfolio MLX unificado: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Builds GGUF (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Builds GGUF (Unsloth UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Builds ROCm (Radiance IQR-V4): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Modelo base de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Esqueleto MLX oQ5e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA de correccion en el tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de correccion en `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorios Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repositorios Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
