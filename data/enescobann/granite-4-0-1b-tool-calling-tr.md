# enescobann/granite-4.0-1b-tool-calling-tr

## Resumen

granite-4.0-1b-tool-calling-tr es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-1b de IBM, especializado en la llamada de funciones (tool calling) en turco. Lo desarrolla el usuario enescobann y se distribuye bajo licencia Apache 2.0. El modelo parte de una base de 1.631.750.144 parametros (aproximadamente 1,6B) y se ha entrenado con LoRA sobre un conjunto de datos turco de llamada de herramientas, fusionando despues los pesos del adaptador en el modelo final.

El problema que resuelve es concreto: la mayoria de los modelos pequenos con capacidad de function calling rinden bien en ingles pero degradan en turco. Este ajuste eleva la puntuacion en BFCL-TR (una traduccion turca del Berkeley Function Calling Leaderboard v3) de 74,4 a 82,0 en peticiones en turco, con mejoras notables en llamadas paralelas y en la deteccion de casos donde no debe invocarse ninguna herramienta (irrelevance).

Es relevante para desarrolladores que construyen agentes o asistentes conversacionales en turco sobre hardware modesto, ya que un modelo de 1,6B puede ejecutarse en GPU de consumo. La contrapartida es que el ajuste se hizo solo con datos en turco, lo que provoca falsos positivos en ingles cuando no se requiere herramienta (la puntuacion de irrelevance en ingles cae de 78 a 26).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (granitemoehybrid, segun tags de Hugging Face; el modelo base es granite-4.0-1b) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; la evaluacion se hizo en fp32 |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo se construye sobre ibm-granite/granite-4.0-1b, etiquetado en Hugging Face con la arquitectura granitemoehybrid. El ajuste se realizo mediante LoRA con r=32 y alpha=64 sobre 4000 ejemplos turcos de llamada de herramientas, derivados del dataset bilalabic/turkish-tool-calling. Los pesos del adaptador se fusionaron posteriormente en el modelo base, de modo que el resultado es un modelo denso listo para inferencia estandar con transformers.

La innovacion principal no esta en la arquitectura sino en el procedimiento de evaluacion: el autor tradujo 250 ejemplos de BFCL v3 (categorias simple, multiple, parallel, parallel_multiple e irrelevance, 50 por categoria) al turco y creo el conjunto BFCL-TR. Ademas, entreno cinco modelos pequenos con los mismos datos y ajustes para comparar de forma controlada. La metrica es exactitud AST: el nombre de la funcion y los argumentos deben coincidir con la respuesta correcta, y en irrelevance la respuesta correcta es no invocar ninguna herramienta.

## Capacidades

- Generacion de llamadas a funciones en formato JSON delimitadas por etiquetas tool_call, compatibles con el esquema OpenAI pasado en el parametro tools.
- Llamadas simples, multiples y paralelas a herramientas.
- Deteccion de irrelevance en turco: reconoce cuando una peticion no requiere herramienta (puntuacion 78 sobre 100 en BFCL-TR).
- Conversacion multiturno basica en turco, aunque con rendimiento limitado (38,8 en el test Turkish Hermes de primera llamada).
- Generacion de texto general en turco e ingles heredada del modelo base.
- Soporte de tool calling mediante la plantilla de chat de transformers (apply_chat_template con tools).
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Asistentes de atencion al cliente en turco: el modelo interpreta peticiones del usuario y emite llamadas estructuradas a APIs internas (consultas de pedidos, cambios de direccion) con un coste computacional bajo gracias a sus 1,6B parametros.
- Agentes de automatizacion de tareas: al soportar llamadas paralelas (92 sobre 100 en BFCL-TR parallel), puede resolver varias subtareas en una sola respuesta, por ejemplo consultar clima y calendario simultaneamente.
- Integracion en pipelines de backend con function calling: el formato de salida JSON delimitado permite parsear las llamadas y ejecutarlas en un orquestador, con validacion de esquema previa.
- Prototipado rapido de agentes en turco sobre GPU de consumo: al caber en tarjetas de gama media y existir version GGUF, sirve para entornos de desarrollo sin infraestructura dedicada.
- Enrutamiento de intenciones: la capacidad de distinguir cuando no hace falta herramienta (irrelevance en turco) permite usarlo como clasificador de primer paso antes de invocar sistemas externos.
- Educacion y demos de function calling: el modelo y su conjunto BFCL-TR sirven como referencia reproducible para comparar estrategias de ajuste en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor en BFCL-TR (250 ejemplos, exactitud AST, incertidumbre aproximada de ±3 puntos):

| Modelo | Parametros | BFCL-TR TR | BFCL-TR EN | Turkish Hermes (multiturno) |
|---|---|---|---|---|
| qwen3.5-0.8b-tool-calling-tr (v2) | 0,8B | 83,6 | 88,4 | 54,7 |
| atasoglu/Turkish-Llama-3-8B-function-calling | 8B | 82,8 | 86,8 | no disponible |
| granite-4.0-1b-tool-calling-tr (este modelo) | 1,6B | 82,0 | 79,2 | 38,8 |
| Tuguberk/Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes | 8B (E4B) | 74,0 | 81,6 | 59,7 |

Desglose por categoria del modelo frente a su base (TR / EN):

| | simple | multiple | parallel | parallel_multiple | irrelevance |
|---|---|---|---|---|---|
| granite-4.0-1b (base) | 80 / 92 | 90 / 94 | 78 / 86 | 70 / 86 | 54 / 78 |
| Este modelo | 76 / 92 | 84 / 92 | 92 / 92 | 80 / 94 | 78 / 26 |

En el torneo interno de cinco modelos entrenados con los mismos 4000 ejemplos y ajustes LoRA, este modelo obtuvo 82,0 en TR tras el ajuste (74,4 antes) y 79,2 en EN (87,2 antes). La mejora en turco proviene de las llamadas paralelas y de la irrelevance turca; la caida en ingles se debe a los falsos positivos en irrelevance.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 6,5 GB para los pesos (1,63B parametros x 4 bytes); en fp16 unos 3,3 GB; en cuantizacion de 8 bits alrededor de 1,7 GB y en 4 bits cerca de 0,9 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para evaluacion en fp32; RTX 4090 o RTX 3090 para fp16 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en fp16 y en tarjetas de 2 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp u Ollama mediante la version GGUF publicada en enescobann/granite-4.0-1b-tool-calling-tr-GGUF, y servidores compatibles con el formato de chat de transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL-TR (TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-1b-tool-calling-tr | 1,6B | no disponible | 82,0 | apache-2.0 | Hugging Face, con GGUF |
| qwen3.5-0.8b-tool-calling-tr (v2) | 0,8B | no disponible | 83,6 | no disponible | Hugging Face |
| atasoglu/Turkish-Llama-3-8B-function-calling | 8B | no disponible | 82,8 | no disponible | Hugging Face |
| Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes | 8B (E4B) | no disponible | 74,0 | no disponible | Hugging Face |

El modelo destaca por ofrecer un rendimiento en turco cercano al de alternativas de 8B con solo 1,6B parametros y licencia Apache 2.0. Frente a qwen3.5-0.8b-tool-calling-tr (v2), este ultimo obtiene mejores puntuaciones tanto en TR como en EN, pero el modelo de granite conserva la ventaja de una licencia permisiva explicita. Frente a Kizagan-E4B, este modelo es mucho mas ligero y mejor en llamada unica en turco, aunque peor en conversacion multiturno.

## Limitaciones y advertencias

- Falsos positivos en ingles: la irrelevance en ingles cae de 78 a 26; el modelo invoca herramientas en peticiones inglesas que no las necesitan. Para uso en ingles conviene el modelo base o qwen3.5-0.8b-tool-calling-tr.
- Entrenado exclusivamente con datos en turco; el rendimiento multilingue fuera de turco e ingles no esta evaluado.
- Rendimiento limitado en conversacion multiturno: 38,8 en el test Turkish Hermes, por debajo de alternativas como Kizagan-E4B (59,7).
- La evaluacion cubre solo llamada de herramienta de un solo turno; no se miden escenarios de agente con multiples pasos.
- El conjunto de test BFCL-TR lo creo el propio autor y los datos de entrenamiento son de estilo similar a BFCL, lo que puede inflar ligeramente las puntuaciones.
- Riesgo de alucinacion en nombres de funciones o argumentos fuera de distribucion: no hay datos publicados sobre robustez ante esquemas de herramientas muy distintos a los de entrenamiento.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base granite-4.0-1b.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la fecha de creacion del repositorio (2026-11-28) debe verificarse frente a la version real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr
- Version GGUF: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset BFCL-TR: https://huggingface.co/datasets/enescobann/bfcl-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Modelo comparable qwen3.5-0.8b-tool-calling-tr: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr
- Modelo comparable atasoglu/Turkish-Llama-3-8B-function-calling: https://huggingface.co/atasoglu/Turkish-Llama-3-8B-function-calling
- Modelo comparable Kizagan-E4B: https://huggingface.co/Tuguberk/Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes
- Dataset Turkish Hermes function calling: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
