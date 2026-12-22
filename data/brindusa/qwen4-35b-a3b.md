# brindusa/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado en el repositorio de Hugging Face `brindusa/Qwen4-35B-A3B`, con licencia Apache 2.0. Segun la model card, el modelo pertenece a la familia Qwen4 y combina un codificador de vision con un backbone de lenguaje de 35.000 millones de parametros totales de los que se activan 3.000 millones por token, mas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (Multi-Token Prediction). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parametros en los pesos completos.

Su relevancia tecnica reside en la arquitectura hibrida: alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esta orientacion hacia secuencias largas y tareas agenticas de largo horizonte, junto con el soporte de tool calling y un modulo MTP para acelerar la decodificacion, lo situa como una opcion eficiente para despliegue autoalojado en entornos con requisitos de contexto muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + capas MoE, con codificador de vision y modulo MTP |
| Parametros totales | 35B (lenguaje) + 20B (embeddings n-gram) + 2B (MTP); 56.823.261.843 en los pesos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card solo indica pesos safetensors en formato Transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de 40 capas con dimension oculta 2048 y un patron de layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. Las capas de Gated DeltaNet emplean 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Las capas de Qwen Sparse Attention usan 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Ademas incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256 y embeddings n-gram (bigramas y trigramas) en la capa 2, con vocabulario de 10.000.000 de entradas.

El vocabulario de entrada y salida es de 248.320 tokens (con padding). El modulo MTP consta de 1 capa entrenada con multiples pasos y fue actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin modificar los pesos principales. La model card indica que el modelo paso por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa para reducir el coste de inferencia en secuencias largas, junto con los embeddings n-gram para mejorar la calidad sin incrementar el coste computacional.

## Capacidades

- Generacion de texto y razonamiento en un unico modelo causal con codificador de vision.
- Comprension de imagen y texto (pipeline `image-text-to-text`), incluyendo tareas de analisis visual.
- Capacidades agenticas de largo horizonte: la model card destaca mejoras sustanciales en tareas que requieren entrega sostenida de trabajo.
- Soporte de tool calling y function calling implicitamente asociado al uso agentico y a la integracion con APIs y frameworks de servido.
- Razonamiento multi-paso con niveles de esfuerzo de pensamiento (thinking) mas concisos y mejor separados entre niveles.
- Generacion de codigo con enfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking) con etiquetas think y control de esfuerzo.
- Decodificacion especulativa mediante el modulo MTP integrado.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno muy largas y recuperar informacion de historiales extensos sin truncar, reduciendo la perdida de contexto en soporte tecnico.
- Agentes autonomos de largo horizonte: la model card enfatiza el rendimiento en tareas de trabajo sostenido, por lo que es adecuado para pipelines agenticos que encadenan decenas de pasos con llamadas a herramientas y verificacion intermedia.
- Generacion de codigo en produccion: su soporte de tool calling y su enfasis en frontend, 3D y videojuegos lo hacen util en pipelines de CI/CD para generar, revisar y corregir codigo asistido por herramientas.
- Analisis de documentos extensos con imagenes: al combinar vision con contexto de un millon de tokens, puede procesar informes con tablas, graficos y texto largo en una sola pasada.
- Desarrollo asistido de interfaces y videojuegos: integrado en herramientas profesionales, puede generar codigo de frontend y assets descriptivos para escenas 3D o mecanicas de juego.
- Investigacion y analisis de repositorios completos: el contexto nativo permite ingerir bases de codigo enteras y responder preguntas sobre arquitectura, dependencias o cambios.
- Despliegue autoalojado eficiente: con solo 3B de parametros activos y arquitectura hibrida, es viable en infraestructura propia para equipos que necesitan privacidad de datos y control de costes.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con `min_pixels` fijado a 4096×32×32). Sin embargo, los valores numericos no estan disponibles en el texto proporcionado, por lo que no se pueden reproducir en una tabla.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56,8B parametros totales en los pesos, en FP16/BF16 el modelo completo requeriria aproximadamente 113 GB de VRAM; con cuantizacion de 8 bits, alrededor de 57 GB, y con 4 bits, alrededor de 28-30 GB (estimaciones basadas en el tamano de los pesos, no confirmadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, serian necesarias configuraciones multi-GPU de clase A100/H100 para precision completa; el modelo activa solo 3B parametros por token, lo que reduce el coste computacional respecto a un denso de 56B.
- Cabe en GPU consumer: no disponible. Con cuantizacion agresiva (4 bits) podria aproximarse a GPUs de 32-48 GB, pero no hay datos confirmados.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card afirma que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes de SGLang, vLLM y TokenSpeed para produccion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para construir una comparativa cuantitativa fiable. La model card menciona como modelos de la misma familia Qwen3.8-Flash-Next y Qwen4-Max, pero sin datos comparativos numericos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de gran escala, debe asumirse riesgo de alucinacion en tareas factuales y agenticas.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto es de 1.048.576 tokens nativos, pero el rendimiento efectivo en el extremo superior de la ventana no esta cuantificado en el texto disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; debe revisarse el cumplimiento de la licencia del codificador de vision y de los datos de entrenamiento, no detallados.
- Caveats para produccion: el modulo MTP fue actualizado el 7 de diciembre de 2026 y la model card indica que los pesos principales no cambian, pero conviene fijar versiones del repositorio y de los frameworks de servido. El repositorio tiene muy pocas descargas (24) y 0 likes, lo que sugiere una adopcion incipiente y menor validacion comunitaria. La model card recomienda versiones recientes de SGLang, vLLM y TokenSpeed por variaciones significativas de rendimiento entre frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/brindusa/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la informacion proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
