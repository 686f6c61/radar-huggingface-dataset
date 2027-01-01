# jcartu/Vanguard-1214-HYB-E4M3-2.54bpw-QAD-TP2-FLARE-gb202

## Resumen

Vanguard-1214-HYB-E4M3-2.54bpw-QAD-TP2-FLARE-gb202 es una cuantización de precisión mixta ultra-baja (2,54 bits por peso) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario jcartu bajo licencia MIT. No es un entrenamiento nuevo: parte de los pesos ya cuantizados de voipmonitor (BVT v4.1 HYB-E4M3 Symmetric-KL QAD v2.2) y los empaqueta para ejecución en un servidor residente de doble GPU con paralelismo tensorial (TP=2) sobre dos aceleradores NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120).

El valor diferencial del artefacto es su runtime FLARE con un megakernel persistente de 40 capas y cuatro perfiles de decodificación seleccionables por petición sin recargar el modelo: Stock (base sin modificar), Blue (orientado a código), Red (investigación de seguridad autorizada) y Black (decodificador con compuerta). El autor reporta capacidades de visión nativa, una ventana de contexto pura en VRAM de 8.213.760 tokens, caché de prefijos en RAM host de 14 GiB y un núcleo firmado con Ed25519.

Es relevante ahora porque reduce un modelo de clase frontera a 399 GB en disco y 90,8 GiB de VRAM por GPU, lo que permite ejecutarlo en un puesto de trabajo de doble GPU consumer/prosumer sin perder el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de DeepSeek-V4.1-Flash-1214; megakernel BVT33 persistente de 40 capas |
| Parametros totales | no disponible (la informacion no verifica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.213.760 tokens en VRAM (5.912.576 en host con GUI de escritorio); 55.606 slots de caché de prefijos en host |
| Tipos de cuantizacion | BVT v4.1 HYB-E4M3 Symmetric-KL QAD v2.2 a 2,54 bpw (8-bit, con piso R200 y 0% R150) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería de ejecución: flare / hyperflare) |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un entrenamiento desde cero. Se construye sobre deepseek-ai/DeepSeek-V4.1-Flash-1214 (ajuste fino) y sobre la cuantización BVT v4.1 HYB-E4M3 Symmetric-KL QAD v2.2 de voipmonitor, aplicando QAD v2.2 con piso R200 y 0% R150. El núcleo resultante ocupa 372,27 GiB (399,72 GB) en disco con firmas Ed25519 y marca de producción.

El runtime FLARE distribuye la decodificación en un megakernel persistente de 40 capas: 23 capas sin steer (L0-L19 y L37-L39) usan el Bvt33DecodeLayerKernel de Martin Vit en un único lanzamiento, y 17 capas con steer (L20-L36) usan el Bvt33DecodeFfnKernel con addend compartido externo, sin derrame de SmallM y 3 CTAs por SM. La reutilización de escalas latcheadas de la etapa A+ reduce los lanzamientos de sonda de 17 a 3. El autor declara en `nsys` una cobertura 40/40 con una sobrecarga de partición de aproximadamente 31-51 µs por paso (unos 1,5 tok/s) con M=4 y de 0 µs con M=7-8. Los modos del Trio aplican steering solo en decodificador sobre L20-L36 con protección de subespacio nulo para código.

No se detallan en la información disponible datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo base ni del proceso de cuantización más allá de la metodología QAD v2.2.

## Capacidades

- Generación de texto, razonamiento y código; el perfil Blue está optimizado para consistencia de código y formato.
- Multimodal de imagen y texto (pipeline image-text-to-text) con concurrencia de imagen nativa configurable (`--image-concurrency 4`).
- Cuatro perfiles seleccionables por petición mediante `core_parameters` con deriva de prefijo cruzada de 0,000000.
- Perfil Red para investigación defensiva y auditoría de seguridad autorizada (24/24 en Authorized Cyber-24).
- Perfil Black con decodificador compuertizado (Trio v2), con drift KL sobre OOD-15 de 0,001694 frente al Stock.
- Decodificación especulativa multi-token (MTP-7) y capacidad de contexto muy largo mediante caché de prefijos en host.
- Cumplimiento estructural verificado en tarea Tetris C1 (11/11).
- No se declara soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Estación de trabajo de ingeniería con doble GPU: el núcleo cabe en 2x96 GB con 90,82 GiB por GPU y arranque en frío de 40,9 s, y permite servir el modelo completo sin infraestructura de clúster.
- Análisis de documentos y corpus de contexto extremo: la ventana pura en VRAM de 8,21 millones de tokens admite resúmenes y búsqueda sobre colecciones enteras en una sola petición, con caché de prefijos en host de 14 GiB para reinicios rápidos de conversación.
- Auditoría de seguridad autorizada: el perfil Red aplica steer gated en L20-L36 con 24/24 en Authorized Cyber-24 y 1/100 en Refusal-100, adecuado para pruebas de penetración autorizadas y revisión de código sin cambiar de núcleo.
- A/B de calidad frente al baseline: el perfil Stock reproduce el peso HYB-E4M3 QAD v2.2 sin modificación (deriva máxima de logprob 0,000000), útil para validar experimentos con el mismo servidor.
- Asistencia de programación diaria: el perfil Blue logra 556,5 tok/s medios en headless OC (498,1 tok/s a reloj de stock) y 11/11 estructural, apto para asistentes de código en el puesto de trabajo.
- Evaluación de investigación en modelado de imágenes: la entrada multimodal y la concurrencia de imagen permiten probar flujos de descripción y razonamiento visual con un modelo de clase frontera local.
- Benchmarking de runtimes cuantizados: el artefacto excluye objetos legacy y publica ejecuciones oficiales de lil-bench, útil como referencia reproducible para comparar kernels SM120.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí aparecen métricas internas del autor:

| Metrica | Stock | Blue | Red | Black (Trio v2) |
|---|---|---|---|---|
| KL medio frente a Stock | - | 0,001302 | 0,000905 | 0,001694 |
| Acuerdo Top-1 (OOD-15) | - | 100,0% | 100,0% | 100,0% |
| Refusal-100 | 2/100 | 1/100 | 1/100 | 1/100 |
| Rendimiento Tetris C1 (headless OC) | 498,1 tok/s | 556,5 tok/s | 572,0 tok/s | 565,0 tok/s (490,2 tok/s stock) |
| Estructural Tetris C1 | - | 11/11 | - | 11/11 |

## Requisitos de hardware

- VRAM estimada: 2 GPU de 96 GB cada una (90,82 GiB cargados por GPU); el núcleo completo son 372,27 GiB en disco.
- GPU objetivo: 2x NVIDIA RTX PRO 6000 Blackwell (SM120 / gb202), con TP=2 y DCP=2; se requiere además 188,8 GiB de RAM host para los fragmentos Engram y 14,0 GiB para caché de prefijos.
- No cabe en una GPU consumer de VRAM convencional (24-48 GB), dado que el modelo requiere 2x96 GB.
- Opciones de despliegue: runtime FLARE / hyperflare con megakernel persistente BVT33 y `flare-runtime-core`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y rendimiento: 40,9 s de arranque en frío; 556,5 tok/s medios en headless OC y 498,1-490,2 tok/s a reloj de stock según perfil; C=32 y MTP-7 configurados por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vanguard-1214-HYB-E4M3-2.54bpw-QAD-TP2-FLARE-gb202 | no disponible | 8,21M tokens en VRAM | MIT | Cuantización 2,54 bpw con megakernel y 4 perfiles de steer |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Modelo base multimodal de DeepSeek sin cuantizar |
| DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD (voipmonitor) | no disponible | no disponible | MIT (según el artefacto citado) | Misma cuantización sin el runtime FLARE ni los perfiles Trio |

No se dispone de datos comparativos de rendimiento frente a modelos de igual tamaño en la información proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento, deriva KL y cumplimiento provienen del propio autor y no incluyen benchmarks estándar verificables.
- El steered de perfiles Blue, Red y Black modifica el comportamiento de decodificación en L20-L36; aunque el autor reporta deriva KL baja, puede cambiar la distribución de salida frente al modelo base en tareas fuera del conjunto OOD-15.
- La cuantización a 2,54 bpw introduce pérdida de precisión medida en 0,02711 de KLD base OOD-15 frente a pesos sin pérdida; no es equivalente al modelo en alta precisión.
- Requiere hardware muy específico (2x RTX PRO 6000 Blackwell SM120) y 188,8 GiB de RAM host; no es portable a configuraciones single-GPU o a GPU Ampere/Ada.
- El soporte de idiomas no se documenta; se desconoce la cobertura multilingüe más allá del comportamiento del modelo base.
- Riesgo de alucinación y sesgos: no hay evaluación published de sesgos ni de tasas de alucinación en la información disponible.
- No se declara soporte de tool calling ni de razonamiento en comandos asociados a agentes; debe verificarse antes de integrarlo en producción.
- La licencia MIT cubre el artefacto y los pesos derivados, pero el modelo base y las condiciones de uso comercial de DeepSeek-V4.1-Flash-1214 no se detallan aquí y deben verificarse.
- El recuento de parámetros está sin verificar y no debe usarse para inferir VRAM ni tamaño de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/Vanguard-1214-HYB-E4M3-2.54bpw-QAD-TP2-FLARE-gb202
- Ejecución lil-bench headless calibrada OC: https://flare.local-inference-lab.ai/bench/runs/8UY6CdK78Xxj
- Ejecución lil-bench a reloj de stock: https://flare.local-inference-lab.ai/bench/runs/WS5ozglRrSIa
- Referencia flashinfer#1006: https://github.com/flashinfer-ai/flashinfer/issues/1006 (enlace citado por el autor, no verificado)
- Referencia hyperflare-blackwell-recipes#939: citado por el autor como receta interna, URL no disponible
