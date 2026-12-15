# Chainbytes/scambuster-aml-qwen3-8b-GGUF

## Resumen

Scambuster AML Qwen3 8B GGUF es la distribucion cuantizada en formato GGUF del modelo Chainbytes/scambuster-aml-qwen3-8b, un ajuste fino sobre Qwen3 de 8.190.735.360 parametros orientado a la evaluacion de riesgo de blanqueo de capitales (AML) y fraude en transacciones de cajeros automaticos de criptomonedas (crypto ATM). Lo desarrolla Chainbytes y esta pensado para operadores de kioscos que necesitan una capa de asesoramiento automatizada que detecte tipologias como estafas a personas mayores, estructuracion de depositos, pig butchering o mulas de dinero.

El modelo recibe los hechos de una transaccion (notas del operador, importes, frecuencia de depositos, destino de fondos) y devuelve JSON estricto con un nivel de riesgo (Low, Medium, High, Critical), una puntuacion numerica, banderas rojas y preguntas sugeridas para el cliente. Se distribuye bajo licencia Apache 2.0 en dos cuantizaciones (Q4_K_M de 5,0 GB y Q8_0 de 8,7 GB) y soporta ingles y espanol. Su relevancia radica en que permite ejecutar un evaluador especializado de AML en hardware de consumo, sin depender de API externas ni de envio de datos de clientes a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,0 GB) y Q8_0 (8,7 GB) en este repositorio; bf16 en el repositorio base |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py en bf16 y posterior llama-quantize) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 en su variante de aproximadamente 8.200 millones de parametros y ha sido ajustado por Chainbytes sobre el modelo base Chainbytes/scambuster-aml-qwen3-8b. La model card de este repositorio no detalla la arquitectura interna ni el numero de tokens de entrenamiento; remite al repositorio principal para datos de entrenamiento, limitaciones y evaluacion completa. Los pesos GGUF se generaron a partir de los pesos fusionados de la "run-3" mediante el flujo estandar de llama.cpp (conversion a bf16 y cuantizacion posterior).

Un detalle tecnico relevante es que el ajuste fino se realizo con el modo de razonamiento de Qwen3 desactivado: la model card indica explicitamente que el modelo fue entrenado con el thinking deshabilitado y que debe mantenerse asi en inferencia (por ejemplo con el parametro enable_thinking a false, la directiva /no_think al final del prompt de sistema o la opcion --think=false en Ollama), junto con temperatura 0. El modelo fue entrenado con un prompt de sistema literal que debe reproducirse tal cual para no degradar el rendimiento. No se documenta en esta ficha el uso de RLHF, DPO ni datos sinteticos concretos mas alla de la mencion a casos sinteticos en las limitaciones.

## Capacidades

- Evaluacion de riesgo AML/KYC sobre transacciones de crypto ATM: devuelve nivel de riesgo, puntuacion, razonamiento, banderas rojas y preguntas sugeridas.
- Deteccion de tipologias concretas: estafas a personas mayores, estructuracion de depositos, pig butchering, mulas de dinero y wallets controladas por terceros.
- Salida en JSON estricto con campos definidos (risk_level, risk_score, reasoning, red_flags, suggested_questions).
- Generacion de texto conversacional en ingles y espanol.
- Soporte de tool calling orientado a una herramienta local de cribado de sanciones (scambuster-ofac), que descarga la lista OFAC SDN y hace el matching en local.
- Politica de edad integrada: una edad declarada de 65 o mas eleva el nivel de riesgo, pero nunca lo lleva por si sola a High o Critical.
- Modo thinking desactivado de forma obligatoria para el comportamiento esperado.

## Casos de uso

- Revision previa de depositos en cajeros de criptomonedas: el operador envia las notas de la transaccion y el modelo devuelve un JSON con nivel de riesgo y banderas rojas para que un analista humano lo revise antes de aprobar el deposito.
- Deteccion de mulas de dinero: el modelo identifica patrones de depositos repetidos a wallets controladas por terceros y sugiere preguntas concretas al cliente ("quien controla la wallet de destino").
- Formacion de personal de cumplimiento: usar las salidas del modelo como material de simulacion para entrenar a empleados en la identificacion de estafas a personas mayores y estructuracion.
- Filtrado previo en pipelines de KYC: integrar el JSON de salida en un sistema de reglas que marque casos para revision manual, reduciendo el volumen de alertas que llegan a un analista.
- Cribado de sanciones en local: combinado con la herramienta scambuster-ofac, el operador puede comprobar nombres contra la lista OFAC sin enviar datos a terceros, con aviso explicito cuando la lista no esta disponible o tiene mas de 48 horas.
- Asistente de preguntas al cliente: el campo suggested_questions permite generar preguntas de seguimiento estandarizadas para el mostrador o para un chat de atencion.
- Despliegue en entornos con poca infraestructura: al caber en 8 GB de RAM o VRAM en Q4_K_M, es adecuado para kioscos o pequenas oficinas sin GPU dedicada.

## Benchmarks y rendimiento

La model card del repositorio GGUF publica resultados sobre un conjunto held-out independiente de 40 casos, evaluado con llama.cpp, temperatura 0 y thinking desactivado:

| Pesos | Precision held-out v3 | Macro F1 | Recall de alto riesgo | JSON valido |
|---|---|---|---|---|
| Full bf16 (repo principal) | 92,5% | 0,91 | 1,00 | 100% |
| Q8_0 (este repo) | 92,5% | 0,91 | 1,00 | 100% |
| Q4_K_M (este repo) | 92,5% | 0,91 | 1,00 | 100% |

Los umbrales de publicacion declarados por el autor son macro F1 >= 0,80, recall de alto riesgo >= 0,95 y JSON valido 100%. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5,0 GB para Q4_K_M y 8,7 GB para Q8_0, segun los tamanos de fichero publicados.
- Q4_K_M esta indicado por el autor para ejecutarse en 8 GB de RAM o VRAM.
- Cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090; en GPUs de 8 GB encaja el Q4_K_M en el limite.
- Opciones de despliegue documentadas: LM Studio, Ollama (ollama run hf.co/Chainbytes/scambuster-aml-qwen3-8b-GGUF:Q4_K_M) y llama.cpp (llama-server con plantilla jinja y enable_thinking a false, temperatura 0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo deriva de Qwen3 8B (8.190.735.360 parametros, licencia Apache 2.0, multilingue ingles/espanol), pero no hay cifras de rendimiento de esos modelos en esta ficha para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado unicamente con casos sinteticos: el comportamiento real de los clientes es mas variado que las plantillas de entrenamiento.
- Las etiquetas y puntuaciones son heuristicas de asesoramiento, no probabilidades de delito.
- Puede producir valoraciones erroneas, JSON invalido o hechos inventados; la decision final debe tomarla una persona formada.
- Aviso legal explicito: es solo asesoramiento y no un programa de cumplimiento. La revision por asesoria juridica de esta version fue renunciada por el CEO de Chainbytes el 2026-12-15 y no ha sido revisada por legal.
- El modelo no conoce listas de sanciones: el cribado OFAC debe hacerse con la herramienta externa scambuster-ofac, que devuelve UNABLE_TO_SCREEN (nunca CLEAR) si la lista falta o tiene mas de 48 horas. Una respuesta del modelo nunca constituye una determinacion de sanciones.
- Requiere el prompt de sistema literal y el modo thinking desactivado; usar otro prompt o activar el razonamiento degrada los resultados.
- El JSON de salida debe validarse antes de usarse en produccion.
- Cobertura linguistica limitada a ingles y espanol.
- Longitud de contexto no documentada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b-GGUF
- Repositorio principal (modelo base): https://huggingface.co/Chainbytes/scambuster-aml-qwen3-8b
- Herramienta de cribado OFAC (scambuster-ofac): referenciada en el repositorio principal
