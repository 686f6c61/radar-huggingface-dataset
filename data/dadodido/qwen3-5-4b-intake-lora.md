# dadodido/Qwen3.5-4B-Intake-LoRA

## Resumen

Qwen3.5-4B-Intake-LoRA es un adaptador LoRA desarrollado por el usuario dadodido sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar al modelo en una tarea muy concreta: la extraccion de informacion estructurada. Dado un esquema JSON y un mensaje en texto libre, el adaptador devuelve un registro JSON que cumple dicho esquema. El esquema forma parte del prompt, de modo que se pueden emplear conjuntos de campos distintos sin reentrenar el adaptador.

El adaptador continua el entrenamiento desde otro adaptador de instrucciones, dadodido/Qwen3.5-4B-MIF-LoRA (v7), y se ha entrenado con datos construidos mediante Adaption Adaptive Data y con el sistema Adaption AutoScientist. Cubre cinco idiomas: yoruba, suajili, kazajo, bengali e ingles, con un enfasis especial en el yoruba, donde se observa la mayor mejora respecto al modelo base.

Es relevante porque aborda un caso de uso practico y poco cubierto: la extraccion de campos estructurados a partir de mensajes conversacionales en lenguas de bajos recursos, manteniendo una tasa de JSON valido del 100 % en el conjunto de prueba. El repositorio es pequeno (0,1 GB), la licencia es Apache 2.0 y se distribuye como adaptador PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; el adaptador en si es de bajo rango |
| Parametros totales | No disponible (depende del modelo base Qwen3.5-4B; el adaptador LoRA anade un subconjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue configura max_model_len=8192) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Yoruba (yo), suajili (sw), kazajo (kk), bengali (bn), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-4B, un transformer de 4 mil millones de parametros, mediante la tecnica LoRA de PEFT. No se trata de un modelo independiente, sino de un conjunto de pesos de bajo rango que modifican el comportamiento del modelo base para una tarea de extraccion estructurada. El entrenamiento parte del adaptador de instrucciones Qwen3.5-4B-MIF-LoRA (v7), de modo que hereda su alineacion conversacional y la especializa.

Los datos de entrenamiento se generaron con Adaption Adaptive Data y el entrenamiento se ejecuto en Adaption AutoScientist, usando el conjunto dadodido/structured-intake-multilingual. El entrenamiento vario la redaccion de la instruccion, los nombres de campo, el orden de los campos y el formato del esquema (estilo JSON o lista de campos). Los campos admitidos son de cuatro tipos: un valor de una lista cerrada, una lista de valores, un entero o un booleano. Se emplearon cuatro esquemas en entrenamiento y se reservo `transport_request` como esquema no visto para evaluar la generalizacion. La decodificacion de referencia es greedy y con el modo de razonamiento desactivado.

## Capacidades

- Extraccion de informacion estructurada: convierte un mensaje en texto libre en un registro JSON que cumple un esquema proporcionado en el prompt.
- Salida JSON valida: en el conjunto de prueba se alcanza una tasa de JSON valido de 1.000 en todos los grupos evaluados.
- Esquemas dinamicos: al formar parte del prompt, permite usar conjuntos de campos distintos sin reentrenar.
- Tipado estricto de campos: soporta valores de lista cerrada, listas de valores, enteros y booleanos, con `null` cuando el dato no se declara.
- Multilingue: yoruba, suajili, kazajo, bengali e ingles.
- Generalizacion parcial a esquemas no vistos: en el esquema reservado mantiene precision de campo alta, aunque la mejora frente al base es limitada.
- Integracion con vLLM mediante LoRARequest, con modo de razonamiento desactivable.
- No esta orientado a seguir instrucciones generales: para eso el autor recomienda el adaptador v7.

## Casos de uso

- Triaje sanitario en zonas rurales: a partir de mensajes de pacientes en yoruba o suajili, el adaptador extrae edad, sexo, sintomas y senales de peligro segun un esquema predefinido, lo que permite clasificar casos y priorizar la atencion.
- Registro de solicitudes de transporte: con un esquema de origen, destino y fecha, el modelo transforma mensajes libres en registros estructurados listos para un sistema de reservas.
- Intake de datos en ONG y programas de campo: conversion de mensajes multilingues en formularios JSON consistentes para su volcado en bases de datos o hojas de calculo.
- Normalizacion de mensajes de atencion al cliente: extraccion de campos como producto, motivo e importe desde conversaciones en ingles y suajili para enrutar tickets.
- Pipelines de ingesta con validacion en codigo: el autor recomienda validar la salida contra el esquema antes de persistirla, lo que encaja en un pipeline ETL que combine el adaptador con un validador JSON Schema.
- Prototipado rapido de nuevas taxonomias: al definirse el esquema en el prompt, un equipo puede probar nuevos conjuntos de campos sin reentrenar, usando el adaptador como extractor generico.
- Investigacion sobre lenguas de bajos recursos: sirve como punto de partida para experimentos de extraccion estructurada en yoruba, kazajo o bengali, donde los modelos generales rinden peor.

## Benchmarks y rendimiento

Conjunto de prueba de 208 mensajes, decodificacion greedy y razonamiento desactivado. La precision de campo mide la proporcion de campos del esquema exactamente iguales a la etiqueta (comparacion estricta de tipo; las listas se comparan como conjuntos). El registro exacto exige que todos los campos sean correctos.

| Ejecucion | Grupo | n | JSON valido | Precision de campo | Registro exacto |
|---|---|---|---|---|---|
| base | yo esquemas vistos | 51 | 1.000 | 0.745 | 0.157 |
| base | yo esquema reservado | 4 | 1.000 | 0.714 | 0.000 |
| base | sw esquemas vistos | 29 | 1.000 | 0.783 | 0.103 |
| base | sw esquema reservado | 10 | 1.000 | 0.771 | 0.100 |
| base | kk esquemas vistos | 33 | 1.000 | 0.890 | 0.485 |
| base | kk esquema reservado | 12 | 1.000 | 0.833 | 0.333 |
| base | bn esquemas vistos | 9 | 1.000 | 0.944 | 0.667 |
| base | bn esquema reservado | 6 | 1.000 | 0.976 | 0.833 |
| base | en esquemas vistos | 39 | 1.000 | 0.956 | 0.692 |
| base | en esquema reservado | 15 | 1.000 | 1.000 | 1.000 |
| dpo-v7 | yo esquemas vistos | 51 | 1.000 | 0.758 | 0.137 |
| dpo-v7 | yo esquema reservado | 4 | 1.000 | 0.750 | 0.250 |
| dpo-v7 | sw esquemas vistos | 29 | 1.000 | 0.778 | 0.103 |
| dpo-v7 | sw esquema reservado | 10 | 1.000 | 0.771 | 0.100 |
| dpo-v7 | kk esquemas vistos | 33 | 1.000 | 0.890 | 0.485 |
| dpo-v7 | kk esquema reservado | 12 | 1.000 | 0.833 | 0.333 |
| dpo-v7 | bn esquemas vistos | 9 | 1.000 | 0.944 | 0.667 |
| dpo-v7 | bn esquema reservado | 6 | 1.000 | 0.976 | 0.833 |
| dpo-v7 | en esquemas vistos | 39 | 1.000 | 0.956 | 0.692 |
| dpo-v7 | en esquema reservado | 15 | 1.000 | 1.000 | 1.000 |
| intake-v1 | yo esquemas vistos | 51 | 1.000 | 0.876 | 0.431 |
| intake-v1 | yo esquema reservado | 4 | 1.000 | 0.786 | 0.250 |
| intake-v1 | sw esquemas vistos | 29 | 1.000 | 0.891 | 0.483 |
| intake-v1 | sw esquema reservado | 10 | 1.000 | 0.814 | 0.000 |
| intake-v1 | kk esquemas vistos | 33 | 1.000 | 0.979 | 0.848 |
| intake-v1 | kk esquema reservado | 12 | 1.000 | 0.821 | 0.333 |
| intake-v1 | bn esquemas vistos | 9 | 1.000 | 0.968 | 0.778 |
| intake-v1 | bn esquema reservado | 6 | 1.000 | 0.976 | 0.833 |
| intake-v1 | en esquemas vistos | 39 | 1.000 | 0.996 | 0.974 |
| intake-v1 | en esquema reservado | 15 | 1.000 | 1.000 | 1.000 |

Bootstrap emparejado sobre la precision de campo en yoruba con esquemas vistos (comparacion preregistrada):

| Comparacion | Diferencia | IC 95 % | n |
|---|---|---|---|
| dpo-v7 menos base | +0.0131 | -0.0065 a +0.0359 | 51 |
| intake-v1 menos base | +0.1306 | +0.0889 a +0.1759 | 51 |
| intake-v1 menos dpo-v7 | +0.1175 | +0.0792 a +0.1548 | 51 |

Generalizacion y seguimiento de instrucciones:

| Metrica | Resultado |
|---|---|
| Esquema reservado, no ingles agrupado (n=32) | 0.844 frente a 0.826 del base (+0.018, IC -0.009 a +0.045) |
| Dev5, todos los primarios (16 ficheros) | v7 0.4265; intake-v1 0.3583 (delta -0.0681, IC -0.1023 a -0.0360) |
| Dev5, idiomas entrenados (12 ficheros) | v7 0.4148; intake-v1 0.3393 (delta -0.0755, IC -0.1144 a -0.0355) |
| Dev5, idiomas reservados (4 ficheros) | v7 0.4615; intake-v1 0.4154 (delta -0.0461, IC -0.1100 a +0.0147) |

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el grueso de los requisitos corresponde al modelo base Qwen3.5-4B.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida y del backend.
- El ejemplo oficial de despliegue usa vLLM con `enable_lora=True`, `max_lora_rank=16`, `language_model_only=True` y `max_model_len=8192`.
- Opciones de despliegue: vLLM con LoRARequest es la ruta documentada por el autor; otros backends compatibles con PEFT y safetensors (por ejemplo, transformers con PEFT) no se detallan en la informacion disponible.
- GPU recomendadas, encaje en GPU de consumo, latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Intake-LoRA | LoRA sobre Qwen3.5-4B | Base de 4B (adaptador de bajo rango) | No disponible (ejemplo con 8192) | yo, sw, kk, bn, en | Apache 2.0 | Hugging Face, PEFT |
| Qwen3.5-4B-MIF-LoRA (v7) | LoRA sobre Qwen3.5-4B | Base de 4B | No disponible | No disponible | No disponible | Hugging Face, PEFT |
| Qwen/Qwen3.5-4B (base) | Transformer denso | 4B | No disponible | No disponible | No disponible | Hugging Face |

El adaptador v7 es el punto de partida y esta orientado a seguir instrucciones generales; el modelo base es la referencia sin especializar. En precision de campo sobre esquemas vistos, intake-v1 supera al base en yoruba (+0.1306), suajili (0.891 frente a 0.783) y kazajo (0.979 frente a 0.890), y en ingles alcanza 0.996 frente a 0.956. En cambio, en seguimiento de instrucciones generales queda por debajo de v7 en todos los grupos del dev set.

## Limitaciones y advertencias

- La mejora se concentra en los esquemas vistos durante el entrenamiento; en el esquema reservado la ganancia frente al base no es concluyente (+0.018, IC que cruza cero).
- El adaptador es peor que v7 en seguimiento de instrucciones generales (delta -0.0681 en el dev set completo); el autor recomienda usar v7 para esa tarea.
- El conjunto de prueba contiene 8 mensajes (6 en yoruba, todos de tipo `market_message`) que coinciden exactamente con mensajes de entrenamiento; el autor aporta el analisis sin ellos, pero conviene tenerlo en cuenta al interpretar los resultados.
- Los tamanos de muestra de algunos grupos son muy pequenos (4 mensajes en el esquema reservado de yoruba, 6 en bengali), lo que amplia los intervalos de confianza.
- Riesgo de alucinacion en campos no declarados: el modelo puede rellenar valores no presentes en el mensaje; el autor recomienda validar la salida contra el esquema en codigo antes de usarla.
- Cobertura linguistica limitada a cinco idiomas; no se documenta comportamiento en otras lenguas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales ni la licencia del modelo base en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dadodido/Qwen3.5-4B-Intake-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador de instrucciones previo (v7): https://huggingface.co/dadodido/Qwen3.5-4B-MIF-LoRA
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/dadodido/structured-intake-multilingual
- Codigo del proyecto (ver `INTAKE.md`): https://github.com/dipankarchettri/multilingual-if-qwen3.5-4b
