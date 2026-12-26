# mangaba-ai/Mangaba-Agente-Zero-595M-v2

## Resumen

Mangaba-Agente-Zero-595M-v2 es un modelo de lenguaje de 595,2 millones de parametros desarrollado por Mangaba AI (Brasil), entrenado integramente desde pesos aleatorios y especializado en llamada a herramientas (function calling / tool calling) en portugues e ingles. La ficha corresponde a la segunda version de la familia Agente-Zero-595M, obtenida mediante una noche adicional de ajuste supervisado sobre una mezcla de datos reequilibrada.

El modelo emplea una arquitectura de decodificador estilo Qwen3 con 45 capas, dimension de 1.152, 18 cabezas de atencion (6 de clave/valor) y longitud de contexto de 2.048 tokens, con tokenizer BPE en bytes propio de 32.768 tokens que incluye etiquetas de llamada a herramienta como tokens unicos. La innovacion principal de la linea es el crecimiento del modelo por etapas (model growth): nacio con 125M, se ensancho a 409M por clonacion de anchura y se profundizo a 595M por insercion de capas con proyecciones de salida inicializadas a cero, de modo que el ajuste parte de un modelo funcionalmente equivalente al anterior.

Es relevante para desarrolladores porque demuestra que un modelo sub-1B, entrenado solo con datos publicos y con licencia Apache 2.0, puede alcanzar un 97,2 % de JSON valido y un 98,0 % de acierto en la decision de invocar o responder frente a 1.855 ejemplos de evaluacion en portugues e ingles, lo que lo hace viable para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (transformer), 45 capas, dimension 1.152, 18 cabezas (6 de clave/valor, 64 por cabeza), FFN 2.560 |
| Parametros totales | 595,2 millones (37,7 M en embedding, compartido con la salida) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; el autor usa bfloat16 en el ejemplo) |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de solo decodificador con la configuracion citada en Qwen3 (atencion con 6 cabezas de clave/valor sobre 18 de consulta, FFN de 2.560 de dimension). El tokenizer es un BPE en bytes propio de 32.768 tokens, con los literalmente denominados tokens de herramienta (el delimitador de llamada a herramienta y sus etiquetas asociadas) reservados como tokens unicos.

El crecimiento se realizo en tres etapas: 125M desde pesos aleatorios el 20/12, ensanchamiento a 409M por clonacion 2x de la anchura el 22/12, y profundizacion a 595M el 23-24/12 mediante la adicion de 15 capas nuevas (una tras cada dos existentes), copias de la anterior con las proyecciones de salida puestas a cero, de forma que la diferencia en los logits antes de entrenar es exactamente cero. El pretreino acumula 1,13 mil millones de tokens en la etapa de 125M, mas 0,29 mil millones para 409M y mas 0,30 mil millones para 595M (4 h 28 min en una NVIDIA L40S). La mezcla de pretreino es: portugues 45 % (GigaVerbo-v2, porcion educativa), ingles 25 % (FineWeb-Edu), codigo 15 % (CodeParrot) y conversaciones con herramientas 15 %. El ajuste supervisado de la v1 uso 283.597 conversaciones con herramientas (xLAM/APIGen, Glaive, Hermes y function-calling-pt-pt), 0,41 mil millones de tokens en 6 h 08 min con perdida solo en los turnos del asistente y perdida de validacion de 0,537. La v2 reequilibra las mismas conversaciones replicando ToolACE y Hermes 3x y reduciendo el peso de Glaive.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Llamada a herramientas en formato OpenAI, con el resultado emitido entre <tool_call> y </tool_call>.
- Decision de invocar herramienta o responder en texto cuando ninguna herramienta aplica (evaluado en When2Call: 100 % sobre 568 ejemplos).
- Emision de argumentos JSON estructurados para las llamadas.
- Seguimiento de conversaciones multiturno con papel de herramienta (role tool).
- Tarea especifica de agentes de un solo paso con bucle de herramienta externo; no dispone de modo de razonamiento extendido explicito.

## Casos de uso

- Asistente de servicio al cliente en portugues: el modelo decide si debe consultar una API de pedidos o responder en texto, con 98,0 % de acierto en la decision de llamada sobre 1.855 ejemplos, y contextos de 2.048 tokens suficientes para un historial conversacional corto.
- Agencia de billetes y reservas: genera llamadas JSON validas al 97,2 % para funciones con parametros como ciudad, fecha o numero de dias, integrhable con endpoints REST mediante un orquestador que reenvie la salida del modelo.
- Automatizacion de procesos internos (RPA): para tareas donde las herramientas cambian poco y la salida debe ser JSON estricto, la tasa del 97,2 % permite añadir solo un validador de esquema como red de seguridad.
- Copiloto de terminal o CLI de bajo coste: el modelo cabe en una RTX 4090 o incluso en un portatil con cuantizacion, y puede emitir llamadas a comandos locales para flujos de un solo paso.
- Gestion de cuerpo de ayuda con busqueda: el modelo solicita la herramienta de busqueda cuando la consulta requiere informacion externa y responde directamente cuando no, gracias al entrenamiento especifico de When2Call.
- Despliegue en entornos con equipos modestos y conectividad limitada: al tener 595M de parametros y licencia Apache 2.0, puede ejecutarse en CPU con cuantizacion para clasificacion de intenciones y llamadas de herramientas de baja concurrencia.
- Pruebas de investigacion sobre model growth: la linea documenta el paso 125M→409M→595M, por lo que sirve como referencia para experimentos de crecimiento de profundidad y anchura en modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.855 ejemplos separados antes de cualquier entrenamiento (los valores de accuracy no estan verificados en model-index):

| Base de prueba | Ejemplos | JSON valido | Decision correcta | Nombre correcto | Llamada identica |
|---|---:|---:|---:|---:|---:|
| xLAM (ingles) | 325 | 99,4 % | 99,7 % | 97,2 % | 77,8 % |
| xLAM traducido (portugues) | 321 | 99,4 % | 99,7 % | 97,2 % | 76,9 % |
| Glaive | 175 | 100 % | 92,0 % | 78,4 % | 70,3 % |
| ToolACE (ingles) | 201 | 93,8 % | 95,5 % | 73,3 % | 49,4 % |
| ToolACE (portugues) | 201 | 93,2 % | 94,0 % | 69,8 % | 42,4 % |
| Hermes traducido (portugues) | 28 | 89,3 % | 96,4 % | 67,9 % | 32,1 % |
| When2Call (EN y PT) | 568 | — | 100 % | — | — |
| **General** | **1.855** | **97,2 %** | **98,0 %** | **87,4 %** | **65,7 %** |

Frente a la v1, la v2 mejora un 1,1 % en JSON valido, 0,7 % en decision, 2,6 % en nombre de herramienta y 0,7 % en llamada identica. La mayor mejora se da en Glaive (nombre +13,5, llamada identica +10,8) y ToolACE en ingles (nombre +5,3). En ToolACE en portugues la llamada identica cae 1,8 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 1,2 GB de pesos mas activaciones, en torno a 2-3 GB de VRAM, segun el tamaño de batch y la longitud del contexto.
- En cuantizacion de 8 bits: en torno a 0,6 GB de pesos; en 4 bits, en torno a 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU de 6 GB o mas de VRAM en bfloat16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) y tarjetas de datacenter como A100, H100 o L40S usadas por el autor para entrenamiento. Cabe holgadamente en GPUs de consumo, incluso en iGPU con q4.
- Despliegue: compatible con transformers y text-generation-inference segun las etiquetas del Hub; llama.cpp y Ollama no figuran entre las etiquetas pero son habituales para safetensors convertidos, no documentado por el autor.
- Latencia y throughput: no disponibles. El autor solo documenta tiempos de entrenamiento (4 h 28 min para los 0,30 mil millones de tokens de la etapa 595M y 6 h 08 min para el SFT de 0,41 mil millones de tokens). En una GPU de consumo se esperan decenas de tokens por segundo en bfloat16 para un modelo de 0,6B, pero es una estimacion no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---:|---:|---|---|---|
| Mangaba-Agente-Zero-595M-v2 | 595 M | 2.048 | pt, en | Apache 2.0 | Tool calling, pretreino desde cero |
| Mangaba-Agente-Zero-595M (v1) | 595 M | 2.048 | pt, en | Apache 2.0 | Misma arquitectura y tokenizer, 0,7-2,6 puntos por debajo en metricas de agente |
| Modelos Qwen3 pequenos (estilo arquitectonico referenciado) | 0,6B-1,7B (segun variante) | Variable | Multilingue | Licencia del proyecto Qwen | Uso general; el autor no usa pesos de terceros |

No se han documentado mas comparativas oficiales en la informacion disponible. Las etiquetas del repositorio mencionan xLAM, Glaive, ToolACE y Hermes solo como fuentes de datos y pruebas, no como modelos comparados.

## Limitaciones y advertencias

- Tamano muy pequeño (595M): requiere reentrenamiento o prompting cuidadoso para tareas fuera del dominio de llamada a herramientas; no se reportan resultados en razonamiento matematico, codigo general ni conocimiento.
- Contexto limitado a 2.048 tokens, insuficiente para historiales largos o documentos extensos; el usuario debe truncar o resumir.
- Solo dos idiomas documentados (portugues e ingles); el portugues en la variante de Brasil, por lo que el portugues europeo no ha sido evaluado.
- Riesgo de alucinacion en nombres de herramienta y argumentos: la tasa de llamada identica es del 65,7 %, es decir, uno de cada tres llamadas no reproduce exactamente nombre y argumentos. Se recomienda validar el JSON contra un esquema y limitar las herramientas expuestas.
- La evaluacion es auto-reportada y no verificada en model-index; los conjuntos de prueba usan datos de la misma familia (xLAM, Glaive, ToolACE, Hermes) que el entrenamiento, lo que puede inflar los resultados.
- En ToolACE en portugues la llamada identica cae al 42,4 %: los argumentos en portugues son menos fiables que en ingles.
- La generacion usa el formato de etiquetas de herramienta y requiere un orquestador que reenvie el resultado en un mensaje con papel tool; no se ha documentado una integracion con marcos de agentes como LangChain o LlamaIndex.
- En el ejemplo del autor se elimina el campo token_type_ids del batch; este reintento requiere controlarse en produccion con versiones concretas de transformers.
- Licencia Apache 2.0: uso comercial permitido con atribucion, sin copyleft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M-v2
- Version anterior: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M
- Coleccion de modelos base desde cero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Articulo del reequilibrio (v2): https://www.mangaba.ia.br/artigos/agente-595m-v2-reequilibrado-em-uma-noite
- Articulo del 595M (profundidad): https://www.mangaba.ia.br/artigos/agente-595m-mais-fundo-em-duas-noites
- Datasets citados: Polygl0t/gigaverbo-v2, HuggingFaceFW/fineweb-edu, codeparrot/codeparrot-clean, argilla/apigen-function-calling, glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1, jgalego/function-calling-pt-pt.
