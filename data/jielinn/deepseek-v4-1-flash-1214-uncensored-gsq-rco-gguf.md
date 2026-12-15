# Jielinn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, realizada por AtomicChat y redistribuida en Hugging Face por el usuario Jielinn. El modelo base, desarrollado por DeepSeek, es un modelo de mezcla de expertos (MoE) multimodal con capacidad de entrada de texto e imágenes, y esta variante se distribuye en tres builds de cuantización mixta de precisión (IQ1_M, IQ2_XXS y Q2_K-Fast) junto con un proyector de visión opcional en BF16 y un módulo de decodificación especulativa DSpark.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de gran escala (el repositorio ocupa 1160,1 GB en total, con builds individuales de entre 231,47 GB y 303,70 GB) sobre hardware de servidor mediante llama.cpp, con métricas de fidelidad frente al modelo de referencia (acuerdo top-1 y KL media) publicadas por el autor de la cuantización. La variante se etiqueta como "uncensored", lo que implica que se ha eliminado o reducido el filtrado de seguridad del modelo base, un aspecto crítico para su evaluación en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantización | IQ1_M, IQ2_XXS, Q2_K-Fast (GGUF); proyector de visión BF16; DSpark |
| Idiomas soportados | no disponible (el autor menciona texto multilingüe en sus mediciones) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build), mmproj BF16, DSpark |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura de mezcla de expertos (MoE) con soporte multimodal de entrada de imágenes y texto. Esta distribución es una cuantización GGUF de precisión mixta (GSQ-RCO) realizada por AtomicChat sobre los pesos originales del checkpoint de DeepSeek, sin que la información disponible detalle el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta distribución es el esquema de cuantización mixta GSQ-RCO, que produce tres builds con distintos compromisos entre tamaño en disco y fidelidad al modelo de referencia. El autor publica métricas de fidelidad medidas sobre 12 ventanas de 4096 tokens de texto multilingüe: acuerdo top-1 (frecuencia con la que ambos modelos predicen el mismo siguiente token) y KL media (divergencia entre distribuciones de tokens). Además, se ofrece un módulo DSpark de decodificación especulativa y un proyector de visión BF16 de 972 MB para entrada de imágenes.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala.
- Entrada multimodal de imágenes y texto (pipeline image-text-to-text), mediante el proyector de visión BF16 opcional.
- Decodificación especulativa mediante el módulo DSpark opcional.
- Ejecución local con llama.cpp (`llama-server`), incluyendo soporte de plantillas Jinja (`--jinja`) y atención flash (`-fa on`).
- Variante "uncensored": el filtrado de seguridad del modelo base ha sido eliminado o reducido.
- Capacidades multilingües mencionadas por el autor en las mediciones de fidelidad (texto multilingüe).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo MoE de gran escala en servidores con múltiples GPU: el autor probó el build IQ2_XXS en ocho GPU A100 de 80 GB, lo que permite ejecutar el modelo en infraestructura propia sin depender de API externas.
- Inferencia multimodal con entrada de imágenes: descargando el proyector de visión BF16 (972 MB) y añadiendo `--mmproj` a `llama-server`, el modelo puede procesar prompts de imagen y texto, útil para análisis de documentos escaneados o descripción de imágenes en entornos con requisitos de privacidad.
- Evaluación de cuantizaciones de precisión mixta: las métricas publicadas (acuerdo top-1 y KL media) permiten a investigadores comparar el impacto de IQ1_M (81,957% top-1, KL 0,308283), IQ2_XXS (85,202%, KL 0,213498) y Q2_K-Fast (89,611%, KL 0,101363) frente al modelo de referencia.
- Generación de texto multilingüe con contexto moderado: el ejemplo de ejecución usa `-c 8192`, adecuado para tareas de resumen, traducción o generación de documentos de hasta 8192 tokens.
- Aceleración de inferencia con decodificación especulativa: integrando el módulo DSpark en llama.cpp se puede reducir la latencia de generación en entornos de producción.
- Investigación sobre modelos sin filtrado de seguridad: la variante "uncensored" es relevante para estudios de alineación, red-teaming y análisis de comportamiento de modelos sin restricciones, con las advertencias legales y éticas correspondientes.
- Integración en pipelines de CI/CD o herramientas de desarrollo: mediante `llama-server` con interfaz HTTP local (`--host 127.0.0.1 --port 8956`), el modelo puede consumirse como servicio desde aplicaciones internas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al modelo de referencia Flash 1214, medidas sobre 12 ventanas de 4096 tokens de texto multilingüe:

| Build | Tamaño (7 shards) | Acuerdo top-1 | KL media |
|---|---:|---:|---:|
| IQ1_M | 231,47 GB | 81,957% | 0,308283 |
| IQ2_XXS | 248,99 GB | 85,202% | 0,213498 |
| Q2_K-Fast | 303,70 GB | 89,611% | 0,101363 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los builds ocupan entre 231,47 GB (IQ1_M) y 303,70 GB (Q2_K-Fast) en disco, por lo que la inferencia requiere memoria proporcional al tamaño del build más el contexto.
- GPU recomendadas: el autor probó el build IQ2_XXS en ocho GPU A100 de 80 GB (640 GB de VRAM agregada).
- GPU de consumo: no cabe en GPU de consumo (el build más pequeño, IQ1_M, ocupa 231,47 GB).
- Opciones de despliegue: llama.cpp (`llama-server`), con flags `-ngl 99 -fa on -c 8192 -np 1 --jinja`; Atomic Chat como aplicación de escritorio; descarga vía `hf download`.
- Latencia y throughput: no disponible en la información proporcionada.
- Nota: el proyector de visión BF16 (972 MB) y el módulo DSpark son descargas opcionales separadas; la generación de texto solo requiere los siete shards.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible (MoE) | no disponible | MIT | GGUF, 3 builds |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | no disponible (MoE) | no disponible | no disponible | GGUF |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (AtomicChat) | no disponible (MoE) | no disponible | no disponible | GGUF |
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | no disponible (MoE) | no disponible | no disponible | Checkpoint original |

La información disponible no incluye parámetros, contexto ni resultados de rendimiento de los modelos comparables, por lo que la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- Variante "uncensored": el filtrado de seguridad del modelo base ha sido eliminado o reducido, lo que incrementa el riesgo de generar contenido dañino, ilegal o inapropiado; no es adecuada para aplicaciones orientadas al público sin controles adicionales.
- Riesgo de alucinación: no cuantificado en la información disponible; al tratarse de un modelo de gran escala sin datos de benchmarks de tareas, no hay evidencia publicada sobre su tasa de alucinación.
- Fidelidad de cuantización: el build IQ1_M presenta un acuerdo top-1 del 81,957% y KL media de 0,308283 frente al modelo de referencia, lo que implica una degradación notable respecto a Q2_K-Fast (89,611% y 0,101363).
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el ejemplo de ejecución usa 8192 tokens. Los idiomas soportados no están listados, aunque el autor menciona texto multilingüe en las mediciones.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial, pero el modelo base y los pesos originales de DeepSeek pueden tener condiciones adicionales no reflejadas en la información disponible.
- Requisitos de hardware muy elevados: el build más pequeño ocupa 231,47 GB, lo que excluye su ejecución en GPU de consumo y limita su despliegue a servidores con múltiples GPU de 80 GB.
- El proyector de visión y el módulo DSpark son descargas separadas; las pruebas de imagen se realizaron sobre AD-MXFP4 y las pruebas GSQ-RCO cubrieron solo texto, según el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Jielinn/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint de DeepSeek (revisión): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repositorio de referencia AtomicChat (GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Variante Flash 1017 Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Layouts RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de Atomic Chat: https://x.com/atomic_chat_hq
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- API vía AIMLAPI: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums SHA-256: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Licencia MIT: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/LICENSE
