# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 es un paquete de pesos e infraestructura de inferencia preparado por el usuario `aliasocracy` a partir del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No es un modelo entrenado de cero, sino un "core" de despliegue optimizado para ejecutarse en una única NVIDIA DGX Spark con GPU GB10 (arquitectura `sm_121`, 121,6 GiB de memoria unificada), utilizando el runtime Hyperflare (`flare`) de NVIDIA. El repositorio ocupa 230,1 GB e incluye pesos en safetensors junto con grafos y kernels CUDA precompilados.

El modelo base pertenece a la familia Mistral 5 y tiene 95B parámetros totales con 7B activos (arquitectura MoE, segun los identificadores `A7B` y la etiqueta `mistral5`), con capacidades multimodales (Pixtral Vision activado). La contribución del repositorio es de ingeniería de despliegue: cuantización MXFP8 del `lm_head` y del cabeza de borrador MTP-7, decodificación especulativa adaptativa, prefill empaquetado multi-peticion y una ventana de contexto de 1.048.576 tokens con un pool de KV de 8,30 millones de tokens.

Su relevancia radica en que demuestra inferencia de un MoE multimodal de 95B en hardware de escritorio/sobremesa (DGX Spark) con `TP=1`, alcanzando hasta 243,3 tok/s en lote de 16 y 5.504 tok/s en prefill en frío, con una huella cargada de 60,92 GiB y arranque en caliente de 20,3 segundos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5) con atención y vision Pixtral; runtime Hyperflare para GB10/sm_121 |
| Parametros totales | 95B (segun nombre del modelo; no confirmado en ficha) |
| Parametros activos | 7B (segun sufijo A7B; no confirmado en ficha) |
| Longitud de contexto | 1.048.576 tokens (prefill chunk de 4.096 tokens con `--packed-prefill`) |
| Tipos de cuantizacion | MXFP8-GDP (lm_head en BF12 bit-exact), MXFP8 draft head; no se detalla soporte de GGUF ni otros formatos |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (repo de 230,1 GB; 56,4 GiB almacenados segun ficha) |

## Arquitectura y entrenamiento
El modelo base es un Mixture of Experts multimodal de la familia Mistral 5, con 95B parámetros totales y 7B activos, e incluye un codificador de visión Pixtral. El repositorio no documenta la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO; toda esa información es no disponible. Lo que sí se detalla es la cadena de entrenamiento posterior: el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `9cd610c3`) se empaqueta en un runtime `flare` compilado para `sm_121`, con cuantización MXFP8-GDP (`w_decay_beta` en BF16) y un `lm_head` en BF12 bit-exact.

Las innovaciones destacadas del paquete son de inferencia, no de entrenamiento. La versión v4 sustituye el cabeza de borrador NVFP4 por MXFP8 en el MTP-7 (decodificación especulativa con anchos adaptativos 1, 2, 4 y 8), lo que mejora la aceptación del borrador en tareas estructuradas: +12,7% en JSON, +11,7% en Count y +22,4% en Python con `temp=0`. Se añaden 26 kernels de streaming `evict_first`/`ld.cs`, muestreo `raw_lse` de una sola pasada, una lista corta ascendente, grafos de prefill empaquetado para múltiples peticiones y rollback de convolución corregido. El resultado es una huella cargada de 60,92 GiB, un pool KV de 8,30M tokens y 121 grafos preparados.

## Capacidades
- Generación de texto y razonamiento autoregresivo con decodificación especulativa MTP-7.
- Capacidad multimodal: visión Pixtral activada, con concurrencia de imagen de 4 y OCR verificado en 483 ms.
- Contexto muy largo de hasta 1.048.576 tokens, validado con pruebas needle a 19K, 78K, 157K y 292K tokens.
- Generación de código y salida estructurada (JSON), con mejoras específicas medidas en tareas de Python, JSON y conteo.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling y razonamiento agéntico multi-paso: no disponible de forma explícita en la ficha.
- Modo "thinking": no disponible.
- Audio: no disponible.
- Inferencia con `max_concurrency = 16` y `speculative_token_capacity = 128`.

## Casos de uso
- Asistentes de contexto largo: el modelo gestiona hasta 1.048.576 tokens, por lo que sirve para analizar documentación extensa, contratos o repositorios completos en una sola pasada; el prefill de 292K tokens se completa en 58,42 s a 5.004 tok/s.
- Digitalización y OCR de documentos: con la visión Pixtral activada y OCR en 483 ms, puede extraer texto de capturas, PDFs escaneados y formularios en un flujo de ingesta documental.
- Generación de código en producción local: con 52,4 tok/s en Python (`temp=1.0`) y 65,2 tok/s en modo greedy, es apto para autocompletado y generación de funciones dentro de un IDE o pipeline en una máquina DGX Spark.
- Salida estructurada y validación de JSON: la mejora del 12,7% en aceptación de borrador en JSON sugiere uso en pipelines que extraen campos de forma fiable sin salir del rango de 60 GiB de memoria.
- Despliegue on-premise con privacidad de datos: al ejecutarse en una única DGX Spark con 121,6 GiB de memoria unificada y sin dependencia de la nube, encaja en entornos con requisitos de soberanía de datos.
- Servicio multi-usuario de baja/media concurrencia: con 243,3 tok/s agregados en lote de 16 (16 tok/s por petición), es viable para un equipo interno que comparta la Spark.
- Investigación en IA open source: los grafos, kernels y métricas de throughput documentadas permiten reproducir benchmarks y estudiar el efecto de la cuantización MXFP8 frente a NVFP4 en la aceptación del borrador.
- Evaluación de modelos MoE en hardware Blackwell: útil como banco de pruebas para medir el impacto de `--packed-prefill` y las políticas de streaming L2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento disponibles son de inferencia del runtime `flare`:

| Workload | `temp=1.0` (realista) | `temp=0.0` (referencia) |
|---|---:|---:|
| No-MTP (C=1) | 38,5 tok/s | 38,6 tok/s |
| C=1 Prose (256 tok) | 44,1 tok/s | 43,3 tok/s |
| C=1 Python (256 tok) | 52,4 tok/s | 65,2 tok/s |
| C=1 JSON / Count | 67,1 tok/s | 66,8 tok/s |
| C=1 (75K ctx) | 45,5 tok/s | 44,7 tok/s |
| C=4 Batch | 115,4 tok/s | 110,2 tok/s |
| C=8 Batch | 166,0 tok/s | 172,0 tok/s |
| C=16 Batch | 243,3 tok/s | 241,7 tok/s |

| Prefill en frío | Rendimiento | Notas |
|---|---:|---|
| 19K ctx | 5.504 tok/s | 19.449 tok en 3,53 s, needle PASS |
| 78K ctx | 5.434 tok/s | 77.626 tok en 14,28 s, needle PASS |
| 157K ctx | 5.250 tok/s | 156.506 tok en 29,81 s, needle PASS |
| 292K ctx | 5.004 tok/s | 292.383 tok en 58,42 s, needle PASS |

## Requisitos de hardware
- Hardware objetivo: 1× NVIDIA DGX Spark con GB10 (`sm_121`), memoria unificada de 121,6 GiB.
- Memoria cargada: 60,92 GiB (56,4 GiB en disco segun la ficha del repo; el tamaño total del repositorio es de 230,1 GB).
- Pool KV: 8,30M tokens (50,3 GiB, 1.164 snaps; 8,36M sin MTP).
- GPU de consumo: no aplica; el paquete compila para `sm_121`, por lo que no se indica compatibilidad con RTX 4090 ni otras consumer GPUs.
- GPU recomendadas: DGX Spark GB10; existe una variante para 2× Spark (`TP=2 + DCP=2`) en el repositorio TP2.
- Opciones de despliegue: runtime Hyperflare (`flare`), versiones `v0.7.6+` y `v0.7.10+`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque: 20,3 s en caliente; 34,9 s con `--verify-weights`.
- Concurrencia máxima: 16 peticiones (`speculative_token_capacity = 128`).
- Latencia de prefill: entre 3,53 s (19K) y 58,42 s (292K).

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoría en la información disponible. Dentro del propio ecosistema del repositorio solo existe una alternativa comparable: la variante `aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2`, que emplea `TP=2 + DCP=2` sobre 2× DGX Spark con un pool KV de 25,71M y un rendimiento medio de 98,1 tok/s en C=1 y 643,3 tok/s pico en C=32.

| Modelo | Paralelismo | Hardware | Contexto | Rendimiento pico | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano 95B TP1 (este) | TP=1 | 1× DGX Spark | 1.048.576 | 243,3 tok/s (C=16) | other |
| NemoChonk-Nano 95B TP2 | TP=2 + DCP=2 | 2× DGX Spark | no disponible | 643,3 tok/s (C=32) | other |

## Limitaciones y advertencias
- Licencia `other`: no se especifican condiciones de uso comercial, redistribución ni atribución, por lo que es necesario revisar los términos del modelo base Mistral antes de producción.
- Es un empaquetado de inferencia, no un modelo nuevo: cualquier limitación del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` se hereda íntegramente.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados.
- Dependencia de hardware: los kernels y grafos se compilan para `sm_121` (GB10), de modo que el repositorio no es directamente ejecutable en otras GPUs sin recompilación.
- Repositorio marcado como obsoleto para instalaciones nuevas: el autor recomienda migrar al core unificado `aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10` para v5 y posteriores.
- Los datos de rendimiento provienen del propio autor y no de una evaluación independiente; las métricas de calidad (MMLU, HumanEval, etc.) no están disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su uso en producción no está contrastado por terceros.
- La model card está truncada en la información disponible; algunas secciones (por ejemplo, Sampling & Shortlist) están incompletas.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1
- Core unificado recomendado: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10
- Variante dual DGX Spark (TP2): https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
