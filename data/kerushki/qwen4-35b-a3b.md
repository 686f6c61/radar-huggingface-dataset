# Kerushki/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo mixture-of-experts (MoE) publicado en Hugging Face bajo el identificador Kerushki/Qwen4-35B-A3B. El repositorio distribuye los pesos y ficheros de configuración en formato Transformers, compatibles con vLLM, SGLang y TokenSpeed, y se publica con licencia Apache 2.0. La arquitectura declarada combina atención lineal (Gated DeltaNet) y atención dispersa propia (Qwen Sparse Attention), con un módulo de predicción multi-token (MTP) y embeddings de n-gramas.

El modelo activa una fracción pequeña de sus parámetros por token: 35B totales con 3B activados, más 20B de embeddings de n-gramas y 2B de MTP. La ventana de contexto nativa declarada es de 1.048.576 tokens (1M), lo que lo sitúa en la categoría de modelos diseñados para tareas agénticas de largo horizonte y secuencias muy largas con huella de caché reducida. El repositorio ocupa 113,7 GB y los metadatos del Hub contabilizan 56.823.261.843 parámetros de pesos completos.

Su relevancia práctica estriba en la combinación de contexto de 1M tokens, activación dispersa (8 expertos enrutados más 1 compartido sobre 256), soporte de visión mediante codificador de imagen y compatibilidad con motores de servicio de alto rendimiento. No obstante, el repositorio no había recibido descargas ni likes en el momento del registro, y la model card no aporta cifras de benchmarks en forma de tabla, por lo que la evaluación independiente queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B principales (56.823.261.843 en metadatos del Hub), más 20B de embeddings de n-gramas y 2B de MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

Detalles adicionales de configuración declarados por el autor: dimensión oculta 2048; token embedding 248.320 (con padding); n-gram embedding de 10.000.000 entradas (bigramas y trigramas en la capa 2); 40 capas; disposición 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)); Gated DeltaNet con 32 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Qwen Sparse Attention con 16 cabezas Q y 2 KV, dimensión de cabeza 256, RoPE de dimensión 64, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, dimensión de cabeza 128 y presupuesto de 512 bloques o 2.048 tokens; MoE con 256 expertos, 8 enrutados más 1 compartido activados, dimensión intermedia de experto 512; Gated Residual con 4 ramas y rango de cuello de botella 256; salida LM de 248.320 con padding; MTP de 1 capa entrenada en varios pasos.

## Arquitectura y entrenamiento
El modelo emplea una pila de 40 capas que alterna bloques de atención lineal Gated DeltaNet con bloques de Qwen Sparse Attention en una proporción de 3 a 1, cada uno seguido de un bloque MoE. La atención lineal reduce el coste computacional y la memoria de caché en secuencias largas, mientras que la atención dispersa selecciona un subconjunto de 512 bloques (2.048 tokens) mediante un indexador MQA, lo que permite mantener el coste de atención acotado incluso con 1M tokens de contexto. La combinación de ambos mecanismos es el argumento principal de eficiencia del diseño.

El MoE cuenta con 256 expertos de dimensión intermedia 512; por cada token se activan 8 expertos enrutados y 1 compartido. Sobre esta base se añaden dos componentes auxiliares: un módulo MTP de una capa, entrenado con múltiples pasos, orientado a acelerar la decodificación especulativa, y una capa de embeddings de n-gramas (bigramas y trigramas) en la capa 2, que según el autor mejora la calidad sin incrementar el coste de cálculo ni la memoria del acelerador. El bloque Gated Residual con 4 ramas y rango 256 completa la configuración.

La model card indica que el modelo pasa por preentrenamiento y postentrenamiento, pero no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento. El informe de actualización de 2026/12/07 señala que el módulo MTP se actualizó para mejorar la velocidad de generación sin modificar los pesos principales, por lo que la calidad de salida no debería verse afectada.

## Capacidades
- Generación de texto y razonamiento en tareas de largo horizonte, con énfasis declarado en productividad profesional y flujos de trabajo agénticos.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesionales.
- Soporte de tool calling y function calling implícito en el despliegue vía API y en los motores compatibles; la model card menciona herramientas integradas en el servicio gestionado Qwen Cloud.
- Capacidad multimodal de entrada (texto e imagen) con contexto de hasta 1M tokens.
- Módulo MTP para decodificación especulativa y mayor velocidad de generación.
- Modos de razonamiento con distintos niveles de esfuerzo ("thinking"), describidos por el autor como más concisos y mejor separados entre niveles.
- Capacidad multilingüe: no confirmada con listado de idiomas; no disponible.

## Casos de uso
- Análisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir informes anuales, expedientes legales o bases de código completas en una sola pasada, reduciendo la necesidad de fragmentación y recuperación externa.
- Agentes autónomos de largo horizonte: la combinación de contexto largo, MTP y razonamiento por niveles de esfuerzo lo hace adecuado para tareas de múltiples pasos mantenidas en el tiempo, como automatización de procesos de oficina o gestión de incidencias.
- Ingeniería de software asistida: generación y revisión de código con soporte de tool calling, integrable en pipelines de CI/CD para análisis estático, propuestas de parche y revisión de pull requests sobre repositorios extensos.
- Desarrollo frontend y prototipado visual: a partir de una imagen (mockup) y una especificación textual, el modelo puede generar estructura de componentes, estilos y código de interfaz, apoyándose en el codificador de visión.
- Atención al cliente multironda: conversaciones de múltiples turnos sobre historiales extensos de cliente, con recuperación de información de documentación adjunta y uso de herramientas para consultas a APIs.
- Procesamiento multimodal de facturas y formularios: extracción de campos desde imágenes junto con validación textual y generación de informes estructurados en un mismo flujo.
- Evaluación y resumen de cumplimiento normativo: comparación de cláusulas o políticas contra extensas bases documentales y generación de resúmenes con referencias por fragmento.

## Benchmarks y rendimiento
La model card incluye una imagen de resultados de benchmarks, pero no publica los valores en texto ni en tabla. Los benchmarks citados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (procedentes de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno del autor) y ChartoGraphy (con min_pixels configurado a 4096×32×32). En la información disponible no se proporcionan las cifras numéricas ni la comparación con modelos similares.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Los pesos completos ocupan 113,7 GB en el repositorio; en precisión de 16 bits, los 56,8B parámetros del Hub requieren aproximadamente 114 GB de memoria, lo que exige múltiples GPU o cuantización.
- Con 3B parámetros activos por token, el coste de inferencia por token es mucho menor que el de un modelo denso de 35B, pero la memoria necesaria para cargar todos los expertos sigue siendo elevada.
- No caben en una GPU de consumo (RTX 4090 con 24 GB) sin cuantización agresiva; incluso con cuantización a 4 bits, el modelo completo de 56,8B parámetros rondaría los 28-30 GB, por encima de la capacidad de una RTX 4090 individual.
- Opciones de despliegue declaradas oficialmente: SGLang, vLLM y TokenSpeed, todos con soporte de Transformers. Llama.cpp, Ollama y TGI no se mencionan en la model card; su disponibilidad no está confirmada.
- El contexto de 1M tokens está diseñado para reducir la huella de caché mediante atención lineal y dispersa, pero no se publican cifras de latencia ni throughput.
- No se proporcionan estimaciones de VRAM por cuantización ni GPU recomendadas específicas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B principales (56,8B en Hub), +20B n-gramas, +2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Blog y servicio Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Mencionado en model card |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie, diseñado para aplicaciones agénticas de largo horizonte, y Qwen3.8-Flash-Next como antecedente de la adopción comunitaria de la arquitectura Qwen4. No se dispone de parámetros ni especificaciones de esos modelos en la información proporcionada; tampoco se han identificado alternativas equivalentes de otros fabricantes con datos verificables en el material disponible.

## Limitaciones y advertencias
- La información sobre idiomas soportados no está disponible; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- No se publican cifras de benchmarks en la model card: las afirmaciones de rendimiento son cualitativas y no verificables con los datos disponibles.
- La model card no detalla la composición del dataset ni las técnicas de alineamiento (RLHF, DPO); el riesgo de sesgos y alucinaciones no puede cuantificarse.
- El repositorio registra 0 descargas y 0 likes en el momento del registro: no existe validación independiente por parte de la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el servicio oficial Qwen Cloud ofrece características adicionales (herramientas integradas, escalabilidad) que el despliegue autoalojado no incluye, y la model card recomienda la API para producción.
- El tamaño del repositorio (113,7 GB) y la carga completa de los expertos MoE imponen requisitos de memoria y almacenamiento considerables.
- El módulo MTP requiere compatibilidad con la versión adecuada del framework; el autor recomienda usar la última versión de SGLang, vLLM o TokenSpeed para un rendimiento óptimo.
- No se proporcionan estimaciones de latencia, throughput ni huella de caché real con 1M tokens; el comportamiento a máxima longitud contextual no está documentado con medidas.

## Enlaces
- [Modelo en Hugging Face: Kerushki/Qwen4-35B-A3B](https://huggingface.co/Kerushki/Qwen4-35B-A3B)
- [Servicio gestionado Qwen Cloud](https://www.qwencloud.com)
- [Qwen4-35B-A3B Overview en Qwen Cloud](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [SGLang](https://www.sglang.io/)
- [Qwen4-35B-A3B Cookbook (SGLang)](https://docs.sglang.io/cookbook)
- [Imagen de resultados de benchmarks](https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Mercor APEX-Agents Leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/)
