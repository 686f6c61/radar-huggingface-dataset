# ExclusiveMovies/Qwen1.5-1.8B-Chat

## Resumen

Qwen1.5-1.8B-Chat es la variante conversacional de 1.800 millones de parámetros de la familia Qwen1.5, desarrollada por Alibaba Cloud (equipo Qwen). Se trata de un modelo transformer decoder-only preentrenado sobre una gran cantidad de datos y posteriormente alineado mediante supervisión fina (SFT) y optimización directa de preferencias (DPO). Qwen1.5 se concibe como la versión beta de Qwen2 e incorpora mejoras frente a la generación anterior: tokenizador adaptado a múltiples lenguajes y código, soporte estable de contexto de 32.000 tokens en todos los tamaños y eliminación de la dependencia de `trust_remote_code`.

El modelo resuelve tareas de generación de texto y conversación multi-turno en un tamaño reducido (1,8B parámetros, repositorio de 3,7 GB en safetensors), lo que lo hace apto para despliegue en GPU de consumo y entornos con recursos limitados. Es relevante porque ofrece una ventana de contexto de 32K en un modelo pequeño, algo poco habitual en esa escala, y porque su formato de pesos es compatible directamente con `transformers>=4.37.0`.

Esta ficha corresponde a la réplica publicada por el usuario ExclusiveMovies (`ExclusiveMovies/Qwen1.5-1.8B-Chat`), que reproduce los pesos originales de `Qwen/Qwen1.5-1.8B-Chat` bajo la licencia Tongyi Qianwen Research License Agreement. No consta ningún ajuste adicional por parte de ese usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen1.5, tipo `qwen2` en el Hub) |
| Parametros totales | 1.836.828.672 (1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (soporte estable declarado para todos los tamaños) |
| Tipos de cuantizacion | GPTQ-Int4, GPTQ-Int8, AWQ y GGUF (variantes oficiales de Qwen); pesos base en safetensors |
| Idiomas soportados | Inglés (etiqueta `en` en el Hub); la model card declara soporte multilingüe para base y chat |
| Licencia | Tongyi Qianwen Research License Agreement (no comercial; uso comercial requiere licencia de Alibaba Cloud) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,7 GB |
| Requisito de libreria | `transformers>=4.37.0` |

## Arquitectura y entrenamiento

Qwen1.5 emplea una arquitectura transformer decoder-only con activación SwiGLU, sesgo en las proyecciones QKV y atención de consultas agrupadas (GQA). La model card indica que la versión beta no incluye GQA (salvo en el modelo de 32B) ni la mezcla de atención de ventana deslizante y atención completa, que sí forman parte del diseño previsto de la serie. El tokenizador se ha mejorado para adaptarse a múltiples lenguajes naturales y código.

El entrenamiento consta de un preentrenamiento sobre una gran cantidad de datos no especificada en la información disponible, seguido de post-entrenamiento con supervisión fina (SFT) y optimización directa de preferencias (DPO). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros de RLHF/DPO más allá de la mención a SFT y DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones en inglés, con soporte multilingüe declarado por el autor de la serie.
- Generación de código y matemáticas: la model card no detalla métricas, pero la familia Qwen1.5 se presenta con mejoras de preferencia humana en modelos chat.
- Contexto largo de hasta 32.000 tokens, útil para documentos extensos y conversaciones con historial amplio.
- Formato de mensajes con roles `system`, `user` y `assistant`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo gestiona diálogos multi-turno con historial extenso gracias a sus 32.000 tokens de contexto, con un coste de inferencia bajo por su tamaño de 1,8B.
- Resumen y extracción de información de documentos largos: la ventana de 32K permite procesar informes o artículos completos en una sola pasada, algo poco frecuente en modelos de esta escala.
- Generación de código asistida en entornos de desarrollo: el tokenizador adaptado a código y el tamaño reducido permiten integrarlo en plugins de IDE o pipelines de revisión con latencia baja.
- Prototipado rápido de aplicaciones de chat: al no requerir `trust_remote_code` y ser compatible con `transformers>=4.37.0`, se integra con el ecosistema estándar sin código personalizado.
- Despliegue en GPU de consumo o en el borde: con cuantización GPTQ-Int4, AWQ o GGUF, el modelo cabe en tarjetas de gama media y en equipos con poca VRAM, útil para demos locales y pruebas offline.
- Generación de datos sintéticos y aumento de datasets en inglés: el modelo puede producir pares pregunta-respuesta o paráfrasis a gran escala con coste reducido.
- Evaluación comparativa de técnicas de cuantización: al existir variantes oficiales GPTQ-Int4, GPTQ-Int8, AWQ y GGUF, sirve como banco de pruebas para medir degradación de calidad frente a tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 6-8 GB de VRAM para contexto moderado.
- Con cuantización GPTQ-Int4 o AWQ: alrededor de 1-1,5 GB de pesos, apto para GPU de 4 GB o incluso inferencia en CPU con GGUF.
- GPU recomendadas: cualquier GPU con 8 GB o más para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño y solo tienen sentido en despliegues con muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en FP16 y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (>=4.37.0), vLLM, llama.cpp y Ollama mediante GGUF, TGI y servidores compatibles con la API de OpenAI a través de vLLM o TGI. Las variantes oficiales GPTQ y AWQ requieren backends como AutoGPTQ, AutoAWQ o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen1.5-1.8B-Chat (esta ficha) | 1,8B | 32.000 tokens | Tongyi Qianwen Research (no comercial) | Hugging Face, safetensors; variantes GPTQ/AWQ/GGUF |
| Qwen1.5-0.5B-Chat | 0,5B | 32.000 tokens | Tongyi Qianwen Research (no comercial) | Hugging Face |
| Qwen1.5-4B-Chat | 4B | 32.000 tokens | Tongyi Qianwen Research (no comercial) | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B IT | 2,6B | 8.000 tokens | Gemma Terms of Use | Hugging Face |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Licencia no comercial: la Tongyi Qianwen Research License Agreement (fecha de publicación 30 de noviembre de 2023) permite uso, reproducción y distribución solo con fines no comerciales; el uso comercial exige licencia de Alibaba Cloud.
- La redistribución obliga a entregar una copia del acuerdo y a conservar el aviso "Tongyi Qianwen is licensed under the Tongyi Qianwen RESEARCH LICENSE AGREEMENT, Copyright (c) Alibaba Cloud. All Rights Reserved.". El repositorio de ExclusiveMovies mantiene esta licencia y advierte de que su propia licencia no puede sustituirla.
- La model card original advierte de que la versión beta no incluye GQA (salvo en 32B) ni la mezcla de atención de ventana deslizante y completa, por lo que el rendimiento en contexto largo puede diferir del diseño final de la serie.
- Riesgo de code switching y casos de generación degradada: la model card recomienda usar los hiperparámetros de `generation_config.json`.
- El modelo se etiqueta como inglés (`en`); aunque la serie declara soporte multilingüe, no hay garantía de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Es un modelo de 1,8B parámetros: su capacidad de razonamiento complejo, matemáticas avanzadas y código de larga extensión es limitada en comparación con modelos de mayor tamaño.
- No se documenta soporte de tool calling, agentes ni visión, lo que restringe su uso en pipelines agénticos.
- El repositorio de ExclusiveMovies tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Qwen1.5-1.8B-Chat
- Repositorio original de Qwen: https://huggingface.co/Qwen/Qwen1.5-1.8B-Chat
- Licencia: https://huggingface.co/Qwen/Qwen1.5-1.8B-Chat/blob/main/LICENSE
- Blog de Qwen1.5: https://qwenlm.github.io/blog/qwen1.5/
- Repositorio GitHub: https://github.com/QwenLM/Qwen1.5
- Paper (Qwen Technical Report): https://arxiv.org/abs/2309.16609
