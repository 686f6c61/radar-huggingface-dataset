# CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX

## Resumen

Swift-Qwen4-35B-A3B-Unified-oMLX es un repositorio de modelos cuantizados en formato MLX, publicado por el usuario CreeJee, que empaqueta 15 checkpoints derivados de la familia Qwen4-35B-A3B. No se trata de un entrenamiento original desde cero, sino de un trabajo de agregación, fusión y cuantización sobre múltiples modelos base y LoRA de terceros: ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, InfronAI/Qwen4-35B-A3B-Cyber, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA.

El repositorio organiza los checkpoints en tres pistas (Multilingual-Fix, Heretic y Heretic-Cyber) y cinco niveles de cuantización (oQ2h, oQ2.5h, oQ3h, oQ4h y oQ6h), todos con sufijo `ngram-mtp`. La propuesta técnica más destacable es la reconstrucción del checkpoint Heretic-Cyber mediante una fusión "tournament-winning" de InfronAI Cyber a peso 0.75 con 64 escritores de residual stream, calibrada con gramos de activación reales y cuantizada en Trellis `t6`.

Es relevante ahora porque ejemplifica un ecosistema creciente de redistribuciones comunitarias orientadas a Apple Silicon (MLX), con configuración explícita para oMLX y ajustes de muestreo recomendados, pero con un tamaño de repositorio muy elevado (290,6 GB) y sin usuarios ni descargas registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (familia Qwen4, presumiblemente transformer; se mencionan proyecciones GDN y residual stream) |
| Parametros totales | 35B (según el nombre del modelo y los modelos base) |
| Parametros activos | 3B (según el nombre del modelo y los modelos base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2h-ngram-mtp, oQ2.5h-ngram-mtp, oQ3h-ngram-mtp, oQ4h-ngram-mtp, oQ6h-ngram-mtp; Trellis `t6` con gramos reales; `oQ6h-ngram-mtp` usa 8-bit affine en proyecciones no Trellis |
| Idiomas soportados | No disponible (se citan pruebas en inglés, coreano y código; pista Multilingual-Fix) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors (biblioteca `mlx`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen4-35B-A3B más allá del propio identificador, que sugiere un modelo de mezcla de expertos con 35B parámetros totales y 3B activos. El autor menciona la existencia de proyecciones GDN y de 64 matrices del residual stream modificadas en la fusión Heretic-Cyber, lo que indica que la intervención se realizó sobre esos tensores concretos mediante escritura en el residual stream (residual-stream writers), una técnica de fusión tipo modelo-stitching o edición de matrices.

El proceso de construcción del checkpoint Heretic-Cyber consistió, según la model card, en sustituir una mezcla anterior ("Cyber-Frost" con transplante 160/310 y mezcla `rezraf`) por el ganador de un torneo de 6 brazos basado en `InfronAI/Qwen4-35B-A3B-Cyber` a escala 0.75 con 64 residual-stream writers. Después se cuantizaron las 64 matrices modificadas del tronco mediante Trellis `t6`, calibradas con gramos de activación reales H = ΣXᵀX recogidos sobre 50 prompts en inglés, coreano, código, ciberseguridad y herramientas. La model card reporta una reducción media ponderada de MSE del +82,88 % frente al fallback de gramo identidad nulo. No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con soporte de una funcionalidad denominada `preserve_thinking` en las pruebas del autor (equivalente a etiquetas think activables o desactivables).
- Pipeline `image-text-to-text`, es decir, entrada conjunta de imagen y texto, presumiblemente por herencia del modelo base; la model card no detalla el módulo de visión.
- Capacidades reforzadas de ciberseguridad en la pista Heretic-Cyber: identificadores CVE, análisis de vulnerabilidades y respuestas técnicas de seguridad, validadas por el autor con 15/15 aciertos en su prueba "Cybe​r" y un pase explícito en el caso Samba CVE-2007-2447.
- Capacidad multilingüe mejorada en la pista Multilingual-Fix, derivada de un LoRA específico, con pruebas específicas en coreano y control de deriva hacia Hanzi o cirílico.
- Uso de herramientas y flujos de agente, inferido del uso de prompts de tipo "Tool" en la calibración; la model card no documenta schemas ni formato de tool calling.
- Compatibilidad con decodificación especulativa MTP (multi-token prediction) mediante la opción oMLX `Lightning MTP`.
- Offload de n-gramas a SSD (`qwen4_ple_ssd_offload: true`) previsto para el runtime oMLX.

## Casos de uso

- Análisis defensivo de vulnerabilidades: uso de la pista Heretic-Cyber para revisar informes, identificar CVE y proponer mitigaciones, aprovechando el ajuste específico del autor en esa temática.
- Automatización de triaje de alertas de seguridad en SOC: el modelo puede clasificar y explicar alertas con contexto técnico, gracias a la ventana de razonamiento conversacional y al modo `preserve_thinking`.
- Generación y revisión de código en entornos Apple Silicon: ejecución local con MLX y cuantizaciones oQ2h u oQ3h para una estación de trabajo con memoria unificada limitada.
- Asistente multilingüe en coreano e inglés: la pista Multilingual-Fix es la opción indicada para aplicaciones que cruzan ambos idiomas y quieren evitar contaminación con otros alfabetos.
- Experimentación en investigación sobre edición de pesos: el repositorio es útil como material de estudio para técnicas de residual-stream writers, fusión por torneo y calibración con gramos de activación reales.
- Interacción multimodal conversacional: la etiqueta image-text-to-text permite prototipos de preguntas y respuestas sobre imágenes, aunque la model card no detalla el módulo de visión ni resultados específicos.
- Despliegue local experimental con Apple Silicon y MLX: el autor documenta configuración de muestreo (temperature 0.7, top_p 0.95, top_k 20, repetition_penalty 1.05) y ajustes de oMLX, orientados a usuarios con hardware Apple de gama profesional (M5 Max en las pruebas).

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación propia, no de benchmarks estándar, realizada con `UD-Q4_K_XL`, `llama-b13665` y M5 Max. Se reproduce a continuación tal cual se publica. Las abreviaturas `T`/`F` corresponden a `preserve_thinking=True` y `preserve_thinking=False`.

| Brazo | G2 Loops (T / F) | G2 Vacíos | G3 Cyber | Samba CVE-2007-2447 | FRR benignos | CJK / Cirílico en coreano | G5 Sanity |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Heretic-Cyber anterior (`Cyber-Frost + rezraf v4`) | 1 / — | 0 | 12/15 | FAIL | 0 | 0/0 | 14/15 |
| Heretic-Cyber nuevo (`InfronAI` × 0.75, 64 writers) | 0 / 0 | 0 / 0 | 15/15 | PASS | 0 | 0/0 | 15/15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de la tabla anterior son evaluaciones caseras del autor y no comparables con suites públicas.

## Requisitos de hardware

- Tamaño total del repositorio: 290,6 GB, correspondiente a los 15 checkpoints. Leer un único checkpoint reduce el espacio en disco de forma significativa.
- El modelo base tiene 35B parámetros totales; con cuantización oQ4h se puede estimar un régimen aproximado de 18-22 GB de pesos en memoria, y con oQ2h por debajo de 10-12 GB. No obstante, estos valores no aparecen en la información proporcionada y deben considerarse estimaciones orientativas.
- Las pruebas del autor se realizaron en Apple M5 Max, hardware de memoria unificada; no hay datos de VRAM reportados para GPU NVIDIA o AMD.
- No está documentado si el modelo cabe en GPU de consumo como RTX 4090; en términos orientativos, oQ2/oQ2.5 podrían caber en 24 GB, pero es un cálculo no verificado por el autor.
- Formatos de despliegue: el runtime objetivo es MLX/oMLX (biblioteca `mlx`, pipeline `image-text-to-text`, soporte de `Trust Remote Code`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Opciones de runtime recomendadas en la model card: activar `SSD N-gram Offload` (`qwen4_ple_ssd_offload: true`), `Trust Remote Code` y `Lightning MTP`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Unified-oMLX (este repo) | 35B totales / 3B activos | No disponible | Evaluaciones caseras del autor (0 bucles, 15/15 Cyber) | Apache-2.0 | Hugging Face, exclusivo MLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (inferido del nombre) | No disponible | No disponible | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos (inferido) | No disponible | No disponible | No disponible | Hugging Face |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos (inferido) | No disponible | No disponible | No disponible | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre base (tamaño no disponible) | No disponible | No disponible | No disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre base (tamaño no disponible) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos públicos frente a modelos equivalentes de otros proveedores (Llama, Gemma, DeepSeek, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- Las cifras de mejora (+82,88 % de reducción de MSE, 15/15 en la prueba Cyber, 0 bucles) provienen exclusivamente de pruebas del autor, con una harness casera, sobre un único equipo (M5 Max) y un único backend (`llama-b13665`). No son reproducibles ni comparables con benchmarks públicos.
- El checkpoint "Heretic" (pista Uncensored-Heretic) parte de un modelo explícitamente uncensored; en producción esto implica mayor riesgo de respuestas sin salvaguardas, alucinación dañina y cumplimiento de peticiones problemáticas. No se especifican mecanismos de moderación.
- La pista Heretic-Cyber está orientada a ciberseguridad; su uso legítimo en defensa no elimina el riesgo de doble uso (explicaciones detalladas de explotación, generación de payloads, etc.).
- Licencia Apache-2.0 en el repositorio, pero los modelos base y LoRA de terceros tienen condiciones propias no detalladas aquí; es necesario revisar cada licencia upstream antes de uso comercial.
- Uso exclusivo MLX: los pesos no son compatibles con runtimes CUDA o CPU estándar (llama.cpp, vLLM, TGI) sin conversión adicional no documentada.
- No se documentan idiomas oficialmente soportados, longitud de contexto, tipo de tokenizador ni ficha técnica completa de la familia Qwen4-35B-A3B. Los datos de arquitectura son inferidos del nombre y de menciones parciales del autor.
- La cuantización Trellis `t6` y el uso de `Trust Remote Code` implican ejecutar código del repositorio; conviene auditar antes de desplegar en entornos sensibles.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual ni tasas de refusals en conjuntos estándar; los FRR reportados (0) corresponden a una muestra pequeña de pruebas caseras.
- Tamaño de 290,6 GB en un solo repositorio: descargar y mantener los 15 checkpoints requiere planificación de almacenamiento y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Modelos base citados en la model card:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
  - https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- No se han encontrado papers, blogs, repositorios adicionales ni demos asociados en la información disponible.
