# CMSManhattan/JiRackUltra_14b

## Resumen

JiRack Ultra 14B es un modelo de generación de texto de 14.770.033.664 parámetros publicado por CMSManhattan bajo licencia MIT. Según su model card, se trata de una reescritura de un modelo de la familia DeepSeek (la model card menciona "DeepSeek model redesigned by CMSManhattan") con soporte nativo de arquitectura ternaria estilo BitNet (1.58 bits) y cuantizaciones GGUF listas para usar, orientado a inferencia eficiente en CPU. El modelo se distribuye en safetensors y GGUF, con un repositorio de 153,1 GB que incluye múltiples variantes de cuantización.

La propuesta del autor gira en torno a tres ejes: inferencia en CPU de bajo coste mediante ternarización (TQ_2 en llama.cpp y Ollama vía QAT), un tokenizador propio (JiRackPrecisionTokenizer) con etiquetas específicas para routing, tool calling, multimedia y robótica, y un ecosistema de herramientas asociado (IDE de agente de programación, plugins para Eclipse, JetBrains y VS Code, aplicaciones de escritorio y Android, servidor Java ONNX). El modelo declara soporte para 13 idiomas, entre ellos el español.

La relevancia del modelo reside en su enfoque de eficiencia: un modelo de ~14,8B parámetros con cuantización ternaria que, según el autor, puede ejecutarse en CPU con requisitos de memoria reducidos. No obstante, la información pública disponible es escasa en cuanto a detalles de entrenamiento verificables y resultados de benchmarks, y la model card mezcla especificaciones técnicas con material promocional del ecosistema JiRack.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (tag `qwen2`) con soporte ternario estilo BitNet (1.58 bits) según la model card; el autor la describe como derivada de un modelo DeepSeek |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (referencia), GGUF Q4 (variante `-cpu-q4`), TQ_2 / TQ2_0 ternaria (llama.cpp, con soporte AVX2 y AVX-512), ONNX QAT |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX (exportación documentada) |

## Arquitectura y entrenamiento

La model card describe el modelo como una arquitectura transformer (etiqueta `qwen2` en Hugging Face) reescrita por CMSManhattan a partir de un modelo DeepSeek, con soporte nativo de pesos ternarios (1.58 bits) al estilo BitNet. El autor denomina a esta combinación "JiRack Ternary Architecture" e incluye un tokenizador propio, JiRackPrecisionTokenizer, que añade etiquetas específicas para routing, media, visión, sonido, tool call y robótica. No se detalla en la información disponible el número de capas, dimensión oculta, número de cabezas de atención ni la longitud de contexto nativa.

En cuanto al entrenamiento, la model card menciona un proceso de QAT (Quantization-Aware Training) con dos scripts (`train_qat_ultra_14b_bf16_fulltext_ada_warmup.py` y `train_qat_ultra_14b_bf16_with_mask_ada_warmup.py`) y un conjunto de datos SFT preparado a partir de datasets de NVIDIA Nemotron con tokenizador Open Assistant (`prepared_sft_data_ultra14b/`). Las cuantizaciones publicadas se generaron a partir del modelo FP16, y el autor ofrece servicios de ternarización QAT a medida sobre datasets del cliente. No se especifica el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, SSM) más allá de la propia ternarización.

## Capacidades

- Generación de texto conversacional e instructiva, con soporte declarado de 13 idiomas (incluido el español).
- Tool calling / function calling: el tokenizador JiRackPrecisionTokenizer incorpora etiquetas específicas para tool calls, y la model card enlaza ejemplos con Spring AI (Java) y Gorilla (Python), además de datasets como ToolBench y Hermes function-calling.
- Routing: etiquetas dedicadas en el tokenizador para enrutamiento, orientadas a despliegues RAG con un modelo experto.
- Capacidades multimodales declaradas a nivel de tokenizador (media, visión, sonido): la model card menciona estas etiquetas, pero no se documenta si el modelo base procesa realmente imágenes o audio.
- Robótica: etiquetas específicas de robótica en el tokenizador ("RoboTech"), sin detalles técnicos sobre su funcionamiento.
- Modo de razonamiento: la model card menciona una variante de chat "sin reasoning" en Ollama, lo que sugiere soporte de modo de razonamiento en el modelo principal, aunque no se detalla.
- Inferencia eficiente en CPU mediante cuantización ternaria TQ_2 con instrucciones AVX2 y AVX-512.
- Exportación a ONNX documentada mediante guía específica.

## Casos de uso

- Despliegue en CPU de bajo coste: la cuantización ternaria TQ_2 permite ejecutar un modelo de ~14,8B parámetros en llama.cpp u Ollama sobre CPU con requisitos de memoria reducidos, lo que lo hace adecuado para entornos sin GPU dedicada o con presupuesto de infraestructura limitado.
- Modelo experto en pipelines RAG: el autor lo presenta explícitamente como modelo experto para despliegues RAG, con etiquetas de routing en el tokenizador que facilitan la clasificación y derivación de consultas dentro de un sistema multi-modelo.
- Agente de programación en IDE: el ecosistema JiRack incluye plugins para VS Code, JetBrains y Eclipse que ejecutan el modelo vía Ollama en un PC local, con un flujo que solicita confirmación antes de aplicar cambios, lo que encaja en tareas de refactorización y generación de código asistida con revisión humana.
- Automatización de tool calling en aplicaciones empresariales: con soporte declarado para Spring AI (Java) y Gorilla (Python), el modelo puede integrarse en backends que necesiten invocar APIs externas mediante function calling estructurado.
- Asistente conversacional multilingüe: al cubrir 13 idiomas, incluidos español, francés, alemán, portugués, árabe y varios asiáticos, puede emplearse en atención al cliente o asistentes internos con cobertura internacional.
- Chat offline en dispositivos móviles y escritorio: el autor distribuye aplicaciones Android (modelos de 2B y 8B para 4 GB y 8 GB de RAM) y aplicaciones de escritorio para Windows con modelos de 8B, 16B y 36B, lo que permite asistentes sin conexión en hardware de consumo.
- Prototipado de robótica y routing: las etiquetas específicas del tokenizador permiten experimentar con clasificación de comandos y enrutamiento en sistemas embebidos o de automatización, aunque sin garantías documentadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial para GPU. Según la tabla de variantes de la model card, la versión completa en FP16 ocupa 28,1 GB y requiere aproximadamente 28-32 GB de RAM; la variante Q4 y la ternaria TQ_2 reducen sustancialmente ese requisito, aunque la información disponible está truncada y no detalla cifras exactas para cada cuantización.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un modelo de 14,8B en FP16 requiere del orden de 30 GB de memoria, lo que encaja en A100 40/80 GB, H100 o GPUs de consumo con 24 GB solo en cuantizaciones de 8 bits o inferiores.
- Cabe en GPU de consumo: en cuantizaciones Q4 o ternarias es plausible en GPUs con 8-16 GB de VRAM, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama (soporte declarado), exportación a ONNX (con servidor Java JiRack), GGUF para ejecución en CPU. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRack Ultra 14B | 14,77B | no disponible | Ternaria TQ_2, GGUF Q4, ONNX | MIT | Hugging Face, Ollama, apps de escritorio y Android |
| Qwen2.5-14B (referencia de familia) | 14,7B | 32K (según versión) | GGUF, AWQ, GPTQ | Apache 2.0 (según versión) | Hugging Face, Ollama, vLLM |
| BitNet b1.58 (referencia ternaria de Microsoft) | ~3B (variantes publicadas) | no disponible | Ternaria nativa | MIT (según variante) | Hugging Face, repositorio de investigación |

La comparación con Qwen2.5-14B se basa únicamente en el tag `qwen2` del repositorio y en el tamaño de parámetros; no hay datos de rendimiento que permitan una comparación cuantitativa. La comparación con BitNet b1.58 se ofrece como referencia de la técnica de ternarización, no como modelo equivalente en tamaño.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks verificables (MMLU, HumanEval, GSM8K u otros), por lo que el rendimiento real del modelo es desconocido y no puede compararse objetivamente con alternativas.
- La model card mezcla especificaciones técnicas con material promocional del ecosistema JiRack (plugins, aplicaciones, servicios de QAT), lo que dificulta distinguir qué capacidades están implementadas y cuáles son propuestas comerciales.
- Las capacidades multimodales (visión, sonido, media) se declaran a nivel de etiquetas del tokenizador, pero no se documenta si el modelo procesa realmente entradas de imagen o audio.
- La atribución de la arquitectura es ambigua: el repositorio etiqueta `qwen2`, mientras la model card menciona un modelo DeepSeek reescrito. No hay documentación técnica que aclare la base real.
- No se especifica la longitud de contexto soportada, un dato crítico para casos de uso con documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo derivado y con datos de entrenamiento no detallados, deben asumirse los riesgos habituales y validarse en el dominio de aplicación.
- La licencia MIT permite uso comercial, pero el modelo incluye pesos derivados de terceros cuya procedencia exacta no se detalla; conviene verificar la compatibilidad de licencias de los modelos base antes de un despliegue comercial.
- El soporte de Ollama para producción se describe como "en progreso" en la model card, por lo que la estabilidad en entornos productivos no está garantizada.
- El repositorio es muy grande (153,1 GB) debido a las múltiples variantes; la descarga completa no es necesaria, pero conviene seleccionar la cuantización adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_14b
- Tokenizador JiRackPrecisionTokenizer: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Demo de chat en vivo: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_14b
- Demo ternaria de producción: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-16B-chat
- Guía de QAT a GGUF TQ2_0 para llama.cpp: https://huggingface.co/CMSManhattan/JiRackUltra_14b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_14b.md
- Guía de exportación a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_14b/blob/main/jirackultra_14b_onnx_export_guide.md
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- Sitio web de JiRack: https://www.jirack.com
- Plugin de Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin de JetBrains: https://plugins.jetbrains.com/plugin/35073-jirack-agent
- Plugin de VS Code: https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- Spring AI Alibaba (ejemplos de tool calling en Java): https://github.com/alibaba/spring-ai-alibaba
- Gorilla (ejemplos de tool calling en Python): https://github.com/ShishirPatil/gorilla
- ToolBench: https://github.com/OpenBMB/ToolBench
- Dataset Hermes function-calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Modelo Qwen2-7B-Instruct-glaive-function-calling (referencia de tool calling): https://huggingface.co/xalss/Qwen2-7B-Instruct-glaive-function-calling
