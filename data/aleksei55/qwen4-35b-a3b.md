# Aleksei55/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `Aleksei55/Qwen4-35B-A3B`. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), además de una capa de mezcla de expertos (MoE) con 256 expertos. El modelo declara 35B de parámetros con 3B activados, más 20B de embeddings n-gram y 2B del módulo MTP; el recuento real de safetensors del repositorio asciende a 56.823.261.843 parámetros.

La propuesta central del modelo es la eficiencia en contextos largos: la model card anuncia una ventana nativa de 1.048.576 tokens con una huella de caché reducida gracias a la atención lineal y dispersa, junto con embeddings de bigramas y trigramas que buscan mejorar la calidad sin incrementar el coste computacional. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas multimodales de imagen a texto.

Es relevante ahora porque, de confirmarse los datos de la model card, ofrecería un contexto de un millón de tokens con solo 3B de parámetros activos por token, lo que lo situaría en una franja de coste de inferencia muy competitiva para despliegues autoalojados. No obstante, el repositorio no presenta descargas ni interacciones y la información disponible procede únicamente de la model card, por lo que los datos deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y MTP |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con dimensión oculta de 2048 y un layout repetido 10 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno con su capa MoE asociada. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La atención dispersa usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario es de 248.320 tokens (con padding) y los embeddings n-gram alcanzan los 10 millones de bigramas y trigramas en la capa 2. El módulo MTP consta de una capa entrenada con múltiples pasos y, según la actualización del 7 de diciembre de 2026, se revisó para mejorar la velocidad de generación sin alterar los pesos principales. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el volumen de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con distintos niveles de esfuerzo de pensamiento, que la model card describe como mejor separados entre sí.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multipaso y uso de herramientas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto nativo de 1.048.576 tokens para documentos y conversaciones extensas.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos: con un millón de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas transversales sin trocear el contenido, lo que reduce la pérdida de contexto entre módulos.
- Agentes autónomos de larga duración: su orientación a tareas de largo horizonte y su bajo número de parámetros activos (3B) permiten mantener sesiones agénticas prolongadas con un coste por paso contenido.
- Atención al cliente automatizada: la ventana de contexto permite conservar historiales multi-turno muy largos y documentación de producto en la misma sesión.
- Generación de código en producción: la compatibilidad con vLLM y SGLang facilita integrarlo en pipelines de CI/CD para revisión, generación de pruebas y refactorización.
- Procesamiento de documentos con imágenes: al aceptar entrada imagen-texto, puede extraer y razonar sobre tablas, gráficos y capturas dentro de flujos documentales.
- Desarrollo frontend y prototipado visual: la model card destaca su rendimiento en entregables visuales y creativos, útil para generar interfaces a partir de bocetos o capturas.
- Investigación sobre eficiencia: su combinación de atención lineal, atención dispersa y MoE lo convierte en un objeto de estudio para experimentos de inferencia en contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parámetros en safetensors implican aproximadamente 113,7 GB en precisión de 16 bits; en cuantización de 8 bits rondaría los 57 GB y en 4 bits unos 28-30 GB, sin contar caché KV ni codificador de visión.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue en 16 bits requeriría varias GPU de 80 GB (A100/H100) o una H200; en cuantización baja podría abordarse con una RTX 4090 de 24 GB solo si el peso efectivo se reduce por debajo de ese umbral, algo no confirmado.
- Cabe en GPU de consumo: no confirmado; dependerá de la cuantización disponible, que no se detalla.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles; la model card solo afirma mejoras de velocidad con el MTP actualizado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La información procede exclusivamente de la model card del autor; no hay descargas ni validación independiente en el repositorio.
- No se detallan los datos de entrenamiento, la composición del dataset ni los métodos de alineación, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera de los idiomas no especificados.
- La ventana de un millón de tokens es una cifra declarada; no hay mediciones independientes de degradación en contextos extremos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los componentes de terceros y del codificador de visión.
- El repositorio tiene 0 descargas y 0 likes, por lo que su madurez y soporte comunitario son inexistentes a fecha de la información.

## Enlaces

- Hugging Face: https://huggingface.co/Aleksei55/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
