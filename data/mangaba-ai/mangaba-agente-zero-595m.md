# mangaba-ai/Mangaba-Agente-Zero-595M

## Resumen

Mangaba-Agente-Zero-595M es un modelo de lenguaje de 595,2 millones de parametros desarrollado por Mangaba AI, especializado en llamada de herramientas (function calling) y construccion de agentes conversacionales en portugues e ingles. Su particularidad principal es que ha sido entrenado desde cero, sin partir de ningun modelo base de terceros: la linea comenzo con un modelo de 125M de pesos aleatorios, se amplio a 409M mediante clonacion de anchura (crecimiento 2x) y finalmente a 595M mediante crecimiento en profundidad, anadiendo 15 capas nuevas de forma que se preserva la funcion original.

La arquitectura sigue el estilo del decodificador Qwen3, con 45 capas, dimension de modelo 1.152, 18 cabezas de atencion (6 de clave/valor) y una ventana de contexto de 2.048 tokens. El modelo se entreno en dos noches sobre una unica NVIDIA L40S en un centro de datos de Brasil, partiendo de conjuntos de datos publicos: GigaVerbo-v2, FineWeb-Edu, CodeParrot-Clean y varios datasets de function calling (APIGEN, Glaive, Hermes y function-calling en portugues). Su relevancia radica en que demuestra que es posible construir un agente funcional con tool calling en portugues con un presupuesto de computo muy reducido y sin depender de pesos preentrenados ajenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (transformer denso, 45 capas, dim. 1.152, 18 cabezas, FFN 2.560) |
| Parametros totales | 595.243.008 (595,2 M; 37,7 M en embedding compartido con la salida) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16 en safetensors) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 45 capas con dimension 1.152, 18 cabezas de atencion (6 de clave/valor, 64 dimensiones por cabeza) y FFN de 2.560. Su tokenizador es un BPE propio en bytes con 32.768 tokens, que incluye los tokens especiales de tool calling como tokens unicos: etiquetas tools, tool_call y tool_response. El crecimiento de la linea se hizo en dos fases: de 125M a 409M mediante clonacion 2x de la anchura, y de 409M a 595M mediante crecimiento en profundidad, insertando 15 capas nuevas (una tras cada dos) como copias de la anterior con las proyecciones de salida zeradas, de modo que la diferencia en logits antes de entrenar es nula y el modelo nuevo responde igual que el 409M hasta el ajuste.

El preentrenamiento acumulado suma aproximadamente 1,72 mil millones de tokens repartidos en tres etapas: 1,13 B para el 125M, 0,29 B adicionales para el 409M y 0,30 B mas para el 595M (4 h 28 min sobre una L40S). La mezcla es la misma en todas las etapas e incluye portugues (45%, GigaVerbo-v2), FineWeb-Edu, CodeParrot-Clean y datasets de function calling. El postentrenamiento consistio en un ajuste agentico mas largo realizado en la noche del 24/12, recorriendo todas las conversaciones sin repeticion. No se indica el uso de RLHF o DPO en la informacion disponible; la linea tecnica menciona Muon en las etiquetas del modelo.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Llamada de herramientas (tool calling / function calling) con esquema formato OpenAI, emitiendo la llamada entre las etiquetas tool_call y tool_response.
- Decision de llamar a una herramienta o responder en texto segun convenga (evaluado en el dataset When2Call).
- Construccion de agentes con razonamiento en varios pasos, devolviendo resultados con mensajes de rol tool.
- Alta tasa de generacion de JSON valido en la salida de llamadas (96,1% en evaluacion).
- Soporte de plantilla de chat nativa en el tokenizador, que inyecta las herramientas en el formato de entrenamiento.
- Capacidad de generacion de codigo limitada al preentrenamiento con CodeParrot-Clean (sin evaluacion especifica publicada).

## Casos de uso

- Agentes de atencion al cliente en portugues: el modelo decide cuando consultar una API (por ejemplo, previsao do tempo o estado de un pedido) y cuando responder directamente en texto, con una tasa de acierto de decision del 100% en el conjunto When2Call.
- Orquestacion de herramientas en backend de voz o chat brasilenos: su salida JSON valida (96,1%) y su tamano reducido permiten desplegarlo en un servidor de baja capacidad para integrarlo con servicios internos.
- Asistentes de uso domestico o aplicaciones moviles con presupuesto de memoria reducido: con 595M de parametros en bfloat16 (~1,2 GB) cabe en una GPU de gama de consumo o incluso en CPU cuantizado, lo que lo hace adecuado para entornos privados sin conexion a la nube.
- Prototipado rapido de pipelines de tool calling en portugues: el modelo respeta el formato OpenAI, por lo que se puede conectar a frameworks de agentes sin adaptar el esquema.
- Enrutado de consultas en aplicaciones multilingues portugues/ingles: la tasa de acierto en la decision de llamar o responder permite utilizarlo como clasificador previo para decidir si una peticion requiere ejecutar una funcion.
- Investigacion sobre entrenamiento desde cero y tecnicas de crecimiento de modelos (hypercloning, depth growth, Muon): el repo publica los pesos intermedios y los articulos, lo que permite reproducir experimentos de escalado a presupuesto minimo.
- Generacion de codigo asistida en entornos ligeros, apoyada en su entrenamiento con CodeParrot-Clean, aunque sin evaluacion especifica de calidad en HumanEval u otros benchmarks.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index, `verified: false`). Evaluacion sobre 1.855 ejemplos separados antes del entrenamiento (xLAM, Glaive, ToolACE, When2Call y Hermes, en portugues e ingles), primer turno del asistente y generacion voraz:

| Conjunto de prueba | Ejemplos | JSON valido | Decision correcta | Nombre de herramienta | Llamada identica (nombre y argumentos) |
|---|---:|---:|---:|---:|---:|
| xLAM (ingles) | 325 | 99,4% | 99,7% | 96,9% | 78,2% |
| xLAM traducido (portugues) | 321 | 99,1% | 99,7% | 96,3% | 76,0% |
| Glaive | 175 | 100% | 89,1% | 64,9% | 59,5% |
| ToolACE (ingles) | 201 | 90,5% | 93,5% | 68,0% | 48,8% |
| ToolACE (portugues) | 201 | 92,1% | 94,0% | 68,6% | 44,2% |
| When2Call (EN y PT) | 568 | — | 100% | — | — |
| **General** | **1.855** | **96,1%** | **97,3%** | **84,8%** | **65,0%** |

Comparacion declarada frente al Mangaba-Agente-Zero-409M en los mismos ejemplos: +1,2 puntos en JSON valido, +0,8 en nombre de herramienta, +3,0 en llamada identica y -0,1 en decision. En Glaive el modelo de 595M queda por debajo del 409M, aunque el autor no aporta las cifras exactas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 o float16 (595,2M de parametros); en cuantizacion de 8 bits rondaria los 0,6-0,7 GB y en 4 bits unos 0,35-0,4 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el autor entrenó en una NVIDIA L40S; para inferencia son suficientes GPU de gama consumer como RTX 3060, RTX 4060 o superiores, y cabe sobradamente en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (biblioteca indicada por el autor), text-generation-inference (tag en el Hub), endpoints compatibles; para CPU o movil no se documentan formatos GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de contexto: 2.048 tokens de ventana, por lo que la memoria KV es muy reducida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling en portugues | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Mangaba-Agente-Zero-595M | 595,2 M | 2.048 | Si (entrenado especificamente, 97,3% de decision) | Apache 2.0 | Hugging Face |
| Mangaba-Agente-Zero-409M | ~409 M | No disponible | Si (cifras ligeramente inferiores segun el autor) | Apache 2.0 | Hugging Face |
| Mangaba-Agente-Zero-125M | ~125 M | No disponible | Si (version inicial de la linea) | Apache 2.0 | Hugging Face |
| Qwen3 de menor tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con modelos de terceros en la informacion proporcionada. La comparacion natural es con las versiones anteriores de la propia linea Mangaba, cuyas metricas generales se reportan como ligeramente inferiores en llamada identica y JSON valido.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (2.048 tokens): limita conversaciones largas y el encadenamiento de muchas herramientas en un mismo prompt.
- Solo portugues e ingles: el rendimiento en otros idiomas, incluido el castellano, no esta evaluado ni garantizado.
- Rendimiento inferior al 409M en el conjunto Glaive, segun reconoce el autor; la precision de llamada identica en ToolACE cae al 44,2% en portugues.
- Riesgo de alucinacion en nombres de herramientas (84,8% de acierto global) y argumentos: en ToolACE solo el 48,8% de las llamadas coinciden exactamente con la referencia en ingles.
- Modelo de 595M con solo 1,72 mil millones de tokens de preentrenamiento acumulado: conocimiento del mundo y calidad de generacion abierta muy limitados en comparacion con modelos de mayor escala.
- Evaluacion declarada por el autor con `verified: false`; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) disponibles.
- El formato de salida depende de la plantilla de chat y de los tokens especiales de tool calling; usarlo sin `apply_chat_template` puede degradar el formato.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar en dominio propio antes de desplegar en produccion.
- No hay cuantizaciones oficiales ni soporte documentado para llama.cpp/Ollama en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M
- Version anterior (409M): https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-409M
- Version inicial (125M): https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Version actual (v2): https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M-v2
- Coleccion de modelos base desde cero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Articulo tecnico: https://www.mangaba.ia.br/artigos/agente-595m-mais-fundo-em-duas-noites
- Articulo del 409M: https://www.mangaba.ia.br/artigos/agente-409m-crescido-em-uma-noite
- Articulo del 125M: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
