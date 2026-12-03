# CMSManhattan/JiRackUltra_7b

## Resumen
JiRack Ultra 7B (CPU) es un modelo de generación de texto de 7.615.616.512 parámetros publicado por CMSManhattan en Hugging Face y derivado de un modelo DeepSeek, según indica el autor en la model card. Su propuesta principal es la inferencia eficiente en CPU mediante una arquitectura ternaria de estilo BitNet (1.58 bits) y cuantizaciones GGUF listas para usar, con el objetivo declarado de reducir costes de infraestructura en despliegues cloud y en entornos sin GPU.

El modelo se distribuye bajo licencia MIT, soporta 13 idiomas (inglés, chino, japonés, coreano, francés, español, portugués, alemán, italiano, ruso, árabe, vietnamita y tailandés) y está etiquetado para tareas de routing, tool calling, robótica, multimedia y generación de código. El autor acompaña el modelo con un tokenizador propio (JiRackPrecisionTokenizer) orientado a mejorar el tool calling en modelos pequeños y con variantes GGUF (Q4_K_M, Q3_K_M, Q2_K) y contenedores Docker para despliegue en CPU.

La relevancia actual del modelo reside en su enfoque de compresión extrema (ternario) para ejecución local y en su ecosistema de herramientas asociado (plugins de IDE, app Android, UI de escritorio, servidor Java con ONNX). No obstante, la información pública disponible es limitada: no se han publicado resultados de benchmarks ni detalles completos del proceso de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en DeepSeek, con soporte ternario nativo estilo BitNet (1.58 bits); detalles de capas y atención no disponibles |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario TQ_2 / TQ2_0 (Llama.cpp, con AVX2 y AVX-512), GGUF Q4_K_M, Q3_K_M, Q2_K; FP16 como referencia; exportación a ONNX |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX (exportación) |

## Arquitectura y entrenamiento
El modelo se presenta como un transformer derivado de DeepSeek y "refactorizado" con características BitNet, es decir, con pesos ternarios (-1, 0, +1) que permiten una multiplicación matricial muy eficiente en CPU. El autor menciona que las cuantizaciones actuales se generaron a partir del modelo en FP16 y que la arquitectura ternaria permite una compresión adicional mediante QAT (Quantization-Aware Training) personalizado por tarea, incluyendo doble QAT vía ONNX. También se mencionan adaptaciones del proceso de entrenamiento para evitar olvido catastrófico y mesetas tempranas, aunque sin detallar la metodología.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El autor indica que el modelo incorpora un tokenizador actualizado (JiRackPrecisionTokenizer) con etiquetas específicas para routing, media, visión, sonido, tool call y robótica, diseñado para mejorar la calidad del tool calling en modelos pequeños. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades
- Generación de texto conversacional multilingüe en 13 idiomas.
- Tool calling y function calling, reforzado mediante el tokenizador propio y ejemplos basados en ToolBench y Hermes function calling.
- Routing y etiquetado especializado (tags de routing, media, visión, sonido y robótica en el tokenizador).
- Generación de código y soporte declarado para agentes de codificación (plugins de VS Code, JetBrains y Eclipse).
- Razonamiento multi-paso y uso como modelo experto en despliegues RAG.
- Capacidades declaradas de robótica y multimedia a través de etiquetas del tokenizador, sin detalles técnicos publicados.
- Ejecución en CPU con instrucciones AVX2 y AVX-512 mediante cuantización ternaria.
- Variante de chat sin razonamiento disponible en Ollama.

## Casos de uso
- Atención al cliente automatizada en CPU: el modelo puede gestionar conversaciones multi-turno en servidores sin GPU, lo que reduce el coste de infraestructura en comparación con despliegues basados en aceleradores.
- Tool calling en aplicaciones empresariales: su tokenizador específico y los ejemplos con Spring AI (Java) y Gorilla (Python) permiten integrarlo en backends corporativos para invocar APIs de forma estructurada.
- Agente de codificación local: los plugins para VS Code, JetBrains y Eclipse permiten usarlo como asistente de código en un PC doméstico vía Ollama, con revisión de cambios antes de aplicarlos.
- RAG como modelo experto: el autor lo posiciona explícitamente como modelo experto en despliegues RAG, donde la latencia y el coste por consulta son críticos.
- Chat offline en dispositivos móviles: existen builds para Android (modelo 8B para teléfonos con 8 GB de RAM), útil en entornos sin conectividad.
- Despliegue en contenedores Docker: las variantes Q4_K_M, Q3_K_M y Q2_K permiten ajustar el equilibrio calidad/memoria en servidores con recursos limitados (desde ~4,5 GB de RAM con Q2_K).
- Routing y clasificación de intenciones: las etiquetas de routing del tokenizador permiten usarlo como componente de enrutamiento en sistemas multi-agente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada según las variantes oficiales: Full 15,24 GB (~16,7 GB de RAM), Q4_K_M 4,68 GB (~6,2 GB), Q3_K_M 3,81 GB (~5,3 GB), Q2_K 3,02 GB (~4,5 GB).
- Inferencia en CPU con soporte para instrucciones AVX2 y AVX-512 en la cuantización ternaria TQ2_0.
- GPU no necesaria; el modelo está optimizado para CPU. No se especifican GPU recomendadas ni requisitos de VRAM para aceleración.
- Cabe en hardware de consumo: la variante Q4_K_M (~6,2 GB de RAM) es viable en portátiles convencionales; la variante de 2B asociada está pensada para teléfonos con 4 GB de RAM.
- Opciones de despliegue: Llama.cpp, Ollama, Docker (imágenes cmsmanhattan/jirack-ultra-7b-cpu), exportación a ONNX con servidor Java, y UI de escritorio y Android propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| JiRack Ultra 7B | 7,62 B | no disponible | Ternario, GGUF, ONNX | MIT | CPU de bajo consumo, tool calling |
| Qwen2-7B-Instruct | 7,6 B | 32.768 tokens (según especificación pública de Qwen2) | GGUF, AWQ, GPTQ | Apache 2.0 | Propósito general, multilingüe |
| BitNet b1.58 (Microsoft) | ~3 B y variantes | no disponible en esta ficha | Ternario | MIT (research) | Investigación en modelos ternarios |

La comparación con Qwen2-7B-Instruct se justifica por el tamaño y por ser la base citada en los ejemplos de tool calling del autor. BitNet b1.58 es la referencia académica del enfoque ternario. No se dispone de datos de rendimiento comparativos para JiRack Ultra 7B.

## Limitaciones y advertencias
- No se han publicado benchmarks, por lo que no es posible verificar las capacidades declaradas (tool calling, robótica, routing) con datos objetivos.
- La model card contiene afirmaciones de marketing y enlaces a productos externos; conviene tratarla con cautela y validar el modelo en el caso de uso concreto.
- La información sobre el proceso de entrenamiento (datos, tokens, RLHF/DPO) es inexistente, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo y código.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con ventanas largas.
- Aunque la licencia es MIT, el modelo deriva de DeepSeek; conviene revisar las condiciones de la licencia del modelo original antes de un uso comercial a gran escala.
- El soporte de Ollama para producción se describe como "en progreso", por lo que la estabilidad en ese entorno no está garantizada.
- Las capacidades de visión, sonido y robótica se anuncian como etiquetas del tokenizador, no como módulos multimodales verificados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_7b
- Tokenizador: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Demo de chat: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_7b
- Demo ternaria de producción: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-8B-chat
- Guía QAT a Llama.cpp GGUF TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_7b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0.md
- Guía de exportación a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_7b/blob/main/jirackultra_7b_onnx_export_guide.md
- Ollama: https://ollama.com/cmsmanhattan
- Sitio web: https://www.jirack.com
- Plugin Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin JetBrains: https://plugins.jetbrains.com/plugin/35073-jirack-agent
- Plugin VS Code: https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- ToolBench: https://github.com/OpenBMB/ToolBench
- Spring AI Alibaba: https://github.com/alibaba/spring-ai-alibaba
- Gorilla: https://github.com/ShishirPatil/gorilla
