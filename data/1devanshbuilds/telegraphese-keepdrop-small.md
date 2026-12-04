# 1DevanshBuilds/telegraphese-keepdrop-small

## Resumen

Telegraphese keep/drop small es un modelo de clasificación de tokens a nivel de palabra disenado especificamente para comprimir prompts de LLM mediante eliminacion selectiva de palabras, siguiendo el enfoque de LLMLingua-2. Lo desarrolla el autor independiente 1DevanshBuilds como componente del proyecto Telegraphese (presentado en el evento Kiroween 2026), y parte de DistilBERT cased afinado sobre 1.256 prompts sinteticos distribuidos en 14 dominios.

El modelo resuelve un problema concreto de ingenieria de contexto: reducir el numero de tokens que se envian a un LLM (system prompts, ficheros de steering, descripciones de herramientas) sin alterar elementos criticos como numeros, negaciones, rutas, URLs o bloques de codigo. Para ello asigna a cada palabra una etiqueta binaria (1 = conservar, 0 = descartar) y el pipeline del proyecto conserva aproximadamente el 60 por ciento de las palabras por probabilidad, aplicando despues una comprobacion offline que restaura cualquier segmento que haya perdido un elemento obligatorio.

Su relevancia practica esta en el formato de despliegue: se distribuye como ONNX int8 de 63 MB y se ejecuta en el navegador mediante transformers.js, lo que permite comprimir prompts en el cliente sin coste de servidor. Es un modelo pequeno, de proposito especifico y con licencia MIT, no un modelo generativo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT cased), clasificacion de tokens |
| Parametros totales | no disponible (DistilBERT base: aproximadamente 66 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la ventana de DistilBERT, 512 tokens) |
| Tipos de cuantizacion | int8 (exportacion ONNX); se menciona comparacion con fp32 |
| Idiomas soportados | no disponible (modelo base cased, datos de entrenamiento en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8, 63 MB); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un DistilBERT cased estandar con una cabeza de clasificacion de tokens. La etiqueta se predice sobre el primer sub-token de cada palabra separada por espacios en blanco: 1 indica conservar y 0 indica descartar. No emplea atencion lineal, decodificacion especulativa ni mecanismos hibridos; es un encoder clasico orientado a una tarea auxiliar de compresion.

El entrenamiento se realizo sobre 1.256 prompts sinteticos de 14 dominios, redactados y etiquetados por agentes Kiro para el proyecto Telegraphese. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicables a esta tarea). La innovacion destacable no esta en la arquitectura sino en el pipeline: seleccion top-60 por ciento por probabilidad de conservacion, lista de elementos forzados que nunca se eliminan (numeros, negaciones, palabras de reglas, codigo, comillas, URLs, rutas y nombres) y una verificacion offline que restaura segmentos danados. El autor indica que la exportacion int8 coincide con fp32 en todos los tokens comprobados y que el modelo iguala a una version multilingue BERT tres veces mayor entrenada con los mismos datos.

## Capacidades

- Clasificacion binaria keep/drop a nivel de palabra sobre texto de prompt.
- Compresion de system prompts, ficheros de steering y descripciones de herramientas de LLM.
- Eliminacion de palabras sin reescritura ni parafraseo: solo borra, no genera texto nuevo.
- Preservacion forzada de numeros, negaciones, palabras de reglas, codigo, comillas, URLs, rutas y nombres.
- Ejecucion en navegador mediante transformers.js y ONNX int8.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no documentadas; los datos de entrenamiento parecen estar en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Compresion de system prompts en el cliente: el modelo etiqueta cada palabra de un prompt de sistema y el pipeline conserva el 60 por ciento superior, reduciendo tokens antes de enviar la peticion a una API de LLM sin coste de servidor adicional.
- Reduccion de ficheros de steering en asistentes de codigo: permite recortar instrucciones largas manteniendo forzados rutas, nombres de ficheros y bloques de codigo, util en editores o IDE que cargan contexto extenso.
- Optimizacion de descripciones de herramientas: al comprimir los esquemas de function calling se reduce el prompt enviado en cada turno de un agente, con la garantia de que los identificadores y valores literales no se alteran.
- Preprocesado en aplicaciones web sin backend: al ejecutarse como ONNX int8 en el navegador, encaja en extensiones o demos estaticas que necesitan comprimir texto sin infraestructura propia.
- Filtrado previo en pipelines RAG: puede usarse para condensar fragmentos recuperados antes de insertarlos en el contexto del LLM, conservando cifras y referencias que no deben perderse.
- Investigacion sobre compresion de prompts: sirve como linea base reproducible (keep F1 0,901 al 60 por ciento) para comparar tecnicas de prompt compression en dominios acotados.

## Benchmarks y rendimiento

Resultados en el conjunto held-out de 70 prompts, segun la model card del autor:

| Metodo | Keep F1 | Palabras conservadas | Registros que pierden un elemento obligatorio |
|---|---:|---:|---:|
| Etiquetas (objetivo) | 1,000 | 70% | 0/70 |
| Baseline de reglas | 0,867 | 90% | 6/70 |
| Este modelo, conservar 60% | 0,901 | 60% | 0/70 |
| Este modelo, conservar 70% | 0,939 | 70% | 0/70 |

Validacion: keep F1 de 0,955. El autor senala que iguala a una version BERT multilingue tres veces mayor (0,900 / 0,937) entrenada con los mismos datos. Los datos son sinteticos y el conjunto de test procede de la misma distribucion, por lo que deben interpretarse como cifras in-domain.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en int8 (63 MB de pesos ONNX); en fp32, aproximadamente 250-300 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en navegador y dispositivos de gama baja.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime, y conversion a otros runtimes si se necesita.
- Latencia y throughput: no disponibles de forma numerica; al ser un encoder de aproximadamente 66 millones de parametros sobre secuencias cortas, la inferencia es de milisegundos en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Despliegue |
|---|---|---|---|---|---|
| Telegraphese keep/drop small | aproximadamente 66 M (DistilBERT) | 512 tokens (base) | Clasificacion keep/drop, solo eliminacion | MIT | ONNX int8, navegador |
| LLMLingua-2 (Microsoft) | no disponible | no disponible | Clasificacion de tokens para compresion | MIT | Biblioteca Python |
| Version BERT multilingue de Telegraphese | aproximadamente 3 veces mayor | no disponible | Mismo enfoque, multilingue | no disponible | no disponible |

La comparativa con LLMLingua-2 se basa en el enfoque metodologico citado por el autor; no se dispone de resultados de benchmarks cruzados entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son in-domain: datos sinteticos y test de la misma distribucion, por lo que el rendimiento en prompts reales puede ser inferior.
- Solo elimina palabras; no reescribe ni parafrasea, de modo que prompts con sintaxis fragil pueden degradarse.
- La ventana de contexto esta limitada por DistilBERT (512 tokens); prompts mas largos requieren troceado.
- Idiomas soportados no documentados; el entrenamiento parece en ingles y el modelo base es cased, lo que puede penalizar otros idiomas.
- Riesgo de eliminar informacion relevante no incluida en la lista de elementos forzados (por ejemplo, matices semanticos no cubiertos por reglas).
- No es un modelo generativo: no debe usarse para responder, razonar ni invocar herramientas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/1DevanshBuilds/telegraphese-keepdrop-small
- Proyecto Telegraphese: https://telegraphese.vercel.app
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
