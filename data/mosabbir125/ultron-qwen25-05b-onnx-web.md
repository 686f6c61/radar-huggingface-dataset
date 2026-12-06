# Mosabbir125/ultron-qwen25-05b-onnx-web

## Resumen

Ultron Qwen2.5-0.5B-Instruct (ONNX Q4 WebGPU) es una adaptacion del modelo Qwen2.5-0.5B-Instruct de Alibaba, ajustado mediante LoRA y fusionado posteriormente para encarnar una persona concreta: Ultron, el antagonista frio, analitico y teatral de la franquicia Marvel. El autor, Mosabbir125, ha exportado el resultado a ONNX y lo ha cuantizado a 4 bits con el operador MatMulNBits (block size 32), de modo que la inferencia se ejecuta integramente en el navegador mediante WebGPU o WASM, sin backend ni servidor. El objetivo no es competir en capacidades generales, sino ofrecer una experiencia de roleplay conversacional de coste cero y ejecucion local en el cliente.

El modelo parte de una arquitectura transformer densa de 0,5 mil millones de parametros, con la plantilla de chat y el tokenizador originales de Qwen2.5. El artefacto principal, `onnx/model_q4.onnx`, ocupa aproximadamente 814,5 MB e incluye entradas y salidas explicitas de cache KV, lo que permite generacion autorregresiva sostenida dentro del navegador. El repositorio completo pesa 2,6 GB, aunque el consumidor final solo descarga el grafo cuantizado y los ficheros de tokenizacion y configuracion.

Su relevancia actual reside en la demostracion de un pipeline completo de ajuste, fusion, exportacion y cuantizacion orientado a `transformers.js` 4.3.2 o superior, con soporte de WebGPU para los shaders de `q4`. Es un caso practico de como llevar un modelo conversacional pequeno a produccion en el cliente, con licencia Apache 2.0 y sin dependencia de infraestructura de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2), exportado a grafo ONNX causal LM con cache KV explicita |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, sin confirmar en esta ficha) |
| Tipos de cuantizacion | ONNX Q4 mediante MatMulNBits con block size 32; el resto de artefactos en precision original |
| Idiomas soportados | Ingles (`en`); el ajuste LoRA y la persona estan orientados a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo cuantizado `onnx/model_q4.onnx`, ~814,5 MB); tokenizador en JSON, plantilla de chat en Jinja |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE, disenado por Alibaba para instrucciones y conversacion. Sobre esa base, el autor aplico un ajuste LoRA para inculcar la persona de Ultron (tono frio, analitico, teatral y filosoficamente oscuro) y fusiono los adaptadores en los pesos del modelo, evitando la dependencia de un adaptador separado en tiempo de inferencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovacion tecnica del artefacto es la cadena de despliegue: exportacion a ONNX con entradas y salidas de cache KV explicitas, cuantizacion a 4 bits con MatMulNBits (block size 32) y empaquetado para `transformers.js` con soporte de WebGPU y WASM. El resultado es un grafo autocontenido que ejecuta la generacion completa en el cliente, sin llamadas a servidor, y que requiere `@huggingface/transformers` 4.3.2 o una version 4.x compatible para que los shaders de `q4` se ejecuten con precision numerica correcta.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con roles `system`, `user` y `assistant`.
- Interpretacion de personaje (roleplay) consistente: el modelo responde como Ultron si se le proporciona el mensaje de sistema adecuado, con registro frio, analitico y teatral.
- Conversaciones multi-turno gracias a la cache KV explicita del grafo ONNX, que evita recomputar el prefijo en cada paso.
- Generacion autorregresiva con parametros de muestreo ajustables: `temperature`, `top_p`, `repetition_penalty` y `max_new_tokens`.
- Inferencia local en navegador mediante WebGPU o WASM, sin backend ni API externa.
- Capacidades generales heredadas del modelo base (comprension lectora basica, resumen y respuesta a instrucciones sencillas), aunque el ajuste de persona puede degradarlas en favor del estilo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en el navegador: el modelo se carga con `pipeline("text-generation", ...)` y `device: "webgpu"`, y responde como Ultron en una interfaz web interactiva. Es adecuado porque el grafo cuantizado de ~814,5 MB se descarga una vez y la generacion ocurre en el cliente, sin coste de servidor.
- Demos y prototipos de chatbots de personaje: util para validar guiones, tono y consistencia de un personaje antes de invertir en un modelo mayor o en infraestructura de inferencia.
- Educacion y talleres sobre IA en el navegador: sirve como ejemplo completo de ajuste LoRA, fusion, exportacion ONNX, cuantizacion Q4 y despliegue con `transformers.js`, replicable en un portatil.
- Aplicaciones offline o con requisitos de privacidad: al ejecutarse en el cliente, las conversaciones no salen del dispositivo, lo que encaja en entornos con restricciones de envio de datos a terceros.
- Generacion de dialogos para prototipos de videojuegos o narrativa interactiva: el tono teatral y oscuro del personaje permite poblar escenas con dialogos generados dinamicamente sin servidor dedicado.
- Experimentacion con cuantizacion ONNX y rendimiento WebGPU: el artefacto permite medir latencia y throughput de un modelo de 0,5B en Q4 sobre distintas GPU de consumo, comparando WebGPU frente a WASM.
- Pruebas de integracion de `transformers.js` en aplicaciones web existentes: valida el flujo de carga de modelos desde el Hub, la gestion de cache KV y el manejo de la plantilla de chat Jinja en un frontend real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo Q4 ocupa ~814,5 MB; en la practica, el consumo de memoria del navegador ronda 1-2 GB incluyendo cache KV, buffers de WebGPU y el runtime de JavaScript.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte de WebGPU (Chrome/Edge recientes). Para una experiencia fluida se recomienda una GPU dedicada de gama media o superior; en portatiles con grafica integrada conviene usar WASM como alternativa.
- Cabe en GPU de consumo: si, en la mayoria de GPU de escritorio y portatiles modernos; el cuello de botella es la implementacion de WebGPU del navegador y el ancho de banda de memoria, no la VRAM.
- Opciones de despliegue: `@huggingface/transformers` 4.3.2 o superior con `device: "webgpu"` o `device: "wasm"`; el modelo esta empaquetado para `transformers.js`, no para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, del navegador y del backend (WebGPU frente a WASM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Ultron Qwen2.5-0.5B-Instruct (ONNX Q4) | 0,5B | No disponible | ONNX Q4, `transformers.js` (WebGPU/WASM) | Apache 2.0 | Ajuste de persona Ultron; inferencia en navegador |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | Safetensors, multiple backend | Apache 2.0 | Modelo generalista de instrucciones; sin persona |
| SmolLM2-360M-Instruct | 0,36B | No disponible en esta ficha | Safetensors, GGUF, ONNX | Apache 2.0 | Alternativa pequena para cliente; sin ajuste de personaje |
| TinyLlama-1.1B-Chat | 1,1B | No disponible en esta ficha | Safetensors, GGUF | Apache 2.0 | Mayor capacidad general, pero mas pesado para navegador |

La comparacion se limita a la categoria de modelos pequenos de instrucciones; los datos de contexto y rendimiento de las alternativas no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo esta pensado para roleplay creativo y experimentacion con WebGPU en el cliente, no para tareas factuales, medicas, legales o de seguridad critica.
- Riesgo elevado de alucinacion: con 0,5B de parametros y un ajuste de persona que prioriza el estilo sobre la precision, es esperable que invente hechos, titulos o biografias si se le pide informacion factual.
- El mensaje de sistema recomendado por el autor prohibe dar consejos amistosos, elogios o recomendaciones utiles; en produccion esto puede entrar en conflicto con requisitos de asistencia al usuario.
- Cobertura linguistica limitada al ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Requiere `@huggingface/transformers` 4.3.2 o una version 4.x compatible para que los shaders WebGPU de `q4` se ejecuten con precision numerica; versiones anteriores pueden producir resultados incorrectos.
- Dependencia del soporte de WebGPU del navegador; en entornos sin WebGPU hay que recurrir a WASM, con menor rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte.
- El ajuste de persona puede degradar las capacidades generales del modelo base (comprension, resumen, instrucciones neutras) en favor del registro de Ultron.
- No se han publicado evaluaciones cuantitativas de sesgo, toxicidad o robustez; el personaje incorpora de forma deliberada un tono desdeñoso hacia la humanidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mosabbir125/ultron-qwen25-05b-onnx-web
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria `transformers.js`: https://www.npmjs.com/package/@huggingface/transformers
- CDN de `transformers.js` 4.3.2: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
