# aichatdiy/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una variante del modelo Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de visión perteneciente a la serie Qwen4 de Alibaba. Esta versión concreta, publicada por el usuario aichatdiy bajo licencia Apache 2.0, se distribuye como un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activados por token. El repositorio, creado el 5 de diciembre de 2026, no contiene pesos en el momento de la consulta (tamaño de 0,0 GB) y no registra descargas ni interacciones.

La relevancia técnica del modelo reside en su arquitectura híbrida: combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para lograr una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida. Incorpora además embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2) y una capa MTP (multi-token prediction) de 2.000 millones de parámetros, orientadas a decodificación especulativa y eficiencia en inferencia.

El sufijo "uncensored" sugiere que se trata de un ajuste o fine-tuning comunitario orientado a eliminar restricciones de alineamiento del modelo base, si bien la model card no documenta el proceso de modificación ni los datos empleados. Al no haber pesos publicados ni resultados de evaluación propios, la ficha se apoya en las especificaciones del modelo base Qwen4-35B-A3B que el autor reproduce en el README.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatibilidad declarada con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de 40 capas con un layout oculto de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, cada una intercalada con capas MoE. La dimensión oculta es de 2048, con 256 expertos de dimensión intermedia 512 y 8 expertos enrutados más 1 compartido activados por token. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimensión 128 y presupuesto de 512 bloques (2048 tokens). Incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario es de 248.320 tokens (con padding) y los embeddings de n-gramas alcanzan los 10 millones de entradas en la capa 2, lo que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. La capa MTP de 1 nivel, entrenada con múltiples pasos, habilita decodificación multi-token. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no especifica el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se documenta el proceso de "uncensoring" aplicado por el autor del repositorio.

## Capacidades

- Generación de texto y razonamiento de largo alcance gracias a la ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades de agente de horizonte largo: la model card destaca mejoras en tareas sostenidas de múltiples pasos y productividad profesional.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Modo de razonamiento con niveles de esfuerzo diferenciados y thinking más conciso (etiquetas think).
- Decodificación especulativa mediante capa MTP y embeddings de n-gramas.
- Compatibilidad con tool calling y function calling a través de motores de servicio como vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Asistentes de conocimiento de horizonte largo: el modelo puede mantener tareas de trabajo profesional que requieren contexto sostenido de cientos de miles de tokens, como análisis de documentación extensa o seguimiento de proyectos, gracias a su ventana nativa de 1M de tokens y su caché reducida.
- Desarrollo frontend asistido: generación y refactorización de código de interfaz con soporte de tool calling, integrable en pipelines de CI/CD mediante vLLM o SGLang para validación automática de componentes.
- Modelado 3D y desarrollo de videojuegos: la model card señala mejoras específicas en el uso de software profesional para entregables visuales y creativos, lo que lo hace adecuado para generar scripts de herramientas de modelado o lógica de juego.
- Automatización de flujos agénticos: con decodificación MTP y razonamiento multi-paso, puede orquestar tareas de automatización que requieren múltiples rondas de interacción con herramientas externas.
- Procesamiento de documentos escaneados y capturas: al ser image-text-to-text, puede extraer información de imágenes y combinarla con razonamiento sobre texto largo, útil en digitalización de archivos o auditoría documental.
- Investigación sobre alineamiento y modelos sin censura: al tratarse de una variante "uncensored", sirve para estudiar el comportamiento de modelos sin restricciones de alineamiento en entornos controlados de evaluación.
- Despliegue local autoalojado: con 3B parámetros activos y compatibilidad con SGLang, vLLM y TokenSpeed, es apto para servir en infraestructura propia con coste de cómputo contenido por token.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) sin tabla de valores numéricos. Las referencias citadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (procedentes de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 35B totales con 3B activos requiere cargar todos los pesos en memoria; en FP16 supondría del orden de 70 GB, aunque la cuantización reduciría esta cifra. El dato exacto no está documentado.
- GPU recomendadas: no disponible. La model card recomienda motores de servicio de alto rendimiento (SGLang, vLLM, TokenSpeed) para cargas de producción, lo que sugiere despliegue en GPU de centro de datos (A100, H100 o equivalentes).
- ¿Cabe en GPU de consumo? No disponible. El tamaño de 35B totales más 20B de embeddings n-gram y 2B de MTP hace improbable su ajuste en GPU de consumo sin cuantización agresiva, pero no se aportan datos.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. La model card incluye cookbooks y recetas para SGLang y vLLM.
- Latencia y throughput: no disponibles. La arquitectura está optimizada para eficiencia en secuencias largas (atención lineal y dispersa, caché reducida), pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Repositorio sin pesos (0,0 GB) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Pesos oficiales en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship de la serie Qwen4 |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento comparativo con otros modelos, por lo que no es posible establecer una comparación cuantitativa. El modelo base Qwen4-35B-A3B es la referencia directa más próxima.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamaño de 0,0 GB), por lo que el modelo no es descargable ni utilizable en el momento de la consulta.
- La variante "uncensored" no documenta el proceso de modificación ni los datos de ajuste, lo que impide evaluar su comportamiento real y sus sesgos.
- Riesgo elevado de alucinación y de contenido inapropiado al tratarse de un modelo sin alineamiento declarado; no se recomienda su uso en producción sin evaluación previa.
- No se documentan los idiomas soportados, lo que limita la planificación de despliegues multilingües.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos y de evaluación hace inviable su adopción en producción.
- Los benchmarks citados en la model card corresponden al modelo base y no a esta variante, por lo que no son representativos de su rendimiento.
- El contexto de 1M de tokens, aunque nativo, puede degradar la calidad en tareas de recuperación de información muy dispersa; no se aportan datos al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- TokenSpeed: https://lightseek.org/tokenspeed/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
