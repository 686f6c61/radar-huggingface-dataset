# CMSManhattan/JiRackUltra_1b

## Resumen

JiRack Ultra 1B es un modelo de generación de texto de aproximadamente 1.500 millones de parámetros (1.777.088.000 según los pesos en safetensors) desarrollado por CMSManhattan. Está construido sobre una base de la familia Qwen2 (según la etiqueta `qwen2` del repositorio) y la model card lo describe como un derivado de un modelo DeepSeek rediseñado por el autor, con soporte nativo de cuantización ternaria al estilo BitNet (1.58 bits) y orientado explícitamente a inferencia en CPU.

El modelo se presenta como una pieza de infraestructura más que como un asistente generalista: su tokenizer ha sido modificado para incluir etiquetas específicas de enrutamiento (routing), llamada a herramientas (tool call) y robótica. El autor lo posiciona como un "modelo experto" para despliegues RAG y para abaratar costes de infraestructura en la nube, con cuantizaciones GGUF listas para usar en llama.cpp y Ollama.

Su relevancia actual reside en la combinación de tres factores poco habituales en modelos de este tamaño: arquitectura ternaria con QAT, un conjunto de cuantizaciones extremadamente agresivas (hasta Q2_K en 0,24 GB) y una ventana declarada de soporte multilingüe de 13 idiomas. No obstante, la documentación disponible es fundamentalmente promocional y no incluye resultados de benchmarks verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2, con soporte ternario BitNet (1.58 bits) y QAT |
| Parámetros totales | 1.777.088.000 (≈1,78 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria nativa (TQ2_0), Q4_K_M, Q3_K_M, Q2_K, FP16 de origen |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX (guía de exportación disponible) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer derivado de Qwen2 con soporte ternario nativo al estilo BitNet, es decir, pesos restringidos a tres valores (-1, 0, +1) en las capas cuantizadas, lo que corresponde a una precisión efectiva de 1.58 bits. El autor menciona que las cuantizaciones publicadas se generaron a partir del modelo en FP16, pero que la arquitectura permite mayor compresión mediante QAT (quantization-aware training) específico por tarea, incluyendo doble QAT vía ONNX. También se indica soporte para instrucciones AVX2 y AVX-512 en la conversión a TQ2_0 para llama.cpp.

En cuanto a los datos de entrenamiento, número de tokens, composición del dataset y uso de RLHF o DPO, la información proporcionada no incluye ningún dato concreto. La model card menciona de forma genérica la incorporación de etiquetas de tool calling inspiradas en ToolBench, `hermes-function-calling-v1` y `Qwen2-7B-Instruct-glaive-function-calling`, así como un tokenizer propio (JiRackPrecisionTokenizer) con tokens dedicados a routing, tool call y robótica, pero no detalla el proceso de ajuste ni el volumen de datos empleado.

## Capacidades

- Generación de texto conversacional en 13 idiomas, con cobertura declarada de inglés, chino, japonés, coreano, francés, español, portugués, alemán, italiano, ruso, árabe, vietnamita y tailandés.
- Llamada a herramientas (tool calling / function calling) mediante tokens dedicados del tokenizer JiRack Precision.
- Enrutamiento (routing) explícito, pensado para arquitecturas de recuperación y selección de expertos en pipelines RAG.
- Capacidades orientadas a robótica, según la etiqueta y el tokenizer del modelo; no se especifica la interfaz concreta ni el formato de acción.
- Generación de código, mencionada en la model card junto con integración en IDE de agente (Cursor, Windsurf, Devin, plugins de Eclipse, JetBrains y VS Code).
- Ejecución en CPU como modo principal de despliegue, con variantes GGUF para llama.cpp y Ollama.
- Exportación a ONNX para servir el modelo desde un servidor Java (ONNX JiRack Java server).
- No se documenta modo de razonamiento extendido (thinking), visión ni audio.

## Casos de uso

- Enrutamiento en pipelines RAG: el tokenizer incluye tokens específicos de routing que permiten al modelo decidir qué fuente o experto consultar antes de generar la respuesta; su tamaño reducido hace viable mantenerlo como clasificador/enrutador en CPU junto a un modelo mayor que redacte.
- Llamada a herramientas en backends empresariales: la model card referencia ejemplos de tool calls en Spring Boot (spring-ai-alibaba) y en Python (Gorilla), de modo que el modelo puede actuar como capa de selección de funciones en un servicio Java o Python sin consumir GPU.
- Asistente conversacional de bajo coste: con cuantización Q4_K_M (1,12 GB) o Q3_K_M (0,92 GB) el modelo cabe en contenedores pequeños y puede atender conversaciones multi-turno en 13 idiomas con un consumo de RAM en torno a 1,4-1,6 GB.
- Despliegue en dispositivos con memoria limitada: la variante Q2_K ocupa 0,24 GB y requiere aproximadamente 1,0 GB de RAM, lo que permite ejecutarlo en entornos embebidos, contenedores con límites estrictos o máquinas virtuales modestas.
- Automatización de agentes de código en IDE: los plugins publicados para VS Code, JetBrains y Eclipse apuntan a un uso como agente de codificación local sobre Ollama, con revisión humana de los cambios propuestos antes de aplicarlos.
- Prototipado de robótica e integración de acciones: los tokens de robótica del tokenizer permiten experimentar con salidas estructuradas de comandos, aunque la documentación no detalla el esquema exacto ni validaciones de seguridad.
- Servicio de inferencia en CPU con Docker: la model card incluye un arranque con `docker run` sobre la imagen `cmsmanhattan/jirack-ultra-1b-cpu-q4:latest`, pensado para despliegues reproducibles sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estandarizada, ni comparaciones numéricas con modelos de tamaño similar.

## Requisitos de hardware

- VRAM para GPU: no se especifica; el modelo está diseñado para inferencia en CPU y las variantes publicadas se describen en términos de RAM, no de VRAM.
- RAM estimada por variante (según la model card):
  - Full ternario: 3,56 GB de pesos, ~4,1 GB de RAM.
  - Q4_K_M: 1,12 GB de pesos, ~1,6 GB de RAM (opción recomendada por el autor).
  - Q3_K_M: 0,92 GB de pesos, ~1,4 GB de RAM.
  - Q2_K: 0,24 GB de pesos, ~1,0 GB de RAM.
- GPU recomendadas: no disponibles. No se documenta comportamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad; el foco declarado es CPU con instrucciones AVX2 y AVX-512.
- Opciones de despliegue: llama.cpp, Ollama (imágenes `cmsmanhattan/jirack-ultra-1b-cpu*`), Docker, ONNX Runtime (incluido un servidor Java), y aplicaciones de escritorio y Android publicadas por el autor.
- Latencia y throughput: no disponibles. No se publican tokens por segundo ni métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Enfoque |
|---|---|---|---|---|---|
| JiRack Ultra 1B | ≈1,78 B | No disponible | Ternaria (1.58 bits), Q2_K a 0,24 GB | MIT | CPU, tool calling, routing |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según documentación pública de Qwen) | GGUF estándar (Q4_K_M, Q8_0) | Apache 2.0 | Asistente generalista multilingüe |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens (según documentación pública de Meta) | GGUF estándar | Llama 3.2 Community License | Asistente generalista, edge |
| BitNet b1.58 2B4T | 2 B | No disponible en la información de esta ficha | Ternaria nativa | MIT (según publicación de Microsoft) | Investigación en modelos ternarios |

La comparación con Qwen2.5-1.5B-Instruct y Llama 3.2 1B es pertinente por tamaño, pero no se dispone de datos de rendimiento de JiRack Ultra 1B que permitan establecer una comparación cuantitativa. La ventaja declarada de JiRack es la compresión extrema (0,24 GB en Q2_K) y el soporte nativo de tokens de tool calling; la desventaja es la ausencia de benchmarks publicados y de una longitud de contexto documentada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas verificables de calidad, razonamiento, código o matemáticas, lo que impide evaluar su rendimiento frente a alternativas del mismo tamaño.
- Longitud de contexto no documentada: no se indica la ventana máxima, un dato crítico para RAG y conversaciones multi-turno.
- Documentación promocional y dispersa: la model card mezcla enlaces a productos comerciales, plugins de IDE, aplicaciones de escritorio y APK de Android con información técnica; parte de las afirmaciones (soporte de producción en Ollama, partnership con NVIDIA y FISERV) no van acompañadas de evidencia.
- Riesgo de alucinación: no se documentan técnicas de mitigación ni evaluaciones de fidelidad; en un modelo de 1,78 B el riesgo es estructuralmente alto, especialmente en dominios especializados.
- Idiomas: se declaran 13 idiomas, pero no se aporta ninguna evaluación por idioma; el rendimiento en español, árabe o tailandés podría ser notablemente inferior al de inglés y chino.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero el autor ofrece servicios de QAT personalizado y menciona cláusulas NDA en su proceso de entrenamiento, lo que conviene revisar si se contrata ese servicio.
- Procedencia de los datos de entrenamiento no documentada: no se especifica la composición del dataset ni posibles sesgos heredados de la base Qwen2/DeepSeek.
- Cuantizaciones muy agresivas: Q2_K a 0,24 GB implica una degradación de calidad no cuantificada; para producción conviene validar Q4_K_M o superior con evaluaciones propias.
- Soporte de tool calling dependiente del tokenizer: requiere usar el tokenizer JiRack Precision y adaptar el procesador de tool calls, lo que añade complejidad de integración frente a modelos con formato estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_1b
- Tokenizer: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Demo en Spaces: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_1b
- Guía de QAT a GGUF TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_1b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_1b.md
- Guía de exportación a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_1b/blob/main/jirackultra_1b_onnx_export_guide.md
- Demo de producción ternaria: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-2B-chat
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- Sitio web: https://www.jirack.com
- Plugin de Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin de JetBrains: https://plugins.jetbrains.com/plugin/35073-jirack-agent
- Plugin de VS Code: https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- ToolBench: https://github.com/OpenBMB/ToolBench
- Gorilla (tool calling en Python): https://github.com/ShishirPatil/gorilla
- Spring AI Alibaba: https://github.com/alibaba/spring-ai-alibaba
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Modelo de referencia para tool calling: https://huggingface.co/xalss/Qwen2-7B-Instruct-glaive-function-calling
