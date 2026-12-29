# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 es una cuantización GGUF v3 en formato propietario VTQ 1.0 (variante `VTQ_T3`, 3,125 bits por peso, tipo GGML 66) del modelo `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, a su vez un derivado "uncensored"/"abliterated" de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed, con el objetivo explícito de permitir inferencia nativa en GPU Volta (Tesla V100, `sm_70`) y en configuraciones híbridas x86_64 AVX2.

El modelo base es un transformer MoE de 40 capas y 384 expertos enrutados con 551.880.835.184 parámetros totales según los metadatos del Hub (543,58 B en el bloque MoE enrutado, según la model card). La cuantización reduce el repositorio a 228,7 GB, lo que lo hace desplegable en hardware de gama alta pero muy alejado de una GPU de consumo. La model card incluye además un borrador especulativo DSpark de tres capas (5,64 GiB) y depende de sidecars Engram (FP8 sin pérdida, 188,83 GiB) y Vision (BF16, 925,6 MiB) alojados en un repositorio compartido.

Su relevancia radica en tres factores: la licencia MIT heredada, la apuesta por hardware Volta descatalogado pero abundante en clústeres, y el uso de cuantización vectorial/lattice sin calibración (VTQ 1.0). No hay información sobre benchmarks, idiomas soportados ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados), con sidecars Engram y Vision y borrador especulativo DSpark de 3 capas |
| Parametros totales | 551.880.835.184 (metadatos del Hub); 543,58 B en MoE enrutado segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 `VTQ_T3` (3,125 bpw, tipo GGML 66) para MoE enrutado; Q8_0 para proyecciones densas (wo_a/b, wq_a/b, wkv, shared experts); BF16/F32 sin perdida para embeddings, normas, routers, compresores, indexadores y mHC; FP8 para sidecar Engram; BF16 para sidecar Vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (archivo principal + borrador `VX-DeepSeek-V4.1-Flash-1214-DSpark-VTQ-T3.gguf` de 5,64 GiB + sidecars Engram y Vision) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas y 384 expertos enrutados. La cuantización aplica `VTQ_T3` a los pesos MoE con superbloques E8 trellis de 128 elementos, obteniendo 16,17 dB de SQNR respecto a la fuente MXFP4. Las proyecciones densas (`wo_a/b`, `wq_a/b`, `wkv` y expertos compartidos) se mantienen en Q8_0 con 45,01 dB de SQNR medio y 43,96 dB en el peor caso, mientras que embeddings, normas, routers, compresores, indexadores y mHC se conservan en BF16/F32 sin pérdida. El proceso de cuantización VTQ 1.0 es libre de calibración (calibration-free) según el repositorio de la herramienta.

El modelo base `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` incorpora 62 tensores densos FP8 "ramp-ablated" en `layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`, verificados mediante SHA-256 frente a los shards LFS de Hugging Face. La model card no proporciona detalles sobre datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO), aunque sí menciona un borrador especulativo DSpark de tres capas incluido como archivo separado y conservado bit a bit idéntico al original.

## Capacidades

- Generación de texto conversacional (tag `conversational` y `endpoints_compatible` en el Hub).
- Razonamiento y procesamiento de contexto mediante el bloque MoE del modelo base, sin datos publicados de rendimiento.
- Soporte multimodal de visión a través del sidecar Vision en BF16 alojado en el repositorio compartido.
- Memoria auxiliar Engram (FP8 sin pérdida, capas 1 y 14) mediante sidecar de 188,83 GiB.
- Decodificación especulativa con el borrador DSpark de tres capas.
- Comportamiento "uncensored" y "abliterated": se eliminan o atenúan los mecanismos de rechazo en los tensores indicados.
- Compatibilidad con motores de inferencia del ecosistema Xceed: CUDAXceed, VoltaXceed (`sm_70`, objetivo principal), AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed y TuringXceed.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación de alineación y red-teaming: el modelo permite evaluar cómo responde una variante sin censura a instrucciones sensibles, útil para estudios comparativos frente al modelo base original.
- Inferencia en infraestructura Volta legacy: clústeres con Tesla V100 (`sm_70`) pueden ejecutar el modelo mediante VoltaXceed sin necesidad de recompilar para Ampere o superiores.
- Despliegue en entornos con AVX2: la model card indica soporte para inferencia híbrida x86_64 AVX2, útil en servidores sin GPU de última generación.
- Generación de texto conversacional en inglés o idiomas del modelo base: el tag `conversational` y `endpoints_compatible` permiten exponerlo como API compatible con endpoints estándar a través de `vx serve`.
- Experimentación con decodificación especulativa: el borrador DSpark incluido permite medir la ganancia de throughput frente a inferencia sin drafter, con un coste de disco de 5,64 GiB adicionales.
- Proyectos de investigación multimodal con presupuesto de VRAM alto: el sidecar Vision en BF16 permite análisis de imágenes siempre que se disponga de al menos 189 GiB en disco para los sidecars Engram y Vision.
- Evaluación de cuantizaciones lattice/vectoriales: sirve como caso de estudio de VTQ 1.0 con métricas SQNR publicadas (16,17 dB en MoE, 45,01 dB en proyecciones densas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de fidelidad de la cuantización: 16,17 dB SQNR para el bloque MoE enrutado frente a la fuente MXFP4, y 45,01 dB de media / 43,96 dB en el peor caso para las proyecciones densas Q8_0. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF principal más el borrador DSpark ocupan aproximadamente 219 GiB, por lo que la inferencia completa necesita al menos esa cantidad más el overhead de KV cache y estados intermedios. Con los sidecars Engram (188,83 GiB) y Vision (925,6 MiB), el espacio total en disco supera los 408 GiB.
- GPU recomendadas: el objetivo nativo es Tesla V100 (`sm_70`) mediante VoltaXceed. El ecosistema Xceed cubre también A100 (`sm_80`), RTX 30 (`sm_86`), RTX 40 / L40S (`sm_89`), H100 / H200 (`sm_90a`), Blackwell (`sm_100a/103a/120a/121a`) y Turing (`sm_75`).
- Consumer GPU: 551.880.835.184 parámetros totales en GGUF de 219 GiB no caben en ninguna GPU de consumo (incluidas RTX 4090 con 24 GB). Es necesaria una configuración multi-GPU de nivel empresarial.
- Opciones de despliegue: `vx serve ./VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 --host 0.0.0.0 --port 8080` mediante VoltaXceed; compatible con otros motores del ecosistema Xceed (CUDAXceed como hub unificado, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, TuringXceed). No hay evidencia de compatibilidad directa con llama.cpp, vLLM, Ollama o TGI, ya que VTQ 1.0 es un formato propietario.
- Latencia y throughput estimados: no disponible en la información proporcionada. El borrador DSpark está pensado para acelerar la decodificación, pero no se publican tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 | 551,88 B totales (543,58 B en MoE enrutado) | no disponible | MIT | GGUF v3 VTQ 1.0 | Hugging Face, motores Xceed |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base sin cuantizar) | no disponible | no disponible | MIT (heredada) | safetensors probablemente | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base original) | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face |

No esta disponible la comparacion con otros modelos de la misma categoria (mismo tamaño o misma tarea) porque la informacion proporcionada no incluye datos de contexto, benchmarks ni parametros del modelo original.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": se han desactivado mecanismos de rechazo en 62 tensores densos FP8, lo que aumenta el riesgo de generar contenido inapropiado, ilegal o inseguro. No debe desplegarse en aplicaciones de cara al público sin filtros y moderación adicionales.
- La cuantización VTQ_T3 del bloque MoE (3,125 bpw) introduce pérdida de precisión medible (16,17 dB SQNR) frente a la fuente MXFP4; se espera cierta degradación de calidad respecto al modelo sin cuantizar, no medida en benchmarks.
- El formato VTQ 1.0 es propietario del ecosistema Xceed: no es compatible de forma documentada con llama.cpp, vLLM, TGI ni Ollama, lo que restringe las opciones de producción y crea dependencia de un conjunto de repositorios mantenidos por un único autor.
- Los sidecars Engram (188,83 GiB) y Vision (925,6 MiB) se alojan en un repositorio separado y deben descargarse o enlazarse explícitamente; sin ellos el modelo queda incompleto.
- La model card no documenta el dataset de entrenamiento, los idiomas efectivamente soportados ni el riesgo concreto de alucinación del modelo base.
- La licencia MIT heredada permite uso comercial, pero debe respetarse la licencia original del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuya información no está disponible en la documentación consultada.
- No se publican benchmarks de calidad, por lo que cualquier decisión de producción debería ir precedida de una evaluación propia frente al modelo original sin cuantizar.
- El modelo ocupa 228,7 GB en disco más los sidecars (más de 408 GB en total), lo que dificulta el almacenamiento y transferencia en entornos cuotificados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3
- Repositorio de sidecars compartidos: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Modelo base uncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- CUDAXceed (hub de motores): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Configuración interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
