# ai-sage/GigaChat4-708B-A41B-bf16

## Resumen

GigaChat 4 es el modelo insignia de la familia GigaChat, desarrollado por ai-sage (Sber). Se trata de un modelo de lenguaje de arquitectura híbrida que combina Mixture-of-Experts (MoE) con DeepSeek Sparse Attention (DSA) y Gated DeltaNet (GDN), con 708.000 millones de parámetros totales y 41.000 millones activos por token. Esta ficha corresponde al checkpoint final ajustado por instrucciones en BF16, que soporta tanto modo instantáneo como modo de razonamiento en un único modelo, seleccionable por petición.

El modelo resuelve el problema de unificar conversación multilingüe, tareas agénticas de varios pasos, tool calling, salidas estructuradas, razonamiento matemático, código y question answering sobre documentos largos en un solo checkpoint, a diferencia de GigaChat 3.5, que ofrecía checkpoints separados para modo instantáneo y razonamiento. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto de un millón de tokens.

Es relevante ahora porque combina atención lineal recurrente (Gated DeltaNet) con atención dispersa (DSA) en proporción 3:1, decodificación especulativa mediante MTP recurrente o un drafter DFlash2 independiente, y una licencia MIT que permite uso comercial sin restricciones. El repositorio ocupa 1.427 GB en BF16, lo que condiciona fuertemente su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet y DeepSeek Sparse Attention (DSA) sobre capas MLA |
| Parametros totales | 708B (710.235.315.584 según safetensors) |
| Parametros activos | 41B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16 (este repo), FP8 (repo alternativo), GGUF (repo alternativo) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo tiene 64 capas decodificadoras con tamaño oculto de 7.168. Intercala 48 capas de atención lineal (Gated DeltaNet) con 16 capas de atención dispersa (DSA sobre MLA) en proporción 3:1. Cada capa MoE cuenta con 256 expertos enrutados, de los que se activan 8 por token, más 1 experto compartido. Las 3 primeras capas decodificadoras usan FFN densas. DSA selecciona 2.048 tokens por consulta, lo que permite recuperar información de contextos muy largos sin coste cuadrático. GatedNorm se aplica a las salidas de bloque antes de la suma residual. Incorpora 1 capa MTP integrada que se reutiliza de forma recurrente.

El contexto se extendió de forma progresiva de 32K a 128K y finalmente a 1M tokens. DSA se introdujo a 128K mediante entrenamiento solo del indexer, seguido de optimización conjunta del indexer y el backbone a 1M tokens. Para estabilidad del preentrenamiento se usaron ProRes (warm-up residual progresivo), z-loss específico por proyección con softcapping de logits y DLR (rescalado dinámico de learning rate por bloque MoE ante desbalanceo de carga de expertos). Tras el SFT, se entrenaron expertos con RL en matemáticas, código, tool use y flujos agénticos multi-turno, consolidados después en un único modelo mediante destilación on-policy multi-profesor con optimizador Muon. Soporta decodificación especulativa con MTP recurrente estilo EAGLE-3 (una sola capa reutilizada, ~3× menos parámetros de drafter que GigaChat 3.5) o con DFlash2, un drafter BF16 de cinco capas que predice bloques de ocho posiciones (un token ancla y siete borradores).

## Capacidades

- Generación de texto conversacional multilingüe en ruso e inglés.
- Razonamiento matemático y de múltiples pasos, con modo de razonamiento seleccionable por petición.
- Generación de código.
- Tool calling y function calling.
- Salidas estructuradas (structured output).
- Tareas agénticas multi-turno y razonamiento multi-paso.
- Question answering sobre documentos largos gracias a la ventana de 1M tokens.
- Modo instantáneo y modo de razonamiento en un único checkpoint.
- Decodificación especulativa integrada (MTP recurrente y DFlash2) para acelerar la generación.
- Etiquetas think para el modo de razonamiento (según la model card).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el hilo de interacciones extensas sin truncar el historial.
- Análisis de documentación extensa: question answering sobre contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, apoyándose en DSA para recuperar pasajes relevantes.
- Generación de código en producción: soporta tool calling y salidas estructuradas, lo que permite integrarlo en pipelines de CI/CD para revisión, generación y refactorización de código con formato de salida controlado.
- Agentes autónomos multi-paso: su soporte de flujos agénticos y function calling lo hace adecuado para orquestar herramientas y APIs en tareas de varios pasos.
- Asistentes de razonamiento matemático: el modo de razonamiento seleccionable por petición permite activar cadenas de razonamiento solo cuando la tarea lo requiere, ahorrando coste en consultas simples.
- Procesamiento de corpus en ruso e inglés: adecuado para empresas que operan en ambos idiomas y necesitan un único modelo para generación, resumen y extracción de información.
- Extracción de datos estructurados: con soporte de structured output, puede convertir texto libre en JSON u otros formatos validables para ingestión en bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de "Evaluation Results" con tablas, pero su contenido no se ha incluido en la información proporcionada, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1.420 GB solo para pesos, más overhead de KV cache y estados recurrentes; requiere múltiples aceleradores.
- VRAM estimada en FP8: aproximadamente 710 GB para pesos, todavía fuera del alcance de una sola GPU convencional.
- GPU recomendadas: clústeres de H100 o A100 de 80 GB en configuración multi-nodo; el tamaño en BF16 exige del orden de 18 GPU de 80 GB solo para pesos.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16 ni FP8; la variante GGUF permite cuantizaciones más agresivas, pero el tamaño total sigue requiriendo agregación de memoria o offloading.
- Opciones de despliegue: SGLang (existe un cookbook específico para GigaChat 4), llama.cpp/Ollama para la variante GGUF, y frameworks compatibles con pesos safetensors y código personalizado (custom_code).
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa (MTP recurrente o DFlash2) está diseñada para reducir la latencia de generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaChat4-708B-A41B | 708B / 41B | 1.048.576 | MIT | BF16, FP8, GGUF |
| DeepSeek-V3 (referencia de arquitectura MoE con MLA y DSA) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |
| GigaChat 3.5 (generación anterior de la familia) | no disponible en la información | no disponible en la información | no disponible en la información | checkpoints separados instant/reasoning |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Idiomas soportados limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- El tamaño de 708B en BF16 (1.427 GB de repo) hace inviable el despliegue en hardware de consumo y exige infraestructura multi-GPU o multi-nodo.
- Aunque la licencia es MIT, conviene revisar el archivo LICENSE.txt del repositorio para confirmar condiciones exactas.
- La variante BF16 requiere frameworks con soporte de código personalizado (custom_code), lo que puede complicar la integración con herramientas estándar.
- El modo de razonamiento consume más tokens por respuesta; en producción conviene seleccionarlo por petición para controlar coste y latencia.
- No se han publicado resultados de benchmarks en la información disponible, lo que impide validar afirmaciones de rendimiento frente a competidores.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16
- Hugging Face (FP8): https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Hugging Face (GGUF): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF
- Hugging Face (base): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-base
- Hugging Face (checkpoints intermedios): https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints
- Colección de modelos: https://huggingface.co/collections/ai-sage/gigachat-4
- Informe técnico (PDF): https://github.com/salute-developers/gigachat4/blob/main/GigaChat_4.pdf
- Blog: https://giga.chat/blog/en
- GitHub: https://github.com/salute-developers/gigachat4
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4
- Licencia: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16/blob/main/LICENSE.txt
