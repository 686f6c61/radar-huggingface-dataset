# aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.50bpw es una cuantización de 3,50 bits por peso (bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantización la firma aktor-lab (Lasse "Maxrio9" y Niklas Lenz "Nipale-ai") mediante su propio formato FITQ (trellis) y su motor de inferencia TensorFold, orientado específicamente a GPUs NVIDIA Blackwell con arquitecturas `sm_120` (RTX PRO 6000, RTX 50-series) y `sm_121` (DGX Spark).

El objetivo de este empaquetado es reducir el modelo original a un tamaño que quepa en tarjetas de 24 GB de VRAM sin degradar de forma apreciable la calidad en inglés. Según la model card, mantiene una divergencia KL forward de 0,05186 nats/token frente a BF16, un 92,76 % de coincidencia top-1 y 99,58 % top-5, con una perplejidad de 3,799 frente a 3,809 del modelo de referencia. El tronco de texto ocupa 15,12 GiB en tarjeta.

Es relevante porque ofrece una vía práctica de ejecutar un MoE de 35B parámetros en hardware de consumo profesional (24 GB) y en estaciones compactas como DGX Spark, donde reporta 57,0 tok/s en decodificación simple con concurrencia 1. La contrapartida principal es que el rendimiento multilingüe cae de forma notable (KL 0,143, top-1 83,6 %), por lo que el propio autor recomienda cuantizaciones de 4,00 bpw o superiores para cargas multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (el modelo base Qwen4-35B-A3B la define; no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | FITQ (trellis) a 3,50 bpw; formato propietario `model.fitq` |
| Idiomas soportados | no disponible (la model card advierte que el multilingue es debil en este tier) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (TensorFold), no safetensors ni GGUF |
| Tamano del repositorio | 38,0 GB |
| Tamano del archivo de pesos | 37.932.645.504 B (37,93 GB) |
| Huella en tarjeta (tronco de texto) | 15,12 GiB |
| Hardware objetivo | NVIDIA Blackwell `sm_120` (RTX PRO 6000, RTX 50-series), `sm_121` (DGX Spark) |
| Motor de inferencia | TensorFold (rama `qwen4-fitq`) |
| MTP | 541 tensores MTP conservados |
| SHA-256 del archivo | `b82032efdfbb195ee48647ccc03bdf4b3c00f684dea5819f9f9fe09b99805aba` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste de cómputo por token muy inferior al de un denso equivalente. Sobre esa base, aktor-lab aplica una cuantización FITQ basada en trellis con empaquetado Hadamard de bloques de entrada de hasta 4.096 elementos (pack `r4096`), admitido por TensorFold sin modificaciones. El resultado se sirve exclusivamente a través del motor TensorFold, que incluye kernels CUDA específicos para `sm_120a` y `sm_121a`.

No se detallan en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La model card sí documenta el proceso de cuantización: evaluación con `fitq eval` contra el checkpoint BF16 local con los mismos token IDs en ambos lados, sobre un corpus de seis dominios (chat, código, matemáticas, multilingüe, estructurado y herramientas) con 32 × 2.048 = 65.504 predicciones y ruta de activación A8. Se conservan 541 tensores MTP, aunque el autor indica que sirven con exactitud pero son más lentos que la decodificación simple en TensorFold, por lo que recomienda usar el drafter DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas, evaluados dentro del corpus de seis dominios de la cuantización.
- Generación de código, también cubierta por el corpus de evaluación.
- Salidas estructuradas (structured output) y uso de herramientas (tools) según los dominios evaluados.
- Decodificación especulativa mediante el drafter complementario DFlash2-FITQ-6.00bpw, con paridad greedy verificada 6/6 frente a decodificación simple.
- Soporte de visión a través del servidor TensorFold (`--vision`), con respuestas HTTP 200 verificadas para JPEG y WebP en las pruebas de release.
- Capacidades multilingües presentes pero degradadas en este tier de 3,50 bpw (top-1 83,6 %).
- Concurrencia multi-slot en el servidor (hasta 16 slots en DGX Spark según las recetas de release).

## Casos de uso

- Despliegue en tarjetas de 24 GB: el tronco de texto ocupa 15,12 GiB, por lo que cabe en RTX 4090, RTX 5090 y RTX PRO 4500 con margen para el drafter y el contexto. Adecuado para estaciones de trabajo con una sola GPU.
- Inferencia de baja latencia en DGX Spark: con 57,0 tok/s en decodificación simple a concurrencia 1, es una opción para prototipos y demos locales en hardware compacto.
- Servicio conversacional con decodificación especulativa: emparejado con el drafter DFlash2-FITQ-6.00bpw, mantiene identidad exacta de tokens greedy (6/6) y acelera la generación en cargas de chat.
- Evaluación de calidad de cuantizaciones: útil para investigadores que quieran medir el impacto de 3,50 bpw frente a 4,00 y 6,00 bpw sobre el mismo modelo base, con métricas KL y top-k publicadas.
- Procesamiento de imágenes en pipeline multimodal: el servidor TensorFold admite `--vision` con JPEG y WebP, lo que permite tareas de descripción o extracción de información de imágenes en local.
- Cargas de trabajo en inglés con contexto largo: las pruebas de release cubren contextos de 16K y 171,7K tokens con respuestas HTTP 200, lo que lo hace apto para resumen de documentos extensos en inglés.
- Investigación en decodificación especulativa: los receipts documentan comparativas ABBA entre decodificación simple y DFlash2 con métricas de tokens por segundo, útiles como referencia reproducible.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 publicadas en la model card (corpus v1, 65.504 predicciones, ruta A8):

| Metrica | FITQ 3.50 bpw | BF16 (referencia) |
|---|---|---|
| KL forward (nats/token) | 0,05186 | 0 (referencia) |
| Top-1 agreement | 92,76 % | 100 % |
| Top-5 agreement | 99,58 % | 100 % |
| Perplejidad | 3,799 | 3,809 |
| KL multilingue | 0,143 | 0 (referencia) |
| Top-1 multilingue | 83,6 % | 100 % |

Rendimiento de decodificación reportado:

| Escenario | Hardware | Throughput |
|---|---|---|
| Decodificacion simple, c=1 | DGX Spark GB10 (`sm_121`) | 57,0 tok/s |
| Copia verbatim con widecopy-127 | DGX Spark GB10 (clock cap 2.200 MHz, `stock: false`) | 977,03 tok/s (+51,92 %) |
| Copia verbatim con widecopy-127 | RTX 5090 (limite 450 W) | +26,29 % a +98,0 % |
| Decodificacion 128K con widecopy-127 | RTX 5090 | +87,2 % |
| Copia con widecopy-127 | RTX PRO 4500 (stock) | +40,38 % |
| `--parallel 1` `req_max_proposed=127` | RTX 5090 (450 W) | 6.284,92 tok/s (copia) |
| `--parallel 2` `req_max_proposed=31` | RTX 5090 (450 W) | 2.856,15 tok/s (copia) |
| Soak `c=4` 20/20 | RTX PRO 6000 96 GB | 219,742 tok/s |

## Requisitos de hardware

- VRAM estimada: 15,12 GiB para el tronco de texto, más overhead del drafter DFlash2 (6,00 bpw) y del contexto. El autor indica que se admite con `--card-cap 24` (212 grupos, 0 rechazados).
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000, RTX 5090, RTX PRO 4500) y `sm_121` (DGX Spark GB10). No se menciona soporte para generaciones anteriores (Hopper o Ampere) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB de la familia RTX 50-series; en RTX 4090 no se confirma compatibilidad porque los kernels están compilados para `sm_120a`/`sm_121a`.
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `model.fitq`.
- Latencia y throughput: 57,0 tok/s en DGX Spark a c=1; 219,742 tok/s en soak c=4 sobre RTX PRO 6000; aceleraciones de copia de hasta +98 % con widecopy-127 en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.50bpw (este) | 35B totales / ~3B activos | no disponible | `model.fitq` (TensorFold) | Apache-2.0 | Blackwell `sm_120`/`sm_121` |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / ~3B activos | no disponible | `model.fitq` (TensorFold) | Apache-2.0 | Blackwell `sm_120`/`sm_121` |
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | Ampla gama de GPUs |
| Qwen4-35B-A3B FITQ 4.00 bpw (`1197886d`) | 35B totales / ~3B activos | no disponible | `model.fitq` (TensorFold) | Apache-2.0 | Blackwell `sm_120`/`sm_121` |

El tier de 3,50 bpw prioriza el encaje en 24 GB y la velocidad de decodificación simple, mientras que el de 4,00 bpw y el de 6,00 bpw (este último como drafter) ofrecen mayor fidelidad, especialmente en multilingüe. El BF16 original es la referencia de calidad pero requiere mucha más VRAM y no se sirve con TensorFold.

## Limitaciones y advertencias

- Multilingüe degradado: KL 0,143 y top-1 83,6 %, muy por debajo del rendimiento en inglés; el autor recomienda 4,00 bpw o superior para cargas multilingües.
- Dependencia total del motor TensorFold: el formato `model.fitq` no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y obliga a usar la rama `qwen4-fitq` del repositorio de aktor-lab.
- Compatibilidad restringida a Blackwell: los kernels están compilados para `sm_120a` y `sm_121a`; no se confirma funcionamiento en GPUs Hopper o Ampere.
- Los tensores MTP conservados (541) sirven con exactitud pero son más lentos que la decodificación simple en TensorFold; es necesario usar el drafter DFlash2 para aprovechar la decodificación especulativa.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información proporcionada.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y del motor TensorFold por separado.
- Las mediciones de rendimiento en DGX Spark con `stock: false` y límite de reloj a 2.200 MHz, y en RTX 5090 con límite de 450 W, no son directamente comparables con configuraciones de fábrica.
- No hay reclamación de velocidad para el pack `v1.0.3` `1197886d` en RTX 5090; las cifras se refieren al pack `v1.0.2` `4067a980`.
- La verificación en Windows se realizó solo por compilación cruzada y pruebas de host, sin mediciones de velocidad nativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2-FITQ-6.00bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama `qwen4-fitq`): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Resto de modelos de aktor-lab: https://huggingface.co/aktor-lab
- Receipt de release `3accfe344` (Windows y sufijo): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
- Receipt de release `8eb4bb5cd` (plain8_u1 PDL): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-plain8-u1-pdl-qtr-8eb4bb5cd-20261212/README.md
- Receipt de release `1b61bf0da` (widecopy-127): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-dualarch-widecopy-127-20261211/README.md
- Receipt de paridad greedy: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n6-fitq-3p50-42d29304-20261204/README.md
- Perfiles de los autores: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
