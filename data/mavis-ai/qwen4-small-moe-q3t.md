# mavis-ai/Qwen4-Small-MoE-Q3T

## Resumen

mavis-ai/Qwen4-Small-MoE-Q3T es una cuantizacion data-free del modelo multimodal Qwen4-35B-A3B, desarrollada por mavis-ai para su plataforma R.E.V.I.S. (Cognitive OS local para IA multiagente en Mac). El modelo base, del equipo Qwen, es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para entrada de texto, imagenes y video, con una longitud de contexto nativa de 1.048.576 tokens. Esta version cuantizada reduce los pesos a un formato Q3T propietario (expertos en trellis de 3 bits, resto de lineales en 8 bits) para ejecutarse en silicio Apple.

La relevancia de esta ficha radica en su caracter atipico: no es un modelo autonomo ni un fine-tune, sino un artefacto de despliegue altamente especializado. Requiere un repositorio auxiliar obligatorio (la tabla de embeddings n-gram de 20.000 millones de parametros, distribuida aparte) y solo funciona en el motor de inferencia propietario de R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior. No es compatible con mlx-lm, transformers ni vLLM.

El paquete incluye un drafter MTP (Multi-Token Prediction) para decodificacion especulativa, lo que acelera la generacion en hardware Apple. Con 930 descargas y licencia Apache 2.0, esta pensado para usuarios del ecosistema R.E.V.I.S. que necesiten un modelo multimodal de gran contexto en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de MoE) |
| Parametros totales | 35.000 millones (modelo base); 12.173.285.267 en los safetensors de este repo |
| Parametros activos | 3.000 millones (8 de 256 expertos enrutados + 1 experto compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativa del modelo base) |
| Tipos de cuantizacion | Q3T: expertos enrutados en trellis de 3 bits; resto de lineales en 8 bits afines (grupo 64); router, gates, normas y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis-coded para expertos), con config.json, tokenizer tiktoken y ficheros de politica de cuantizacion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 capas: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 de Qwen Sparse Attention, cada una seguida de una capa de mezcla de expertos. Cuenta con 256 expertos enrutados (8 activos por token) mas un experto compartido, tamano de experto intermedio 512, hidden size 2048 y vocabulario de 248.320 tokens. Ademas incorpora una tabla de embeddings n-gram de 20.000 millones de parametros (bigramas y trigramas, leida en la capa 2, con 160.003.584 filas de 128 valores) y un modulo MTP de 2.000 millones de parametros para decodificacion especulativa.

Esta version Q3T es una cuantizacion sin datos de calibracion (data-free): los expertos enrutados se almacenan como tensores trellis de 3 bits que requieren un kernel de decodificacion especifico, mientras que los 416 lineales restantes (incluidos embeddings y LM head) usan cuantizacion afín de 8 bits con grupo 64 y reajuste de escala y sesgo por minimos cuadrados. No se aplico ningun tipo de entrenamiento ni ajuste fino; es una derivacion directa del checkpoint BF16 oficial (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). La tabla n-gram no esta incluida y debe descargarse por separado.

## Capacidades

- Generacion de texto multimodal: acepta texto, imagenes y video como entrada (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de contexto ultralargo: hasta 1.048.576 tokens nativos.
- Decodificacion especulativa mediante el drafter MTP incluido (`Qwen4-35B-A3B-Draft-Q8` + `ProposalHead`), que acelera la inferencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: orientado explicitamente a IA multiagente dentro de R.E.V.I.S.
- Capacidades multilingues: no disponible.
- Cache KV en 8 bits en tiempo de ejecucion.

## Casos de uso

- Asistentes multiagente locales en Mac: el modelo esta disenado para R.E.V.I.R.S. como motor cognitivo de agentes que coordinan tareas, aprovechando su contexto de 1M de tokens para mantener estado de conversacion extenso.
- Analisis de documentos largos con imagenes: la ventana de contexto permite procesar manuales, informes o contratos de cientos de paginas junto con sus figuras en una sola pasada.
- Procesamiento de video y transcripcion visual: al aceptar video como entrada, sirve para resumir o extraer informacion de grabaciones dentro de flujos locales.
- Generacion de codigo en local: para desarrolladores que trabajan en Mac y necesitan un asistente de codigo sin enviar datos a la nube, con la ventaja de privacidad que ofrece el despliegue 100% local.
- Investigacion y prototipado de IA multimodal: util para experimentar con modelos MoE de gran contexto en hardware Apple sin infraestructura de servidor.
- Automatizacion de flujos documentales sensibles: al ejecutarse integramente en local, es adecuado para entornos con requisitos de confidencialidad donde no se permite la inferencia en la nube.
- Evaluacion de tecnicas de cuantizacion extrema: el formato Q3T con expertos trellis de 3 bits constituye un caso de estudio para investigadores interesados en compresion de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla NGram de 8 bits, pero no incluye los valores numericos.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos del modelo ocupan 16,17 GB (15,1 GiB); el repositorio completo pesa 18,3 GB. La tabla n-gram obligatoria anade 23,04 GB (8 bits) o 40,96 GB (BF16).
- Hardware objetivo: Apple silicon (Mac), con macOS 27 o posterior.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Motor de inferencia: exclusivamente R.E.V.I.S. v1.3.5 o superior, cuyo motor integrado proporciona los kernels de decodificacion trellis.
- Latencia y throughput: no disponibles; la model card solo indica que se midieron cifras de velocidad con la tabla de 8 bits, sin publicar valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q3T | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en Apple silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato propietario y la dependencia de un motor cerrado, a cambio de un menor uso de memoria en Apple silicon.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.5+ y macOS 27+.
- Dependencia externa obligatoria: sin la tabla n-gram (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) colocada junto al directorio, la carga se rechaza con el codigo `unsupportedProfile`.
- La tabla n-gram no puede colocarse dentro del directorio del modelo; debe estar en una carpeta hermana.
- No es un fine-tune: hereda integramente los sesgos y riesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion de 3 bits en expertos puede degradar la calidad frente al BF16 original.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero mavis-ai no reclama propiedad sobre el modelo; los derechos subyacentes son del equipo Qwen.
- Al ser una cuantizacion data-free sin calibracion, la fidelidad respecto al original no esta verificada con metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NGram 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla NGram BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter): https://x.com/mavis_ai_jp
