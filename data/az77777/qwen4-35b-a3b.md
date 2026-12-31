# AZ77777/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el usuario AZ77777 en Hugging Face, etiquetado con pipeline `image-text-to-text`. La model card lo presenta como parte de la serie abierta Qwen4, construida sobre un diseño híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) combinado con Mixture of Experts: 35B de parámetros con 3B activos, más 20B de embeddings de n-gram y 2B de módulo de predicción multi-token (MTP).

La pieza más relevante del diseño es su ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida, gracias a la atención lineal y al presupuesto de 2048 tokens de la atención dispersa. Está orientado a cargas agenticas de largo horizonte, desarrollo frontend, modelado 3D y generación de código, y exporta pesos en safetensors con licencia Apache 2.0, lo que permite uso comercial.

Ahora bien, el repo de Hugging Face muestra 0 descargas y 0 likes, los metadatos del Hub reflejan 56.823.261.843 parámetros totales (coherente con 35B + 20B n-gram + 2B MTP) y un tamaño de 113,7 GB. La model card no incluye datos verificables de idiomas, cuantizaciones ni resultados numéricos de benchmarks en texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE + n-gram embeddings + MTP + codificador de visión |
| Parámetros totales | 35B (lenguaje) + 20B (n-gram embedding) + 2B (MTP); 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3B (8 expertos enrutados de 256 + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, vLLM, SGLang, TokenSpeed) |

Datos estructurales adicionales de la model card: dimensión oculta 2048, 40 capas, layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, vocabulario y salida LM de 248.320 (con padding), 10.000.000 de embeddings de bigramas/trigramas en la capa 2, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimensión 256, RoPE 64, indexador MQA con 4 cabezas de consulta y 1 compartida, dimensión 128, presupuesto de 512 bloques o 2048 tokens), 256 expertos con dimensión intermedia 512, Gated Residual con 4 ramas y rango de cuello de botella 256, y 1 capa MTP entrenada en varios pasos.

## Arquitectura y entrenamiento

El bloque de atención alterna tres capas de Gated DeltaNet por cada capa de Qwen Sparse Attention, cada una seguida de una capa MoE. La Gated DeltaNet es un mecanismo de atención lineal recurrente que evita el crecimiento cuadrático de la caché KV, lo que explica la reducción de memoria en secuencias largas. La Qwen Sparse Attention selecciona un subconjunto fijo de bloques mediante un indexador MQA con 4 cabezas de consulta y una cabeza clave compartida, con un presupuesto de 512 bloques (2048 tokens), de modo que el coste por token en contextos de un millón de tokens permanece acotado. El MoE activa 9 de 256 expertos (8 enrutados más 1 compartido) con dimensión intermedia 512, lo que mantiene los 3B activos frente a los 35B totales. Sobre esa base se añaden 10 millones de embeddings de n-gram en la capa 2 —calidad de modelo sin coste de cómputo adicional, según el autor—, un Gated Residual de 4 ramas con rango 256 y un módulo MTP de 1 capa para decodificación especulativa y aceleración de la generación.

El modelo se distribuye como modelo preentrenado y postentrenado. El autor indica una actualización del 7 de diciembre de 2026: el módulo MTP se revisó para mejorar la velocidad de generación sin modificar los pesos del modelo principal, con el objetivo de no alterar la calidad de salida. No se detallan en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otra técnica de alineamiento concreta. Tampoco se describe el entrenamiento del codificador de visión más allá de su presencia en la arquitectura.

## Capacidades

- Generación de texto multiturno y razonamiento de largo horizonte, con más de 1M de tokens de contexto nativo.
- Razonamiento visual (image-text-to-text): el modelo incluye codificador de visión y procesa entradas de imagen y texto.
- Generación de código con foco declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidad agentica de múltiples pasos y tareas prolongadas, con menos rondas de interacción y razonamiento más conciso por ronda según el autor.
- Decodificación especulativa mediante el módulo MTP de 1 capa entrenado en varios pasos.
- Compatibilidad con frameworks de despliegue: Transformers, vLLM, SGLang y TokenSpeed; adaptador de API de chat/endpoints.
- Niveles de esfuerzo de razonamiento ("thinking") claramente separados y con menor coste de tokens entre niveles.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la model card, aunque el servicio gestionado Qwen Cloud cita herramientas integradas de forma oficial.

## Casos de uso

- Mantenimiento de repositorios de software de gran tamaño: el contexto de 1.048.576 tokens permite cargar monorepos o suites de pruebas completas sin trocear en trozos independientes, y el MoE de 3B activos mantiene el coste por token bajo en sesiones largas.
- Agentes autónomos de flujo de trabajo: el diseño apunta a tareas de largo horizonte con menos rondas de interacción; encaja en automatizaciones que encadenan lectura de documentos, edición de ficheros y verificación, donde cada ronda adicional multiplica el coste.
- Desarrollo frontend y prototipado visual asistido: al aceptar imagen y texto, el modelo puede recibir capturas o mockups y generar componentes HTML/CSS/JS, revisar regresiones visuales o comparar capturas antes y después de un cambio.
- Documentación técnica y análisis de manuales extensos con figuras: el codificador de visión permite extraer datos de diagramas, tablas e ilustraciones de manuales de productos industriales dentro de una única ventana de contexto.
- Modelado 3D y desarrollo de juegos asistidos por herramientas: el autor destaca mejoras en entregables visuales y creativos con software profesional, caso aplicable a la generación de scripts de escena o de materialización de assets.
- Búsqueda y recuperación sobre corpus largos: con caché KV reducida por la atención lineal, es viable mantener conversaciones de atención al cliente o soporte técnico con historiales de cientos de miles de tokens sin incurrir en el coste cuadrático habitual.
- Generación de código en CI/CD: el formato safetensors con soporte en vLLM, SGLang y TokenSpeed permite servir el modelo detrás de un endpoint compatible y consumirlo desde pipelines para revisión de código, generación de pruebas o triaje de fallos.

## Benchmarks y rendimiento

La model card referencia una imagen con puntuaciones (`score.png`) y cita fuentes de terceros, pero no presenta cifras en texto, por lo que no se pueden reproducir números de forma verificable en esta ficha.

| Benchmark | Fuente citada | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | No disponible en texto |
| FrontierCode-AA 2.0 | Artificial Analysis | No disponible en texto |
| AA-Briefcase v1.1 | Artificial Analysis | No disponible en texto |
| AutomationBench-AA | Artificial Analysis | No disponible en texto |
| APEX-Agents v1.1 | Leaderboard de Mercor | No disponible en texto |
| Work360 | Benchmark interno del autor | No disponible en texto |
| ChartoGraphy (min_pixels 4096×32×32) | Autor | No disponible en texto |

No se han publicado resultados numéricos de benchmarks en el texto disponible, ni de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible como dato del autor, y no es posible calcularla con exactitud sin conocer las cuantizaciones publicadas. A título orientativo por tamaño de pesos, los 113,7 GB del repositorio en safetensors implican por encima de 128 GB en fp16/BF16 para el conjunto de pesos; las cifras de fp8, int8 o 4 bits no aparecen en la información.
- GPU recomendadas: el autor no indica GPU concretas. Los textos de despliegue mencionan SGLang, vLLM y TokenSpeed para cargas de producción y alto throughput, lo que en la práctica implica aceleradores de centro de datos con memoria suficiente para los pesos más la caché de activaciones.
- Cabe en GPU de consumo: no hay datos sobre cuantizaciones GGUF ni sobre despliegue en RTX 4090 u otras tarjetas de consumo; la memoria requerida según el repo (113,7 GB) excede la memoria típica de una tarjeta única de consumo.
- Opciones de despliegue: Hugging Face Transformers (formato nativo), vLLM, SGLang y TokenSpeed, además de la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`. No se menciona llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput: no disponibles en números. El autor afirma mejoras de velocidad tras actualizar el módulo MTP y que la eficiencia de inferencia varía significativamente entre frameworks, recomendando las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache 2.0 | Hugging Face (repo con 0 descargas, 0 likes) y API Qwen Cloud |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Citado en la model card como precedente comunitario de la arquitectura Qwen4 |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog oficial de Qwen, descrito como modelo ultra-disperso para agentes de largo horizonte |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No se han documentado en la información proporcionada |

No se dispone en la información suministrada de parámetros, contexto, resultados comparativos ni licencia de modelos alternativos concretos de la misma categoría (MoE de ~35B con activos de ~3B y contexto de un millón de tokens), por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El repositorio corresponde a un usuario de Hugging Face (AZ77777), no a una organización oficial de Qwen; la autoría real de los pesos no está verificada en la información disponible y conviene contrastarla con la distribución oficial.
- El repo marca 0 descargas y 0 likes, lo que indica que no hay validación comunitaria ni evidencia de uso en producción.
- El metadato del Hub (56.823.261.843 parámetros) no coincide con la nomenclatura comercial del nombre; parte de esa cifra procede de 20B de n-gram embeddings y 2B de MTP, lo que condiciona el tamaño real a almacenar (113,7 GB) frente a la cifra de 35B del nombre.
- No hay datos de benchmarks en texto: la tabla de rendimiento de la model card es una imagen, por lo que no es verificable ni auditable desde el repositorio en un entorno de integración continua o de revisión de código.
- No se documenta la longitud de contexto efectiva tras cuantización ni el impacto de la atención dispersa con presupuesto fijo de 2048 tokens en tareas de recuperación exacta dentro de secuencias muy largas.
- Sesgos y comportamiento en idiomas distintos del inglés: no documentados; el campo de idiomas del Hub figura como no disponible.
- El módulo MTP se actualizó el 7 de diciembre de 2026; cualquier comparación de velocidad debe hacer explícita la revisión del repositorio utilizada.
- En despliegue self-hosted, el autor advierte de que eficiencia y throughput varían significativamente según el framework, y de que el uso de la API gestionada Qwen Cloud es la vía recomendada para no mantener infraestructura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero no hay información sobre términos de servicio de la API Qwen Cloud ni sobre datos de entrenamiento que pudieran arrastrar condiciones adicionales (por ejemplo, del codificador de visión).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZ77777/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado citado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
