# arman-52/qwen3-4b-toolcall-dpo-merged

## Resumen

arman-52/qwen3-4b-toolcall-dpo-merged es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario arman-52, orientado de forma especifica a la generacion de llamadas a herramientas (tool calling) en formato JSON estricto y a la abstencion controlada cuando ninguna herramienta disponible puede satisfacer la peticion del usuario. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022.468.096 parametros totales y hereda la ventana de contexto de su base, aunque el autor declara que el entrenamiento se realizo sobre secuencias de hasta 2.048 tokens y que la optimizacion esta pensada para tool calling en ingles hasta 4K de contexto.

La relevancia del modelo reside en su pipeline de post-entrenamiento en dos etapas: un ajuste supervisado con QLoRA (rango 16 sobre todas las capas lineales) seguido de una optimizacion por preferencias directas (DPO) sobre pares construidos a partir de fallos reales del modelo en la etapa anterior. El autor publica una evaluacion determinista sobre 200 casos congelados que separa llamadas positivas de casos de abstencion, lo que permite medir no solo la validez sintactica del JSON sino tambien la precision del nombre de herramienta y de los argumentos.

Se distribuye con licencia Apache 2.0, en formato safetensors y pesos BF16 fusionados (repo de 8,1 GB), y esta etiquetado para uso con transformers y text-generation-inference. Es un modelo pequeno y desplegable en hardware de consumo, lo que lo hace util como componente especializado dentro de pipelines de agentes que necesitan salidas estructuradas fiables sin recurrir a modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino del base Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el autor indica optimizacion para tool calling hasta 4K de contexto y entrenamiento con max_seq_length=2048 |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion (bitsandbytes); pesos publicados en BF16; el autor reporta evaluacion de una variante AWQ W4A16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 4.022 millones de parametros, derivado del checkpoint instruct Qwen/Qwen3-4B-Instruct-2507. El post-entrenamiento se realizo en dos etapas. La primera consistio en un ajuste supervisado con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion y computo en bfloat16, LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado a todas las capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), programacion coseno con tasa de aprendizaje 2e-4, warmup del 5 por ciento, empaquetado de secuencias y longitud maxima de 2.048 tokens. El conjunto de entrenamiento se compuso de ejemplos de tool calling validados contra esquema, con un 20 por ciento de prompts negativos orientados a la abstencion.

La segunda etapa aplico DPO con beta 0,1, tasa de aprendizaje coseno de 5e-6, warmup del 10 por ciento y el checkpoint SFT como modelo de referencia. Los pares de preferencia se extrajeron de fallos reales del modelo SFT sobre una particion de validacion reservada: errores de sintaxis, violaciones de esquema, argumentos requeridos ausentes e invocaciones falsas positivas en prompts de abstencion. El entrenamiento se ejecuto en Hugging Face Jobs con instancias a10g-large y l40sx1 y un presupuesto declarado de aproximadamente 10 dolares. El contrato de salida es JSON crudo con una lista `tool_calls`, cada una con `name` y `arguments`, y una lista vacia como respuesta determinista de abstencion.

## Capacidades

- Generacion de llamadas a herramientas en JSON conforme a JSON Schema, incluyendo llamadas simples, multiples y anidadas.
- Abstencion determinista: devuelve `{"tool_calls": []}` cuando ninguna herramienta disponible puede resolver la peticion.
- Salida estructurada estricta, sin envoltorios en texto libre, pensada para parseo directo con `jsonschema` u otros validadores.
- Soporte de function calling y tool calling en el sentido de seleccion de herramienta y construccion de argumentos a partir de la peticion del usuario y del esquema proporcionado.
- Razonamiento multi-paso limitado: el modelo emite la llamada, pero la orquestacion de agentes y la reinyeccion de resultados recae en el sistema anfitrion.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- Capacidades heredadas del base Qwen3-4B-Instruct-2507 (generacion de texto general, codigo y matematicas) no se evaluan ni se garantizan especificamente en esta ficha.

## Casos de uso

- Orquestacion de agentes con herramientas externas: el modelo recibe la definicion de herramientas en JSON Schema y la peticion del usuario, y devuelve la llamada estructurada lista para ejecutar; su entrenamiento con negativos reduce las invocaciones espurias en produccion.
- Enrutamiento de peticiones a APIs internas: en un backend de atencion al cliente, el modelo selecciona entre endpoints como consulta de pedido, cambio de direccion o devolucion, y rellena los argumentos requeridos sin post-procesado de texto libre.
- Automatizacion de flujos RPA: integrado en un pipeline que valida la salida con `jsonschema` antes de disparar acciones sobre sistemas corporativos, con umbral de revision humana para llamadas de bajo riesgo.
- Asistentes de consola o CLI: el modelo traduce lenguaje natural a comandos de herramientas del sistema, con abstencion cuando la peticion queda fuera del conjunto de herramientas declarado.
- Evaluacion y generacion de datos sinteticos de tool calling: su contrato de salida fijo y su comportamiento de abstencion lo hacen util como generador de ejemplos etiquetados para entrenar o validar otros sistemas.
- Componente especializado en pipelines compuestos: se puede usar como submodelo de bajo coste para la fase de seleccion de herramienta, delegando la generacion de lenguaje natural a un modelo mayor, lo que reduce latencia y coste por consulta.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B en BF16, cabe en una unica GPU de consumo y permite servir tool calling en local o en el borde sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un benchmark determinista congelado de 200 casos (160 llamadas positivas simples, multiples y anidadas, mas 40 casos de abstencion), excluidos de SFT y DPO:

| Etapa / checkpoint | JSON valido (%) | Esquema valido (%) | Nombre de herramienta (%) | F1 claves de argumento (%) | F1 valores de argumento (%) | Abstencion (%) | Exact match global (%) |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (zero-shot) | 99,5 | 99,5 | 96,9 | 95,9 | 90,2 | 100,0 | 86,0 |
| Qwen/Qwen3-4B-Instruct-2507 (3-shot) | 100,0 | 100,0 | 97,5 | 95,7 | 90,9 | 100,0 | 86,5 |
| QLoRA SFT (BF16) | 100,0 | 99,5 | 96,9 | 96,0 | 91,4 | 100,0 | 86,5 |
| QLoRA SFT + DPO (BF16) | 100,0 | 99,5 | 96,9 | 96,0 | 91,4 | 100,0 | 86,5 |
| SFT + DPO (AWQ W4A16 via vLLM) | 98,0 | 97,5 | 91,2 | 90,6 | 86,7 | 100,0 | 82,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB para contextos moderados.
- Cuantizacion de 4 bits (AWQ W4A16 o similar): alrededor de 2,5 a 3 GB de pesos, con margen adicional para cache KV.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; L40S y A10G son suficientes para despliegue de una sola instancia; RTX 4090, RTX 3090 y RTX 4080 cubren inferencia en BF16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, y en tarjetas de 12 a 16 GB en BF16.
- Opciones de despliegue: transformers, text-generation-inference (el repo esta etiquetado como compatible con endpoints), vLLM (el autor evaluo la variante AWQ con vLLM), llama.cpp y Ollama mediante conversion a GGUF (no se publican pesos GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arman-52/qwen3-4b-toolcall-dpo-merged | 4,02B | Optimizado hasta 4K (entrenamiento a 2048) | Tool calling JSON estricto con abstencion | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | No disponible en la informacion proporcionada | Instruct generalista, tool calling no especializado | Apache 2.0 | Hugging Face |
| Alternativas especializadas en tool calling de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con el base muestra una mejora marginal en exact match global (86,5 frente a 86,0 en zero-shot) y en F1 de valores de argumento (91,4 frente a 90,2), con un comportamiento de abstencion identico al 100 por cien en ambos casos.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para ingles; no se documenta ni se garantiza comportamiento en castellano u otros idiomas.
- La ventana de contexto efectiva para tool calling se declara hasta 4K, aunque el entrenamiento se realizo con secuencias de 2.048 tokens; esquemas y prompts mas largos pueden degradar la precision.
- El autor recomienda validar las salidas con `jsonschema` en produccion y aplicar un umbral de revision humana para llamadas de alto riesgo o de baja confianza.
- Riesgo de alucinacion en nombres de herramienta o argumentos cuando el esquema es ambiguo o el prompt se aleja de la distribucion de entrenamiento; la evaluacion publicada no cubre dominios fuera del benchmark congelado.
- La ganancia frente al modelo base es pequena en el benchmark publicado; la mejora principal es la consistencia del formato y la abstencion, no un salto general de capacidad.
- La cuantizacion AWQ W4A16 reduce el exact match global del 86,5 al 82,0 por cien, por lo que conviene validar la variante cuantizada antes de desplegarla.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el base, es previsible que arrastre los sesgos de su corpus de entrenamiento, no documentados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni soporte del autor; el repo tiene 95 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arman-52/qwen3-4b-toolcall-dpo-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de TRL (mencionado en las etiquetas): https://github.com/huggingface/trl
- Repositorio de bitsandbytes (cuantizacion de entrenamiento): https://github.com/bitsandbytes-foundation/bitsandbytes
- vLLM (evaluacion de la variante AWQ): https://github.com/vllm-project/vllm
