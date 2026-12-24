# 4ltena/kasumi-3-155M

## Resumen

`kasumi-3-155M` es un modelo de lenguaje de referencia de la arquitectura Noesis v3, desarrollado por Altena Works y publicado por el usuario 4ltena en Hugging Face. Se trata de un modelo estrictamente attention-free, tokenizer-free (operando a nivel de byte UTF-8) y de memoria constante O(1), sin KV-cache, construido sobre el marco teórico denominado Conformal Spherical-Spectral Duality (CSSD). Con 154,9 millones de parámetros activos en inferencia (75,3 millones por byte gracias a un MoE disperso con un experto compartido y 12 expertos enrutados con top-2), su interés radica en demostrar que es posible eliminar la atención cuadrática y el tokenizador manteniendo estabilidad de gradientes a contextos largos.

El modelo se distribuye como checkpoint de referencia con pesos de entrenamiento parciales: según la model card, el pretraining completo de 0B a 2,0B de bytes UTF-8 sigue en curso (fase 1 superada en 1,05B bytes) y los pesos finales (`kasumi-3-155m.safetensors`) se subirán al completarse. Esto lo convierte en una pieza de investigación arquitectónica más que en un modelo listo para producción.

Su relevancia actual reside en la validación empírica de la estabilidad O(1) a 16K bytes (reducción de 2.237× en la norma de gradiente inicial frente a Noesis v2.4) y en la eliminación de la saturación por `tanh`, con resultados de ablación controlada en 20 brazos sobre una RTX 4080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Noesis v3 (CSSD): attention-free, byte-level, tokenizer-free, MoE disperso, DeltaRule + Cayley-Spinor SU(2), estado recurrente O(1) |
| Parametros totales | 154,9M activos en inferencia (154.948.576); 156,7M en checkpoint de entrenamiento (incluye 1,77M de cabezas Soft-MTP solo de entrenamiento) |
| Parametros activos | 75,3M por byte (75.322.336): 1 experto compartido + top-2 de 12 expertos enrutados |
| Longitud de contexto | No especificada formalmente; validada experimentalmente de 1K a 16K bytes con estado O(1) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en BF16/FP32; estado recurrente en FP8 o FP32) |
| Idiomas soportados | Inglés (en), japonés (ja), multilingüe |
| Licencia | nal-1.0 (licencia personalizada, categoría "other") |
| Formato de pesos | safetensors (pesos finales pendientes de subida); librería PyTorch |

## Arquitectura y entrenamiento

Noesis v3 abandona por completo la atención y el tokenizador. La entrada se procesa como bytes UTF-8 (vocabulario de 256) mediante un stem causal de bigramas S⁷ con convolución DWConv4, seguido de una topología "hourglass" de 14 capas con dimensión oculta d=768 y 12 cabezas (d_h=64, divididas en 8 rápidas y 4 lentas). El núcleo combina 12 capas de mezcla secuencial Coarse Core con 2 capas Fine Dec: 5 DeltaRule Dual-Read Coarse, 4 DeltaRule Single-Read Coarse, 3 Cayley-Spinor SU(2) Coarse y 1 Cayley-Spinor SU(2) Fine (γ₀=0,02). El FFN del Coarse Core es un MoE sin pérdida auxiliar (1 experto compartido + 12 enrutados top-2, d_ff=288). La memoria de largo alcance usa un operador unificado pre-norm con banco MLI fijo de 8.192 ranuras en 3 niveles y salto episódico de 2 hops. El puente entre niveles emplea un Causal Chord de lag cero (r=128, compuerta Cayley S¹) y una FiLM algebraico-seno S¹.

El estado recurrente persistente ocupa 671,0 KiB en FP8 o 2,06 MiB en FP32, más 10,16 MiB de banco MLI de presupuesto fijo, sin crecimiento con la longitud de secuencia. Respecto a Noesis v2, se eliminan todas las compuertas de saturación `tanh` y se sustituye SO(8) por SU(2). El entrenamiento se realiza en BF16 puro; la model card reporta una ablación controlada de 20 brazos (360 pasos, 17,69M bytes a T=4096, B=3, GA=4) y barridos de estabilidad de 1K a 16K. No se detallan la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte UTF-8 sin tokenizador, con vocabulario de 256 símbolos.
- Modelado de lenguaje causal con memoria recurrente de estado constante (sin KV-cache).
- Capacidad multilingüe declarada para inglés, japonés y multilingüe.
- Razonamiento de largo alcance mediante el operador unificado y el banco MLI de 8.192 ranuras.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades especiales: cabezas Soft-MTP solo de entrenamiento (no activas en inferencia), logit softcap de 30,0, y etiquetas think no mencionadas en la model card.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como referencia reproducible para estudiar mezcladores secuenciales DeltaRule y Cayley-Spinor SU(2) frente a transformers, gracias a su ablación controlada de 20 brazos y sus gates de verificación (memcheck, causalidad, paridad FP32).
- Procesamiento de flujos de bytes sin tokenizador: adecuado para pipelines que necesitan operar sobre datos binarios o texto no segmentable (logs, código, japonés sin espacios) sin coste de vocabulario ni artefactos de tokenización.
- Inferencia con memoria acotada en dispositivos con VRAM limitada: al no requerir KV-cache, el estado persistente fijo (671 KiB en FP8) permite servir secuencias muy largas sin crecimiento de memoria, útil en entornos embebidos o de borde.
- Validación de estabilidad a contexto largo: los resultados de 1K a 16K bytes con ratio de gradiente O(1) (1,136×) lo hacen útil como banco de pruebas para técnicas de entrenamiento en contextos extensos.
- Modelado de lenguaje en japonés a nivel de byte: al evitar el tokenizador, puede cubrir vocabulario japonés completo sin problemas de cobertura de subpalabras, aunque el entrenamiento está en curso.
- Base para destilación o ajuste fino experimental: su tamaño de 154,9M activos permite experimentar en una sola RTX 4080, como demuestra la propia ablación del autor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos empíricos son de ablación interna y estabilidad de gradientes:

| Variante | steady_tps | gn₁ (4K) | s11@4K (mejor) | mli_gain |
|---|---:|---:|---:|---:|
| Noesis v2.4 Baseline | 87.071 B/s | 839,45 | 1,58022 | -0,04871 |
| kasumi-3-155M (Noesis v3) | 94.018 B/s (+8,0%) | 4,56 (184×↓) | 1,50198 (-0,07824) | -0,05090 |

| Arquitectura | gn₁(1K) | gn₁(4K) | gn₁(16K) | gn(16K)/gn(1K) | Reducción @16K vs v2.4 |
|---|---:|---:|---:|---:|---:|
| Noesis v2.4 | 65,69 | 834,42 | 12.550,68 | 191,06× | 1,0× |
| kasumi-3-155M | 4,94 | 4,97 | 5,61 | 1,136× (O(1)) | 2.237× |

Gates de verificación: CUDA Memcheck con 0 errores, fuga causal máxima de 0,000e+00 en fronteras de chunk mod-8, y paridad CUDA↔PyTorch FP32 con CE_diff de 4,19e-4 y 294/294 gradientes verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 154,9M parámetros activos en BF16 el peso ronda los 310 MB, más estado recurrente de 671 KiB (FP8) o 2,06 MiB (FP32) y banco MLI de 10,16 MiB.
- GPU recomendadas: el autor valida el entrenamiento y la ablación en una única RTX 4080; no se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 8 GB o superiores; los 154,9M activos permiten incluso GPUs de gama media.
- Opciones de despliegue: la model card solo referencia PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 94.018 B/s en entrenamiento (steady_tps) sobre RTX 4080; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kasumi-3-155M | 154,9M activos (75,3M/byte) | Validado 1K–16K bytes | Attention-free, byte-level, MoE, O(1) | nal-1.0 (other) | Checkpoint parcial; pesos finales pendientes |
| kasumi-2-170M (Noesis v2.4) | 157,9M activos | No disponible | Attention-free, byte-level, SO(8) | No disponible | Referencia interna del autor |
| Mamba-130M | ~130M | No disponible | SSM selectivo | Apache 2.0 | Público en Hugging Face |
| GPT-2 124M | 124M | 1.024 tokens | Transformer con atención | MIT | Público en Hugging Face |

La comparativa con Mamba y GPT-2 se ofrece como referencia de categoría por tamaño; no se han publicado resultados de benchmarks comparativos directos en la información disponible.

## Limitaciones y advertencias

- Pesos finales no publicados: la model card indica que el pretraining sigue en curso (fase 1 superada en 1,05B bytes de 2,0B) y que `kasumi-3-155m.safetensors` se subirá al completarse; el modelo no es utilizable en producción en su estado actual.
- Licencia nal-1.0 personalizada: las restricciones de uso comercial no están detalladas en la información disponible; es necesario revisar el archivo LICENSE antes de cualquier uso.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones downstream de 7 suites, por lo que no se puede comparar su calidad con modelos establecidos.
- Idiomas limitados: solo inglés, japonés y multilingüe declarado; el rendimiento real en otros idiomas no está verificado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de referencia con entrenamiento parcial, el riesgo es alto.
- Sin soporte documentado de tool calling, agentes ni despliegue en servidores de inferencia estándar (vLLM, TGI, llama.cpp).
- Longitud de contexto máxima: no especificada formalmente; la validación a 16K bytes es experimental y no garantiza comportamiento estable más allá.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento no está detallado.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/kasumi-3-155M
- Technical Report (PDF): Noesis_v3_Technical_Report.pdf (referenciado en la model card)
- Technical Report (Markdown): Noesis_v3_Technical_Report.md (referenciado en la model card)
- Arquitectura (figura): assets/fig_noesis_v3_architecture.png
- Validación empírica (figura): assets/fig_noesis_v3_ablation_and_scaling.png
- Licencia: LICENSE (en el repositorio)
