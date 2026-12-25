# ggufvault/granite-4.0-micro-GGUF

## Resumen
Granite 4.0 Micro es un modelo de lenguaje de 3,40 mil millones de parámetros, desarrollado por IBM, con arquitectura híbrida GraniteMoeHybridForCausalLM y una ventana de contexto de hasta 131.072 tokens. Su propósito es ofrecer un modelo base compacto y versátil para tareas conversacionales, con capacidad multilingüe y pensada para su uso en despliegues ligeros.

Esta ficha analiza específicamente la variante GGUF cuantizada del modelo, publicada por el usuario ggufvault bajo el identificador `ggufvault/granite-4.0-micro-GGUF`. La cuantización estática de tipo K-Quant, generada con llama.cpp, incluye los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar el modelo en entornos locales con herramientas como Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

La relevancia de esta versión GGUF radica en que reduce la barrera de entrada para usuarios con hardware modesto, manteniendo la licencia Apache 2.0 del modelo original y ofreciendo un template de chat con soporte para herramientas y documentos en formato XML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (híbrida MoE) |
| Parámetros totales | 3.402.836.480 (3,40B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura GraniteMoeHybridForCausalLM, una arquitectura híbrida que combina mecanismos de mezcla de expertos (MoE) con componentes lineales de atención. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en la fase de alineación.

La versión GGUF ha sido cuantizada por ggufvault mediante conversión estática K-Quant con llama.cpp, usando como corpus de calibración el conjunto `bartowski_v6`, que combina datos de chat multiturno, llamadas a funciones, matemáticas con razonamiento encadenado y fragmentos de código. La documentación de esta variante menciona etiquetas think para el modo de razonamiento, y el template de chat incluido soporta herramientas y documentos en etiquetas XML.

## Capacidades
- Generación de texto conversacional con contexto de hasta 131.072 tokens.
- Soporte de tool calling y function calling mediante etiquetas XML `<tools>` y `<tool_call>`.
- Capacidad de agentes y razonamiento multi-paso, con plantilla que gestiona llamadas a herramientas encadenadas.
- Procesamiento de documentos externos proporcionados en el prompt mediante etiquetas `<documents>`.
- Capacidad multilingüe (sin lista de idiomas confirmada en la información disponible).
- Modo de razonamiento con etiquetas think, según la documentación del template.
- Compatibilidad con numerosos motores de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso
- Asistentes conversacionales locales: el modelo puede gestionar diálogos multiturno con contexto extenso, útil para aplicaciones de escritorio o entornos sin conexión a internet.
- Automatización de atención al cliente: su soporte de tool calling permite conectar el modelo a APIs de backend para consultar pedidos, tickets o bases de conocimiento.
- Análisis de documentos largos: con 131.072 tokens de contexto y soporte de documentos en etiquetas XML, puede resumir o responder preguntas sobre contratos, manuales o informes extensos.
- Generación de código asistida: integrable en entornos de desarrollo mediante Ollama o LM Studio, útil para completar fragmentos y sugerir soluciones en proyectos de tamaño medio.
- Chatbots con acceso a herramientas en productos de consumo: el formato XML de llamadas a funciones es compatible con frameworks que analizan respuestas estructuradas.
- Evaluación y prototipado de agentes: el bajo coste de ejecución local permite iterar en el diseño de pipelines multi-paso sin depender de servicios en la nube.
- Docencia e investigación en IA: su tamaño de 3,40B permite ejecutarlo en equipos de laboratorio para experimentar con cuantizaciones y comparar el impacto de Q4_K_M frente a Q8_0 en la calidad de las respuestas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 2 y 4 GB para Q4_K_M, y entre 4 y 6 GB para Q8_0, dependiendo de la longitud de contexto utilizada.
- GPU recomendadas: NVIDIA RTX 3060, RTX 4060, RTX 4070 y superiores; también funciona en Apple Silicon (M1/M2/M3) mediante llama.cpp.
- Compatible con GPUs de consumo (RTX 3060 o superior, GPUs integradas de Apple Silicon); también puede ejecutarse en CPU exclusiva con un rendimiento moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card).
- Latencia y throughput: no se han publicado mediciones específicas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite 4.0 Micro (GGUF) | 3,40B | 131.072 | Apache 2.0 | GGUF, transformers | Modelo híbrido MoE con tool calling |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | GGUF, transformers | Contexto menor, sin arquitectura híbrida documentada |
| Llama 3.2 3B | 3,21B | 131.072 | Llama 3.2 Community License | GGUF, transformers | Licencia restrictiva para uso comercial en ciertos casos |
| Phi-3.5-mini | 3,8B | 131.072 | MIT | GGUF, transformers | Arquitectura transformer densa |

La información sobre arquitectura y contexto de los modelos comparados se basa en conocimiento general de la categoría; no se dispone en esta ficha de resultados de benchmarks que permitan comparar directamente el rendimiento.

## Limitaciones y advertencias
- Sesgos: no se dispone de información específica sobre sesgos del modelo base en esta variante GGUF; deben evaluarse antes de su uso en producción.
- Riesgo de alucinación: como cualquier modelo de 3,40B, el riesgo de generar respuestas incorrectas aumenta en tareas abiertas y con poca información contextual.
- Limitaciones de idioma: no se ha publicado la lista exacta de idiomas soportados; se recomienda validar el comportamiento en español antes de desplegarlo.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial, siempre que se cumplan los términos de la licencia.
- Caveat importante: la cuantización Q4_K_M reduce la precisión numérica y puede degradar el rendimiento en tareas sensibles; para producción crítica se recomienda validar la variante Q8_0 o el modelo base sin cuantizar.
- El template de chat incluido en el GGUF debe cargarse con `--jinja` en llama.cpp para que el soporte de herramientas y documentos funcione correctamente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
