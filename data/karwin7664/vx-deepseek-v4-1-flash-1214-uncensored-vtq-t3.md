# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 es una cuantizacion GGUF v3 del modelo DeepSeek-V4.1-Flash-1214 en su variante sin censura (abliterated), publicada por el usuario karwin7664 bajo el formato propietario VTQ 1.0 (tipo `VTQ_T3`, 3.125 bits por peso) y orientada a inferencia nativa en GPUs Volta (Tesla V100, `sm_70`) mediante el runtime VoltaXceed. El modelo base es `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, derivado a su vez de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, con 62 tensores densos FP8 sometidos a "ramp ablation" para eliminar mecanismos de rechazo.

El modelo tiene 551.880.835.184 parametros totales segun los metadatos del Hub, con una arquitectura MoE de 40 capas y 384 expertos enrutados (543,58B parametros en el bloque MoE) mas proyecciones densas (`wo_a/b`, `wq_a/b`, `wkv`, expertos compartidos). El repositorio ocupa 228,7 GB e incluye un drafter especulativo DSpark de 3 capas (5,64 GiB) y depende de sidecars compartidos (Engram de 188,83 GiB en FP8 y Vision de 925,6 MiB en BF16) alojados en un repositorio separado.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo MoE de mas de 500B parametros en hardware Volta de 16/32 GB mediante cuantizacion agresiva a 3,125 bpw; por otro, ofrece una variante sin filtros de seguridad para investigacion sobre alineacion, red-teaming y evaluacion de sesgos. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados), con DSpark speculative drafter de 3 capas y sidecars Engram/Vision |
| Parametros totales | 551.880.835.184 (551,88B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T3 (3,125 bpw, GGML type 66) para MoE enrutado; Q8_0 para proyecciones densas; BF16/F32 sin perdida para embeddings, norms, routers, compressors, indexers y mHC; FP8 sin perdida para Engram; BF16 para Vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (con drafter DSpark en GGUF separado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados, que concentran 543,58B parametros. Las proyecciones densas (`wo_a/b`, `wq_a/b`, `wkv`) y los expertos compartidos se cuantizan en Q8_0, con un SQNR medio de 45,01 dB y minimo de 43,96 dB, practicamente sin perdida respecto al original. Los tensores de embeddings, normalizacion, routers, compresores, indexers y mHC se mantienen en BF16/F32 sin cuantizar. El bloque MoE enrutado se comprime con VTQ_T3 (E8 trellis de superbloques de 128 elementos), con un SQNR de 16,17 dB frente a la fuente MXFP4.

El modelo base fue sometido a un proceso de "ramp ablation" sobre 62 tensores densos FP8 en `layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`, verificado criptograficamente con SHA-256 contra los shards LFS de Hugging Face. El paquete incluye un drafter especulativo DSpark de 3 capas (5,64 GiB, 100% identico bit a bit al upstream) para decodificacion especulativa. Los sidecars Engram (188,83 GiB, FP8 sin perdida, capas 1 y 14) y Vision (925,6 MiB, BF16 sin perdida) son SHA-256 identicos al modelo base `DeepSeek-V4.1-Flash-1214` y se alojan en un repositorio compartido. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline `conversational` en los metadatos).
- Razonamiento y generacion de codigo, heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas no detalladas en la model card).
- Capacidad de vision mediante el sidecar Vision en BF16 (925,6 MiB), aunque no se especifican tareas concretas.
- Memoria extendida mediante el sidecar Engram (188,83 GiB, FP8) en las capas 1 y 14.
- Decodificacion especulativa mediante el drafter DSpark de 3 capas incluido en el paquete.
- Comportamiento sin censura (abliterated) orientado a evitar rechazos en consultas que el modelo base filtraria.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de mecanismos de rechazo sobre el comportamiento del modelo, comparando respuestas frente a la variante original DeepSeek-V4.1-Flash-1214.
- Red-teaming y evaluacion de jailbreaks: sirve como modelo de referencia para medir la eficacia de filtros de seguridad en pipelines de moderacion, al disponer de una variante sin censura con la misma arquitectura.
- Inferencia en hardware Volta: el formato VTQ_T3 a 3,125 bpw y el runtime VoltaXceed permiten desplegar un MoE de 551,88B parametros en Tesla V100 (16/32 GB) mediante hibrido con CPU x86_64 AVX2, un escenario inviable con pesos FP8 o BF16.
- Experimentacion con decodificacion especulativa: el drafter DSpark de 3 capas incluido permite medir ganancias de throughput en generacion autoregresiva sobre el modelo principal.
- Evaluacion de cuantizacion extrema: el paquete documenta SQNR por bloque (16,17 dB en MoE, 45,01 dB en densas), lo que lo convierte en un caso de estudio para medir el impacto de cuantizacion a 3,125 bpw en modelos MoE de gran escala.
- Investigacion multimodal con sidecar Vision: el sidecar Vision en BF16 permite explorar tareas de vision-lenguaje sobre el modelo base, aunque la model card no detalla las tareas soportadas.
- Servicio conversacional local: el pipeline `conversational` y la compatibilidad con endpoints permiten exponer el modelo mediante `vx serve` en un puerto HTTP local para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (SQNR): 16,17 dB para el bloque MoE enrutado frente a MXFP4, y 45,01 dB medio / 43,96 dB minimo para las proyecciones densas Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 228,7 GB; el nucleo VTQ-T3 mas el drafter DSpark suman aproximadamente 219 GiB, a los que se anaden los sidecars Engram (188,83 GiB, FP8) y Vision (925,6 MiB, BF16). No se especifica la VRAM minima para inferencia completa; el diseno hibrido Volta + CPU AVX2 sugiere que parte de los pesos se descargan a RAM del sistema.
- GPU recomendadas: Tesla V100 (`sm_70`) es el objetivo declarado del runtime VoltaXceed. No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no disponible; el tamano del paquete (228,7 GB) y los sidecars (188,83 GiB) hacen inviable su carga completa en GPUs de consumo.
- Opciones de despliegue: VoltaXceed (`vx serve ./VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 --host 0.0.0.0 --port 8080`). El formato es GGUF v3, por lo que en teoria es compatible con otros runtimes GGUF, pero la cuantizacion VTQ_T3 (GGML type 66) es propietaria y no se confirma soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 | 551,88B (MoE, 40L x 384E) | no disponible | VTQ_T3 (3,125 bpw) + Q8_0 + BF16/F32 | MIT | Hugging Face, runtime VoltaXceed |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible en la informacion | no disponible | FP8 (fuente) | no disponible | Hugging Face (deepseek-ai) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible en la informacion | no disponible | FP8 (fuente, 62 tensores abliterated) | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La variante "uncensored / abliterated" elimina mecanismos de rechazo mediante ablacion de 62 tensores densos FP8; esto incrementa el riesgo de generar contenido danino, sesgado o ilegal y limita su uso responsable a entornos de investigacion controlados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion a 3,125 bpw en el bloque MoE (SQNR 16,17 dB) puede degradar la calidad respecto al modelo FP8 original.
- La cuantizacion VTQ_T3 (GGML type 66) es propietaria del runtime VoltaXceed; no se confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que restringe las opciones de despliegue.
- El modelo depende de sidecars externos (Engram de 188,83 GiB y Vision de 925,6 MiB) alojados en un repositorio separado; sin ellos el modelo no es funcional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni parametros activos, lo que impide evaluar su idoneidad para tareas de contexto largo o multilingues.
- La licencia MIT permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de proveedores de servicios o normativas locales.
- El pipeline no esta definido en los metadatos del Hub (`no disponible`), aunque los tags incluyen `conversational`.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3
- Modelo base sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecars compartidos (Engram + Vision): https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Runtime VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
