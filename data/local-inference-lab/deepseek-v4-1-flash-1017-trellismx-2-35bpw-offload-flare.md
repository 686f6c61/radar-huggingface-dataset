# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE es un paquete de ejecución cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1017, publicado por local-inference-lab. Se trata de una compresión a 2.350 bits por peso (bpw) mediante la técnica Hybrid TrellisMX, con escalas CSF en línea sin pérdida (2.389 bpw efectivos) y destilación consciente de cuantización (QAD-v5) de rango completo. El objetivo es servir el modelo completo —40 capas y 384 expertos por capa, sin poda de expertos— en una única GPU NVIDIA SM120, incluyendo la torre de visión multimodal.

La relevancia de esta ficha radica en que no se distribuye un modelo nuevo, sino un runtime firmado de Hyperflare (Flare), el motor de inferencia nativo en Rust de NVIDIA. El paquete permite ejecutar un modelo de escala frontier con offloading zero-copy de expertos desde RAM a VRAM, verificado en una RTX PRO 6000 Blackwell de 96 GB y en una RTX 5090 de 32 GB. No es compatible con Transformers, vLLM, SGLang ni llama.cpp: requiere el contenedor Flare oficial.

El repositorio ocupa 384.6 GB e incluye los pesos cuantizados y el núcleo de ejecución en la revisión `gb202`. La licencia declarada es MIT, heredada del modelo base. No se especifican los idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 384 expertos por capa) con torre de visión; runtime Hyperflare (Flare) en Rust |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 93.5K tokens verificados en prefill; caché KV configurable (2.16M tokens con 70.4 GB de pool VRAM) |
| Tipos de cuantizacion | Hybrid TrellisMX 2.350 bpw; escalas CSF en línea sin pérdida (2.389 bpw efectivos); formatos e2m1, e4m3, mxfp8, nvfp4, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | runtime propietario Flare (no safetensors, no GGUF); revision `gb202` |
| Tamano del repositorio | 384.6 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 40 capas y 384 expertos por capa, más una torre de visión que procesa imágenes junto con texto. La cuantización emplea Hybrid TrellisMX a 2.350 bpw con escalas CSF en línea sin pérdida, lo que eleva la tasa efectiva a 2.389 bpw. Los pesos se obtuvieron mediante destilación consciente de cuantización (QAD-v5) de rango completo, y según el autor son matemáticamente idénticos a los de la variante TP=2, sin recuantización adicional.

El paquete incorpora un predictor de offloading aprendido denominado `v3_full`, con doble horizonte (`k=4` para `ram_far_dma`) y desbloqueo de `embed_L1..L3`. El offloading es de tasa variable y zero-copy, con una selección tipo knapsack ponderada por bytes (`hit_rate / expert_bytes`) entrenada sobre 962K tokens exactos a 2.35 bpw y tokens de contexto largo de 4K–16K. También integra decodificación especulativa MTP (multi-token prediction) con verificación adaptativa y pesos de supervivencia de tokens admitidos basados en `draft_confidence` de DSpark. El runtime subyacente es `NVIDIA/hyperflare-inference` v0.6.0 sin modificaciones.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (verificado hasta 93.5K tokens en prefill en frío).
- Procesamiento multimodal image-text-to-text: la torre de visión está habilitada y verificada de extremo a extremo (12/12 pruebas).
- Tool calling y function calling: verificado con 14/14 pruebas de tool-calling y multi-turno.
- Recuperación en contexto largo: prueba `longctx_needle` superada en 8K, 24K y 48K (24/24).
- Decodificación especulativa MTP con verificación adaptativa (`--mtp-draft-tokens 7`, presupuesto de verificación hasta 64 tokens).
- Concurrencia configurable hasta `C=16` con política de scheduler `balanced`.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Análisis de código en contexto largo: el modelo mantiene 104.06 tok/s de media en decodificación con 9K de contexto y alcanza 114.99 tok/s en análisis de código de 10.2K tokens, adecuado para revisión de repositorios completos o parches extensos.
- Asistentes multimodales en una sola GPU: con la torre de visión habilitada y 2.16M de tokens de caché KV, se puede desplegar un asistente que procese capturas, diagramas y documentación junto con texto en hardware de 96 GB.
- Atención al cliente automatizada multi-turno: las pruebas de tool-calling y multi-turno (14/14) y la concurrencia hasta `C=16` permiten gestionar varias conversaciones simultáneas con 109.86 tok/s agregados a `C=4`.
- Procesamiento por lotes de documentos largos: el prefill en frío a 6.297–7.238 tok/s para entradas de 11.7K a 93.5K tokens hace viable indexar o resumir corpus extensos sin caché de prefijo.
- Despliegue en estaciones de trabajo con 32 GB de VRAM: verificado en RTX 5090 con 1.11M de tokens KV y 17.4 tok/s en decodificación `C=1`, útil para prototipado y desarrollo local.
- Recuperación aumentada (RAG) con contexto masivo: la prueba de aguja en 48K y la caché KV configurable hasta 32.0M de tokens (con `--pool-vram-memory 44G`) permiten inyectar grandes volúmenes de contexto recuperado.
- Servicio de inferencia con offloading a RAM: en hosts con 192–256 GB de RAM se puede usar `--embedding-table-storage disk --embedding-table-cache-size 16G` para reducir el consumo de host a ~170–185 GiB manteniendo los 148.71 GiB de expertos en RAM y cero lecturas de SSD para MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX PRO 6000 Blackwell de 96 GB, `--pool-vram-memory 70400M --pool-ram-memory 160G`, 2.16M KV, 0.00 GiB lecturas SSD):

| Metrica | Resultado |
|---|---|
| KLD FP64 B200 (128 × 8.192) | 0.106979 |
| Top-1 (128 × 8.192) | 90.34% |
| KLD FP64 B200 (512 × 2.048) | 0.067734 |
| Top-1 (512 × 2.048) | 91.10% |
| Decodificacion adaptativa C=1 | 110.19 tok/s por usuario (96.62 tok/s sostenido) |
| Decodificacion adaptativa C=4 | 109.86 tok/s agregado (38.27 tok/s por usuario) |
| Decodificacion fija W8 C=1 | 106.12 tok/s (94.14 tok/s sostenido) |
| Decodificacion contexto largo 9K | 104.06 tok/s media (hasta 114.99 tok/s en 10.2K) |
| Prefill en frio 11.7K | 6.297 tok/s |
| Prefill en frio 46.7K | 7.072 tok/s |
| Prefill en frio 93.5K | 7.238 tok/s |
| Vision E2E | 12/12 |
| Tool-calling + multi-turno | 14/14 |
| longctx_needle (8K/24K/48K) | 24/24 |

En RTX 5090 de 32 GB (`--memory-limit 32000M --pool-vram-memory 6000M`): arranque en 31.745 MiB de VRAM, 1.11M tokens KV, ~17.4 tok/s en `C=1` y 3.600 tok/s de prefill en frío a 93.5K sobre PCIe Gen5. La variante TP=2 hermana reporta hasta 341.8 tok/s en `C=1` y 971.6 tok/s en `C=16`. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU de 96 GB (RTX PRO 6000 Blackwell, SM120): configuración de referencia con `--pool-vram-memory 70400M`, 2.16M tokens KV y 0.00 GiB de lecturas SSD.
- GPU de 32 GB (RTX 5090): verificada con `--memory-limit 32000M --pool-vram-memory 6000M`, ~17.4 tok/s en `C=1`.
- RAM del sistema: ~340 GiB con tablas Engram en RAM (384 GiB recomendados); ~170–185 GiB con `--embedding-table-storage disk --embedding-table-cache-size 16G`.
- Los 148.71 GiB de expertos enrutados residen íntegramente en RAM; las tablas Engram ocupan 188.8 GiB.
- Ajuste de caché KV sin reexportar: `--pool-vram-memory 64G` da 7.89M tokens KV; `44G` da 32.0M tokens KV.
- Despliegue exclusivo mediante el contenedor `ghcr.io/local-inference-lab/flare:release`; no compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Se recomienda `--ulimit memlock=-1:-1` y, en modo disco, `--security-opt seccomp=unconfined` para IO directo de Engram.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento depende de la política de offloading y de la concurrencia configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE (TP=1) | 40 capas, 384 expertos/capa (totales no disponibles) | hasta 93.5K verificado; 2.16M KV | 110.19 tok/s C=1; 17.4 tok/s en RTX 5090 | MIT | runtime Flare, 1 GPU |
| DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE (TP=2) | identicos | identico | 341.8 tok/s C=1; 971.6 tok/s C=16 | MIT | runtime Flare, 2× 96 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | no disponible | pesos originales |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario de Flare: no se puede cargar en Transformers, vLLM, SGLang, llama.cpp ni Ollama, lo que limita la portabilidad y ata el despliegue al contenedor oficial.
- El requisito de RAM del host es elevado (~340 GiB en configuración completa; ~170–185 GiB en modo disco), lo que excluye muchos entornos de servidores convencionales.
- El rendimiento en GPU de 32 GB cae a ~17.4 tok/s en `C=1`, insuficiente para producción de alta concurrencia.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de idiomas en la información disponible.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial, ya que la información disponible no detalla restricciones adicionales.
- La cuantización a 2.35 bpw introduce una divergencia medible respecto al modelo original (KLD 0.106979 y Top-1 90.34% en la evaluación de referencia); tareas sensibles a la fidelidad exacta pueden verse afectadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE
- Rama `gb202` con README completo: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-Offload-FLARE/blob/gb202/README.md
- Variante TP=2 hermana: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime upstream: https://github.com/NVIDIA/hyperflare-inference
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
