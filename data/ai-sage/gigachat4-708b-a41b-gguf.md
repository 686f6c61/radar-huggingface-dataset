# ai-sage/GigaChat4-708B-A41B-GGUF

## Resumen

GigaChat 4 es el modelo insignia de la familia GigaChat, desarrollado por el equipo ai-sage (vinculado a Salute Developers, la división tecnológica del banco ruso Sber). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 708.000 millones de parámetros totales y 41.000 millones de parámetros activos por token, disenado para conversación multilingüe, tareas agénticas de varios pasos, tool calling, salidas estructuradas, razonamiento matemático, generación de código y respuesta sobre documentos largos.

La innovación principal reside en su columna vertebral híbrida: combina capas de Gated DeltaNet (atención lineal con estado recurrente de tamano fijo) y capas de DeepSeek Sparse Attention (DSA) sobre MLA en una proporción 3:1, lo que permite una ventana de contexto de 1.048.576 tokens. A diferencia de GigaChat 3.5, que ofrecía checkpoints separados para modo instantáneo y de razonamiento, GigaChat 4 integra ambos modos en un único modelo seleccionable por petición.

Este repositorio concreto contiene la versión cuantizada en formato GGUF del modelo final ajustado por instrucciones, pensada para despliegue en entornos con recursos limitados mediante llama.cpp y derivados. El modelo base en BF16 está disponible por separado, y la licencia es MIT, lo que facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal) y DeepSeek Sparse Attention (DSA) sobre MLA, proporción 3:1 |
| Parametros totales | 708B (710.235.315.584 según safetensors) |
| Parametros activos | 41B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF (múltiples variantes disponibles en el repositorio; el modelo base también en BF16 y FP8) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (este repo); BF16 y FP8 en repositorios hermanos |
| Capas del decoder / hidden size | 64 / 7.168 |
| Capas de atención lineal / dispersa | 48 / 16 |
| Expertos enrutados / activos / compartidos | 256 / 8 / 1 |
| Capas iniciales con FFN densa | 3 |
| Tokens DSA seleccionados por query | 2.048 |
| Capas MTP integradas | 1 (reutilizada de forma recurrente) |

## Arquitectura y entrenamiento

GigaChat 4 extiende la columna vertebral híbrida de GigaChat 3.5 anadiendo DSA a sus capas de multi-head latent attention (MLA). El modelo intercala capas de GatedDeltaNet, que mantiene un estado recurrente de tamano fijo para procesamiento eficiente, con capas de DSA, que atienden selectivamente a 2.048 tokens previos por consulta, permitiendo la recuperación de información en contextos largos. Cada capa MoE combina un bloque de atención con expertos compartidos y enrutados, seleccionando 8 de 256 expertos enrutados por token junto a un experto compartido, y aplica GatedNorm a las salidas del bloque antes de la suma residual.

La ventana de contexto se extendió progresivamente de 32K a 128K y finalmente a 1M tokens. DSA se introdujo a 128K mediante entrenamiento solo del indexador, seguido de optimización conjunta del indexador y el backbone a 1M tokens. Para la estabilidad del preentrenamiento a escala se emplearon técnicas como Progressive Residual Warm-up (ProRes), z-loss específico de proyección con softcapping de logits y reescalado dinámico de la tasa de aprendizaje (DLR) para bloques MoE con desequilibrio persistente de carga de expertos.

Tras el ajuste supervisado, se entrenaron modelos expertos con aprendizaje por refuerzo en matemáticas, código, uso de herramientas y flujos agénticos multi-turno. Estos expertos se consolidaron en un único modelo mediante destilación on-policy multi-profesor, donde el estudiante genera sus propias respuestas y recibe retroalimentación específica de cada tarea del profesor correspondiente, usando el optimizador Muon. El modelo soporta decodificación especulativa mediante un drafter MTP recurrente estilo EAGLE-3 (una sola capa de predicción reutilizada, reduciendo parámetros del drafter unas 3 veces frente a GigaChat 3.5) o mediante DFlash2, un drafter separado de cinco capas en BF16 que predice tokens en paralelo usando bloques de ocho posiciones.

## Capacidades

- Generación de texto conversacional multilingüe (ruso e inglés).
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y comprensión de código.
- Modo de razonamiento (reasoning) y modo instantáneo seleccionables por petición dentro del mismo checkpoint.
- Tool calling y function calling para integración con APIs y sistemas externos.
- Salidas estructuradas (structured output) para generación con formato validable.
- Tareas agénticas multi-paso y flujos de trabajo con múltiples herramientas.
- Respuesta a preguntas sobre documentos largos gracias a la ventana de 1M tokens.
- Decodificación especulativa para acelerar la generación (MTP recurrente o DFlash2).
- Capacidad de conversación multi-turno con contexto extenso.

## Casos de uso

- Atención al cliente automatizada en ruso e inglés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el hilo de interacciones largas y consultando historiales completos sin truncamiento.
- Análisis de documentos extensos: informes financieros, contratos o expedientes de cientos de páginas pueden procesarse en una sola pasada gracias a la ventana de 1.048.576 tokens, extrayendo respuestas con recuperación selectiva vía DSA.
- Agentes autónomos con tool calling: integración en pipelines donde el modelo decide qué funciones invocar, encadena llamadas y valida resultados, adecuado por su entrenamiento específico en flujos agénticos multi-turno.
- Generación de código en producción: soporta salidas estructuradas y function calling, lo que permite integrarlo en asistentes de IDE, revisión automatizada de código o generación de tests dentro de pipelines de CI/CD.
- Asistencia matemática y razonamiento técnico: el modo reasoning permite resolver problemas de varios pasos, útil en herramientas educativas o de análisis cuantitativo.
- Extracción de datos estructurados: con soporte de structured output, puede convertir texto libre en JSON u otros formatos validables para alimentar bases de datos o sistemas ETL.
- Despliegue en infraestructura con recursos limitados: la versión GGUF permite ejecutar el modelo cuantizado mediante llama.cpp u Ollama en entornos donde no cabe el BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo completo en BF16 ocupa aproximadamente 1,4 TB (708B parámetros × 2 bytes); las cuantizaciones GGUF reducen el requisito según el nivel elegido, pero incluso en cuantizaciones agresivas de 4 bits se requiere del orden de 350-400 GB de memoria combinada.
- GPU recomendadas: para el modelo completo en BF16 se necesitan múltiples aceleradores de clase A100 80GB, H100 80GB o superiores; el despliegue en GGUF puede distribuirse entre CPU y GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB es insuficiente); requeriría configuraciones multi-GPU o volcado a RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; SGLang para las versiones BF16/FP8 (existe una receta en el SGLang Cookbook); vLLM y TGI no están confirmados en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa (MTP recurrente o DFlash2) está disenada para acelerar la generación autoregresiva verificando múltiples tokens borrador en una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| GigaChat 4 (708B-A41B) | 708B / 41B | 1.048.576 | MIT | GGUF, BF16, FP8 |
| DeepSeek-V3 (referencia de arquitectura MLA/MoE) | ~671B / ~37B | 128K (estándar) | MIT (versión base) | BF16, FP8, GGUF |
| GigaChat 3.5 (generación anterior) | no disponible | no disponible | no disponible | no disponible |

La comparación con DeepSeek-V3 se incluye por compartir el enfoque de MLA y MoE de escala similar; GigaChat 4 anade atención lineal híbrida y una ventana de contexto muy superior. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados oficialmente a ruso e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan tasas específicas.
- Sesgos potenciales derivados de los datos de entrenamiento, no detallados en la información disponible.
- El enorme tamano (708B parámetros) hace inviable el despliegue en hardware de consumo y exige infraestructura multi-GPU o configuraciones con volcado a RAM.
- Aunque la licencia es MIT, conviene revisar el archivo LICENSE.txt del repositorio para confirmar términos exactos de uso comercial.
- El repositorio GGUF ocupa 3.379,1 GB en total por incluir múltiples variantes de cuantización; debe seleccionarse solo el archivo necesario.
- La decodificación especulativa con DFlash2 requiere cargar un drafter adicional, incrementando los requisitos de memoria.
- No se han publicado benchmarks en la información disponible, por lo que la evaluación de calidad debe realizarse empíricamente.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF
- Modelo base BF16: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16
- Modelo FP8: https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Modelo base (preentrenamiento): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-base
- Checkpoints intermedios: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints
- Colección GigaChat 4: https://huggingface.co/collections/ai-sage/gigachat-4
- Informe técnico (PDF): https://github.com/salute-developers/gigachat4/blob/main/GigaChat_4.pdf
- Blog: https://giga.chat/blog/en
- Repositorio GitHub: https://github.com/salute-developers/gigachat4
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4
- Licencia: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF/blob/main/LICENSE.txt
