# asadkass/gi-wrvu-readers

## Resumen

GI Log · local procedure note readers es un conjunto de adaptadores LoRA publicados por el usuario asadkass sobre los modelos base Qwen3.5-4B y Qwen3.5-0.8B de Alibaba Cloud. Su proposito es actuar como un segundo lector opcional dentro de la aplicacion GI Log, una herramienta que procesa notas de procedimientos gastrointestinales y extrae listas estructuradas de acciones. El modelo recibe una nota breve sin identificadores junto con el tipo de procedimiento y devuelve cuatro listas: acciones realizadas hoy, en historial, no realizadas y planificadas.

El modelo no asigna codigos de facturacion, valores ni modificadores, y no es un dispositivo medico. La relevancia de esta ficha es acotada: se trata de un ajuste fino muy especifico de dominio, entrenado con 20.000 notas sinteticas, orientado a un flujo de trabajo concreto y con evaluacion limitada a datos sinteticos y muestras pequenas de revisores medicos. El repositorio incluye tanto los adaptadores PEFT (en carpetas `4B/` y `0.8B/`) como un GGUF fusionado y cuantizado a Q4_K_M para ejecucion local.

La arquitectura subyacente es la de los modelos Qwen3.5, no descrita en detalle en la informacion disponible. El contexto, el numero exacto de parametros y los idiomas soportados mas alla del ingles no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5; no se detalla en la model card) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado del adaptador 4B); adaptadores LoRA en safetensors; se menciona tambien un export de 8 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA), GGUF (`giwrvu-qwen35-4b-v21-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre la columna vertebral de texto de Qwen3.5-4B (y, como comparacion de investigacion, Qwen3.5-0.8B). Cada adaptador aplica LoRA sobre las proyecciones query y value con rango 8, alpha 16 y dropout cero. El entrenamiento uso una epoca de AdamW con tasa de aprendizaje 0,0002, dos ejemplos por pasada y cuatro pasadas por actualizacion. La ejecucion sobre 4B empleo QLoRA de 4 bits; la de 0.8B uso LoRA en bf16.

Los datos de entrenamiento consistieron en 20.000 notas sinteticas v2.1 generadas por el generador de benchmark del proyecto (semilla 7). No se usaron notas reales para el ajuste fino. La lista de acciones se incluyo en el prompt largo y el tipo de procedimiento alterno entre suministrado y omitido. El adaptador 4B se fusiono con el modelo base y se cuantizo a Q4_K_M con llama.cpp; la aplicacion lo ejecuta localmente con una gramatica JSON restringida y temperatura cero. El SHA-256 del GGUF es `d8a2adeacbdca578cc319114db23a0256caad0f1c7ddd44e6607760da0b5a8ca`.

## Capacidades

- Extraccion estructurada de acciones desde notas de procedimientos gastrointestinales en cuatro listas: realizadas hoy, en historial, no realizadas y planificadas.
- Generacion de salida restringida mediante gramatica JSON y temperatura cero en el flujo de la aplicacion.
- Procesamiento de notas breves sin identificadores junto con el tipo de procedimiento.
- Capacidad de comparacion entre dos tamanos (4B y 0.8B) para investigacion.
- No asigna codigos de facturacion, valores ni modificadores.
- No es un dispositivo medico ni proporciona consejo medico o de facturacion.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Revision asistida de notas de procedimientos gastrointestinales: la aplicacion GI Log envia una nota breve sin identificadores y el tipo de procedimiento al modelo, que devuelve las cuatro listas de acciones; la aplicacion pide al usuario resolver discrepancias entre el modelo y el emparejador de reglas. Es adecuado porque el modelo fue ajustado especificamente para esta tarea y su salida se restringe con gramatica JSON.
- Segundo lector en un flujo de extraccion con reglas: el modelo actua como lector opcional junto al emparejador de reglas del proyecto, ofreciendo una segunda opinion sobre las acciones detectadas y permitiendo que el usuario arbitre.
- Ejecucion local con privacidad de datos: al distribuirse como GGUF Q4_K_M y ejecutarse en la maquina del usuario con llama.cpp, permite procesar texto clinico sin enviarlo a un servicio de inferencia alojado, algo que la model card exige explicitamente.
- Investigacion comparativa de tamanos de modelo: el adaptador 0.8B sirve como comparacion de investigacion frente al 4B para estudiar el efecto del tamano en la extraccion de acciones.
- Evaluacion de extraccion antes de codificacion y valores por defecto: los resultados del proyecto miden la extraccion previa a la asignacion de codigos, por lo que el modelo encaja en una etapa temprana de un pipeline de revision humana.
- Generacion de conjuntos sinteticos de prueba: el generador de benchmark del proyecto y los datos sinteticos v2.1 permiten reproducir evaluaciones controladas del modelo en entornos de desarrollo.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el emparejador de reglas con los adaptadores 4B y 0.8B en tres conjuntos. La metrica "Displayed Done" exige que coincida todo el conjunto de acciones escritas.

| Lector congelado | Sintetico v2 con tipo | Sin solapamiento de alias | Entradas de medicos |
|---|---:|---:|---:|
| Emparejador | 2.478/5.000 | 686/2.483 | 32/37 |
| Adaptador 4B | 4.572/5.000 | 2.271/2.483 | 29/37 |
| Adaptador 0.8B | 4.148/5.000 | 1.903/2.483 | 21/37 |

Otros datos reportados:

- La regla preespecificada retuvo el emparejador. Los adaptadores obtuvieron 7/10 en las lecturas doradas frente a 8/10 del emparejador.
- En la muestra pequena de medicos, los 25 acuerdos entre el emparejador congelado y el 4B fueron correctos; la muestra no permite establecer precision fiable ni distinguir estadisticamente ambos lectores.
- Sobre las 37 entradas de desarrollo y 155 entradas revisadas previamente: el GGUF 4B actual con gramatica actualizada obtuvo 25/37 y 126/155; el adaptador 4B guardado obtuvo 29/37 y 121/155; el archivo de 4 bits sin gramatica obtuvo 126/155 y 25/37; el export de 8 bits con gramatica corregida obtuvo 124/155 y 26/37.
- La gramatica GGUF original coincidio con el adaptador en el 95,73 % de 1.055 entradas de registro.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ejecucion en GPU de consumo: no disponible; el GGUF Q4_K_M del 4B esta pensado para ejecutarse en la maquina del usuario con llama.cpp, pero no se detallan requisitos minimos.
- Opciones de despliegue: llama.cpp para el GGUF con gramatica JSON y temperatura cero; PEFT para cargar los adaptadores LoRA sobre los modelos base Qwen3.5-4B y Qwen3.5-0.8B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GI Log 4B (este) | No disponible | No disponible | 4.572/5.000 sintetico; 29/37 medicos | Apache 2.0 | Hugging Face |
| GI Log 0.8B (este) | No disponible | No disponible | 4.148/5.000 sintetico; 21/37 medicos | Apache 2.0 | Hugging Face |
| Emparejador de reglas del proyecto | No aplica | No aplica | 2.478/5.000 sintetico; 32/37 medicos | No disponible | Repositorio del proyecto |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: no proporciona consejo medico ni de facturacion y nunca debe determinar tratamiento o reclamaciones.
- No asigna codigos de facturacion, valores ni modificadores.
- Riesgo de extraccion incorrecta: cualquier lector puede omitir acciones o confundir hallazgos, historial, negacion o planes con trabajo realizado hoy.
- Entrenado solo con datos sinteticos: no se usaron notas reales para el ajuste fino, lo que limita la generalizacion a texto clinico real.
- Evaluacion limitada: la muestra de medicos es pequena y no permite establecer precision fiable ni distinguir estadisticamente los lectores.
- El emparejador de reglas supero a los adaptadores en las lecturas doradas (8/10 frente a 7/10) y en las entradas de medicos (32/37 frente a 29/37).
- Solo ingles: la model card declara unicamente `en`.
- Requiere revision humana en todos los casos.
- Privacidad: la model card advierte de no enviar texto privado a un servicio de inferencia alojado.
- Los datos de las 37 y 155 entradas se usan ahora como datos de desarrollo, por lo que no constituyen una evaluacion independiente.
- Las figuras de evaluacion miden extraccion antes de codificacion y valores por defecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de la licencia; se incluye el aviso de Alibaba Cloud para los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/asadkass/gi-wrvu-readers
- Codigo del proyecto: https://github.com/aokassamali/gi-wrvu
- Generador de benchmark: https://github.com/aokassamali/gi-wrvu/tree/main/src/giwrvu
- Documentacion de evaluacion: https://github.com/aokassamali/gi-wrvu/blob/main/docs/EVAL.md
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
