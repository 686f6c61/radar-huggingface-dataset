# kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF

## Resumen
El repositorio `kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF` es un release GGUF cuantizado por Kataguru (Jari Katajisto) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo mixto de expertos (MoE) de 95.192.439.439 parámetros totales y 6.7B activos, con expertos en espacio latente y función de activación squared-ReLU, encoder de visión Pixtral y cabezal de decodificación especulativa MTP. La cuantización emplea el método QuantWise v4.1 (variante Option D), documentado en un preprint en Zenodo, y no elimina ningún experto ni neurona (0 % de pruning).

Resuelve el problema del elevado coste de memoria del modelo nativo MXFP4 (54.04 GiB), reduciendo el peso principal a 43.11 GiB (−20.2 %) manteniendo la compatibilidad directa con `llama.cpp` sin modificaciones (build >= b13709) y con LM Studio. Resulta relevante ahora porque demuestra que es posible reducir huella en disco y VRAM de un MoE de ~95B con visión y draft especulativo sin tocar las proyecciones nativas `up_exps`, y porque publica métricas empíricas comparativas frente al modelo oficial, incluyendo pruebas específicas para fidelidad en finés (`Kotus-200`) y detección de sangrado de alfabetos no latinos en prompts europeos (`Euro-120`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de espacio latente (Latent-Space MoE) con expertos squared-ReLU, encoder de visión Pixtral y cabezal MTP para decodificación especulativa |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | 6.7B |
| Longitud de contexto | 32.768 tokens (configuración verificada en benchmarks; el modelo base no declara otra en la información disponible) |
| Tipos de cuantización | QuantWise v4.1 Option D: `IQ2_S/IQ3_S` en proyecciones `down_exps` (con rotación Hadamard de Paley-Sylvester) y `MXFP4` nativo sin modificar en `up_exps`; vision projector en BF16; MTP draft en MXFP4-BF16 |
| Idiomas soportados | inglés, finés, alemán, francés, italiano, checo, húngaro y multilingüe |
| Licencia | Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`, archivo `LICENSE.md`) |
| Formato de pesos | GGUF (archivo principal de 43.11 GiB, `mmproj` BF16 de 3.2 GiB y draft MTP de 4.8 GiB) |

## Arquitectura y entrenamiento
El modelo se apoya en la arquitectura del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: una mezcla de expertos en espacio latente de 95.2B totales con 6.7B parámetros activos, expertos squared-ReLU y un encoder de visión de la familia Pixtral. Incluye además un cabezal MTP (Multi-Token Prediction) que actúa como modelo de borrador para decodificación especulativa y que en esta cuantización se distribuye separado en un GGUF `MXFP4-BF16` de 4.8 GiB.

El trabajo de cuantización aplica la rotación plana de Kronecker-Hadamard $H_{768} = H_{12}^{Paley(q=11)} \otimes H_{64}^{Sylvester}$ únicamente sobre las proyecciones enrutadas `down_exps` ($Q_{768} W_{\text{dn}}$), y la pliega en las proyecciones latentes de subida. Según los datos del autor, el error relativo del `Gate 0` es 4.59e-7 y la proporción de ceros exactos baja del 29.70 % al 18.16 %. Las `up_exps` en MXFP4 nativo quedan intactas, lo que evita doble cuantización y coste de cómputo adicional en tiempo de ejecución. El proceso no aplica pruning: 0 % de expertos eliminados y 0 % de neuronas eliminadas, y no modifica el tokenizador ni el chat template del modelo base. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni fases de RLHF/DPO, dado que este repositorio es un release de cuantización y no de entrenamiento.

## Capacidades
- Generación de texto conversacional en siete idiomas declarados (en, fi, de, fr, it, cs, hu) y multilingüe adicional.
- Razonamiento científico de nivel posgrado, evaluado con GPQA-Diamond (25 preguntas fallidas o vacías sobre el conjunto de prueba indicado).
- Comprensión de imágenes en modalidad image-text-to-text mediante el encoder Pixtral, con OCR verificado de 613 caracteres sin sangrado CJK en 6.7 segundos.
- Razonamiento sobre código, medido con Code KLD y con el benchmark específico `FI-Coder-20` (18/20).
- Capacidad multilingüe orientada a fidelidad morfológica y léxica en finés mediante `Kotus-200`.
- Decodificación especulativa mediante cabezal MTP separado (144.6 tok/s verificados en 2× RTX 5090).
- Compatibilidad directa con `llama.cpp` (build >= b13709) y LM Studio sin modificaciones.
- No se documenta en la información disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso
- Servicio conversacional multilingüe en Europa: el modelo cubre siete idiomas declarados y la cuantización se ha validado específicamente contra sangrado de caracteres CJK/cirílicos en 120 prompts europeos (`Euro-120`, 0/120 problemas), lo que lo hace adecuado para asistentes en inglés, finés, alemán, francés, italiano, checo y húngaro.
- Procesado documental con OCR integrado: el `mmproj` BF16 de Pixtral ha extraído 613 caracteres de forma limpia en 6.7 segundos, útil para digitalización de formularios y captura de texto en imágenes sin recurrir a un servicio externo.
- Razonamiento técnico y científico: la puntuación de 75.76 % en `GPQA-198`, en paridad con el modelo nativo de 54 GiB, lo hace apto para asistentes de dominio científico o de soporte técnico especializado.
- Generación de código en entornos donde el contexto multilingüe importa: el modelo logra 18/20 en `FI-Coder-20` y KLD de código de 0.0432, lo que permite asistencia de programación en proyectos donde se mezclan instrucciones en inglés con documentación en finés u otros idiomas europeos.
- Despliegue en workstations con 48 GiB de VRAM: al ocupar 43.11 GiB el archivo principal, una configuración de doble GPU RTX 5090 o doble RTX 3090/4090 puede ejecutar el modelo con visión y draft MTP sin recortar capas a memoria del sistema.
- Inferencia de alta velocidad con decodificación especulativa: con el `mtp` draft activado se alcanzan 144.6 tok/s en 2× RTX 5090, lo que permite integraciones de chat interactivo o pipelines de generación en batch con `n_parallel = 4`.
- Evaluación de métodos de cuantización en investigación: al publicar el preprint con DOI y código de evaluación comparativa (KLD, Kotus-200, GPQA-198, Ind80, FI-Coder-20, Euro-120), es un caso de uso directo para equipos que comparan técnicas de cuantización de MoE en modelos de más de 90B.

## Benchmarks y rendimiento

Mediciones realizadas por el autor con `llama-server b13709` en 2× RTX 5090, `-ts 24,24`, contexto de 32.768 tokens, `n_parallel = 4` y `mmproj` BF16. KLD medido con `llama-perplexity b13709` sobre 12 × 512 tokens contra los logits del modelo oficial MXFP4 nativo.

| Modelo | Tamaño | EN KLD ↓ | Code KLD ↓ | FI KLD ↓ | Kotus-200 ↑ | GPQA-198 ↑ | Ind80 ↑ | FI-Coder-20 ↑ | Euro-120 ↓ | Velocidad (sin MTP) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MXFP4 nativo oficial | 54.04 GiB | — | — | — | 65.00 % | 75.76 % | 81.25 % | 100.0 % | 0/120 | 122.9 tok/s |
| QuantWise v2 | 43.11 GiB | 0.0432 | 0.0470 | 0.0533 | 56.50 % | 75.25 % | 75.00 % | 100.0 % | 0/120 | 170.8 tok/s |
| QuantWise v4.1 Good (Option D) | 43.11 GiB | 0.0451 | 0.0432 | 0.0532 | 69.50 % | 75.76 % | 75.00 % | 90.0 % (18/20) | 0/120 | 169.6 tok/s |

Datos adicionales del autor: GPQA-198 con 24 respuestas vacías en v4.1 frente a 26 en el modelo nativo y 33 en v2. Con `mtp` activado se registran 144.6 tok/s en 2× RTX 5090. No se han publicado en la información disponible resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- VRAM estimada: 48 GiB para la vía de ejecución con GPU (archivo principal 43.11 GiB + visión 3.2 GiB + margen de contexto y KV cache); el `mtp` draft añade 4.8 GiB de disco si se carga.
- GPUs recomendadas: 2× RTX 5090 en reparto 24/24 GiB; 2× RTX 3090/4090 como alternativa; Apple Silicon Mac con 64 GiB o más de memoria unificada también soportado.
- No cabe en una GPU consumer de 24 GiB ni en una de 32 GiB; las configuraciones verificadas requieren reparto entre dos GPUs.
- Despliegue: `llama.cpp` sin modificar desde build b13709 (`llama-server` con `--mmproj`, `-ngl 99`, `-fa on` y `-c 32768`) y LM Studio.
- Latencia y throughput verificados: 169.6 tok/s sin MTP y 144.6 tok/s con el draft MTP en 2× RTX 5090; el modelo nativo de 54 GiB alcanza 122.9 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y tamaño | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (MXFP4 nativo) | 95.19B totales / 6.7B activos | no disponible | Mistral 5 Ecosystem Open Weight | MXFP4, 54.04 GiB + mmproj + mtp | Kotus-200 65.00 %; GPQA-198 75.76 %; FI-Coder-20 100 %; 122.9 tok/s | En Hugging Face bajo `mistralai/` |
| QuantWise v2 (GGUF) | 95.19B totales / 6.7B activos | no disponible | Mistral 5 Ecosystem Open Weight | GGUF, 43.11 GiB | Kotus-200 56.50 %; GPQA-198 75.25 %; FI-Coder-20 100 %; 170.8 tok/s | Release del mismo autor |
| QuantWise v4.1 Good (este) | 95.19B totales / 6.7B activos | 32.768 tokens (configuración de evaluación) | Mistral 5 Ecosystem Open Weight | GGUF, 43.11 GiB + mmproj 3.2 GiB + mtp 4.8 GiB | Kotus-200 69.50 %; GPQA-198 75.76 %; FI-Coder-20 90 %; 169.6 tok/s | Este repositorio |

No se dispone en la información proporcionada de comparativas con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias
- `FI-Coder-20` baja a 18/20 (90.0 %) frente a 20/20 del modelo nativo MXFP4 y de QuantWise v2, por lo que hay una pequeña regresión en código específico en finés.
- El KLD en inglés empeora ligeramente frente a QuantWise v2 (0.0451 frente a 0.0432, +4.3 %), aunque el autor la considera dentro de ~1 error estándar combinado.
- La información disponible no detalla sesgos conocidos del modelo base ni tasas de alucinación; conviene validar en el dominio objetivo antes de producción.
- La longitud máxima de contexto del modelo base no figura en la información disponible; la cifra de 32.768 tokens proviene de la configuración de benchmarks del autor.
- Requiere 48 GiB de VRAM o 64 GiB o más de memoria unificada en Apple Silicon, lo que excluye GPUs consumer de 24 GiB.
- Los resultados son del autor del release y de un único harness (`llama.cpp b13709` en 2× RTX 5090); no hay validación independiente publicada en la información disponible.
- La licencia es `mistral-5-ecosystem-open-weight-license` con archivo `LICENSE.md` separado: es obligatorio revisarla antes de uso comercial, ya que no es una licencia Apache o MIT.
- El campo `license: other` de los metadatos del Hub puede provocar que herramientas automáticas de cumplimiento bloqueen o marquen el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-28: es un release reciente sin adopción verificada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25700661
- Registro Zenodo: https://zenodo.org/record/25700661
