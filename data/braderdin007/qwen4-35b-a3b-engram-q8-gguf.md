# braderdin007/qwen4-35b-a3b-engram-q8-gguf

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, desarrollado por Qwen (Alibaba) y publicado en abierto bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, lo que lo hace apto para inferencia local y autoalojada con requisitos de cómputo moderados. La ficha corresponde a una cuantización GGUF en Q8 publicada por el usuario braderdin007, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido, e incorpora embeddings de n-gramas (Engram) que añaden 20.000 millones de parámetros de calidad sin coste adicional de cómputo ni memoria de acelerador. El modelo ofrece una ventana de contexto nativa de 1.048.576 tokens y está orientado a tareas agénticas de largo horizonte, programación y flujos de trabajo de conocimiento sostenidos en el tiempo.

Esta cuantización Q8 en formato GGUF está pensada para ejecutarse con llama.cpp o Unsloth Desktop, e incluye soporte opcional de MTP (decodificación especulativa) integrado en cada cuantización para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B (más 20B de embeddings de n-gramas y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF Q8 (esta ficha); el modelo base admite otras cuantizaciones GGUF de Unsloth Dynamic v3.1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 48,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Qwen Sparse Attention usa 16 cabezas de consulta y 2 de KV con dimensión 256 y presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048, el vocabulario tiene 248.320 tokens (con relleno) y se añaden 10.000.000 de embeddings de n-gramas (bigramas y trigramas) en la capa 2. La capa MTP tiene 1 nivel y se entrenó con múltiples pasos.

El entrenamiento consta de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La innovación principal es el uso de n-gram embeddings (Engram) para mejorar la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador, junto con el diseño de atención híbrida que reduce drásticamente la huella de caché en secuencias largas y permite el contexto nativo de un millón de tokens.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento general.
- Programación, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de visión: el pipeline es image-text-to-text y el modelo incluye un codificador de visión.
- Soporte de razonamiento agéntico de largo horizonte y tareas multi-paso sostenidas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Modo de razonamiento con niveles de esfuerzo diferenciados (la model card menciona etiquetas think).
- Decodificación especulativa opcional mediante MTP integrado en las cuantizaciones.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el contexto nativo de 1.048.576 tokens permite mantener sesiones extensas con documentación, historial de conversación y ficheros de proyecto sin truncar, adecuado para asistentes de trabajo que deben recordar decisiones a lo largo de días.
- Generación de código en producción: el modelo está optimizado para programación y puede integrarse en pipelines de CI/CD para revisión automática, generación de parches o desarrollo de interfaces frontend con herramientas profesionales.
- Desarrollo de videojuegos y modelado 3D asistido: la model card destaca el rendimiento en entregables visuales y creativos con software profesional, útil para generar scripts, assets o configuración de escenas.
- Despliegue local autoalojado: con 3B parámetros activos y cuantización GGUF, se puede ejecutar en equipos de consumo mediante llama.cpp o Unsloth Desktop, lo que facilita entornos con requisitos de privacidad y sin conexión.
- Procesamiento de documentos largos con visión: al ser image-text-to-text, puede analizar capturas, diagramas o páginas escaneadas junto con texto extenso en flujos de extracción de información.
- Agentes multi-paso para automatización de tareas: la combinación de razonamiento agéntico de largo horizonte y menor número de rondas de interacción reduce el coste por tarea en orquestaciones complejas.
- Atención al cliente automatizada: la ventana de contexto de un millón de tokens permite gestionar conversaciones multi-turno con historial extenso y base de conocimiento adjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B están en proceso de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para la cuantización Q8: el repositorio ocupa 48,3 GB, por lo que la inferencia completa requiere aproximadamente 50 GB de memoria (VRAM o RAM según el backend).
- La model card indica que el offload de Engram a SSD reduce el uso de RAM/VRAM y que Unsloth Desktop permite ejecutar una cuantización de 3 bits en 18 GB de RAM; esta ficha Q8 es sustancialmente mayor.
- GPU recomendadas: no disponible de forma explícita; por el tamaño de la cuantización se necesitan aceleradores con 48 GB o más (A6000, A100 80 GB, H100) o bien descarga parcial a RAM/SSD.
- En GPU de consumo (RTX 4090 de 24 GB) la cuantización Q8 no cabe completa; sería necesario usar cuantizaciones menores (por ejemplo, 3-4 bits) o el mecanismo de offload de Engram.
- Opciones de despliegue: llama.cpp y Unsloth Desktop según la model card; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | GGUF Q8 en Hugging Face |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos alternativos de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no publica todavía resultados de benchmarks, por lo que el rendimiento real no está verificado de forma independiente.
- No se especifican los idiomas soportados ni la calidad multilingüe.
- No se detallan los datos de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos y riesgos de alucinación.
- La cuantización Q8 ocupa 48,3 GB y no cabe en GPU de consumo estándar; requiere hardware profesional o mecanismos de offload.
- El repositorio tiene 0 descargas y 0 likes, y está publicado por un usuario individual (braderdin007) a partir del modelo base de Qwen; conviene verificar la integridad de los pesos antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de Unsloth deben cumplir sus propias condiciones.
- El tamaño del repo (48,3 GB) y el uso de Engram con offload a SSD implican requisitos de almacenamiento y latencia de disco que pueden afectar al rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/braderdin007/qwen4-35b-a3b-engram-q8-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Discord de Unsloth: https://discord.gg/unsloth
