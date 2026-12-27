# MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3 es una cuantización no oficial en formato EXL3/Shelf del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, publicada por el usuario MalyVitalosnik. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 6.700 millones activos por token, pensado para generación de texto en contextos muy largos.

El paquete ofrece dos builds completas y alternativas: una de 2,1 bits por peso (26,66 GB) para una única GPU de 32 GB, y otra de 4,6 bits por peso (57,73 GB) para dos GPU de 32 GB. La versión de 4,6 bpw conserva los pesos de los expertos enrutados y la capa MTP en el formato MXFP4 original del modelo base, lo que minimiza la pérdida de calidad.

La relevancia de esta publicación radica en que permite ejecutar un MoE de 95B con ventanas de contexto de hasta 524.288 tokens en hardware de consumo profesional (Radeon AI PRO R9700 de 32 GB) mediante el motor Shelf sobre ROCm. No obstante, se trata de builds no oficiales, solo texto (sin codificador visual) y limitadas al motor Shelf; no son compatibles con ExLlamaV3, TabbyAPI, Transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capa MTP (multi-token prediction) en el build de 4,6 bpw |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | Aproximadamente 6.700 millones (6,7B) por token |
| Longitud de contexto | 393.216 tokens (build 2,1 bpw, una petición); 2 x 524.288 tokens (build 4,6 bpw, dos peticiones concurrentes) |
| Tipos de cuantizacion | EXL3 en dos niveles: 2,13 bpw (decoder) y 4,62 bpw (decoder); embeddings y head de salida en int8; expertos enrutados y capa MTP en MXFP4 (build 4,6 bpw); KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors con cuantización EXL3 (formato Shelf, con etiquetas exl3, shelf y quantized) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts de Mistral AI con 95B de parámetros totales y unos 6,7B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La model card menciona una capa MTP (multi-token prediction), presente en el build de 4,6 bpw, que se utiliza para decodificación especulativa con 3 drafts (`--mtp-drafts 3`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La cuantización EXL3 realizada por el autor no implica reentrenamiento: se trata de una compresión de pesos que, en el build de 4,6 bpw, mantiene el formato MXFP4 original en experto enrutados y capa MTP. La capa de embeddings y la head de salida se mantienen en int8 en ambos builds. Ambas builds eliminan el codificador visual y son exclusivamente de texto, aunque `config.json` conserva la configuración de visión del modelo original.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no disponibles).
- Razonamiento de alto esfuerzo, con presupuesto de tokens de inferencia configurable (`--inference-budget-tokens` de hasta 131.072 tokens).
- Conocimiento científico y razonamiento tipo GPQA Diamond, medido en 83,1% (2,1 bpw) y 87,3% (4,6 bpw) sobre 166 preguntas.
- Procesamiento de contextos muy largos: 393.216 tokens en una GPU y 2 x 524.288 en dos GPU con KV cache FP8.
- Decodificación especulativa mediante MTP con 3 drafts en el build de 4,6 bpw.
- Procesamiento concurrente de peticiones: hasta 2 en el build 4,6 bpw y 1 en el build 2,1 bpw.
- No incluye capacidades de visión (el codificador visual se ha eliminado y `--no-vision` es obligatorio).
- No hay información disponible sobre tool calling, function calling ni uso agéntico.

## Casos de uso

- Analisis de documentos largos: el modelo puede ingerir hasta 393.216 tokens en una única GPU de 32 GB (build 2,1 bpw), lo que permite analizar libros completos, expedientes o repositorios de código en una sola petición.
- Investigación científica asistida: su resultado de 87,3% en GPQA Diamond (build 4,6 bpw) lo hace adecuado para responder preguntas de nivel posgrado en física, química y biología, con presupuesto de razonamiento alto.
- Procesamiento de dos contextos simultáneos muy largos: el build 4,6 bpw soporta dos peticiones concurrentes de 524.288 tokens, útil para comparación de documentos, revisión de contratos o fusión de información entre dos fuentes extensas.
- Generación de texto en entornos con restricciones de VRAM: el build 2,1 bpw cabe en una única GPU de 32 GB con un pico medido de 29,95 GB, permitiendo desplegar un MoE de 95B en hardware de una sola tarjeta.
- Razonamiento en servidor local con privacidad: el despliegue mediante `shelf-server` en loopback sobre Radeon AI PRO R9700 permite ejecutar un modelo de 95B en infraestructura propia sin envío de datos a terceros.
- Decodificación especulativa para reducir latencia: la capa MTP con 3 drafts del build 4,6 bpw acelera la generación en escenarios de razonamiento largo, donde el modelo consume una media de 5.869 tokens de salida por respuesta correcta en GPQA.
- Validación de cuantizaciones: el repositorio incluye `SHA256SUMS` y`meta.yaml` para reproducibilidad, útil en entornos de evaluación de impacto de cuantización sobre calidad.

## Benchmarks y rendimiento

Resultados en GPQA Diamond (166 de las 198 preguntas, seed 0, Shelf, razonamiento alto, temperatura 1, `min_p` 0,005, hasta 32.768 tokens de salida):

| Build | Aciertos de 166 | Precision | Cortes | Tokens de salida por acierto | Media de tokens de salida |
|---|---|---|---|---|---|
| EXL3 2,1 bpw (26,66 GB) | 138 | 83,1% | 10 | 8.042 | 6.686 |
| EXL3 4,6 bpw (57,73 GB) | 145 | 87,3% | 7 | 6.719 | 5.869 |
| Original | 144 | 86,7% | 8 | 7.096 | 6.155 |

Diferencia frente al original en seed 0: el build 4,6 bpw se desvía +0,6 puntos porcentuales (-3,0 a +4,2) y el build 2,1 bpw se desvía -3,6 puntos (-7,8 a +0,6), con un ratio de tokens de salida por acierto de 1,13 (1,01 a 1,29) respecto al original.

Con dos seeds (332 respuestas), el build 2,1 bpw obtuvo 274 aciertos (82,5%) con 18 cortes, frente a 257 aciertos (77,4%) de la cuantización UD-IQ2_XXS de Unsloth en `llama.cpp` (los datos adicionales sobre este último punto están truncados en la model card).

## Requisitos de hardware

- Build 2,1 bpw: 1 GPU de 32 GB; pico de VRAM de 29,95 GB con 4,25 GB libres, una petición de 393.216 tokens, KV cache FP8 y sin offload. Contenedor limitado a 46 GB de memoria con `memlock` ilimitado.
- Build 4,6 bpw: 2 GPU de 32 GB; pico de 33,54 GB y 33,51 GB (unos 665 MB libres por tarjeta) con dos peticiones de 524.288 tokens, KV cache FP8 y MTP. Contenedor limitado a 60 GB de memoria.
- GPU probadas: Radeon AI PRO R9700 (32 GB, gfx1201) con ROCm 7.2.4. No se han probado A100, H100 ni RTX 4090.
- Motor requerido: Shelf en el commit `eecc10e745ab7da4465fd98f9ac83b0c9a5293e0`, compilado para gfx1201. ExLlamaV3, TabbyAPI, Transformers, vLLM y llama.cpp no están soportados y no deben cargar estos archivos.
- Servidores: `shelf-server` (HTTP en loopback) probado con 2,1 bpw; `shelf-compute mistral5 --serve-stdio` (JSON Lines en stdin/stdout) probado con 4,6 bpw.
- Throughput y latencia: no disponibles de forma explícita; la model card solo indica 6.719 y 8.042 tokens de salida por respuesta correcta en GPQA para los builds 4,6 y 2,1 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3 (4,6 bpw) | 95B totales, 6,7B activos | 2 x 524.288 tokens | 87,3% (166 preguntas) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-exl3 (2,1 bpw) | 95B totales, 6,7B activos | 393.216 tokens | 83,1% (166 preguntas) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales, 6,7B activos | No disponible | 86,7% (166 preguntas) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Unsloth UD-IQ2_XXS GGUF (26,76 GB) | 95B totales, 6,7B activos | No disponible | 77,4% (332 respuestas, 2 seeds) | Sin datos (deriva del modelo base) | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- Builds no oficiales: ni Mistral ni los autores de Shelf han creado ni respaldado estas cuantizaciones.
- Solo texto: el codificador visual está eliminado; es obligatorio usar `--no-vision` y no se pueden procesar imágenes.
- Compatibilidad restringida: solo funcionan con el motor Shelf en el commit indicado sobre gfx1201 y ROCm 7.2.4; no cargan en ExLlamaV3, TabbyAPI, Transformers, vLLM ni llama.cpp.
- MTP ausente en 2,1 bpw: es obligatorio pasar `--no-mtp` porque los tensores correspondientes no están en los archivos.
- Pérdida de precisión: el build 2,1 bpw se desvía -3,6 puntos porcentuales en GPQA respecto al original y el autor advierte de una pequeña pérdida de precisión "probable".
- Idiomas: no hay datos publicados sobre cobertura multilingüe; solo se ha verificado inglés.
- Licencia: sujeta a mistral-5-ecosystem-open-weight-license; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de tasas de alucinación ni de sesgos.
- Hardware específico: no hay pruebas publicadas en GPU NVIDIA; los resultados y configuraciones están limitados a Radeon AI PRO R9700.
- Repo de 84,4 GB: descargar sin filtros incluye ambas builds; es necesario usar `--include` para descargar solo una.
- `SHA256SUMS` no cubre `README.md`.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build 2,1 bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/2.1bpw
- Build 4,6 bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/4.6bpw
- Indice de tamanos (meta.yaml): https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/blob/main/meta.yaml
- Motor Shelf: https://github.com/kusuriya-labs/shelf
- GGUFs de Unsloth comparados: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/230bd63684ec5070de38c6feecec8ce2767de429
- Documentación de conteo de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
