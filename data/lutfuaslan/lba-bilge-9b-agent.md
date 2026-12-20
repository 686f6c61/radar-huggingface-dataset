# lutfuaslan/LBA-Bilge-9B-Agent

## Resumen
LBA-Bilge-9B-Agent es un modelo de lenguaje de 9.031.693.312 parametros (aproximadamente 9B) especializado en llamada de herramientas (*tool calling*) y razonamiento agentico en turco. Lo desarrolla Lutfu ASLAN como un ajuste fino (SFT + DPO) sobre BILGEM-AI/Bilge-9B-base, un modelo base creado por TUBITAK BILGEM. El modelo esta disenado para elegir una herramienta de las que se le proporcionan, leer el resultado y encadenar la siguiente llamada cuando es necesaria, siguiendo el formato de llamada de herramientas de Qwen3/Hermes.

Su relevancia actual radica en que cubre un nicho poco atendido: agentes conversacionales y pipelines de function calling en turco, con soporte nativo para el esquema de herramientas estilo OpenAI y plantillas de chat que inyectan las definiciones de herramientas en el prompt. Se distribuye en pesos BF16 para Transformers y en cuatro cuantizaciones GGUF (Q8_0, Q4_K_M, Q4_K_S, IQ4_XS) pensadas para llama.cpp y llama-server. La longitud de contexto es de 4096 tokens, compartida entre definiciones de herramientas, conversacion y resultados de herramientas.

El modelo se publica bajo la licencia comunitaria TUBITAK Bilge (`bilge-community-1.0`), con avisos de marca y atribucion, y esta pensado para despliegues que requieran aprobacion humana en acciones irreversibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags del repositorio) |
| Parametros totales | 9.031.693.312 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | BF16 (Transformers); GGUF: Q8_0, Q4_K_M, Q4_K_S, IQ4_XS |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de BILGEM-AI/Bilge-9B-base, un transformer denso de aproximadamente 9B parametros con arquitectura Qwen3 (indicada en los tags del repositorio). El entrenamiento se realizo en dos fases: SFT (supervised fine-tuning) y DPO (Direct Preference Optimization), orientadas a tareas de llamada de herramientas, conversacion multi-turno y seguimiento de instrucciones en turco.

Los datos de entrenamiento combinan conjuntos abiertos de tool calling y chat en turco (Tuguberk/turkish-hermes-function-calling, atasoglu/turkish-tool-calling-10k, atakans/tr-agentic-tool-calling-v1, entre otros) junto con datos sinteticos generados especificamente para este modelo. El formato de llamada de herramientas es el de Qwen3/Hermes (`<tool_call>` en el prompt, segun la model card), y la plantilla de chat inyecta las definiciones de herramientas en el prompt, por lo que es necesario activar `--jinja` en llama-server. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset sintetico.

## Capacidades
- Generacion de texto conversacional en turco con formato ChatML.
- Llamada de herramientas (*tool calling*) y function calling en formato OpenAI, con salida en el formato Qwen3/Hermes.
- Razonamiento agentico multi-paso: lee resultados de herramientas y decide la siguiente llamada.
- Soporte de conversaciones multi-turno con roles `user`, `assistant` y `tool`.
- Capacidad de encadenar llamadas sucesivas cuando una tarea requiere varios pasos.
- Instrucciones de sistema personalizables (la model card recomienda indicar el nombre del modelo en el mensaje de sistema para evitar confusion con LBA-Bilge-9B-Chat).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso
- Asistentes de atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con contexto de hasta 4096 tokens y puede invocar herramientas como consulta de pedidos o estado de tickets, integrandose en un backend que ejecute las llamadas y devuelva resultados.
- Automatizacion de tareas empresariales con function calling: en pipelines que exponen APIs internas (CRM, ERP, calendario) como herramientas, el modelo selecciona la funcion adecuada y construye los argumentos en JSON, siempre que se validen los argumentos antes de ejecutar.
- Agentes de consulta de datos: el modelo puede recibir una pregunta en turco, elegir una herramienta de consulta a base de datos y encadenar una segunda llamada para formatear o resumir el resultado.
- Integracion en CI/CD y pipelines de desarrollo: aunque su foco es turco, puede usarse como capa de enrutamiento de herramientas en flujos donde las instrucciones y definiciones esten en turco, con validacion estricta de argumentos.
- Chatbots de dominio especifico con herramientas acotadas: por ejemplo, un asistente de reservas que llama a funciones de disponibilidad y confirmacion, con aprobacion humana obligatoria para acciones irreversibles.
- Prototipado rapido de agentes en local: gracias a las cuantizaciones GGUF (Q4_K_M de 5,53 GB), se puede desplegar con llama-server en una estacion de trabajo para pruebas de concepto de agentes en turco.
- Evaluacion de modelos agenticos en turco: util como referencia para comparar tecnicas de SFT/DPO en tool calling dentro de la comunidad hispanohablante interesada en modelos multilingues de nicho.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 18-19 GB en BF16 (pesos de 9B), 9,60 GB en Q8_0, 5,53 GB en Q4_K_M, 5,27 GB en Q4_K_S y 5,00 GB en IQ4_XS, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para BF16; RTX 4090 (24 GB) para BF16 con margen ajustado o para Q8_0; RTX 3090/4080 o GPUs con 8-12 GB para cuantizaciones Q4.
- Cabe en GPU de consumo: si, en RTX 3060 12GB o superiores con Q4_K_M/Q4_K_S/IQ4_XS; en GPUs de 8 GB puede requerir offload parcial o contexto reducido.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja` obligatorio), Transformers con safetensors, text-generation-inference (el repositorio incluye el tag `text-generation-inference` y `endpoints_compatible`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. El contexto maximo de 4096 tokens limita el tamano de prompts y resultados de herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LBA-Bilge-9B-Agent | 9,03B | 4096 | Tool calling en turco | bilge-community-1.0 | Hugging Face (BF16 + GGUF) |
| LBA-Bilge-9B-Chat | no disponible | no disponible | Chat en turco | bilge-community-1.0 (presumible) | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B (aprox.) | no disponible | Modelo base turco | bilge-community-1.0 | Hugging Face |
| Qwen3 (familia, referencia) | variable (0,6B-235B) | hasta 32K+ en variantes | Generalista multilingue | Apache-2.0 en la mayoria de variantes | Hugging Face |

La comparativa con modelos de proposito general como la familia Qwen3 es relevante porque el formato de llamada de herramientas de LBA-Bilge-9B-Agent sigue el esquema Qwen3/Hermes; sin embargo, LBA-Bilge-9B-Agent esta especializado en turco y limitado a 4096 tokens de contexto, mientras que las variantes Qwen3 suelen ofrecer contextos mayores y cobertura multilingue mas amplia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente con datos en turco, su rendimiento fuera del turco no esta garantizado.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede inventar valores para campos obligatorios ausentes en lugar de preguntar; es obligatorio validar los argumentos de cada llamada.
- Limitacion de contexto: 4096 tokens compartidos entre definiciones de herramientas, conversacion y resultados; los resultados largos deben truncarse antes de pasarlos al modelo.
- Riesgo de inyeccion de prompt: el texto contenido en resultados de herramientas puede manipular al modelo; deben eliminarse secretos, contrasenas y claves antes de enviar resultados.
- Riesgo de bucles y omision de pasos: el modelo puede repetir la misma llamada o saltarse un paso en cadenas largas; conviene fijar un limite de pasos.
- Restricciones de licencia: `bilge-community-1.0` es una licencia comunitaria con condiciones de atribucion y avisos de marca (LICENSE, NOTICE, TRADEMARK.md); debe revisarse antes de uso comercial.
- Caveat de produccion: las acciones irreversibles (borrado, pagos, envios de correo, cambios de registros) requieren aprobacion humana explicita; no deben ejecutarse solo porque el modelo lo solicite.
- Identidad: el modelo puede presentarse como LBA-Bilge-9B-Chat; se recomienda fijar el nombre en el mensaje de sistema.
- Dependencia de `--jinja` en llama-server para que la plantilla de chat escriba las definiciones de herramientas en el prompt.

## Enlaces
- Hugging Face: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Agent
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo hermano de chat: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Tuguberk/turkish-hermes-function-calling: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Dataset atasoglu/turkish-tool-calling-10k: https://huggingface.co/datasets/atasoglu/turkish-tool-calling-10k
- Dataset atakans/tr-agentic-tool-calling-v1: https://huggingface.co/datasets/atakans/tr-agentic-tool-calling-v1
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset zonay/turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Dataset egenksban10/tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Dataset AlicanKiraz0/Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset cisimcik/turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset AlicanKiraz0/Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
