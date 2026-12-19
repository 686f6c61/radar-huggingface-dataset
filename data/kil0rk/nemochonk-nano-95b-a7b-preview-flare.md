# kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FLARE es un paquete de despliegue firmado («Flare core») del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, preparado por el usuario `kil0rk`. No es un modelo entrenado desde cero, sino una exportación optimizada y firmada del modelo de Mistral para ejecutarse en una única GPU Blackwell de gama profesional (`gb203` / SM120, 32 GiB), con offload jerárquico de los expertos MoE entre VRAM, RAM de host y NVMe.

El modelo base es un Mixture-of-Experts de 95,2B parámetros totales con 6,7B activos por token, entrada multimodal (texto e imagen) y una ventana de contexto declarada de 1.048.576 tokens. El paquete emplea cuantización online MXFP8 para los pesos y un draft head en NVFP4 para decodificación especulativa (MTP), lo que permite servir un MoE de casi 100B en hardware de 32 GiB de VRAM.

Su relevancia radica en que demuestra una vía práctica de inferencia local de modelos MoE grandes en una sola GPU consumer/prosumer, con resultados medidos de tool calling (97/100 en `tool-eval-bench` hardmode) y soporte de concurrencia de 4 peticiones con chunk de prefill de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tiered-MoE con offload), multimodal imagen+texto |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (metadata del core); 524.224 tokens con la configuración de KV usada en las mediciones |
| Tipos de cuantizacion | MXFP8 online (GDP) para pesos; NVFP4 para draft head; KV cache con compresión lossless en CPU |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (`model.safetensors` + directorio `weights/`) |
| Vocabulario | 262.144 tokens |
| Revision / rama | `gb203-tp1` (core ID `gb203-tp1-202612182214`) |
| Hardware objetivo | `gb203` / SM120, 32 GiB, GPU única (TP1) |
| Concurrencia máxima | 4 peticiones |
| Prefill chunk size | 8.192 tokens |
| Decodificación especulativa | MTP con anchuras 1, 2, 4; draft head NVFP4 |
| Tamaño del repo | 60,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste computacional por token a aproximadamente el 7% del total de parámetros. Acepta entrada multimodal (imagen y texto) y declara un contexto de 1.048.576 tokens en los metadatos del core. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base de Mistral y no están incluidos en la información proporcionada.

La capa de optimización propia de este repositorio (Flare / Hyperflare) introduce varias innovaciones técnicas: cuantización online MXFP8 de los pesos, un draft head en NVFP4 para decodificación especulativa con MTP (anchuras 1, 2 y 4), y un pool dinámico de expertos MoE (`tiered_moe_device_pool`) con offload jerárquico entre VRAM (hasta 44,62 GiB en 14 extents), RAM de host mapeada (4,61 GiB fijos) y un directorio NVMe. Las asignaciones fijas de rango son 13,89 GiB en dispositivo y 33 grafos capturados. El core no es una exportación bit-exacta de precisión stock y no incluye despliegues para `gb10` ni `gb202`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 95,2B con 6,7B activos por token.
- Entrada multimodal imagen+texto (pipeline `image-text-to-text`), con concurrencia de imagen de 4.
- Tool calling / function calling: validado con `tool-eval-bench` en modo hardmode (97/100).
- Razonamiento multi-paso y uso de herramientas en escenarios de agentes (109 escenarios evaluados).
- Contexto largo: hasta 1.048.576 tokens declarados, con KV cache configurable (512K en las mediciones) y compresión lossless en CPU.
- Decodificación especulativa MTP con draft head NVFP4 para reducir latencia en generación.
- Multilingüe: no disponible (los idiomas no están listados en la información proporcionada).
- Servicio concurrente de hasta 4 peticiones con prefill chunk de 8.192 tokens.

## Casos de uso

- Agentes de tool calling en producción: el modelo obtiene 97/100 en `tool-eval-bench` hardmode con 109 escenarios, lo que lo hace adecuado para asistentes que encadenan llamadas a herramientas y requieren fiabilidad en la selección de funciones.
- Análisis de documentos largos: con una ventana declarada de 1M tokens (512K configurados en la medición), puede procesar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Asistentes multimodales de atención al cliente: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, con hasta 4 peticiones concurrentes.
- Inferencia local en estación de trabajo: el offload jerárquico VRAM/RAM/NVMe permite ejecutar un MoE de 95B en una RTX PRO 4500 de 32 GiB, útil para equipos con presupuesto de VRAM limitado que no pueden usar un clúster.
- Generación de código asistida con contexto de repositorio: el contexto largo y el soporte de tool calling permiten integrarlo en pipelines que consultan ficheros y ejecutan herramientas antes de proponer cambios.
- Evaluación y benchmarking de infraestructura: el paquete incluye scripts (`try-gb203-tp1.sh`), perfiles de publisher y recetas reproducibles, útil para validar rendimiento de serving en hardware SM120 antes de escalar.
- Procesamiento batch de tareas de razonamiento con imagen: la concurrencia de imagen de 4 y el prefill chunk de 8.192 tokens permiten lotes moderados en un único proceso en el puerto 30000.

## Benchmarks y rendimiento

Resultados de `tool-eval-bench` hardmode (`--hardmode --seed 42 --timeout 240 --no-live`), medidos en un RTX PRO 4500 Blackwell 32 GiB (SM120) con el core `gb203-tp1`:

| Metrica | Resultado |
|---|---:|
| Score | 97 / 100 |
| Puntos | 211 / 218 |
| Rating | Excellent (5 estrellas) |
| Deployability | 84 |
| Quality | 97 |
| Responsiveness | 52 (mediana 2,9 s) |
| Fallos críticos de seguridad | TC-108 |
| Escenarios | 109 |
| Tiempo total | 1348,6 s |

Se ejecutó también `tool-eval-bench` en modo throughput (`--perf-only --perf-preset short`) con llama-benchy 0.4.0 (continuation `tg=128`, prefill `pp=2048`, profundidades 0 / 4096 / 8192, concurrencia 1 / 2 / 4, 3 repeticiones), pero los valores numéricos de tokens/s y TTFT no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: asignación fija de 13,89 GiB en dispositivo más un pool dinámico MoE de hasta 44,62 GiB (14 extents); en la práctica el paquete está dimensionado para 32 GiB de VRAM con offload a RAM de host (4,61 GiB mapeados fijos, `--pool-ram 48G`) y NVMe.
- GPU objetivo: NVIDIA RTX PRO 4500 Blackwell 32 GiB (SM120, `gb203`), un proceso, TP1. No es compatible con `gb10` (DGX Spark) ni con `gb202` (RTX PRO 6000) según la model card.
- GPU consumer: no está soportado en GPUs consumer estándar; el core está firmado y optimizado específicamente para la clase `gb203` / SM120.
- Despliegue: runtime Flare (`flare run ...`), con el helper `try-gb203-tp1.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Configuración de servicio: `--max-concurrency 4`, `--prefill-chunk-size 8192`, `--kv-cache-limit 524288`, `--memory-limit -512M`, `--pool-vram 16G`, `--pool-ram 48G`, `--prefix-cache-memory 16G`, `--lossless-kv-compression cpu`, puerto 30000.
- Latencia: mediana de 2,9 s en el benchmark de tool calling (responsiveness 52). Throughput en tokens/s no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FLARE | 95,2B | 6,7B | 1.048.576 (512K configurado) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repo de `kil0rk`) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base oficial) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva: mismo tamaño y contexto, pero el paquete FLARE añade cuantización MXFP8, draft head NVFP4, offload jerárquico y firma de publisher para ejecución en una sola GPU de 32 GiB. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El core no es una exportación bit-exacta de precisión stock: la cuantización MXFP8 y el draft head NVFP4 introducen aproximaciones respecto al modelo base.
- Solo está soportado en `gb203` / SM120 (RTX PRO 4500 32 GiB); no funciona en `gb10` ni `gb202`, lo que restringe enormemente el hardware válido.
- El contexto efectivo en las mediciones fue de 524.224 tokens (`--kv-cache-limit 524288`), no el 1.048.576 declarado en los metadatos; hay que ajustar la configuración de KV para aprovechar el contexto completo.
- La licencia es `mistral-5-ecosystem-open-weight-license` (`license: other`), con restricciones que deben revisarse en `LICENSE.md` antes de cualquier uso comercial.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; son riesgos inherentes a modelos de este tipo que deben evaluarse en el caso de uso concreto.
- El benchmark de tool calling registra un fallo crítico de seguridad (TC-108) en 109 escenarios, lo que exige validación adicional en flujos sensibles.
- El paquete está firmado por un publisher de terceros (`kil0rk`), no por Mistral; en el primer uso Flare solicita revisar y aceptar el namespace del publisher y la licencia del modelo base.
- Los resultados de rendimiento se midieron en un host concreto (`pluto`) y deben reproducirse en el hardware y configuración de destino antes de planificar capacidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime (rama `nemochonk-v5`): https://github.com/kilork/hyperflare-inference/tree/nemochonk-v5
- Commit del runtime: https://github.com/kilork/hyperflare-inference/commit/c1958ab47d03c53c6e21851cb098f16f7c175764
- Upstream del runtime: https://github.com/NVIDIA/hyperflare-inference
- Recetas (rama `mistral5-v5-upstream`): https://github.com/kilork/hyperflare-recipes/tree/mistral5-v5-upstream
- Commit de recetas: https://github.com/kilork/hyperflare-recipes/commit/69b0ed6b148564ae04788b9b5fe7a81610c00670
- Upstream de recetas: https://github.com/local-inference-lab/hyperflare-recipes
