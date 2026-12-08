# guangyou1/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es una distribución de cuantizaciones GGUF del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario guangyou1 y generada con la herramienta de cuantización de mradermacher. Se trata de una variante "abliterated" (también etiquetada como heretic, uncensored y decensored) de un modelo de 9.197 millones de parámetros construido sobre la arquitectura Qwen 3.5, orientado a razonamiento, matemáticas, STEM y uso de herramientas, con soporte multilingüe en inglés, chino, coreano, japonés, español y ruso.

El modelo surge de un proceso de destilación (distillation) a partir de DeepSeek, combinado con fases de SFT, RL y GSPO (una variante de optimización de política), según las etiquetas de la model card. El resultado es un modelo denso de aproximadamente 9B parámetros que conserva capacidades de razonamiento y function calling, pero con las capas de rechazo y alineación de seguridad reducidas mediante técnicas de abliteration. La licencia es Apache 2.0.

La relevancia práctica de esta ficha reside en que el repositorio contiene únicamente cuantizaciones GGUF con imatrix (ficheros i1-Q*), pensadas para inferencia local eficiente en llama.cpp y derivados, con tamaños que van desde 4,0 GB (i1-Q2_K) hasta 7,7 GB (i1-Q6_K). El repositorio completo ocupa 81,3 GB, lo que incluye todos los niveles de cuantización disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5 (según tags qwen3_5) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también se ofrecen quants estáticos en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9,2B parámetros con arquitectura Qwen 3.5, según las etiquetas del repositorio. Las etiquetas indican un pipeline de entrenamiento que incluye destilación desde DeepSeek, seguida de SFT (supervised fine-tuning) y RL con GSPO (Group Sequence Policy Optimization), además de la mención a MTP (multi-token prediction). No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La variante "heretic" o "abliterated" implica que se han aplicado técnicas de modificación de pesos para reducir la tendencia del modelo a rechazar peticiones, típicamente mediante la ortogonalización o ablación de direcciones de activación asociadas con el rechazo. El proceso de cuantización GGUF con imatrix (importance matrix) optimiza la asignación de precisión por tensor, mejorando la calidad de los quants de baja precisión respecto a los quants estáticos convencionales. La model card menciona además que se trata de un "vision model", con ficheros mmproj (si existen) en el repositorio estático de mradermacher, aunque no se confirma su disponibilidad en este repositorio.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de pensamiento extendido.
- Razonamiento matemático y STEM, reforzado por las fases de RL y GSPO del entrenamiento.
- Generación de código y soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso con integración de herramientas.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Posible capacidad de visión (la model card lo describe como vision model), aunque los ficheros mmproj no se confirman en este repositorio.
- Modo conversacional multi-turno.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones que el modelo base alineado.

## Casos de uso

- Razonamiento matemático y resolución de problemas STEM: el modelo puede emplearse para resolver problemas de matemáticas y ciencias paso a paso, aprovechando el entrenamiento con RL y GSPO para tareas de razonamiento estructurado.
- Generación de código en pipelines locales: con soporte de function calling, puede integrarse en herramientas de desarrollo que ejecuten llamadas a funciones y validen código generado en entornos de CI/CD.
- Agentes autónomos multi-paso: su capacidad de tool use y razonamiento multi-paso permite construir agentes que planifiquen, invoquen APIs y verifiquen resultados en flujos de trabajo automatizados.
- Asistencia conversacional multilingüe: al soportar seis idiomas, puede desplegarse en sistemas de atención al cliente o asistentes internos para usuarios en inglés, chino, coreano, japonés, español y ruso.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas con el modelo base alineado en entornos controlados.
- Inferencia local en hardware de consumo: las cuantizaciones i1-Q4_K_M (5,9 GB) e i1-Q5_K_M (6,7 GB) permiten ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Generación de contenido creativo sin restricciones: para aplicaciones de escritura creativa o roleplay donde se requiere menor censura, aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB (i1-Q2_K) hasta 7,7 GB (i1-Q6_K) para los pesos, más overhead de contexto KV cache (variable según longitud de contexto y batch).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para los quants mayores; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 8 GB o más para quants Q4/Q5; los quants Q6_K requieren 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con soporte GGUF), y servidores compatibles con endpoints (según tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF (este) | 9,2B | no disponible | Apache 2.0 | GGUF | Variante abliterated, quants imatrix |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (base) | 9,2B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen 3.5 9B (familia base) | ~9B | no disponible | no disponible | safetensors/GGUF | Arquitectura de referencia |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (estático) | 9,2B | no disponible | Apache 2.0 | GGUF | Quants estáticos de mradermacher |

## Limitaciones y advertencias

- Al ser una variante "abliterated" y "uncensored", el modelo tiene reducidas las capas de rechazo, lo que aumenta el riesgo de generar contenido dañino, ofensivo o ilegal; no es adecuado para aplicaciones de producción sin filtros externos.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o dominios especializados.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de desplegar en casos de contexto largo.
- Aunque soporta seis idiomas, el rendimiento relativo por idioma no está documentado; el español y el ruso podrían tener menor calidad que el inglés y el chino.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineación de seguridad puede implicar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- El repositorio contiene únicamente cuantizaciones GGUF; para fine-tuning o inferencia con transformers se requiere el modelo base en safetensors.
- No se confirma la disponibilidad de ficheros mmproj para visión en este repositorio; verificar en el repositorio estático antes de asumir capacidades multimodales.
- Los quants de menor precisión (Q2, Q3) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso práctico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/guangyou1/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Quants estáticos: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de quant (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
