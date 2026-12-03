# enescobann/qwen3.5-0.8b-tool-calling-tr

## Resumen

qwen3.5-0.8b-tool-calling-tr es un ajuste fino (fine-tune) del modelo Qwen3.5-0.8B de Alibaba, especializado en function calling y tool calling en turco. Lo desarrolla el usuario enescobann y se distribuye con licencia Apache 2.0. El modelo resuelve un problema concreto: los modelos pequenos multilingues rinden muy por debajo en tool calling cuando la peticion se formula en turco, y este ajuste cierra esa brecha hasta el punto de superar a modelos turcos de 8B parametros en la misma prueba.

El modelo parte de una base de 752 millones de parametros (0,8B) y se ha entrenado mediante LoRA sobre datos turcos de llamada a herramientas de uno y varios turnos, con los pesos LoRA fusionados en el modelo final. La ventana de contexto y la arquitectura heredan las del modelo base Qwen3.5-0.8B, del que no se detallan especificaciones en la informacion disponible.

Su relevancia actual radica en la relacion rendimiento/tamano: con menos de mil millones de parametros alcanza 83,6 de precision AST en BFCL-TR (turco) y 88,4 en BFCL-TR (ingles), por encima de modelos turcos publicados de 8B. La version v2 (29 de noviembre de 2026) corrige la debilidad de la v1 en peticiones en ingles sin herramienta relevante (irrelevance pasa de 66 a 86) sin entrenar con ningun ejemplo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun el tag qwen3_5_text); detalles internos no disponibles |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-0.8B; no se especifica) |
| Tipos de cuantizacion | GGUF disponible en repo separado; cuantizaciones concretas no disponibles |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en enescobann/qwen3.5-0.8b-tool-calling-tr-GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con 752 millones de parametros. Sobre el modelo base Qwen/Qwen3.5-0.8B se aplico un ajuste fino con LoRA usando datos turcos de llamada a herramientas en formato de un solo turno y de multiples turnos, y posteriormente los pesos LoRA se fusionaron en el modelo final. Las fuentes de datos citadas son bilalabic/turkish-tool-calling y Tuguberk/turkish-hermes-function-calling. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica destacable es el proceso de seleccion del modelo base: en la fase v1 se entrenaron cinco modelos pequenos (Qwen3.5-0.8B, granite-4.0-1b, LFM2.5-1.2B-Instruct, granite-4.0-350m y LFM2.5-350M) con los mismos 4.000 ejemplos turcos y la misma configuracion de LoRA, y se eligio el que cerraba la brecha entre turco e ingles (de 35,2 a 4,8 puntos de diferencia, con una ganancia de +45,2 en turco). El modelo respeta el formato nativo de tool calling de Qwen3.5: las herramientas se pasan en el parametro `tools` de la plantilla de chat en esquema JSON estilo OpenAI, las llamadas se emiten con etiquetas tool_call y function, y el resultado de la herramienta se devuelve con el rol `tool`. La plantilla admite el parametro `enable_thinking` para desactivar el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Function calling y tool calling en formato nativo de Qwen3.5 (esquema JSON estilo OpenAI), incluyendo llamadas simples, multiples y en paralelo.
- Manejo correcto de peticiones sin herramienta relevante (categoria irrelevance de BFCL), evitando llamadas espurias.
- Conversaciones multi-turno con devolucion de resultados de herramientas mediante el rol `tool`.
- Capacidad de razonamiento configurable mediante el parametro `enable_thinking` de la plantilla de chat (modo thinking heredado del base).
- Capacidades multilingues limitadas a turco e ingles; el modelo no se entreno con ejemplos en ingles y aun asi generaliza a peticiones en ese idioma.
- Soporte de agentes de un solo paso (seleccion de herramienta y argumentos); el rendimiento en uso agentico multi-turno es inferior al de modelos especializados (54,7 en Turkish Hermes frente a 59,7 del mejor modelo comparado).

## Casos de uso

- Asistentes de atencion al cliente en turco: el modelo interpreta la peticion del usuario y emite la llamada a la herramienta adecuada (consulta de pedidos, estado de envio, modificacion de datos) con los argumentos correctos, lo que permite integrarlo como capa de enrutamiento de herramientas en un backend de soporte.
- Automatizacion de flujos de negocio en produccion: con 0,8B de parametros puede desplegarse en CPU o GPU de gama baja y actuar como router de herramientas en pipelines internos donde el coste por peticion es critico.
- Agentes de consulta de datos meteorologicos, financieros o de calendario: el ejemplo de la model card (consulta del tiempo para una ciudad y varios dias) ilustra el patron de extraccion de parametros tipados (string, integer) a partir de lenguaje natural turco.
- Integracion en asistentes de voz o IVR turcos: la baja latencia esperable de un modelo de 0,8B permite encadenar transcripcion, seleccion de herramienta y respuesta en un bucle conversacional.
- Calculo y validacion de formulas con herramientas externas: el modelo emite llamadas a funciones como calculo de IMC con los argumentos numericos correctos, delegando el computo en codigo determinista.
- Prototipado rapido de function calling multilingue: sirve como banco de pruebas para evaluar esquemas de herramientas y plantillas de prompt en turco antes de escalar a modelos mayores.
- Filtrado de peticiones sin herramienta: la mejora en la categoria irrelevance (86 en ingles en v2) permite usarlo como clasificador previo que decide si merece la pena invocar un agente mayor.

## Benchmarks y rendimiento

Los resultados publicados usan BFCL-TR, una traduccion al turco de 250 ejemplos de Berkeley Function Calling Leaderboard v3 (50 de cada categoria: simple, multiple, parallel, parallel_multiple e irrelevance). La metrica es precision AST: el nombre de la funcion y los argumentos deben coincidir con la respuesta correcta; en irrelevance, lo correcto es no llamar a ninguna herramienta. La incertidumbre estadistica es de aproximadamente ±3 puntos.

| Modelo | Parametros | BFCL-TR TR | BFCL-TR EN | Turkish Hermes (multi-turno) |
|---|---|---|---|---|
| qwen3.5-0.8b-tool-calling-tr (v2, este modelo) | 0,8B | 83,6 | 88,4 | 54,7 |
| atasoglu/Turkish-Llama-3-8B-function-calling | 8B | 82,8 | 86,8 | no evaluado |
| granite-4.0-1b-tool-calling-tr (v1) | 1,6B | 82,0 | 79,2 | 38,8 |
| Tuguberk/Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes | 8B (E4B) | 74,0 | 81,6 | 59,7 |
| qwen3.5-0.8b-tool-calling-tr (v1) | 0,8B | 77,6 | 82,4 | 32,4 |
| Qwen3.5-0.8B (base) | 0,8B | 32,4 | 67,6 | 12,9 |

Desglose por categoria (TR / EN):

| Modelo | simple | multiple | parallel | parallel_multiple | irrelevance |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 14 / 80 | 44 / 80 | 8 / 38 | 2 / 66 | 94 / 74 |
| v1 | 82 / 92 | 78 / 90 | 74 / 78 | 70 / 86 | 84 / 66 |
| v2 (este modelo) | 88 / 94 | 92 / 92 | 76 / 82 | 78 / 88 | 84 / 86 |

En la prueba Turkish Hermes (139 dialogos del split de test con seed 42, nunca vistos en entrenamiento; se evalua el primer turno del asistente que llama a una herramienta con exactitud estricta), el modelo obtiene 54,7 frente a 59,7 del Kizagan-E4B, que si se entreno con el split de entrenamiento de ese dataset. La model card advierte de que BFCL-TR es una traduccion propia y de que parte de los datos de entrenamiento (derivados de xLAM) tienen un estilo similar a BFCL, lo que puede favorecer ligeramente al modelo en esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) el modelo de 0,8B ocupa aproximadamente 1,5 GB de pesos; con cuantizacion de 8 bits baja a unos 0,8 GB y con 4 bits a unos 0,5 GB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB, RTX 4060 o superior ejecuta el modelo en fp16 sin problema. Para despliegue en servidor, A100 o H100 no son necesarias por tamano, aunque permiten mayor throughput por batching.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp u Ollama usando los pesos GGUF del repo enescobann/qwen3.5-0.8b-tool-calling-tr-GGUF.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `apply_chat_template` y `tools`), llama.cpp y Ollama a traves de los GGUF, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere soporte en endpoints de Hugging Face). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no se publican mediciones. Por el tamano (0,8B), es esperable una latencia de decodificacion de decenas de milisegundos por token en GPU consumer, pero es una estimacion, no un dato del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL-TR TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-tool-calling-tr | 0,8B | no disponible | 83,6 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| atasoglu/Turkish-Llama-3-8B-function-calling | 8B | no disponible | 82,8 | no disponible | Hugging Face |
| Tuguberk/Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes | 8B (E4B) | no disponible | 74,0 | no disponible | Hugging Face |
| granite-4.0-1b-tool-calling-tr | 1,6B | no disponible | 82,0 | no disponible | Hugging Face |

Frente a Turkish-Llama-3-8B, este modelo logra una puntuacion ligeramente superior en BFCL-TR con una decima parte de los parametros, lo que reduce drasticamente los requisitos de hardware. Frente a Kizagan-E4B, gana en llamada de un solo turno pero pierde en el test multi-turno de Turkish Hermes (54,7 frente a 59,7), coherente con que Kizagan se entreno especificamente para uso agentico. Frente a granite-4.0-1b-tool-calling-tr, ofrece mejor rendimiento en turco y en ingles con la mitad de parametros.

## Limitaciones y advertencias

- El modelo solo se entreno con datos en turco; aunque generaliza al ingles, su comportamiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Rendimiento inferior a modelos especializados en uso agentico multi-turno (54,7 frente a 59,7 en Turkish Hermes); no es la mejor opcion para agentes con cadenas largas de llamadas.
- La evaluacion BFCL-TR es una traduccion propia del autor y parte de los datos de entrenamiento tienen un estilo similar a BFCL, lo que puede inflar ligeramente los resultados; la incertidumbre estadistica es de ±3 puntos.
- Riesgo de alucinacion en nombres de funciones o argumentos no presentes en el esquema de herramientas proporcionado; no se documentan tasas de error fuera del benchmark.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto no se especifica; conviene consultar la model card del base Qwen3.5-0.8B antes de disenar conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene verificar en su propia model card.
- El modelo tiene 0 likes y 539 descargas en el momento de la consulta; es un ajuste reciente y poco validado por la comunidad, por lo que conviene evaluarlo en el dominio propio antes de llevarlo a produccion.
- La version v1 queda disponible con la etiqueta v1 en el mismo repositorio; no mezclar pesos entre versiones, aunque el formato de prompt es identico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr
- Pesos GGUF: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluacion BFCL-TR: https://huggingface.co/datasets/enescobann/bfcl-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset de entrenamiento: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Modelo comparado Turkish-Llama-3-8B: https://huggingface.co/atasoglu/Turkish-Llama-3-8B-function-calling
- Modelo comparado Kizagan-E4B: https://huggingface.co/Tuguberk/Kizagan-E4B-Turkish-Agent-FunctionCalling-Hermes
- Modelo comparado granite-4.0-1b-tool-calling-tr: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr
