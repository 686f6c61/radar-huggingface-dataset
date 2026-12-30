# ETME-TECH/EliasAI-Micro-v4.2

## Resumen
EliasAI-Micro-v4.2 es un modelo de generacion de texto de tipo conversacional, razonamiento y tool calling, desarrollado por ETME TECH (Elias Rickert) como un fine-tune de Qwen/Qwen3.5-2B. Con unos 1,95B de parametros en el backbone de texto (1.881.825.088 en los metadatos del Hub), esta disenado como modelo ligero de borde y escritorio, con foco principal en aleman y soporte secundario de ingles y codigo.

La relevancia del modelo radica en su pipeline de post-entrenamiento en cuatro etapas (SFT con rsLoRA, RLVR/GRPO con verificadores deterministas, CPO-SimPO y un model soup en espacio de pesos) y en un enfasis explicito en estilo natural en aleman, razonamiento adaptativo mediante etiquetas think y tool calling con moderacion. Su arquitectura hibrida combina 18 capas Gated-DeltaNet y 6 capas de atencion completa, con contexto nativo de hasta 262.144 tokens.

El modelo se publica bajo licencia Apache 2.0 en formatos BF16 safetensors y GGUF (Q8_0, Q4_K_M y una variante Q4_0 para ARM), pensados para ejecutarse desde Raspberry Pi 5 hasta GPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM hibrida: 18 capas Gated-DeltaNet + 6 capas de atencion completa |
| Parametros totales | ~1,95B en el backbone de texto (1.881.825.088 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Nativa hasta 262.144 tokens; post-entrenamiento hasta 5.120 tokens sin truncado |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0 (ARM); BF16 sin cuantizar |
| Idiomas soportados | Aleman (primario, `de`), ingles (secundario, `en`) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B como backbone de texto, con el tower de vision congelado y entrenamiento unicamente sobre las 186 proyecciones de lenguaje del backbone de texto. La arquitectura consta de 24 capas (18 de Gated-DeltaNet y 6 de atencion completa), con `hidden_size = 2048`, `intermediate_size = 6144`, 8 cabezas de query, 2 cabezas KV (`head_dim = 256`) y, en las capas de atencion lineal, 16 cabezas de key/value con `head_dim = 128`. El vocabulario alcanza 248.320 tokens y `tie_word_embeddings` esta activado.

El post-entrenamiento se organizo en cuatro etapas: primero un SFT anti-olvido con rsLoRA (`r=64`, `alpha=64`) sobre unos 8.080 dialogos curados de seis ambitos (matematicas y logica verificadas, codigo Python con tests unitarios, depuracion tecnica, restricciones estrictas de formato, codigo web/UI, MCP tool calling y conversacion general en aleman), con 30% de system-prompt dropout, 35% de dropout de historial multi-turno con etiquetas think y "completion-only loss" hasta 5.120 tokens. Despues se aplico RLVR mediante GRPO con verificadores deterministicos en Python (SymPy, tests unitarios aislados, reglas de formato, validacion de esquemas de tool call y control de moderacion). La tercera etapa fue CPO-SimPO sobre pares de contraste on-policy, con un anclaje NLL para evitar el colapso de entropia. Finalmente se realizo un model soup en espacio de pesos en BF16, combinando el 70% del SFT, el 10% del GRPO y el 20% del SimPO.

## Capacidades
- Generacion de texto conversacional en aleman natural, con enfasis en evitar muletillas de asistente, spam de emojis y estructuras rigidas.
- Razonamiento adaptativo con etiquetas think: respuestas breves en preguntas simples y desarrollo paso a paso en matematicas, logica, depuracion, codigo y explicaciones; desactivable con `enable_thinking=false` en la plantilla de chat.
- Tool calling y function calling en formato Qwen/Hermes (`<tools>`, `<tool_call>`, `<tool_response>`), con soporte para llamadas paralelas, multi-paso y esquemas MCP personalizados.
- Moderacion en el uso de herramientas: no invoca herramientas innecesariamente en charla simple, calculo mental sencillo o conocimiento general aunque haya tools activas.
- Generacion de codigo Python con tests unitarios y codigo web/UI.
- Robustez con y sin system prompt, gracias al entrenamiento con system-prompt dropout y dropout de historial multi-turno.
- Capacidad de grounding dinamico desde system prompt (datos de aplicacion, precios, horarios, contexto en vivo).
- Soporte bilingue aleman-ingles con codigo como dominio adicional.
- No dispone de capacidades de vision, audio ni multimodalidad en este paquete.

## Casos de uso
- Asistente de escritorio en aleman: integrado via llama.cpp u Ollama con la cuantizacion Q4_K_M (1,20 GB), el modelo cabe en portatiles y ofrece conversacion multi-turno con etiquetas think activables; su toneo natural en aleman lo hace adecuado para interfaces de uso diario.
- Chatbot de atencion al cliente sobre Raspberry Pi 5: la variante GGUF ARM Q4_0 (1,12 GB) permite desplegar un asistente local que gestiona conversaciones con cierto contexto y funciona tanto con system prompt de marca como sin el, gracias al dropout de system prompt del entrenamiento.
- Automatizacion de herramientas con MCP: el soporte nativo de `<tool_call>` multi-paso y de esquemas MCP permite conectar el modelo a APIs externas (calendarios, consultas a bases de datos, webs) con la ventaja de que el modelo no invoca herramientas innecesariamente en interacciones triviales.
- Generacion y depuracion de codigo en pipelines de CI: su SFT sobre codigo Python con tests unitarios y su razonamiento en etiquetas think le permiten actuar como assistente de revision de pull requests o explicacion de errores en entornos con recursos limitados.
- Asistente de matematicas y logica en educacion: el pipeline de RLVR con verificadores SymPy reduce los errores en calculo y el thinking adaptativo evita respuestas largas innecesarias, lo que encaja en aplicaciones de ayuda al estudio en aleman.
- Prototipado de agentes ligeros: con un modelo de menos de 2B de parametros en BF16 (3,51 GB), un equipo puede ejecutar el modelo en vLLM para pruebas de agentes multi-paso y grounding dinamico antes de escalar a modelos mayores.
- Integracion en aplicaciones moviles en aleman: el formato GGUF Q4_0 ARM de 1,12 GB y el tamano de contexto nativo de 262K tokens faciles de limitar a 5.120 en la practica permiten ejecucion en smartphones Android o Apple Silicon sin conexion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada de inferencia: BF16 completo ~3,51 GB de pesos (con overhead de KV cache y activaciones, cabe en GPU de 8 GB); Q8_0 ~1,87 GB (GPU de 4 GB suficiente en practica); Q4_K_M ~1,20 GB y Q4_0 ARM ~1,12 GB; para ARM CPU-only el consumo adicional de RAM dependera del contexto, pero con 5.120 tokens es moderado.
- GPU recomendadas: GPU de escritorio con 8 GB o mas para BF16 (RTX 3060, RTX 4060, etc.); tarjetas de 4 GB bastan para Q8_0; no se indica soporte optimizado para A100 o H100, aunque vLLM puede aprovechar ese hardware en BF16.
- CABE en GPU de consumo: si, en practicamente cualquier GPU reciente de 4-8 GB segun cuantizacion.
- Ejecucion en CPU y ARM: documento y model card indican ejecucion directa en Raspberry Pi 5 (Q4_K_M y Q4_0 ARM), portatiles y smartphones; tambien en Apple Silicon.
- Opciones de despliegue: transformers, vLLM (para BF16), llama.cpp y Ollama (para las variantes GGUF), TGI y otros motores compatibles con GGUF o safetensors. El repo incluye chat_template.jinja con soporte de think y tool call.
- Latencia y throughput estimados: no se han publicado cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EliasAI-Micro-v4.2 | ~1,95B | 262.144 nativo (5.120 en post-entrenamiento) | Apache 2.0 | Fine-tune aleman con imagenes GGUF y soporte MCP/thinking |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Apachensegun modelo base | Modelo base del que deriva el EliasAI |
| Qwen3 1.7B | ~1,7B | 32.768 (tipico) | Apache 2.0 | Alternativa generica multilingue con thinking |
| Gemini Flash o Llama 3.2 1B | ~1B-3B | 128K en algunos casos | Apache 2.0 en Llama 3.2 | Alternativas ligeras multilingues; no especializadas en aleman |

## Limitaciones y advertencias
- Idiomas limitados: aunque soporta aleman e ingles, no hay evaluacion publicada de calidad en otros idiomas; un uso en castellano no esta contrastado y podria degradar.
- Sesgos conocidos: al ser un fine-tune de Qwen3.5-2B con datos curados por el autor, los sesgos del modelo base y de los dialogos de entrenamiento no han sido evaluados externamente.
- Riesgo de alucinacion: modelo de ~2B de parametros, con riesgo no despreciable en conocimiento factual, citas y datos actuales; la model card recomienda grounding dinamico desde system prompt.
- Sin benchmarks publicados: no existen tablas de MMLU, HumanEval ni similares en la informacion proporcionada, por lo que la calidad no esta verificada por terceros.
- Tool calling: el soporte MCP y de herramientas depende de esquemas correctos y buena prompt engineering; el modelo intenta moderar las llamadas, pero en produccion conviene validar argumentos antes de ejecutar.
- Thinking adaptativo: el uso de etiquetas think puede consumir tokens y aumentar latencia si se deja activo en produccion; es recomendable gestionar `enable_thinking` segun el caso.
- Licencia Apache 2.0 apropiada para uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B (la informacion disponible indica Apache 2.0 sin mas detalle).
- Repositorio muy reciente (creado el 2026-12-30, 0 descargas, 0 likes) sin validacion de la comunidad, por lo que no hay reportes independientes de calidad o estabilidad.
- Documentacion mayoritariamente en aleman; la model card no ofrece cifras de latencia ni resultado de pruebas comparativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-Micro-v4.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Web del autor (ETME TECH): https://etme.tech
