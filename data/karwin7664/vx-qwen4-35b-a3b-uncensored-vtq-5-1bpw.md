# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw es una cuantización en formato GGUF v3 con el códec VTQ 1.0 (trellis quantization), a 5,1 bits por peso, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. La publica el usuario karwin7664 y está pensada para ejecutarse de forma nativa en los runtimes VoltaXceed y CUDAXceed, orientados a GPUs Volta y Turing (sm_70 y sm_75), sin depender de llama.cpp.

El modelo subyacente es un transformer MoE de la familia qwen4exp: 40 capas corporales (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos por token, una capa MTP embebida (blk.40) para decodificación especulativa, una tabla PLE de n-gramas en la capa 1 y una ventana de contexto de 1M tokens. Los metadatos del Hub declaran 56.376.626.816 parámetros totales en pesos.

Su relevancia práctica radica en que ofrece una variante sin censura del Qwen4-35B-A3B comprimida a ~36,6 GB totales en tres shards, con cuantización mixta (VTQ_T5 para los expertos MoE, Q8_0 para proyecciones densas, BF16 y F32 para componentes sensibles) y con medidas de calidad de cuantización publicadas (SQNR). Está dirigida a quienes quieren desplegar un MoE grande en GPUs Volta/Turing con herramientas específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (qwen4exp): 40 capas corporales (30 GDN + 10 QSA) + 1 capa MTP embebida (blk.40); tabla PLE de n-gramas en capa 1 |
| Parametros totales | 56.376.626.816 (metadatos del Hub) |
| Parametros activos | No disponible (MoE de 256 expertos enrutados con 8 activos por token; el número exacto de parámetros activos no consta) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ_T5 (5,5904 bpw efectivo en el núcleo), Q8_0, IQ4_NL (tabla PLE y expertos del MTP), BF16 y F32 en capas seleccionadas |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (3 shards; conversión "calibration-free" VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de tipo qwen4exp con 40 capas corporales: 30 capas GDN (probablemente gated delta network o variante SSM híbrida) y 10 capas QSA (atención con índice split indexer.q_proj / indexer.k_proj). Incorpora 256 expertos enrutados con 8 activos por token, una tabla PLE (per-layer token embedding) de n-gramas en la capa 1, y una capa MTP (multi-token prediction) embebida en blk.40 con proyección nextn.eh_proj. Buena parte de los parámetros se concentran en la tabla PLE, cuantizada a IQ4_NL en un shard independiente de 11,52 GB.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre el proceso de "desensibilización" aplicado por OpenUncensored. La conversión hecha por karwin7664 no reentrena el modelo: es una cuantización directa desde safetensors BF16 mediante GPU libvtq_enc.so. Se reportan SQNR medidos: 28,367 dB en gate/up y 28,368 dB en down para los expertos MoE VTQ, y 43,499 dB de media para las proyecciones densas Q8_0. El token_embd, HyperConnection, router y los indexer de QSA se mantienen en BF16; normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_{alpha,beta} y ffn_gate_inp_shexp se mantienen en F32.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tags "conversational").
- Razonamiento de múltiples pasos, con soporte de modo de pensamiento nativo de la familia Qwen (no confirmado en la ficha).
- Capacidad MoE grande con 8 expertos activos por token para reducir coste de inferencia.
- Decodificación especulativa mediante la capa MTP embebida (multi-token prediction).
- Contexto de 1M tokens para tareas de contexto largo.
- Multilingüe en inglés, coreano, chino y japonés.
- Variante "uncensored": sin las restricciones de seguridad estándar en las respuestas.
- Tool calling / function calling y soporte de agentes: no disponible (no documentado en la información proporcionada).
- Capacidades de visión, audio o generación de código: no documentado en la información disponible.

## Casos de uso

- Atención al cliente multilingüe en inglés, coreano, chino y japonés: el modelo soporta conversaciones multi-turno con 1M de contexto, lo que permite mantener historiales largos o bases de conocimiento inyectadas sin truncar.
- Procesamiento de documentos largos (libros, expedientes, logs): la ventana de 1M tokens permite analizar corpus extensos en una sola pasada sin segmentación.
- Investigación sobre alineación y comportamiento de modelos "uncensored": útil para estudiar respuestas sin filtros de seguridad en entornos controlados.
- Generación especulativa en producción: la capa MTP embebida (blk.40) puede aprovecharse para acelerar la decodificación en runtimes que la soporten (VoltaXceed/CUDAXceed), reduciendo latencia en cargas de texto.
- Despliegue en GPUs Volta/Turing (V100, T4, RTX 20xx): la cuantización VTQ está optimizada para sm_70 y sm_75, donde no existen alternativas nativas de better-transformer/Marlin.
- Prototipado de agentes conversacionales y chatbots: la combinación de MoE (8 expertos activos) y ~5,1 bpw reduce el coste de inferencia respecto a un modelo denso de 56B en BF16.
- Evaluación de cuantizaciones trellis: los SQNR publicados y el manifiesto permiten replicar y comparar técnicas de compresión para investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha solo aporta métricas de calidad de cuantización (SQNR): gate/up = 28,367 dB, down = 28,368 dB para expertos MoE VTQ_T5; SQNR medio de 43,499 dB para proyecciones densas Q8_0; y verificación con "vx inspect" (0 unknown, 0 missing, MTP presente).

## Requisitos de hardware

- VRAM estimada para inferencia: ~36,6 GB para los pesos completos (24,484 GB núcleo VTQ + 11,520 GB PLE IQ4_NL). Con overhead de caché KV para 1M de contexto, la VRAM requerida crecerá considerablemente; el tamaño exacto de la caché KV no se indica.
- GPUs recomendadas: Volta (V100, T4) y Turing (RTX 20xx, T4) por soporte nativo de sm_70 / sm_75 en VoltaXceed/CUDAXceed. Para Ampere/Ada/Blackwell/Metal, el autor recomienda su variante .fitq (karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-*).
- GPUs consumer: no se recomienda en GPUs con menos de 32 GB (RTX 4090 con 24 GB no podrá cargar los ~36 GB completos sin offload); en GPUs de 48 GB o más (RTX A6000, RTX 6000 Ada/L40S) sería viable con streaming o menor contexto.
- Opciones de despliegue: VoltaXceed y CUDAXceed (vx serve), con libvtq_enc.so para el códec VTQ 1.0. Compatibilidad con llama.cpp no está garantizada explícitamente, aunque el formato es GGUF v3; no se documenta soporte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw (este) | 56,38 B totales, MoE 8 activos | 1M | Apache-2.0 | Hugging Face, GGUF v3 VTQ, 36,6 GB | Pensado para Volta/Turing con CUDAXceed; "uncensored" |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,38 B (safetensors BF16) | 1M | Apache-2.0 | Hugging Face | Base de este modelo; no cuantizado |
| Qwen/Qwen4-35B-A3B | 56,38 B (safetensors) | 1M | Apache-2.0 | Hugging Face | Modelo original; no "uncensored" |
| Qwen4-35B-A3B-Uncensored-FITQ-* | 56,38 B | 1M | No disponible | Hugging Face | Variante .fitq portable (Ampere/Ada/Blackwell/Metal) del mismo autor |

## Limitaciones y advertencias

- Sesgos conocidos: al tratarse de una variante "uncensored", puede producir contenido sensible, ofensivo o peligroso sin filtros; requiere evaluación y guardrails propios en producción.
- Riesgo de alucinación: inherente a los LLM; no se dispone de datos sobre mitigación.
- Idioma: no se ha evaluado en castellano; los idiomas declarados son en, ko, zh, ja.
- Licencia: Apache-2.0, permite uso comercial, aunque el modelo base Qwen tiene su propia responsabilidad de uso.
- Dependencia de runtimes específicos: la inferencia nativa está atada a VoltaXceed/CUDAXceed y al formato VTQ; la portabilidad a llama.cpp u otras herramientas no está documentada.
- Contexto de 1M: a una profundidad tan grande, la calidad de atención puede degradarse y la memoria KV puede ser prohibitiva en GPUs pequeñas; no hay benchmarks en el repositorio.
- Calidad de cuantización: los SQNR de ~28 dB en los expertos MoE indican pérdida notable respecto a BF16; conviene validar tareas críticas frente al modelo base.
- Cuantización "calibration-free": sin calibración puede introducir errores menos controlados que enfoques calibrados; solo se publica SQNR, no perplejidad ni benchmarks aguas abajo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-5.1bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VTQ 1.0: https://github.com/wjsghk7664/VTQ
