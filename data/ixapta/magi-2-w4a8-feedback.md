# Ixapta/MAGI-2-W4A8-Feedback

## Resumen

MAGI-2-W4A8-Feedback es una cuantización W4A8 del modelo base sand-ai/MAGI-2, un Diffusion Transformer audio-video de tipo MoE. Lo publica el usuario Ixapta en Hugging Face como checkpoint fragmentado compatible de forma nativa con ComfyUI. El modelo original cuenta con 482.000 millones de parámetros totales y 27.000 millones activos; el repositorio cuantizado declara 280.001.740.840 parámetros en los metadatos del Hub y ocupa 301,0 GB repartidos en 41 shards de safetensors.

El problema que resuelve es el coste de almacenamiento e inferencia del modelo original en BF16, que ocupa 965,09 GB: la cuantización reduce el peso a 4,56 bits por parámetro en las matrices de expertos y logra una compresión de 3,21x. La propuesta diferencial es el uso de cuantización asimétrica W4A8 (`asym_w4a8_int8`) con codebooks Lloyd-Max de 16 niveles por banco de expertos, búsqueda óptima de escalas F8_E4M3 y realimentación de error 8x8 mediante Cholesky inverso triangular, aplicada a las 72 matrices MoE enrutadas (36 capas x `W_gate_up` y `W_down`, con 4.096 expertos por banco).

Es relevante para desarrolladores que despliegan generación de vídeo y audio en ComfyUI: todas las capas frontera densas (0, 1, 38 y 39), los adaptadores compartidos y los 20 tensores no-expertos de cada capa MoE se mantienen en BF16/FP32 sin pérdida, de modo que el error de reconstrucción se concentra únicamente en los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con capas MoE (Mezcla de Expertos) y stream de audio-video |
| Parametros totales | 280.001.740.840 según metadatos del Hub; el modelo base MAGI-2 declara 482B totales |
| Parametros activos | 27B (modelo base MAGI-2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimétrica (`asym_w4a8_int8`), grupo de 16, `convrot_groupsize=256`, 4 bits empaquetados en I8, escalas F8_E4M3 por grupo, escalas F32 por fila, codebooks Lloyd-Max F32 de 16 niveles; capas frontera y no-expertas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de sand-ai/MAGI-2) |
| Formato de pesos | safetensors (41 shards, `model.safetensors.index.json`, `config.json`), más `SHA256SUMS` para verificación |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de sand-ai/MAGI-2 (revisión `b2622a9d6c127c66ca73d28a73fdd7050f9e171c`), un Diffusion Transformer con 36 capas MoE enrutadas, 4.096 expertos por banco y módulos adicionales de atención, normas, gating, hyper-connections, proyecciones cross-stream, expertos compartidos y routers MoE. Las capas 0, 1, 38 y 39 son bloques densos frontera. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación del checkpoint publicado reside íntegramente en el proceso de cuantización post-entrenamiento, no en un reentrenamiento: cada uno de los 72 bancos de expertos enrutados ajusta un codebook Lloyd-Max de 16 niveles restringido a `[-1,0, +1,0]`, busca entre 11 puntos de recorte sobre escalas normales F8_E4M3 de grupo y aplica realimentación de error 8x8 calculada con Cholesky inverso triangular calibrada directamente sobre los operadores aguas arriba de cada capa (`split_linear` -> router -> `W_gate_up` -> SwiGLU). El formato de cableado coincide con la especificación nativa de ComfyUI `ops.MoEExperts`/`comfy_kitchen`: los cinco tensores `weight`, `weight_s_rel`, `weight_s_channel`, `weight_codebook` y `comfy_quant` (JSON UTF-8 con `format`, `group_size`, `convrot_groupsize` y `num_experts`). La precisión efectiva medida es de 4,5625 bpp en `W_gate_up` y 4,5156 bpp en `W_down`.

## Capacidades

- Generación de vídeo y audio-video mediante Diffusion Transformer con capas MoE.
- Ejecución nativa en ComfyUI como checkpoint fragmentado, con paridad de formato `asym_w4a8_int8` + `ConvRot-256`.
- Integración con los componentes auxiliares del modelo base: codificador de texto Qwen3.5-27B, `turbo_vae`, `ear_vae` y `audio_latent_stats.safetensors`.
- Preservación sin pérdida de capas frontera, adaptadores compartidos, atención, routers MoE y expertos compartidos en BF16/FP32.
- Verificación de integridad mediante `sha256sum -c SHA256SUMS`.
- Soporte de tool calling, agentes, razonamiento multilingüe o modos especiales de pensamiento: no disponible (el modelo no es de texto generativo general y no se declara nada al respecto).

## Casos de uso

- Generación de vídeo con audio sincronizado en ComfyUI: el checkpoint se coloca en `ComfyUI/models/diffusion_models/MAGI-2-W4A8-Feedback/` junto con `config.json` e `index.json`, y se selecciona desde los nodos de MAGI-2 en lugar del modelo BF16 de 965 GB, manteniendo 301 GB de huella en disco.
- Despliegue en infraestructura con almacenamiento limitado: los 41 shards pueden montarse sobre NVMe externo, permitiendo servir el modelo en máquinas donde el BF16 no cabe; la compresión de 3,21x reduce tiempos de carga y requisitos de ancho de banda.
- Producción con restricción de calidad de módulos críticos: al conservar bit a bit las capas densas frontera y los lineales no-expertos, resulta adecuado en flujos que ya funcionan con el base MAGI-2 y que no toleran degradación en routers, normas o proyecciones cross-stream.
- Integración en pipelines de ComfyUI existentes con `MAGI-2-ComfyUI`: el formato `comfy_quant` mantiene paridad exacta con `ops.MoEExperts`, por lo que no requiere nodos propios; también existe el nodo alternativo `ComfyUI-Ixapta` y la opción de apuntar `model_path_override` al `model.safetensors.index.json`.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de reconstrucción frente a `Alissonerdx/MAGI-2-ComfyUI` (`w4a8_sharded`), lo que permite usar este checkpoint como referencia de calidad de cuantización W4A8 en MoE grandes.
- Auditoría de artefactos en entornos regulados: la presencia de `SHA256SUMS`, un `config.json` explícito y un `comfy_quant` con parámetros declarados facilita la verificación de integridad y reproducibilidad de pesos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de reconstrucción de pesos y activaciones frente al modelo BF16 y frente a otra cuantización W4A8:

| Banco o componente | Precisión efectiva | Error relativo L2 medio | SNR medio de peso | SNR mín. / máx. por capa |
|---|---:|---:|---:|---:|
| `W_gate_up` (36 capas, forma `[4096, 4096, 512]`) | 4,5625 bpp | 7,0785 % | 23,001 dB | 22,989 / 23,004 dB |
| `W_down` (36 capas, forma `[4096, 512, 2048]`) | 4,5156 bpp | 7,1355 % | 22,932 dB | 22,496 / 22,969 dB |
| Adaptadores compartidos y capas densas 0, 1, 38, 39 | BF16/FP32 original | 0,0000 % | Exacta | Bit-identical |
| Lineales no-expertos MoE (capas 2..37) | BF16/FP32 original | 0,0000 % | Exacta | Bit-identical |

Comparativa directa frente a `Alissonerdx/MAGI-2-ComfyUI` (`w4a8_sharded`), capa 2, 64 expertos estratificados en las 16 cabezas:

| Componente / métrica | Ixapta/MAGI-2-W4A8-Feedback | Alissonerdx/MAGI-2-ComfyUI | Ganancia |
|---|---:|---:|---:|
| Capas densas frontera (0 y 39) L2 rel. | 0,0000 % (sin pérdida) | 6,8785 % / 6,9717 % | Sin pérdida (-6,9 % error) |
| Lineales no-expertos MoE L2 rel. | 0,0000 % (sin pérdida) | 7,31 % lineales (6,66 % agregado) | Sin pérdida (-7,3 % error) |
| Capa 2 `W_gate_up` L2 rel. / SNR de peso | 7,0765 % / 23,004 dB | 7,2784 % / 22,759 dB | +245 mdB |
| Capa 2 `W_gate_up` activación real `split_linear` L2 / SNR | 7,0202 % / 23,073 dB | 7,2193 % / 22,830 dB | +243 mdB |
| Capa 2 `W_down` L2 rel. / SNR de peso | 7,1160 % / 22,955 dB | 7,3001 % / 22,733 dB | +222 mdB |
| Capa 2 `W_down` activación real `SwiGLU` L2 / SNR | 5,2134 % / 25,658 dB | 5,3994 % / 25,353 dB | +305 mdB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el checkpoint en disco ocupa 301,01 GB (280,34 GiB) en 41 shards, frente a los 965,09 GB del BF16, por lo que la VRAM necesaria en carga completa será similar al tamaño del workload más el estado de activación del DiT, sin dato oficial.
- GPU recomendadas: no disponible explícitamente; por volumen de pesos, la carga completa en memoria de un nodo exige GPU de datacenter con 80 GB o más (A100, H100, H200) o ejecución multi-GPU, sin que el autor especifique configuraciones.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo (280B parámetros en el Hub, 482B en el base) hace improbable la ejecución completa en RTX 4090 o similares sin descarga de capas, dato no confirmado en la información disponible.
- Opciones de despliegue: ComfyUI como destino principal (`MAGI-2-ComfyUI` o `ComfyUI-Ixapta`, seleccionando la carpeta del checkpoint o `model_path_override` apuntando a `model.safetensors.index.json`), con los componentes auxiliares Qwen3.5-27B, `turbo_vae`, `ear_vae` y `audio_latent_stats.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ixapta/MAGI-2-W4A8-Feedback | 280B en metadatos Hub (base 482B totales / 27B activos) | no disponible | Error L2 7,08 % en `W_gate_up` y 7,14 % en `W_down`; capas frontera sin pérdida (23,00 / 22,93 dB SNR) | Apache 2.0 | Hugging Face, 41 shards, 301,01 GB, 0 descargas, 1 like |
| sand-ai/MAGI-2 (base BF16) | 482B totales / 27B activos | no disponible | Referencia sin pérdida de la cuantización | Apache 2.0 | Hugging Face, 965,09 GB en BF16 |
| Alissonerdx/MAGI-2-ComfyUI (`w4a8_sharded`) | no disponible en la información | no disponible | Error L2 de 6,88 % / 6,97 % en capas 0 y 39; 7,31 % en lineales no-expertos; SNR `W_gate_up` de 22,759 dB en capa 2 | no disponible | Hugging Face, compatible con ComfyUI `asym_w4a8_int8` |

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción de aproximadamente el 7 % en L2 relativo en los expertos enrutados; el impacto sobre la calidad visual o sonora final no se mide en la información proporcionada.
- El repositorio es una conversión de terceros (usuario Ixapta) sobre sand-ai/MAGI-2; el autor original no ha validado el checkpoint, y la métrica de descargas es de 0 con 1 like en la fecha de consulta.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide evaluar aplicaciones de texto o conversacionales.
- Requiere los componentes auxiliares del base (Qwen3.5-27B, `turbo_vae`, `ear_vae`, `audio_latent_stats.safetensors`); no es un modelo autónomo.
- La licencia Apache 2.0 se hereda de sand-ai/MAGI-2; no se añaden restricciones específicas del autor de la cuantización, pero tampoco se documentan exenciones o condiciones adicionales de la revisión base más allá de la indicada.
- La descarga son 301,01 GB en 41 shards; el proceso de descarga requiere comprobar integridad con `sha256sum -c SHA256SUMS` por el riesgo de corrupción parcial.
- El número de parámetros notificado por el Hub (280.001.740.840) no coincide con los 482B totales del modelo base, presumiblemente por el empaquetado de 4 bits en I8; no hay aclaración oficial del autor sobre el recuento efectivo.
- No hay información sobre posibles sesgos, alucinación o limitaciones de contexto/idioma del base MAGI-2 en la documentación consultada.

## Enlaces

- https://huggingface.co/Ixapta/MAGI-2-W4A8-Feedback
- https://huggingface.co/sand-ai/MAGI-2
- https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
