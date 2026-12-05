# mangaba-ai/Mangaba-Leve-Ferramentas-1.7B

## Resumen

Mangaba-Leve-Ferramentas-1.7B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-1.7B, orientado especificamente a la llamada de herramientas (tool calling / function calling). Su proposito es que un modelo pequeno de 1.700 millones de parametros seleccione la funcion correcta, rellene los argumentos con precision y, cuando la peticion no requiera ninguna herramienta, no invoque nada. El adaptador se publica bajo licencia apache-2.0, aunque el autor restringe el uso mediante aprobacion previa.

El modelo resuelve un problema concreto en el despliegue de agentes: los modelos pequenos suelen fallar al elegir la herramienta adecuada o al construir los argumentos, lo que rompe pipelines de automatizacion. Segun la model card, el ajuste eleva la seleccion correcta de herramienta del 78 % al 99 % y la llamada exacta del 74 % al 89 % sobre un conjunto de evaluacion de 100 casos de llamada y 50 casos sin herramienta adecuada, manteniendo el 100 % en la decision de no llamar cuando no procede.

Se trata de un adaptador PEFT (LoRA con r16 y alpha 32) entrenado con SFT durante una epoca sobre 2 GPU L40S, con datos abiertos de Hermes y xLAM. No es un modelo completo: requiere cargar Qwen3-1.7B y aplicar el adaptador. Su relevancia actual reside en la posibilidad de obtener comportamiento de agente fiable en hardware modesto, con un peso de repositorio de solo 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA r16, alpha 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | apache-2.0 (con restriccion de uso por aprobacion segun el autor) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento ni la longitud de contexto exacta. El ajuste es un LoRA de rango 16 y alpha 32, con tasa de aprendizaje 1e-4, entrenado mediante SFT durante una sola epoca en 2 GPU NVIDIA L40S. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con pesos completos.

Los datos de entrenamiento son exclusivamente abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). El autor declara que no se uso ningun dato de cliente. La innovacion principal no es arquitectonica sino de objetivo: el conjunto incluye casos de irrelevancia (xLAM irrelevance) para ensenar al modelo a no invocar herramientas cuando la peticion no lo requiere, un comportamiento critico en agentes en produccion.

## Capacidades

- Llamada de herramientas (tool calling) y function calling: seleccion de la funcion correcta entre un conjunto de herramientas disponibles.
- Relleno de argumentos: construccion de la llamada con parametros exactos segun la firma de la funcion.
- Deteccion de irrelevancia: no invoca ninguna herramienta cuando la peticion no lo necesita (100 % en el conjunto de evaluacion del autor).
- Razonamiento multi-paso orientado a agentes: encadenamiento de llamadas dentro de un flujo de agente.
- Multilingue limitado a portugues e ingles.
- Generacion de texto general heredada del modelo base Qwen3-1.7B.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de back-office: el adaptador elige entre funciones de consulta y escritura (por ejemplo, consultar pedidos o crear incidencias) y rellena los argumentos, reduciendo errores de seleccion frente al modelo base sin ajustar.
- Asistentes de atencion al cliente con acciones: con un catalogo de herramientas acotado (consultar estado, cancelar suscripcion, escalar a humano), el modelo decide cuando actuar y cuando responder sin herramienta gracias al entrenamiento en irrelevancia.
- Orquestacion de APIs en pipelines internos: integrado como nodo de decision en un flujo que traduce lenguaje natural a llamadas HTTP estructuradas, con validacion posterior del esquema.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 1,7B, permite ejecutar agentes de function calling en GPU de consumo o incluso CPU con cuantizacion, algo inviable con modelos de 70B.
- Prototipado rapido de asistentes en portugues: util para equipos lusohablantes que necesitan un agente funcional sin coste de entrenamiento propio.
- Filtro de intencion previo a un LLM mayor: usar el modelo como router que decide si una peticion requiere herramienta y cual, derivando solo los casos complejos a un modelo mayor.
- Evaluacion de esquemas de herramientas: banco de pruebas para medir la robustez de un catalogo de funciones antes de pasarlo a produccion con un modelo mas grande.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de evaluacion fuera de entrenamiento (100 casos de llamada y 50 casos sin herramienta adecuada):

| Metrica | Modelo original (Qwen3-1.7B) | Adaptador ajustado |
|---|---|---|
| Herramienta correcta | 78 % | 99 % |
| Llamada exacta (argumentos) | 74 % | 89 % |
| No llamo cuando no debia | 100 % | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 1,7B en fp16 se situa en torno a 3,5-4 GB de pesos, y en cuantizacion de 4 bits en torno a 1-1,5 GB, mas overhead de contexto y del adaptador (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2 NVIDIA L40S; para inferencia basta una GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU de consumo: si, dado el tamano del modelo base.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Leve-Ferramentas-1.7B | 1,7B (base) + LoRA | no disponible | Tool calling ajustado | apache-2.0 con aprobacion del autor | Hugging Face, acceso restringido |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Modelo generalista base | apache-2.0 | Hugging Face, abierto |
| Salesforce/xLAM-1B-fc-r | 1B | no disponible | Function calling especializado | CC-BY-4.0 | Hugging Face, abierto |
| NousResearch/Hermes-2-Pro | 7B | no disponible | Function calling generalista | apache-2.0 | Hugging Face, abierto |

La comparativa se limita a modelos de la misma categoria (function calling de tamano pequeno o medio); no se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El autor restringe el uso a aprobacion previa de Mangaba AI, lo que puede entrar en tension con la licencia apache-2.0 declarada; conviene aclarar las condiciones antes de un uso comercial.
- La titularidad del ajuste esta registrada a nombre del fundador (Dheiver Santos) hasta la constitucion de la empresa; es un riesgo de gobernanza a considerar.
- Evaluacion limitada: los resultados proceden de un conjunto propio de 150 casos, sin benchmarks estandar ni validacion por terceros.
- Idiomas restringidos a portugues e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 1,7B, especialmente en argumentos de funciones con esquemas complejos o anidados.
- La llamada exacta se queda en el 89 %, por lo que se recomienda validacion estricta del esquema (JSON Schema) antes de ejecutar la herramienta.
- El adaptador no incluye pesos completos: requiere descargar Qwen3-1.7B por separado.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Leve-Ferramentas-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del autor: https://mangaba.ia.br
- Dataset Hermes function-calling v1: no disponible (referenciado en la model card como Apache-2.0)
- Dataset xLAM function-calling 60k y xLAM irrelevance: no disponible (referenciados como CC-BY-4.0)
