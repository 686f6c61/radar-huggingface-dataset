# ai-sage/GigaChat4-708B-A41B-base

## Resumen

GigaChat 4 es el modelo insignia de la familia GigaChat, desarrollado por ai-sage (equipo vinculado a Sber/Salute Developers). Se trata de un modelo de lenguaje de arquitectura híbrida que combina Mixture-of-Experts (MoE) con atención dispersa DeepSeek Sparse Attention (DSA) y capas Gated DeltaNet (GDN). Cuenta con 708B parámetros totales y 41B parámetros activos por token, lo que lo sitúa en la categoría de modelos masivos con activación eficiente.

La relevancia de este checkpoint concreto (`GigaChat4-708B-A41B-base`) radica en que es la versión base en BF16, pensada para ajuste fino y evaluación con prompts de texto sin formato. El modelo completo (instruido) soporta conversación multilingüe, tareas agénticas de varios pasos, tool calling, salidas estructuradas, razonamiento matemático, código y respuesta sobre documentos largos.

Una de sus innovaciones más destacables es la ventana de contexto de 1.048.576 tokens (1M), junto con soporte para decodificación especulativa mediante un drafter MTP recurrente o un drafter DFlash2 independiente. El modelo base se distribuye bajo licencia MIT y soporta ruso e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con GatedDeltaNet y DeepSeek Sparse Attention (DSA) sobre capas MLA |
| Parámetros totales | 710.235.315.584 (≈708B) |
| Parámetros activos | 41B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | BF16 (este checkpoint); FP8 y GGUF disponibles en otras variantes de la familia |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Capas del decoder / tamaño oculto | 64 / 7.168 |
| Capas de atención lineal / atención dispersa | 48 / 16 |
| Expertos enrutados / activos / compartidos | 256 / 8 / 1 |
| Capas iniciales con FFN densas | 3 |
| Tokens DSA seleccionados por query | 2.048 |
| Capas MTP integradas | 1 (reutilizada de forma recurrente) |
| Tamaño del repositorio | 1.420,5 GB |

## Arquitectura y entrenamiento

GigaChat 4 extiende el backbone híbrido de GigaChat 3.5 añadiendo DSA a sus capas de multi-head latent attention (MLA). El modelo intercala capas GatedDeltaNet y DSA en una proporción 3:1: GatedDeltaNet mantiene un estado recurrente de tamaño fijo para procesamiento eficiente, mientras que DSA atiende selectivamente a 2.048 tokens anteriores por query, permitiendo recuperar información de contextos largos. Cada capa MoE combina un bloque de atención con expertos compartidos y enrutados, seleccionando 8 de 256 expertos enrutados por token junto con un experto compartido, y aplica GatedNorm a las salidas de bloque antes de la suma residual.

La ventana de contexto se extendió de forma progresiva desde 32K hasta 128K y finalmente hasta 1M tokens. DSA se introdujo a 128K mediante entrenamiento solo del indexador, seguido de optimización conjunta del indexador y el backbone a 1M tokens. Para estabilidad del preentrenamiento a escala se emplearon técnicas como progressive residual warm-up (ProRes), z-loss específico de proyección con softcapping de logits y dynamic learning-rate rescaling (DLR) para bloques MoE con desequilibrio persistente de carga de expertos. Tras el ajuste supervisado, se entrenaron modelos expertos con RL en matemáticas, código, uso de herramientas y flujos agénticos multi-turno, consolidados mediante destilación on-policy multi-profesor con optimizador Muon. El modelo resultante soporta modos instant y reasoning en un único checkpoint.

## Capacidades

- Generación de texto y respuesta a preguntas sobre documentos largos gracias a la ventana de 1M tokens.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y razonamiento sobre código.
- Conversación multilingüe en ruso e inglés.
- Tool calling y function calling (en la variante instruida).
- Salidas estructuradas (structured outputs).
- Tareas agénticas multi-step y flujos de trabajo con herramientas.
- Modos instant y reasoning seleccionables por petición en el modelo instruido (este checkpoint base no incluye el chat template ni la selección por petición).
- Decodificación especulativa con drafter MTP recurrente o DFlash2.
- Este checkpoint base está pensado para prompts de texto sin formato, no para conversación directa.

## Casos de uso

- Ajuste fino específico de dominio: al ser un checkpoint base en BF16, es el punto de partida para SFT y RLHF/DPO sobre datos propios en ruso o inglés, aprovechando los 41B parámetros activos para un coste de cómputo menor que un modelo denso de 708B.
- Procesamiento de documentos legales o técnicos extensos: la ventana de 1M tokens permite ingerir contratos, informes o manuales completos y responder preguntas sobre ellos sin truncar el contexto.
- Investigación en arquitecturas híbridas: sirve para estudiar el comportamiento de la intercalación GatedDeltaNet/DSA y de la atención dispersa a gran escala, así como para reproducir experimentos del informe técnico.
- Generación de código en pipelines: la variante instruida soporta tool calling y puede integrarse en flujos de CI/CD para revisión, generación de tests o completado asistido.
- Asistentes conversacionales en ruso: el modelo está entrenado de forma nativa para ruso e inglés, adecuado para atención al cliente multi-turno en esos idiomas (usando la variante instruida).
- Razonamiento matemático y científico: útil para entornos educativos o de investigación que requieran resolución de problemas con modo reasoning.
- Evaluación comparativa de modelos masivos MoE: como base de referencia para medir el impacto de la atención dispersa y la destilación multi-profesor en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "Evaluation Results" que aparece truncada en el material proporcionado, por lo que no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 1.420,5 GB, por lo que se requiere un clúster multi-GPU de gran capacidad (varias GPU de 80 GB) para cargar los pesos completos.
- La variante FP8 reduce el requisito aproximadamente a la mitad; la variante GGUF permite cuantizaciones adicionales para despliegue más ligero, aunque con pérdida de precisión.
- GPU recomendadas: H100, H200 o A100 de 80 GB en configuraciones multi-nodo; no cabe en GPU de consumo (RTX 4090, 24 GB) en BF16.
- Opciones de despliegue: SGLang (existe una receta específica en el SGLang Cookbook), vLLM y llama.cpp/Ollama para la variante GGUF.
- Se soporta decodificación especulativa (MTP recurrente o DFlash2) para acelerar la generación autoregresiva.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaChat4-708B-A41B-base | 708B / 41B | 1M | MIT | Hugging Face (BF16, FP8, GGUF) |
| DeepSeek-V3 (referencia de MoE con DSA) | ~671B / ~37B | 128K (ampliable) | MIT / licencia propia según versión | Hugging Face |
| Modelos MoE abiertos de gran escala (p. ej. familia con activación ~40B) | variable | variable | variable | variable |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. GigaChat 4 comparte con DeepSeek-V3 el uso de MoE con atención dispersa, pero añade capas GatedDeltaNet híbridas y una ventana de 1M tokens.

## Limitaciones y advertencias

- Este checkpoint es la versión base: no incluye chat template, tool calling ni selección de modo instant/reasoning; para esos usos debe emplearse la variante instruida.
- Idiomas soportados limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- El enorme tamaño (1.420,5 GB en BF16) implica requisitos de infraestructura muy elevados y costes de inferencia significativos.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo LICENSE.txt del repositorio para confirmar condiciones.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperación fina; el uso de DSA selecciona solo 2.048 tokens por query, lo que puede omitir información relevante en documentos muy densos.
- No se dispone de datos de benchmarks publicados en la información consultada, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face (checkpoint base): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-base
- Variante instruida FP8: https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Variante instruida BF16: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16
- Variante GGUF: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF
- Checkpoints intermedios: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints
- Colección de modelos: https://huggingface.co/collections/ai-sage/gigachat-4
- Informe técnico (PDF): https://github.com/salute-developers/gigachat4/blob/main/GigaChat_4.pdf
- Blog: https://giga.chat/blog/en
- GitHub: https://github.com/salute-developers/gigachat4
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4
