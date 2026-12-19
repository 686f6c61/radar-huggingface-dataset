# Nanthasit/sakthai-plus-1.5b

## Resumen

sakthai-plus-1.5b es un modelo de generacion de texto de 1.543.714.304 parametros (~1,54B) desarrollado por Nanthasit, obtenido mediante fine-tuning supervisado (SFT) con rsLoRA y fusion posterior de pesos sobre Qwen/Qwen2.5-1.5B-Instruct. Su proposito principal es el uso como asistente conversacional especializado en tool calling y function calling, con salida en formato de etiquetas tool_call y argumentos JSON, orientado a agentes y despliegue en CPU.

El modelo se presenta como parte de la familia SakThai y esta marcado como DEPRECATED en su propia model card: el autor indica que ha sido superado por sakthai-context-3b-merged-v1 y sakthai-context-0.5b-merged-v8, y reporta un solapamiento de benchmarks con un 27,4% de BFCL v3 AST. Aun asi, conserva interes como ejemplo de fine-tuning ligero de Qwen2.5-1.5B para tool calling con cuantizacion q4_k_m y ejecucion en llama.cpp.

La relevancia actual es limitada: se trata de un modelo pequeno (1,54B), solo en ingles, con licencia Apache 2.0 y 172 descargas en los ultimos 30 dias. Es util para quien necesite un modelo de bajo coste con salida estructurada de llamadas a herramientas, pero no para cargas de produccion exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4_k_m (usada en los benchmarks de tool calling); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados); compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1,54B parametros. Sobre esa base se aplico un fine-tuning supervisado (SFT) con adaptadores rsLoRA, seguido de la fusion de los pesos resultantes en el modelo completo (tipo "merged"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre si se emplearon tecnicas de RLHF o DPO.

Los datos de entrenamiento declarados son dos conjuntos del propio autor: Nanthasit/sakthai-combined-v11 y Nanthasit/SimpleToolCalling. El objetivo del entrenamiento es la generacion de llamadas a herramientas en un formato concreto de etiquetas tool_call con argumentos en JSON, tal como muestran los ejemplos de la model card (por ejemplo, send_email o get_weather). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con rol de asistente.
- Tool calling y function calling con salida estructurada en etiquetas tool_call y argumentos JSON.
- Soporte de agentes y razonamiento multi-paso orientado a la seleccion y ejecucion de herramientas.
- Generacion de argumentos JSON validos para funciones (segun los benchmarks declarados, tasa de exito del 100% en la prueba de llama.cpp).
- Razonamiento de sentido comun basico y resolucion de problemas matematicos sencillos (GSM8K: 50,9).
- Capacidad multilingue limitada: solo se declara ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de agentes con herramientas: el modelo puede recibir una peticion del usuario y emitir una llamada a funcion con argumentos JSON, integrándose en un bucle de agente que ejecute la herramienta y devuelva el resultado.
- Automatizacion de correo y notificaciones: a partir de instrucciones en lenguaje natural, genera llamadas como send_email con destinatario, asunto y cuerpo, tal como se muestra en los ejemplos de la model card.
- Consultas de informacion estructurada: puede invocar funciones como get_weather con parametros de ubicacion, util en asistentes de consulta de datos.
- Despliegue en CPU y entornos con recursos limitados: al ser un modelo de 1,54B y soportar cuantizacion q4_k_m en llama.cpp, es adecuado para inferencia local en equipos sin GPU dedicada.
- Prototipado rapido de pipelines de function calling: sirve para validar esquemas de herramientas y flujos de agente antes de migrar a modelos mayores de la misma familia.
- Clasificacion y enrutado de peticiones: su tasa de acierto en seleccion de herramienta (84,8% declarado) permite usarlo como primer filtro para decidir que funcion invocar en un sistema mayor.
- Educacion y experimentacion: como modelo pequeno y con licencia Apache 2.0, es util para estudiar tecnicas de SFT con rsLoRA y fusion de pesos.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card. No se han verificado de forma independiente.

| Benchmark | Metrica | Valor | Dataset / condiciones |
|---|---|---|---|
| Tool-Calling Accuracy | Tool Call Success Rate | 1,0 (100%) | llama.cpp tool-calling (3-trial, q4_k_m) |
| Tool-Calling Accuracy | Valid JSON Arguments | 1,0 (100%) | llama.cpp tool-calling (3-trial, q4_k_m) |
| Tool-Calling Accuracy | Correct Answer Rate | 1,0 (100%) | llama.cpp tool-calling (3-trial, q4_k_m) |
| Tool-Calling Accuracy | Selection Accuracy | 84,8 | llama.cpp tool-calling (3-trial, q4_k_m) |
| Tool-Calling Accuracy | Arguments Accuracy | 33,7 | llama.cpp tool-calling (3-trial, q4_k_m) |
| Tool-Calling Accuracy | Strict Accuracy | 33,7 | llama.cpp tool-calling (3-trial, q4_k_m) |
| Commonsense Reasoning | WinoGrande (WSC) | 59,6 | lighteval |
| Commonsense Reasoning | HellaSwag | 34,0 | lighteval |
| Commonsense Reasoning | GSM8K | 50,9 | lighteval |

La model card menciona ademas un 27,4% de BFCL v3 AST para este modelo, en el contexto del aviso de deprecacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano (1,54B parametros) y la cuantizacion q4_k_m, la inferencia cabe holgadamente en GPUs de consumo y en CPU.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU consumer con 4-8 GB de VRAM es suficiente en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, el modelo esta etiquetado con cpu-inference y se evaluo con llama.cpp en q4_k_m.
- Opciones de despliegue: transformers, llama.cpp, text-generation-inference (la model card incluye la etiqueta text-generation-inference y endpoints_compatible). No se mencionan vLLM, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 18,5 GB (pesos completos en safetensors); la model card indica 17,3 GB de almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-plus-1.5b (este) | 1,54B | Pesos completos | 27,4% (segun aviso de deprecacion) | Apache 2.0 | Hugging Face, deprecado |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B | Adaptador LoRA | 61,4% | No disponible | Hugging Face |
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | 74,3% | No disponible | Hugging Face |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | No disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | Pesos completos | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia SakThai citados por el autor y al modelo base, ya que no se proporcionan datos de otros modelos de tool calling de tamano similar.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el autor: se recomienda usar sakthai-context-3b-merged-v1 o sakthai-context-0.5b-merged-v8 en su lugar.
- Solapamiento de benchmarks con un 27,4% de BFCL v3 AST, lo que sugiere posible contaminacion o evaluacion poco representativa.
- Solo soporta ingles; no se declara capacidad multilingue.
- La precision de argumentos es baja (33,7% en Arguments Accuracy y Strict Accuracy), por lo que puede generar argumentos incorrectos aunque el JSON sea valido.
- Riesgo de alucinacion inherente a un modelo de 1,54B; no se han publicado evaluaciones de fidelidad.
- No se dispone de informacion sobre sesgos, datos de entrenamiento detallados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el estado de deprecacion y la falta de soporte continuo son un riesgo para produccion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-plus-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v11
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/SimpleToolCalling
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado (3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo recomendado (1.5B, adaptador): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo recomendado (0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
