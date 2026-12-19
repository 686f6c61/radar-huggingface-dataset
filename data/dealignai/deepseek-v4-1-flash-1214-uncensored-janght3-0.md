# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0 es una cuantización mixta JANGHT del modelo DeepSeek-V4.1-Flash-1214-UNCENSORED, publicada por dealignai. Se trata de un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total, sin podar), con soporte nativo de contexto de 1M tokens, tool calling, razonamiento con modos de esfuerzo configurables y decodificación especulativa mediante el borrador DSpark MTP incluido.

La cuantización reduce el peso residente en memoria a 2,965 bits por peso (190,65 GiB para el núcleo más la torre de visión, más 3,92 GiB del borrador DSpark), lo que permite ejecutar el modelo en una máquina Apple Silicon de 256 GB, en 2× DGX Spark o en configuraciones de 2×/4× RTX PRO 6000. Las tablas Engram de n-gramas (189,13 GiB) se mantienen en SSD y se transmiten bajo demanda, de modo que el paquete completo en disco ocupa 383,69 GiB.

El modelo está orientado a desarrolladores e investigadores que necesitan un MoE grande con capacidades agénticas, visión, contexto largo y un nivel de censura reducido (variante abliterated), con una calibración de cuantización verificada frente al checkpoint sin cuantizar mediante KL divergence sobre conversaciones retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 40 capas × 384 expertos enrutados, más expertos compartidos), multimodal visión-lenguaje |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | JANGHT mixto: 2,965 bpw (JANGT 1–3 bit con rotación Hadamard-128 en gate/up; JANGH 2–4 bit con Hadamard-32 en down_proj; MXFP8 bit-exacto en atención, expertos compartidos, indexer/compressor y Engram; GPTQ q6/g64 en embeddings, lm_head, torre de visión y aligner; BF16 en patch embeddings, norms y biases) |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | safetensors (54 shards alineados a 16 KiB), librería mlx; runtime CUDA en jjang-ai/janght-cuda |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total, ninguno descartado en la cuantización). Incluye expertos compartidos, un indexer/compressor para atención de contexto largo, una torre de visión con aligner visión-lenguaje y tablas Engram de n-gramas para memoria de contexto extendida. El contexto nativo es de 1M tokens. El modelo soporta cuatro modos de razonamiento (off, low, high, max) y tool calling nativo.

La cuantización JANGHT v2 se recalibró sobre 1.558 trayectorias multidominio curadas (2,53M tokens y 78 imágenes multimodales) que cubren ciberseguridad ofensiva, ingeniería de software multilingüe, diseño frontend/UI, flujos agénticos de Terminal-Bench, matemáticas de competición, recuperación de contexto largo y visión-lenguaje en los cuatro modos de razonamiento. Cada uno de los 15.360 expertos y las 130 proyecciones de visión y aligner se capturaron con estadísticas de activación completas y se asignaron mediante programación dinámica KL por unidad. La calidad de la cuantización se evaluó con teacher forcing sobre 174 conversaciones retenidas disjuntas (228.380 tokens de asistente, 309.069 tokens puntuados, 16 imágenes VL en 8 dominios): en coding, KL medio 0,0158 y Top-1 del 96,22 %; en seguridad ofensiva y sistemas, KL medio 0,0279 y Top-1 del 93,80 %.

El paquete incluye un borrador especulativo DSpark MTP de 3 etapas (gu2/dn2, 3,92 GiB, con τ = 3,007 de aceptación respecto al fuente), que según el autor permite más de 100 tok/s en código.

## Capacidades

- Generación de texto y razonamiento con cuatro modos de esfuerzo configurables (off, low, high, max).
- Comprensión multimodal imagen-texto mediante torre de visión y aligner cuantizados en q6/g64 GPTQ.
- Tool calling y function calling nativo.
- Flujos agénticos multi-paso, con calibración específica en trayectorias de Terminal-Bench.
- Contexto nativo de 1M tokens con recuperación de contexto largo.
- Capacidades multilingües en inglés, chino, español, francés, ruso y tailandés.
- Decodificación especulativa integrada mediante el borrador DSpark MTP.
- Variante uncensored/abliterated con menor rechazo en dominios sensibles (según el autor, evaluada con HarmBench).
- Memoria de contexto extendida mediante tablas Engram de n-gramas transmitidas desde SSD.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos, documentación de producto y políticas sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores en varios lenguajes.
- Agentes autónomos de terminal y sistemas: la calibración incluye trayectorias agénticas de Terminal-Bench, por lo que es adecuado para tareas de shell, gestión de ficheros y depuración multi-paso.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas y documentos escaneados combinados con texto largo.
- Investigación en ciberseguridad ofensiva: la variante uncensored y la calibración en seguridad ofensiva lo hacen útil para análisis de vulnerabilidades y pruebas de penetración en entornos controlados.
- Asistencia matemática y razonamiento técnico: los modos de esfuerzo alto/max permiten activar cadenas de razonamiento más largas para problemas de competición o derivaciones complejas.
- Diseño frontend y UI: la calibración incluye diseño frontend/UI, por lo que puede generar componentes y maquetas a partir de descripciones e imágenes.
- Procesamiento multilingüe: cubre inglés, chino, español, francés, ruso y tailandés en un mismo modelo, útil para soporte y localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de calidad de cuantización (KL divergence frente al checkpoint sin cuantizar) sobre conversaciones retenidas, pero no resultados de benchmarks estándar como MMLU o HumanEval.

| Metrica de cuantizacion | Coding | Seguridad ofensiva y sistemas |
|---|---|---|
| Posiciones evaluadas | 56.123 | 73.115 |
| KL medio | 0,0158 | 0,0279 |
| KL mediana | 0,0001 | 0,0042 |
| KL P95 | 0,0805 | 0,1252 |
| Top-1 | 96,22 % | 93,80 % |
| Top-5 | 99,98 % | 99,96 % |
| ΔNLL | +0,0117 | +0,0209 |

## Requisitos de hardware

- VRAM/RAM residente: 194,57 GiB (208,91 GB) para el núcleo más el borrador DSpark, más la caché KV. Las tablas Engram (189,13 GiB) permanecen en SSD y se transmiten bajo demanda.
- Almacenamiento: 383,69 GiB (411,99 GB) en disco para el paquete completo; se recomienda SSD NVMe interno o Thunderbolt.
- GPU recomendadas: 2× DGX Spark (256 GB), 2× o 4× RTX PRO 6000, o 1× Apple Silicon de 256 GB (M5 Ultra / M3 Ultra).
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por el tamaño residente de ~195 GiB.
- Opciones de despliegue: librería MLX para Apple Silicon; runtime CUDA jjang-ai/janght-cuda para Blackwell/RTX PRO 6000 y DGX Spark.
- Rendimiento estimado: más de 100 tok/s en código según el autor, con el borrador DSpark MTP incluido (τ = 3,007).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Variante uncensored/abliterated: el modelo está modificado para reducir rechazos, lo que implica mayor riesgo de generar contenido dañino o inapropiado; requiere controles adicionales en producción.
- Riesgo de alucinación inherente a modelos de lenguaje grandes, especialmente en contexto muy largo.
- La cuantización a 2,965 bpw introduce pérdida frente al checkpoint sin cuantizar (KL medio de 0,0158 en coding y 0,0279 en seguridad ofensiva); en tareas de alta precisión puede ser insuficiente.
- Las tablas Engram dependen de streaming desde SSD; un almacenamiento lento degradará la latencia.
- Licencia dealignai-community-v0.3: es una licencia comunitaria con restricciones que deben revisarse antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- El modelo base es de terceros (DeepSeek); las obligaciones de la licencia original pueden aplicar en cascada.
- Soporte de idiomas limitado a seis (en, zh, es, fr, ru, th); el rendimiento en otros idiomas no está garantizado.
- Requiere hardware de gama muy alta (~195 GiB residentes); no es desplegable en estaciones de trabajo convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/DealignAI/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0 (URL proporcionada: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0)
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Runtime CUDA: https://github.com/jjang-ai/janght-cuda
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Sitio del autor: https://dealign.ai
- X/Twitter: https://x.com/dealignai
