# beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La cuantización la publica el usuario beamster (beamivalice) y está diseñada específicamente para el runtime Sushi sobre Apple Silicon, aprovechando el formato STQ (Sushi Trellis Quantization) para reducir el peso del modelo a unos 3 bits por peso de media en los expertos enrutados.

El objetivo es hacer viable un MoE de gran tamaño en equipos de consumo con memoria unificada de Apple (Mac de 24 o 32 GB), manteniendo una calidad próxima al modelo BF16 de referencia. Para ello combina cuantización trellis de precisión mixta en los expertos, 8 bits afín en las proyecciones densas y un árbol de n-gramas PLE en BF16 almacenado en SSD, mapeado en memoria sin ocupar RAM de GPU.

El resultado es un modelo que ocupa 14,66 GiB de pesos residentes en GPU y que, según el autor, permite servir contextos de hasta 468k tokens en un presupuesto de 24 GiB. Es relevante porque demuestra que los MoE grandes pueden ejecutarse localmente en hardware Apple con decodificación especulativa MTP y cuantización KV, algo impensable con los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), con capa MTP y torre de visión |
| Parametros totales | 28.924.685.715 (según safetensors del repo) |
| Parametros activos | no disponible (el nombre indica ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | hasta 1.048.576 tokens (1M) según el autor |
| Tipos de cuantizacion | STQ PAIR1 mixto K2.5/K3.0/K4.0 (3,00 bpw medio) en expertos; STQ SPEC1 K6.0 en tronco denso y lm_head; 8-bit afín en embeddings, gates GDN, proyecciones PLE y MTP denso; BF16/F32 en visión, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos por capa en la parte enrutada, según detalla la model card. Incluye además una capa MTP (multi-token prediction) con arquitectura QSA+MoE que actúa como borrador para decodificación especulativa, una torre de visión y un árbol de n-gramas PLE (probablemente "prompt lookup embedding") distribuido en 128 shards. La cuantización no reentrena el modelo desde cero: aplica una alineación KL de extremo a extremo de 2 épocas para ajustar los parámetros cuantizados a la distribución del modelo BF16 de referencia.

La innovación técnica principal es el esquema STQ con ventanas trellis (`pair1-w16-v1` para expertos, `spec1-w15` para el tronco), que asigna distintos ratios de bits (K2.5, K3.0, K4.0) según la sensibilidad de cada grupo de pesos. El tronco denso y el `lm_head` se cuantizan a 6,0 bpw, mientras que embeddings, gates GDN y proyecciones PLE quedan en 8 bits afín. La torre de visión, routers y norms se preservan sin cuantizar. No se especifican en la información el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto muy largas (hasta 1M tokens en configuración completa).
- Capacidades de visión, ya que la torre visual se conserva sin cuantizar.
- Decodificación especulativa mediante la capa MTP, que acelera la generación.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card, pero esperable en la familia Qwen4).
- Razonamiento multi-paso y uso como agente, apoyado por el contexto largo y la capa MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Asistente de código en local sobre Mac: con 14,66 GiB de pesos residentes y decodificación a más de 250 tok/s en M5 Ultra, se puede integrar en editores o CLI sin depender de la nube.
- Análisis de repositorios completos: la ventana de hasta 468k tokens en un Mac de 32 GB permite cargar árboles de proyecto enteros para revisión, refactorización o generación de documentación.
- Procesamiento de documentos largos con visión: al conservar la torre visual, se pueden pasar capturas, diagramas o PDFs escaneados junto a texto extenso en una sola pasada.
- Agentes autónomos con tool calling: la combinación de contexto largo, MTP y soporte de funciones permite bucles de razonamiento multi-paso con llamadas a APIs locales.
- Investigación y experimentación en cuantización: el repo sirve como referencia reproducible de STQ con métricas KLD y top-1 frente a BF16, útil para estudiar el impacto de la cuantización mixta.
- Despliegue en estaciones de trabajo Apple para prototipado: sustituye a GPUs dedicadas en fases tempranas de desarrollo con un coste de hardware menor.
- Servicio de chat privado en local: al ejecutarse íntegramente en el equipo, es apto para datos sensibles que no pueden salir de la organización.

## Benchmarks y rendimiento

Calidad medida con `sushi kld compare` frente al modelo BF16 de referencia (contexto 8192, sin MTP, KV sin cuantizar):

| Fixture | KLD medio (hasta EOS) | KLD completo | Top-1 agreement |
|---|---:|---:|---:|
| `8cat` (16×512) | 0,099802 | 0,103756 | 90,78% |
| `code8-prose8` (16×512) | 0,069216 | 0,070166 | 92,28% |

En modo serving con KV a 8 bits: `8cat` 0,103204 (90,76% top-1) y `code8-prose8` 0,069797 (92,26% top-1).

Rendimiento en Apple Silicon M5 Ultra 256 GB con `--mtp --kv-quant 8 --mtp-head-kv-quant`:

| Contexto | Prefill (tok/s) | TTFT | Decode (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 7.159 | 0,61 s | 252,1 |
| 8k | 6.979 | 0,64 s | 268,4 |
| 16k | 6.906 | 1,24 s | 234,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 14,66 GiB (11,40 GiB de expertos enrutados, 2,27 GiB de tronco/lm_head/embeddings, 442,4 MiB de MTP, 576,1 MiB de visión).
- Factura total del modelo con arenas y márgenes: 16,15 GiB.
- Contexto de 49,5k tokens en un presupuesto de 18 GiB (Mac de 24 GB).
- Contexto de 468k tokens en un presupuesto de 24 GiB (Mac de 32 GB) con `--kv-quant 8 --mtp --mtp-head-kv-quant --vision`.
- Contexto completo de 1M tokens: 32,08 GiB en GPU (33,08 GiB sin `--mtp-head-kv-quant`).
- Almacenamiento en disco: 53,08 GiB (14,93 GiB de pesos + 38,15 GiB de shards n-gram PLE en BF16, solo en SSD).
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 24 GB; el benchmark se realizó en M5 Ultra de 256 GB.
- No está pensado para GPUs NVIDIA ni para vLLM, llama.cpp, Ollama o TGI: el formato STQ es específico del runtime Sushi para Apple Silicon.
- Throughput medido: 7.159 tok/s de prefill en 4k y 252-268 tok/s de decodificación con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw | ~28,9B totales (activos no disponibles) | hasta 1M | Apache 2.0 | Hugging Face, runtime Sushi (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (BF16) | ~28,9B totales | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato STQ es propietario del runtime Sushi y solo se ejecuta en Apple Silicon; no es portable a llama.cpp, vLLM ni GPUs NVIDIA.
- La cuantización a ~3 bpw introduce degradación medible: KLD de ~0,10 en `8cat` y top-1 de ~90,8%, lo que puede afectar a tareas sensibles a la precisión.
- El árbol n-gram PLE requiere 38,15 GiB en SSD; sin él, el modelo no funciona según lo documentado.
- El contexto de 1M tokens exige 32 GiB de GPU, por encima de muchos Macs de consumo.
- No se detallan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- Idiomas soportados no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben verificarse por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
