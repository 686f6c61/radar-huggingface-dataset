# FJ-Martinez/flint-VortiaxFlow-GGUF

## Resumen

Flint 40B-A2.5B · Vortiax Flow GGUF es un empaquetado especializado del modelo Flint de RecursiveSI, un transformer de arquitectura Mixture-of-Experts (MoE) con aproximadamente 39.800 millones de parametros totales y unos 2.500 millones de parametros activos por token. Lo desarrolla FJ-Martinez y se distribuye bajo licencia Apache 2.0. Su proposito no es mejorar el modelo base, sino hacerlo ejecutable en dispositivos con memoria muy limitada, concretamente en un iPhone, mediante una tecnica de streaming de expertos desde el SSD del telefono.

La innovacion central es el motor Vortiax Flow, un fork de llama.cpp que lee bajo demanda los expertos MoE desde el almacenamiento solido en lugar de mantenerlos en RAM. Para anticipar que expertos hara falta, el repositorio anade un predictor aprendido (`vx.pred.n1`) empaquetado dentro del propio GGUF, que adivina los expertos de la capa siguiente y permite precargarlos. Con ello, segun la model card, el modelo genera unos 31 tokens por segundo en un iPhone 18 Pro Max de 12 GB, totalmente offline, pese a que los pesos cuantizados (11,90 GB) no caben en la memoria que iOS concede a una aplicacion.

Es relevante ahora porque demuestra que un modelo MoE de casi 40.000 millones de parametros puede correr en hardware movil de gama alta mediante cuantizacion agresiva (UD-IQ2_XXS) y streaming de expertos, un patron que puede redefinir el despliegue on-device. La contrapartida es que requiere un motor no publicado a la fecha de la model card y no funciona con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (49 capas: 2 densas y 47 MoE; 256 expertos con 6 activos mas un experto compartido; 35 capas de atencion de ventana deslizante de 513 tokens y 14 capas de atencion completa) |
| Parametros totales | ~39.833.522.164 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible (las capas de ventana deslizante usan 513 tokens; el contexto global no se especifica) |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); predictores almacenados en f16 y convertidos a q8_0 al cargar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`flint-UD-IQ2_XXS-VortiaxFlow.gguf`, 11.904.942.080 bytes); predictores tambien en `.vpr` (VPR1, f16) y `.f16.safetensors` |

## Arquitectura y entrenamiento

El modelo base Flint, de RecursiveSI, es un transformer Mixture-of-Experts de 49 capas. Las dos primeras son densas y el resto MoE, con 256 expertos por capa de los que se activan 6 por token mas un experto compartido, lo que resulta en unos 2,5B parametros activos sobre 39,8B totales. La atencion combina 35 capas con ventana deslizante de 513 tokens y 14 capas de atencion completa, un patron hibrido que reduce coste de atencion en contextos largos. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La aportacion de este repositorio no es de entrenamiento del modelo, sino de reempaquetado: los valores de los pesos son identicos a los del GGUF de Unsloth y no se ha recuantizado nada. Se reordenan los tensores (los residentes primero, los expertos enrutados al final) para que el telefono mapee la parte residente y lea solo los expertos necesarios en una cache por capa en memoria compartida con la GPU. Ademas se anade un predictor de expertos aprendido (`vx.pred.n1`, 46,0 MiB, tensor I8 con bytes crudos), entrenado sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo del propio modelo. El predictor de capa siguiente acierta el 83,7 % del top 6 de media, frente al 78,9 % de reutilizar el router.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Flint (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion on-device totalmente offline en iOS.
- Streaming de expertos MoE desde SSD con precarga predictiva.
- Soporte de plantilla de chat (usada en el entrenamiento del predictor).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo gestiona conversaciones multi-turno en el propio dispositivo sin conexion, con ~31 tok/s de generacion y prefill de 224 a 292 tok/s en prompts de cientos a miles de tokens, adecuado para un asistente personal que no envia datos a la nube.
- Procesamiento de documentos largos en movil: con prompts de 2.222 tokens procesados a 292 tok/s de prefill, puede resumir o responder sobre notas y articulos sin salir del telefono, aprovechando el streaming de expertos para no agotar la RAM.
- Prototipado de aplicaciones iOS con IA embebida: sirve como banco de pruebas para desarrolladores que quieran validar latencia y calidad de un MoE de ~40B en hardware movil antes de disenar su producto.
- Investigacion sobre streaming de expertos: los predictores publicados por separado en `predictors/` permiten estudiar, reutilizar o reentrenar el predictor sin parsear el GGUF, util para lineas de investigacion en inferencia eficiente.
- Demostraciones de privacidad por diseno: escenarios donde la inferencia debe ocurrir localmente por requisitos regulatorios o de confidencialidad, con el modelo corriendo integramente en el dispositivo.
- Evaluacion comparativa de cuantizaciones agresivas: permite medir en movil el impacto de calidad de UD-IQ2_XXS frente al modelo en mayor precision, usando el mismo motor y hardware.
- Despliegue en escritorio o servidor: aunque este empaquetado esta pensado para Vortiax Flow, para entornos de escritorio o servidor la model card recomienda el GGUF original de Unsloth.

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10, decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 61 tokens | 73 tok/s | 0,83 s | 31,1 tok/s |
| 718 tokens | 224 tok/s | 3,20 s | 30,5 tok/s |
| 2.222 tokens | 292 tok/s | 7,62 s | 30,9 tok/s |

Memoria en dispositivo: ~1,1 GB de pesos residentes en memoria de GPU y una cache de ~4,5 GB de expertos (116 de los 256 expertos por capa); el resto permanece en el SSD y se lee bajo demanda. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,1 GB de pesos residentes mas ~4,5 GB de cache de expertos en memoria compartida con GPU; el fichero completo ocupa 11,90 GB en almacenamiento.
- GPU recomendadas: no aplica GPU de servidor; el caso objetivo es un iPhone 18 Pro Max (12 GB, A20 Pro). Para escritorio o servidor, la model card remite al GGUF original de Unsloth.
- Cabe en consumer GPU: no disponible; el empaquetado esta disenado para Vortiax Flow en iOS.
- Opciones de despliegue: Vortiax Flow (obligatorio, aun no publicado segun la model card); llama.cpp estandar no lo soporta por los tensores adicionales. Para escritorio o servidor, usar el GGUF de Unsloth.
- Latencia y throughput: ~31 tok/s de generacion y 73-292 tok/s de prefill en el hardware citado; la velocidad varia con la longitud del prompt, el muestreo y la temperatura del telefono (chats largos seguidos van mas lentos que un telefono frio).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Flint 40B-A2.5B Vortiax Flow GGUF (este) | ~39,8B / ~2,5B | no disponible | UD-IQ2_XXS | Apache 2.0 | Vortiax Flow en iOS (streaming de expertos) |
| Flint (RecursiveSI) | ~39,8B / ~2,5B | no disponible | original (mayor precision) | Apache 2.0 | llama.cpp y otros motores estandar |
| Flint GGUF (Unsloth) | ~39,8B / ~2,5B | no disponible | UD-IQ2_XXS | Apache 2.0 | llama.cpp estandar, escritorio/servidor |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad: UD-IQ2_XXS es una cuantizacion de muy bajo bit, por lo que cabe esperar perdida de calidad frente al modelo a mayor precision.
- Dependencia del motor: requiere Vortiax Flow, que a fecha de la model card no se ha publicado; no funciona con llama.cpp estandar.
- Velocidad variable: depende de la longitud del prompt, el muestreo y la temperatura del dispositivo; sesiones largas degradan el rendimiento.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingue.
- Contexto: no se especifica la longitud de contexto global; solo se documenta la ventana deslizante de 513 tokens en 35 capas.
- Alucinacion y sesgos: no hay informacion publicada sobre sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Flint y del motor Vortiax Flow (basado en llama.cpp, MIT) antes de produccion.
- Predictores: entrenados sobre solo 100 conversaciones, lo que puede limitar su generalizacion a dominios distintos del chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/flint-VortiaxFlow-GGUF
- Modelo base Flint (RecursiveSI): https://huggingface.co/RecursiveSI/flint
- GGUF original de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
