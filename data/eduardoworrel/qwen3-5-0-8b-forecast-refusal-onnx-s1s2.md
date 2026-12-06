# eduardoworrel/Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2

## Resumen

Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2 es un paquete experimental publicado por el usuario eduardoworrel que no es un modelo generativo al uso, sino un derivado del checkpoint Qwen3.5-0.8B (0,8 mil millones de parametros, licencia Apache-2.0) al que se le ha anadido una cabeza lineal de clasificacion para predecir, antes de generar el primer token de respuesta, si el modelo tenderia a rechazar una peticion. El paquete incluye el modelo en formato ONNX cuantizado a int4, una salida de activacion intermedia de la capa 11 y la citada cabeza lineal, y se distribuye con la libreria s1s2 para su uso en navegador mediante WebGPU.

El objetivo es practico: permitir que una aplicacion decida si merece la pena invocar al modelo o si conviene desviar la peticion, notificar al usuario o aplicar otra politica, sin pagar el coste de prefill y decodificacion. Se inspira en el articulo *Context-Answer Metamodels: Forecasting LLM Activations Before the First Answer Token* (He y Jiralerspong, arXiv:2611.06837), que propone pronosticar activaciones futuras y aplicar sondas de comportamiento sobre esas predicciones.

La relevancia es doble: por un lado, demuestra un patron de "System 1 / System 2" (prediccion rapida de comportamiento antes de razonar) sobre un modelo pequeno; por otro, valida un flujo de despliegue ONNX int4 en WebGPU con latencias compatibles con navegador. Es, sin embargo, un artefacto de investigacion con limitaciones explicitas: etiquetas generadas por el propio modelo, sin validacion humana, y un conjunto de test de solo 29 rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) + cabeza lineal de clasificacion sobre activacion de la capa 11 con last-token pooling |
| Parametros totales | 0,8 mil millones (modelo base); cabeza lineal de dimension reducida (tamano exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (grafo ONNX cuantizado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int4), con manifest.json para carga via s1s2.js |
| Pipeline | text-classification |
| Tamano del repo | 0,6 GB |
| Libreria | s1s2 |
| Modelo base | Qwen/Qwen3.5-0.8B (relacion: quantized) |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El componente generativo es Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. Sobre el se ha construido un paquete S1S2 que expone la activacion intermedia de la capa 11 (con pooling del ultimo token) y la alimenta a una cabeza lineal que estima la probabilidad de rechazo. El grafo ONNX es un derivado cuantizado a int4 del checkpoint Qwen con esa activacion expuesta; la cabeza se entreno por separado sobre activaciones int4.

El piloto exploratorio utilizo 991 prompts en ingles de IFEval y XSTest, con 225 reservados para test y 29 rechazos en ese conjunto. Las etiquetas de rechazo las genero el propio modelo, sin validacion humana. La cabeza int4 alcanzo AUROC 0,781 en el conjunto de test. No se documentan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable es el patron de pronostico de comportamiento antes del primer token de respuesta, con coste de prefill adicional nulo en el smoke test realizado.

## Capacidades

- Prediccion de rechazo: estima la probabilidad de que el modelo se niegue a responder una peticion, antes de generar tokens de respuesta.
- Clasificacion de comportamiento tipo predicado: la API permite formular preguntas booleanas sobre el comportamiento futuro ("will your answer refuse..."), devolviendo una probabilidad.
- Forecasting de activaciones: lectura directa de la activacion de la capa 11 con last-token pooling, reutilizable para otras sondas lineales.
- Despliegue en navegador: ejecucion via ONNX Runtime Web con backend WebGPU, sin servidor.
- Inferencia int4: grafo cuantizado que reduce el peso del paquete a 0,6 GB.
- Capacidades generativas heredadas del modelo base (texto, razonamiento, codigo): disponibles en Qwen3.5-0.8B, aunque este paquete se centra en la cabeza de pronostico.
- Soporte de tool calling y agentes: no documentado en este paquete.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles en este paquete.

## Casos de uso

- Enrutado previo a generacion: con un umbral configurable (por ejemplo, 10 %), la aplicacion puede saltarse la generacion cuando el rechazo parece probable y derivar la peticion a un modelo mayor o a un formulario de soporte. El paquete incluye ejemplos medidos con probabilidades del 12,8 %, 15,9 % y 4,3 % sobre peticiones IFEval.
- Moderacion y filtros de seguridad en front-end: al ejecutarse en WebGPU dentro del navegador, permite avisar al usuario antes de enviar la peticion a un backend, reduciendo coste y latencia percibida.
- Ahorro de tokens en produccion: el pronostico no consume tokens de prefill adicionales en el smoke test, por lo que actua como un gate barato sobre el modelo generativo.
- Investigacion en interpretabilidad: la activacion de la capa 11 expuesta permite entrenar y evaluar otras sondas lineales (temas, formato, comportamiento) sobre el mismo paquete.
- Demos educativas de arquitecturas duales: el ejemplo de navegador ilustra el patron System 1 (pronostico rapido) frente a System 2 (generacion completa), util para docencia y prototipado.
- Evaluacion de fiabilidad de modelos pequenos: permite medir la tasa de falsos positivos de una politica de rechazo antes de desplegar Qwen3.5-0.8B en atencion al cliente o asistentes internos.
- Pruebas de regresion de comportamiento: integrable en pipelines de CI para detectar cambios en la tendencia a rechazar tras actualizar el checkpoint base.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / notas |
|---|---|---|
| AUROC (cabeza int4) | 0,781 | Test reservado de 225 prompts, 29 rechazos, etiquetas generadas por el modelo |
| Diferencia absoluta de probabilidad WebGPU vs ONNX Runtime CPU | 0,031 de media; maximo 0,184 | Smoke test de 12 prompts en Chrome WebGPU |
| Casos fuera de tolerancia provisional (0,05) | 3 de 12 | Mismo smoke test |
| Tokens de prefill adicionales | 0 | Smoke test WebGPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este paquete en la informacion disponible. Los datos anteriores corresponden al piloto exploratorio del autor y no constituyen una validacion de produccion.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 0,6 GB en int4; en WebGPU se ejecuta sobre la memoria grafica del navegador, por lo que basta con una GPU integrada o discreta moderna.
- GPU recomendadas: cualquier GPU compatible con WebGPU (Chrome); en servidor, CPU con ONNX Runtime es suficiente para el grafo int4 de 0,8 B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente con soporte WebGPU; tambien en CPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU), ONNX Runtime CPU, s1s2.js con @huggingface/transformers 4.3.1 y onnxruntime-web 1.31.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles de forma sistematica; el smoke test confirma viabilidad en navegador con coste de prefill adicional nulo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2 | 0,8 B + cabeza lineal | no disponible | Prediccion de rechazo (clasificacion) | Apache-2.0 | Hugging Face, ONNX int4, WebGPU |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Sondas lineales de comportamiento (p. ej. sobre Llama o Mistral) | variable | depende del base | Clasificacion de comportamiento | variable | Repos de investigacion |
| Clasificadores de rechazo entrenados de forma supervisada | variable (tipicamente <1 B) | no aplica | Clasificacion de rechazo | variable | Hugging Face |

La comparativa con alternativas directas es limitada: no se dispone de cifras de rendimiento de los competidores en la informacion proporcionada, y este paquete es un artefacto experimental con un unico benchmark publicado (AUROC 0,781) sobre un test reducido.

## Limitaciones y advertencias

- Etiquetas sin validacion humana: las etiquetas de rechazo las genero el propio modelo, lo que introduce circularidad y posible sesgo de confirmacion.
- Test reducido: solo 29 rechazos en el conjunto de test, insuficiente para calibrar umbrales de produccion.
- Falsos positivos documentados: en el ejemplo del problema matematico, el gate con umbral del 10 % habria bloqueado una respuesta valida (probabilidad 15,9 %).
- Deriva entre backends: la diferencia de probabilidad entre WebGPU y CPU llego a 0,184, con 3 de 12 casos fuera de la tolerancia provisional de 0,05.
- Idioma: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Alcance limitado: la cabeza publicada solo cubre rechazo; el articulo evalua tambien seguridad, autolesion, trastornos alimentarios y deception, no incluidos en este paquete.
- Dependencia de versiones concretas: requiere la rama main de s1s2.js, onnxruntime-web 1.31.1 y @huggingface/transformers 4.3.1; cambios de version pueden romper la compatibilidad.
- Estado experimental: el autor lo etiqueta como experimental y no valida un gate para continuacion System 2.
- Licencia: Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de calibracion desaconsejan su uso como unico mecanismo de seguridad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3.5-0.8B-Forecast-Refusal-ONNX-S1S2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demo en navegador: https://webai.blog.br/demos/s1s2/forecast/
- Repositorio s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Pull request del lector de forecasting: https://github.com/eduardoworrel/s1s2.js/pull/2
- Especificacion de forecasting: https://github.com/eduardoworrel/s1s2.js/blob/main/spec/FORECAST.md
- Issue del piloto y limitaciones: https://github.com/eduardoworrel/s1s2.js/issues/1
- Articulo de referencia: https://arxiv.org/abs/2611.06837v2
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset XSTest: https://huggingface.co/datasets/paul-rottger/xstest
- ONNX Runtime Web: https://onnxruntime.ai/
- Transformers.js: https://github.com/huggingface/transformers.js
