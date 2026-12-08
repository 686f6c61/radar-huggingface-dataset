# doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw` es una cuantización asimétrica del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580 bajo licencia Apache 2.0. El modelo base es un MoE híbrido de Qwen con arquitectura que combina Gated DeltaNet (GDN), atención dispersa QSA con contexto de hasta 1M tokens, hiper-conexiones de 4 flujos, embeddings por capa (PLE) de 128 dimensiones, un ViT de visión de 27 capas y decodificación especulativa nativa mediante MTP. El repositorio comprime los 113,68 GB en BF16 originales a 28,17 GB (26,23 GiB), un factor de 4,04×.

La ficha de este repositorio corresponde al nivel "Eco" de la escalera de calidad del autor: la variante de menor huella en disco, con asignación de bits 2,0/2,0/3,0 bpw para las matrices `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, y protección explícita de las capas de frontera (L0, L1, L38, L39) y del módulo MTP. El objetivo es ofrecer una versión del modelo que quepa en una única GPU GB10 de 128 GiB manteniendo una fidelidad medible frente al BF16 original.

Es relevante para desarrolladores que necesiten desplegar un MoE multimodal de gran tamaño en hardware Blackwell de gama única, o que quieran estudiar técnicas de cuantización tipo trellis con calibración Hessiana y asignación asimétrica de bits según la sensibilidad de cada subespacio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN + QSA + hiper-conexión de 4 flujos + PLE de 128 dim + ViT de 27 capas + MTP nativo (SwiGLU en expertos) |
| Parámetros totales | 3.325.242.003 (según safetensors del repo cuantizado); el modelo base se describe como "35B" |
| Parámetros activos | no disponible (top-8 MoE enrutado sobre 40 capas backbone según la model card) |
| Longitud de contexto | hasta 1M tokens (atención dispersa QSA) |
| Tipos de cuantización | Trellis asimétrica TFQ5 / TFP5 v5 / PWV5 v5; expertos enrutados 2,0/2,0/3,0 bpw; PLE en NVFP4 a 4,50 bpw; subespacios no enrutados en BF16 |
| Idiomas soportados | inglés, chino y código |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (contenedor TFP5/PWV5 v5) + `ple_ngram_nvfp4.bin` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE híbrida que combina 30 subcapas de Gated DeltaNet (atención lineal con estado recurrente) y 10 subcapas de atención completa dispersa QSA, distribuidas en 40 capas backbone más una capa MTP. Cada capa incluye hiper-conexiones de 4 flujos (`attn_hyper_connection`, `mlp_hyper_connection`, `hyper_connection_mixer`) y una tabla de embeddings por capa (PLE) de 128 dimensiones con 160.003.584 filas. Los expertos usan SwiGLU con top-8 enrutado y un experto compartido con compuerta. Incluye además un ViT de 27 capas en BF16 para entrada de imagen.

Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información no está disponible en la model card del repositorio cuantizado. La contribución técnica del repositorio es la cuantización: trellis de 16 estados (`L=16`) con ventana de bitshift, calibración Hessiana LDLQ en dos etapas, asignación asimétrica de bits guiada por análisis de sensibilidad (las `down_proj` reciben +1,00 bpw por su papel en la proyección de activaciones bilineales de cola pesada), y verificación XXH64 de las 31.488 matrices de expertos cuantizadas. Los subespacios críticos no enrutados (embeddings, lm_head, atención, routers, expertos compartidos, ViT y tronco MTP) se mantienen en BF16 íntegro.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante el ViT de 27 capas incluido en BF16.
- Generación de código (etiqueta `code` en la model card).
- Capacidades multilingües limitadas a inglés y chino.
- Contexto largo de hasta 1M tokens gracias a la atención dispersa QSA.
- Decodificación especulativa nativa mediante el módulo MTP, con protección específica de sus pesos durante la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una única GPU GB10 de 128 GiB: el peso total (28,17 GB) más la tabla PLE (11,52 GB) caben en memoria de dispositivo, lo que permite servir el modelo sin sharding multi-GPU ni offload a SSD.
- Procesamiento de documentos con imágenes y contexto largo: la combinación del ViT y la ventana de 1M tokens permite analizar informes escaneados, tablas y figuras junto con texto extenso en una sola pasada.
- Generación de código asistida en pipelines de CI/CD: la etiqueta `code` y la baja huella permiten integrar el modelo en flujos de revisión automática o generación de tests donde el coste por token importa.
- Investigación en cuantización de MoE: el repositorio documenta métricas de fidelidad (PPL, KL, Top-1 Agreement) frente a BF16, lo que lo convierte en referencia para estudiar el impacto de la asignación asimétrica de bits en arquitecturas SwiGLU.
- Evaluación comparativa de niveles de compresión: al existir cinco variantes (2,33 / 2,67 / 3,00 / 3,33 / 4,00 bpw) del mismo modelo base, se puede medir el trade-off calidad/huella en un mismo entorno de hardware.
- Prototipado de asistentes bilingües inglés-chino con entrada visual: útil para demos de atención al cliente o extracción de información en mercados con esos dos idiomas.
- Inferencia con decodificación especulativa: el módulo MTP protegido permite acelerar la generación en entornos Blackwell donde el cuello de botella es la latencia por token.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al BF16 original, evaluadas en FP64 sobre 64 secuencias de 1.024 tokens (65.472 predicciones de siguiente token, sin solapamiento de 32-gramas con el corpus de calibración) en cuatro dominios.

| Métrica | Valor |
|---|---|
| Perplejidad (PPL) | 6,1805 (Δ −0,0806 frente a BF16) |
| KL(T=1,0) | 0,17015 nats |
| KL(T=0,7) | 0,23856 nats |
| Top-1 Agreement | 87,80% |
| Compresión frente a BF16 | 4,04× (113,68 GB → 28,17 GB) |
| H_SNR medio en `down_proj` | 19,81 dB (rango 18,7–26,0 dB) |
| SNR medio de la tabla PLE | 21,21 dB |

Comparativa interna de la escalera de calidad del mismo autor:

| Variante | gate/up/down (bpw) | Tamaño | PPL | KL(T=1,0) | Top-1 |
|---|---|---|---|---|---|
| 4,00 bpw | 4,0/4,0/4,0 | 34,88 GB | 6,2198 | 0,07273 | 92,51% |
| 3,33 bpw | 3,0/3,5/3,5 | 32,13 GB | 6,2206 | 0,09584 | 91,15% |
| 3,00 bpw | 2,5/3,0/3,5 | 30,75 GB | 6,1763 | 0,11060 | 90,28% |
| 2,67 bpw | 2,0/2,5/3,5 | 29,48 GB | 6,1134 | 0,14763 | 88,74% |
| 2,33 bpw (esta ficha) | 2,0/2,0/3,0 | 28,17 GB | 6,1805 | 0,17015 | 87,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Huella en disco del repositorio: 28,2 GB (pesos safetensors) más la tabla PLE en `ple_ngram_nvfp4.bin` (11,52 GB).
- VRAM estimada para inferencia: los pesos cuantizados (28,17 GB) más la PLE (11,52 GB) suman aproximadamente 40 GB en dispositivo; el resto del estado en BF16 (subespacios no enrutados, 6,65 GB) y los buffers de activación añaden overhead adicional.
- GPU objetivo declarada: NVIDIA GB10 (Blackwell) con 128 GiB, donde el modelo cabe íntegramente en memoria de dispositivo.
- Opción de streaming: la model card menciona `--ple-offload ssd` para descargar la tabla PLE a SSD si no hay memoria suficiente.
- Viabilidad en GPU de consumo: no confirmada en la información proporcionada; el tamaño total excede la VRAM de tarjetas como RTX 4090 (24 GB) sin offload agresivo.
- Opciones de despliegue: el repositorio usa `library_name: custom` y el contenedor TFP5/PWV5 v5, por lo que requiere el runtime específico del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Asym-TFQ5-2.33bpw (esta ficha) | 3,33B en safetensors del repo; base "35B" | 1M | apache-2.0 | Hugging Face | Cuantización trellis asimétrica, 28,17 GB |
| Qwen4-35B-A3B-Asym-TFQ5-3.00bpw | igual | 1M | apache-2.0 | Hugging Face | 30,75 GB, mejor Top-1 (90,28%) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | igual | 1M | no disponible | Hugging Face | 46,92 GB, referencia de compresión del autor |
| Qwen/Qwen4-35B-A3B (BF16) | "35B" | 1M | apache-2.0 | Hugging Face | 113,68 GB, modelo base sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: Top-1 Agreement del 87,80% frente a BF16 implica que aproximadamente 1 de cada 8 tokens predichos difiere del modelo original.
- El KL de 0,17015 nats (T=1,0) indica desviación en la distribución de probabilidad; puede afectar a tareas sensibles a la calibración de logits.
- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El repositorio usa un contenedor propietario (TFP5/PWV5 v5) y `library_name: custom`; la integración con stacks estándar (vLLM, llama.cpp, TGI) no está garantizada.
- La tabla PLE en NVFP4 requiere hardware compatible con ese formato o el flag de offload a SSD, lo que añade complejidad operativa.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en dominios fuera del corpus de calibración (cuatro dominios, 393.216 tokens).
- El número de parámetros reportado en safetensors (3,33B) no coincide con la denominación "35B" del modelo base; conviene verificar la configuración exacta antes de dimensionar hardware.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2,67 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Variante 3,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 3,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Variante 4,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado en tags: https://arxiv.org/abs/2611.22019
