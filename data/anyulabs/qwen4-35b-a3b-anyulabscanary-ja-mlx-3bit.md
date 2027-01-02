# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit es un checkpoint experimental archivado derivado de Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs mediante post-entrenamiento con aprendizaje por refuerzo online continuo orientado a japones. El modelo emplea una arquitectura MoE (según las etiquetas qwen4_moe y moe) con 35.000 millones de parámetros en el núcleo, a los que se añade una capa Layer-2 N-gram de Per-Layer Embeddings (PLE) de aproximadamente 20.000 millones de parámetros adicionales. La longitud de contexto no está disponible en la información proporcionada.

El paquete está cuantizado a 3 bits con el esquema AnyuLabs-KLC (Kullback-Leibler Calibration), una cuantización MLX de precisión mixta con unas 3,99 bpw efectivas, pensada específicamente para Apple Silicon (Metal/MLX). El snapshot final `canary-20261213` acumula 3.273 pasos de RL online y 52.368 trayectorias on-policy. El repositorio figura como etiquetado `archived` y el autor indica que no se añadirán nuevos snapshots ni mantenimiento, sustituido por la línea Preview-JA1.0.

Es relevante como referencia histórica y de reproducibilidad para quien trabaje con post-entrenamiento en japonés sobre arquitecturas MoE y con cuantización de baja precisión en memoria unificada de Apple. Sin embargo, para uso productivo el propio autor recomienda los canales activos (Edition1.0 BF16, Mainline MLX-3bit o Preview-JA1.0).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetas qwen4_moe, moe); con capa PLE (Per-Layer Embeddings) Layer-2 N-gram de ~20.000 millones de parámetros |
| Parametros totales | 35.000 millones en el núcleo más ~20.000 millones de PLE (~55.000 millones en total según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (esquema AnyuLabs-KLC, ~3,99 bpw efectivas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 6 shards: `model-00001-of-00006.safetensors` a `model-00006-of-00006.safetensors`) |

Datos adicionales del paquete: tamaño del repositorio de 27,7 GB; tamaño de la distribución de pesos de 25,85 GiB; biblioteca `mlx` / `mlx-lm`; modalidad exclusivamente de generación de texto (sin codificador visual); PLE integrada en los shards, por lo que no requiere archivo `--ple` separado.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, una arquitectura Mixture of Experts con 35.000 millones de parámetros en el núcleo. La model card describe además una capa Layer-2 N-gram PLE (Per-Layer Embeddings) de aproximadamente 20.000 millones de parámetros, lo que eleva el tamaño conjunto en BF16 a unos 106 GiB. No se detalla en la información disponible el número de expertos, la dimensión oculta ni el ratio de activación, por lo que el dato de parámetros activos queda como no disponible.

El post-entrenamiento se realizó con una tubería de RL online continuo dentro de AnyuSDK, acumulando 3.273 pasos y 52.368 trayectorias on-policy desde el modelo base. El snapshot final es `canary-20261213`. La cuantización se aplica con AnyuLabs-KLC (Kullback-Leibler Calibration), que preserva la precisión de las rutas de inferencia críticas frente a una cuantización uniforme a 3 bits. El autor indica también que la PLE queda embebida en los shards de pesos, a diferencia de la variante GGUF, que requiere un archivo `--ple` independiente.

## Capacidades

- Generación de texto en japonés como idioma principal declarado.
- Conversación multi-turno (etiqueta `conversational`).
- Generación y asistencia de código (etiqueta `coding`).
- Uso de herramientas / function calling (etiqueta `tool-use`).
- Razonamiento de varios pasos orientado a tareas de código y matemáticas, según los validadores internos de código, matemáticas y formato del autor.
- Capacidad de razonamiento con etiquetas think: no se especifica en la información disponible si este paquete MLX 3-bit activa un modo de pensamiento explícito.
- Visión e imagen: no soportada. El paquete es solo texto; para imagen hay que usar la variante GGUF con `--mmproj` o la versión BF16.
- Audio: no disponible.

## Casos de uso

- Reproducción de experimentos de RL online en japonés: el repositorio conserva el tag `canary-20261213` y las discusiones originales, lo que permite reproducir las métricas de validación internas sobre un mismo checkpoint.
- Evaluación de cuantización 3-bit en Apple Silicon: comparar la calidad del esquema KLC (~3,99 bpw) contra la versión GGUF o BF16 del mismo modelo en tareas de generación y código en japonés.
- Asistente conversacional en japonés sobre equipos con memoria unificada de 48 GB o más, aprovechando la ventana de contexto de la arquitectura base (longitud exacta no disponible).
- Generación de código asistida en japonés con integración de tool calling dentro de flujos locales de `mlx-lm`, en escenarios donde no se quiera depender de servicios en la nube.
- Banco de pruebas de prompts y validadores para agentes de varios pasos: los validadores internos del autor cubren código, matemáticas, formato y retención de estado multi-turno.
- Referencia de linaje para modelos derivados: al estar archivado, sirve como base documentada para estudios de deriva de calidad tras RL prolongado, comparando el intervalo inicial (paso 1–212) con el final (paso 3.074–3.273).
- Investigación sobre arquitecturas MoE con Per-Layer Embeddings: el paquete permite examinar cómo se comporta la PLE cuando está embebida en shards frente al enfoque separado de GGUF.
- No está previsto para producción, sanidad, legal, finanzas ni ejecución automatizada sin supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas de validación internas del bucle de RL, no comparables con leaderboards públicos:

| Intervalo de entrenamiento | Trayectorias acumuladas | Índice de mezcla de caracteres no japoneses | Tasa de validación de código, matemáticas y formato | Retención de estado multi-turno | Cumplimiento de criterios de seguridad objetivos |
|---|---:|---:|---:|---:|---:|
| Inicial (paso 1–212) | 3.392 | no disponible | 94,6% | 90,5% | 99,9% |
| Medio, tras ampliar la base (paso 1.244–1.715) | 27.440 | 67,4 (valor de referencia) | 97,0% (+2,4 pt) | 92,0% (+1,5 pt) | 100,0% |
| Final, últimos 200 pasos (paso 3.074–3.273) | 52.368 | 13,6 (-79,8% frente a la referencia) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada: 48 GB o más recomendados en Apple Silicon para incluir KV cache, búferes de ejecución y sistema operativo.
- 36 GB de memoria unificada: viable solo para contextos cortos o medios; el límite por defecto de Metal Wired Memory (~27 GiB) queda demasiado ajustado con un paquete de 25,85 GiB, por lo que se recomienda cerrar aplicaciones en segundo plano.
- 32 GB de memoria unificada: no recomendado; el límite por defecto de Metal Wired Memory (~21–24 GiB) se supera solo con los pesos.
- Alternativa para 32 GB: variante GGUF Canary-JA con cuantización IQ2_XS y PLE en CPU.
- GPU: solo Apple Silicon (Metal/MLX). No hay soporte documentado para CUDA en este repositorio.
- Opciones de despliegue: `mlx-lm` para el paquete MLX; GGUF (llama.cpp/Ollama) solo a través de la variante GGUF hermana.
- Latencia y throughput: no disponibles.
- Tamaño en disco: 25,85 GiB de pesos; 27,7 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit (este) | ~35B núcleo + ~20B PLE | no disponible | Métricas internas de RL (no benchmarks públicos) | apache-2.0 | Archivado, descargas disponibles |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | ~35B núcleo + ~20B PLE | no disponible | no disponible | apache-2.0 | Activo, mainline |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | ~35B núcleo + ~20B PLE | no disponible | no disponible | apache-2.0 | Activo, mainline |
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | ~35B núcleo + ~20B PLE | no disponible | no disponible | apache-2.0 | Archivado, con PLE separada y mmproj |
| Qwen/Qwen4-35B-A3B (base) | ~35B núcleo + ~20B PLE | no disponible | no disponible | no disponible en la información proporcionada | Activo |

No hay datos públicos de benchmarks ni de contexto que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo **archivado**: el autor ha cerrado el track Canary y no añadirá nuevos snapshots ni mantenimiento. Para uso nuevo se recomienda pioneros como Preview-JA1.0 o Edition1.0 BF16.
- Uso previsto experimental y de evaluación. El autor pide expresamente no desplegarlo en producción, en ámbitos sanitarios, legales, financieros o críticos para la seguridad, ni en sistemas automatizados sin revisión humana.
- Riesgo de alucinación en el código, el contenido y la información: la model card lo cita de forma explícita y lo excluye de garantías.
- Idioma: solo se declara japonés; no hay garantías de calidad en castellano ni en otros idiomas.
- Modo texto únicamente: no incluye codificador visual; no se puede usar para imagen en este formato.
- Cuantización 3-bit: aunque KLC protege rutas críticas, hay degradación frente a BF16 y no se han publicado comparativas de calidad.
- Restricciones de licencia: Apache 2.0. Las advertencias de alto riesgo y la ausencia de garantías son recomendaciones técnicas del autor, no una restricción adicional de campos de uso bajo la licencia.
- Datos no disponibles: parámetros activos, longitud de contexto, número de expertos, benchmarks públicos y rendimiento de throughput/latencia.
- Se ha publicado con 204 descargas y 0 "likes", sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Preview-JA1.0-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- Canary-JA-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary-KO-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Preview-JA1.0-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Preview-JA1.0-MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Preview-JA1.0-MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Preview-JA1.0-MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
- Colección Preview Spins: https://huggingface.co/collections/AnyuLabs/qwen4-35b-a3b-anyulabs-preview-spins-6b302a840999d687a0243d63
- Perfil de AnyuLabs: https://huggingface.co/AnyuLabs
