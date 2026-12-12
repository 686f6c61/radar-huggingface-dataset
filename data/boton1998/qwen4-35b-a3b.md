# Boton1998/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por la comunidad (autor Boton1998 en Hugging Face) bajo la arquitectura Qwen4, la generación posterior a Qwen3.8-Flash-Next. Combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un mezclador de expertos (MoE) de 256 expertos, de los que se activan 8 enrutados más 1 compartido. El modelo declara 35B de parámetros activos sobre un total nominal de 35B más 20B de embeddings n-gram y 2B de MTP, aunque el recuento real de pesos safetensors asciende a 56.823.261.843 parámetros (56,8B).

El modelo resuelve el problema de la inferencia eficiente en contextos largos y en flujos de trabajo agénticos de larga duración: su ventana nativa de 1.048.576 tokens, combinada con atención lineal y un presupuesto de atención dispersa de 512 bloques (2048 tokens), reduce drásticamente la huella de caché KV. Incorpora además embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo, y un módulo de predicción multi-token (MTP) para acelerar la generación.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, con licencia Apache 2.0 y compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. El pipeline declarado es image-text-to-text, por lo que cubre tanto texto como imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (según safetensors); nominal 35B + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno con su capa MoE asociada. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención es de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y el MoE cuenta con 256 expertos de dimensión intermedia 512. Incluye además un residual con compuertas de 4 ramas y rango de cuello de botella 256.

El entrenamiento declara dos fases: preentrenamiento y postentrenamiento, sin que la información disponible detalle el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Las innovaciones técnicas destacadas son los embeddings n-gram (10 millones de bigramas y trigramas inyectados en la capa 2), el módulo MTP de una capa entrenado con múltiples pasos (actualizado el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales) y la combinación de atención lineal con atención dispersa para reducir la caché KV en secuencias largas.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Codificación y tareas de desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según declara el autor.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples pasos e interacción con herramientas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo, con niveles de esfuerzo claramente separados.
- Decodificación especulativa mediante el módulo MTP para acelerar la generación.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información).
- Modo de pensamiento (etiquetas think): la model card menciona niveles de esfuerzo de razonamiento, lo que implica soporte de modo thinking.

## Casos de uso

- Agentes autónomos de larga duración: con 1.048.576 tokens de contexto nativo y atención lineal, el modelo puede mantener el estado de una tarea compleja durante horas sin agotar la caché KV, lo que lo hace adecuado para flujos de trabajo que requieren decenas de pasos encadenados.
- Análisis de repositorios completos: la ventana de un millón de tokens permite cargar bases de código extensas y documentación asociada en una sola pasada para tareas de revisión, refactorización o generación de pruebas.
- Desarrollo frontend asistido: el modelo declara capacidades específicas en frontend, 3D y desarrollo de videojuegos; se integraría en un IDE o pipeline de CI/CD para generar componentes, escenas o lógica de juego a partir de descripciones e imágenes de referencia.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, diagramas o maquetas junto con el texto circundante en tareas de digitalización y auditoría documental.
- Automatización de flujos de trabajo profesionales (Work360): el autor incluye un benchmark propio orientado a flujos industriales y profesionales, lo que sugiere uso en asistentes de productividad que ejecutan tareas de conocimiento con herramientas.
- Atención al cliente con contexto largo: la ventana de un millón de tokens permite arrastrar el historial completo de un cliente y su documentación sin truncamiento, reduciendo pérdidas de contexto en conversaciones multi-turno.
- Despliegue local autoalojado: con 3B de parámetros activos y soporte en vLLM, SGLang y TokenSpeed, es viable en infraestructura propia para equipos que necesitan privacidad de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en formato de texto en la información proporcionada. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno del autor) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numéricos en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el repo ocupa 113,7 GB en safetensors (probablemente en BF16), lo que exigiría del orden de 114 GB solo para pesos en precisión completa; con cuantización a 8 bits bajaría a unos 57 GB y a 4 bits a unos 28-30 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no disponible en la información. Por el tamaño del repo, se necesitan GPUs con 80 GB o más (A100 80GB, H100) para precisión completa; configuraciones multi-GPU para servir en producción.
- ¿Cabe en GPU de consumo? Con cuantización agresiva (4 bits) podría aproximarse a los 28-30 GB, lo que encajaría en una RTX 4090 de 24 GB solo con cuantizaciones más bajas o descarga parcial a CPU; no hay confirmación oficial.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según declara el autor. También existe servicio gestionado vía Qwen Cloud con el nombre de modelo `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles. El autor afirma que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face + Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre Qwen4-Max ni Qwen3.8-Flash-Next (parámetros, contexto, rendimiento o licencia) en la información proporcionada para establecer una comparativa cuantitativa. No se identifican otras alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinación: inherente a los modelos generativos; no se cuantifica en la información.
- Idiomas soportados: no declarados, lo que impide garantizar cobertura multilingüe en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del servicio Qwen Cloud si se usa la API gestionada.
- El recuento real de parámetros (56,8B) difiere del nominal declarado (35B + 20B n-gram + 2B MTP), lo que puede afectar a las estimaciones de memoria y a la planificación de infraestructura.
- El modelo es una publicación de la comunidad (autor Boton1998) con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados declarados.
- Los benchmarks se presentan solo como imagen sin valores numéricos en texto, lo que dificulta su verificación y comparación.
- El módulo MTP se actualizó el 2026/12/07; el autor afirma que la calidad no se ve afectada, pero no hay verificación externa.
- No se detallan los datos de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluación de riesgos de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/Boton1998/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (servicio): https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
