# CMSManhattan/JiRackUltra_7b

## Resumen
JiRack Ultra 7B es un modelo de generacion de texto de 7.615.616.512 parametros, desarrollado por CMSManhattan, derivado de un modelo DeepSeek y refactorizado con soporte nativo para inferencia ternaria estilo BitNet (1,58 bits). Esta orientado a ejecucion en CPU con cuantizaciones GGUF listas para usar y una variante QAT para TQ_2 en llama.cpp y Ollama.

El modelo incorpora un tokenizador propio, JiRackPrecisionTokenizer, que anade etiquetas especificas para enrutamiento, contenido multimedia, vision, sonido, llamadas a herramientas y robotica, pensado para mejorar el tool calling en modelos pequenos. Se distribuye bajo licencia MIT y soporta 13 idiomas, con un enfoque de despliegue economico en infraestructura cloud y como modelo experto en configuraciones RAG.

Su relevancia actual radica en la combinacion de tamano de 7B con arquitectura ternaria y cuantizacion TQ_2, que busca reducir el consumo de memoria y habilitar inferencia en CPU, telefonos y equipos de escritorio sin GPU dedicada. La model card no especifica la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de DeepSeek, con soporte ternario (BitNet) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (TQ_2 / TQ2_0), Q4_K_M, Q3_K_M, ONNX QAT |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura transformer basada en DeepSeek, redesenhada por CMSManhattan con soporte nativo ternario en el estilo de BitNet (1,58 bits). La model card menciona refactorizacion con caracteristicas BitNet y cuantizacion QAT para producir pesos TQ_2 compatibles con llama.cpp y Ollama, incluyendo conversion a TQ2_0 con soporte de instrucciones AVX2 y AVX-512 para rendimiento en CPU.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que las cuantizaciones actuales se realizaron a partir del modelo FP16, y que ofrece servicios externos de QAT y doble QAT con ONNX, asi como protocolos para mitigar olvido catastrofico y mesetas de entrenamiento, sin especificar detalles tecnicos de esos procedimientos.

## Capacidades
- Generacion de texto en 13 idiomas.
- Etiquetas del tokenizador JiRackPrecisionTokenizer para enrutamiento, multimedia, vision, sonido, tool call y robotica.
- Soporte de tool calling y function calling, orientado a modelos expertos de dominio.
- Capacidad de actuar como modelo experto en despliegues RAG.
- "Jirack chat without reasoning", segun la model card, que implica un modo conversacional sin razonamiento (las etiquetas think no se detallan en la informacion disponible).
- Inferencia en CPU mediante cuantizaciones GGUF y ternarias.
- Uso en entornos agenticos y como modelo para IDE de programacion de agentes (integrados en la model card como plugins de Eclipse, JetBrains y VS Code).

## Casos de uso
- Atencion al cliente automatizada en entornos multilingues: el modelo soporta 13 idiomas y un tokenizador con etiquetas de enrutamiento, adecuado para clasificar y dirigir consultas hacia herramientas o flujos internos.
- Modelo experto en RAG: el autor lo posiciona explicitamente como "expert model in RAG deployments", util para responder sobre corpus propios combinando recuperacion con generacion en una ventana de contexto (longitud no disponible).
- Inferencia economica en cloud: orientado a reducir costes de infraestructura al ejecutarse en CPU con GGUF de 3,81-4,68 GB (Q3_K_M/Q4_K_M), lo que permite instancias sin GPU dedicada.
- Tool calling y automatizacion agentica: las etiquetas de tool call del tokenizador propio estan disenadas para mejorar la calidad de llamadas a herramientas en modelos pequenos, aprovechables en pipelines de agentes y automatizacion de flujos.
- Ejecucion en dispositivos locales: la model card menciona versiones Android para modelos de 2B y 8B (apks para telefonos de 4 GB y 8 GB de RAM) y aplicaciones de escritorio offline con UI propia.
- Integracion en IDE de agentes de programacion: plugins oficiales para Eclipse, JetBrains y VS Code que ejecutan los modelos JiRack fabrican localmente via Ollama, solicitando revision de cambios al usuario.
- Robotica y procesamiento multimedia: las etiquetas de robotica, vision y sonido del tokenizador apuntan a aplicaciones de control o procesamiento multimodal, aunque la informacion no confirma la implementacion completa de esas capacidades.
- Exportacion e integracion en servidores empresariales: guia de exportacion a ONNX y referencias a Spring Boot y librerias de tool calling (Spring AI Alibaba, Gorilla) para integracion en servicios enterprise.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia Full (variante Ollama referenciada): ~16,7 GB de RAM para 15,24 GB de pesos.
- VRAM/RAM para Q4_K_M: ~6,2 GB de RAM para 4,68 GB de pesos; variante recomendada por el autor.
- VRAM/RAM para Q3_K_M: ~5,3 GB de RAM para 3,81 GB de pesos.
- No se detallan requisitos de VRAM para FP16 ni para cuantizaciones ternarias TQ_2/TQ2_0, mas alla de su orientacion a CPU.
- Opciones de despliegue: llama.cpp, Ollama (imagenes `cmsmanhattan/jirack-ultra-7b-cpu:latest` y variantes Q4/Q3), ONNX, y un runtime propio de escritorio.
- CPU: soporte de AVX2 y AVX-512 para la cuantizacion TQ2_0, segun la documentacion de ternarizacion.
- Version movil: apks citados para telefonos de 8 GB de RAM (modelo 8B) y 4 GB de RAM (modelo 2B).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| JiRack Ultra 7B | 7,6B | No disponible | MIT | Ternario/BitNet, orientado a CPU, tokenizador propio con etiquetas de tool call |
| Qwen2-7B-Instruct | 7B aprox. | No disponible en esta ficha | No disponible | Referenciado en la model card como base para datasets de function calling |
| JiRackTernaryPrecision-8B-chat | 8B aprox. | No disponible | No disponible | Demo de produccion ternaria del mismo autor |

Los unicos modelos comparables presentes en la informacion son los referenciados por el propio autor; no hay datos de benchmarks que permitan cruzar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- No se publican benchmarks oficiales, por lo que el rendimiento real frente a modelos estandar de 7B no puede verificarse a partir de los datos disponibles.
- La longitud de contexto no este declarada, lo que impide planificar tareas de documentos largos sin medirla previamente.
- La model card incluye afirmaciones sobre socios (NVIDIA, FISERV) y servicios comerciales sin documentacion tecnica que las respalde en el repositorio.
- Las cuantizaciones actuales se generaron desde FP16; el autor indica que una mayor compresion ternaria requiere solicitarle QAT a medida, por lo que las ventajas de BitNet no estan activas en los pesos publicados por defecto.
- El uso de un tokenizador propio implica procesar las etiquetas especiales (routing, vision, sonido, robotica, tool call) de forma compatible con el modelo; descuidar esto puede degradar la calidad del tool calling.
- Las capacidades de vision, sonido y robotica se anuncian a partir de etiquetas del tokenizador, no esta confirmado en la informacion que el modelo procese realmente estas modalidades.
- Licencia MIT, sin restricciones de uso comercial declaradas, pero sin garantias de calidad ni soporte de produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_7b
- Guia QAT a llama.cpp GGUF TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_7b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0.md
- Guia de exportacion ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_7b/blob/main/jirackultra_7b_onnx_export_guide.md
- Tokenizador: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Demo ternario en produccion: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-8B-chat
- Demo en Space: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_7b
- Demos TQ2_0: https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Ollama del autor: https://ollama.com/cmsmanhattan
- Android: https://play.google.com/store/apps/developer?id=CMS+Manhattan
- Escritorio: https://apps.microsoft.com/search/publisher?name=CMS+Manhattan&hl=en-US&gl=US
- Descarga runtime escritorio: https://huggingface.co/CMSManhattan/JiRack-runtime
- IDE de agentes: https://www.jirack.com
- Plugin Eclipse: https://marketplace.eclipse.org/content/jirack-coding-agent
- Plugin JetBrains: https://plugins.jetbrains.com/plugin/35073-jirack-agent
- Plugin VS Code: https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- Libreria de tool calls (Java, Spring AI Alibaba): https://github.com/alibaba/spring-ai-alibaba
- Libreria de tool calls (Python, Gorilla): https://github.com/ShishirPatil/gorilla
- ToolBench: https://github.com/OpenBMB/ToolBench
- Datasets de function calling referenciados: https://huggingface.co/xalss/Qwen2-7B-Instruct-glaive-function-calling y https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
