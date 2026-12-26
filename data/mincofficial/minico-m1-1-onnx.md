# Mincofficial/Minico-M1.1-ONNX

## Resumen

Minico-M1.1-ONNX es la distribucion en formato ONNX de Minico-M1.1, un modelo de generacion de texto de 350 millones de parametros derivado de LiquidAI/LFM2.5-350M mediante el modelo intermedio Minico-M1-1105. Lo publica el usuario Mincofficial como cuantizacion del modelo base Minico-M1.1, pensada para ejecutarse en el navegador o en el dispositivo con Transformers.js y ONNX Runtime, con soporte de WebGPU.

El modelo incorpora un interruptor de razonamiento ("thinking on/off") gestionado mediante el parametro `enable_thinking` en la plantilla de chat. Su proposito es ofrecer generacion conversacional y razonamiento ligero en entornos sin servidor, manteniendo los chats en el cliente y evitando el coste de infraestructura. El repositorio ocupa 2,3 GB e incluye tres variantes: fp32 de referencia (1.451 MB), q8 recomendada (510 MB) y q4 la mas pequena (294 MB).

Su relevancia actual reside en la combinacion de arquitectura LFM2 (familia de Liquid AI), tamano de 350M y empaquetado directo para WebGPU. Es util cuando se necesita un modelo con razonamiento opcional ejecutable en portatil, movil o navegador sin depender de una API externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia de Liquid AI; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 350 millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32, onnx `q8` (int8), onnx `q4` |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | ONNX (`model.onnx`, `model_quantized.onnx`, `model_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2.5-350M de Liquid AI, segun indica la model card: Minico M1.1 es una modificacion de LiquidAI/LFM2.5-350M realizada por medio de Minico-M1-1105. La informacion disponible no detalla el numero de capas, cabezas de atencion, tipo de atencion ni composicion exacta del bloque transformer; esos datos no estan publicados en la model card del repositorio ONNX.

La model card indica que los numeros de benchmarks, limites y entrenamiento medidos por el autor se encuentran en el repositorio principal Mincofficial/Minico-M1.1 y fueron obtenidos con los pesos en precision completa, no con las cuantizaciones. No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF, DPO o ajuste por instrucciones en esta ficha. La innovacion funcional destacada es el interruptor de razonamiento (`enable_thinking`) en la plantilla de chat y la publicacion de builds ONNX con tolerancia de acuerdo frente a PyTorch: 97,2 % para `q8`, 97,2 % para fp32 y 90,6 % para `q4`, medido sobre 6 prompts y 705 tokens en CPU con ONNX Runtime.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking activable o desactivable mediante `enable_thinking` en `apply_chat_template`.
- Ejecucion on-device en navegador o cliente con Transformers.js y ONNX Runtime.
- Aceleracion mediante WebGPU (la demo oficial ejecuta la build de 8 bits en la GPU del navegador).
- Generacion por streaming con `TextStreamer`.
- Mampara de cuantizacion: tres precisiones publicadas (fp32, q8, q4) con distintos tamanos y fidelidad frente a PyTorch.
- No se documenta tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues aparte del ingles.

## Casos de uso

- Asistente conversacional integrado en una web: se cargaria la build `q8` con `AutoModelForCausalLM.from_pretrained` y `device: "webgpu"` para responder en el propio navegador sin enviar datos al servidor.
- Tutoria o ayuda escolar en ingles: con el modo thinking desactivado en preguntas simples (por ejemplo, calculos de porcentajes como el del ejemplo de la model card) y activado en problemas que requieran pasos intermedios.
- Prototipado de aplicaciones de razonamiento ligero: la variante `q4` (294 MB) permite experimentar con el interruptor de razonamiento en entornos de recursos escasos antes de decidir una version mayor.
- Aplicaciones de escritorio o extensiones locales con Electron/Node.js: los pesos ONNX se pueden ejecutar con ONNX Runtime fuera del navegador, evitando APIs de terceros.
- Demos educativas de IA on-device: el repositorio incluye una demo publica con WebGPU que sirve como referencia para implementar carga de modelo, plantilla de chat y streaming.
- Evaluacion comparativa de cuantizaciones: los datos de acuerdo frente a PyTorch (97,2 % en q8; 90,6 % en q4) permiten escoger el compromiso entre tamano y calidad segun el dispositivo objetivo.
- Generacion de texto de bajo coste en entornos sin GPU: la build ONNX puede ejecutarse en CPU con ONNX Runtime, segun la metodologia de medicion declarada por la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite al repositorio principal Mincofficial/Minico-M1.1 para benchmarks, limites y entrenamiento, y precisa que esos numeros se midieron con los pesos en precision completa. El unico dato numerico publicado en este repositorio es la tasa de acuerdo frente a PyTorch (6 prompts, 705 tokens, ONNX Runtime CPU):

| Build | dtype | Tamano | Acuerdo con PyTorch |
|---|---|---|---|
| `onnx/model_quantized.onnx` | q8 | 510 MB | 97,2 % |
| `onnx/model_q4.onnx` | q4 | 294 MB | 90,6 % |
| `onnx/model.onnx` | fp32 | 1.451 MB | 97,2 % |

## Requisitos de hardware

- VRAM/peso en disco segun build: 294 MB en q4, 510 MB en q8, 1.451 MB en fp32; el repositorio completo ocupa 2,3 GB.
- Cabe con holgura en GPU de consumo: cualquier GPU con WebGPU (integrada o dedicada) puede cargar la build q8; un portatil con GPU integrada puede ejecutar q4.
- Ejecucion en CPU mediante ONNX Runtime, opcion usada para medir la tasa de acuerdo de la model card.
- Despliegue recomendado: Transformers.js con `@huggingface/transformers` y ONNX Runtime, con `device: "webgpu"` para aceleracion. Otras herramientas como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Parametros de generacion sugeridos por la model card: `max_new_tokens: 1024`, `do_sample: true`, `temperature: 0.1`, `top_k: 50`, `repetition_penalty: 1.05`.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Minico-M1.1-ONNX | 350M | no disponible | ONNX (q8, q4, fp32) | LFM Open License v1.0 | Thinking on/off, orientado a Transformers.js y WebGPU |
| LiquidAI/LFM2.5-350M | 350M | no disponible | no disponible | no disponible en la informacion | Modelo base sobre el que se construye Minico M1.1 |
| Mincofficial/Minico-M1.1 | 350M | no disponible | pesos PyTorch (implícito en la comparacion) | LFM Open License v1.0 | Repositorio principal; contiene benchmarks y detalles de entrenamiento |
| Mincofficial/Minico-M1-1105 | no disponible | no disponible | no disponible | no disponible | Version intermedia en la cadena de modificacion |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se documenta multilingue.
- Solo se dispone de datos sobre cuantizacion ONNX; la calidad funcional no se evaluo aqui con benchmarks propios.
- La build q4 pierde aproximadamente 6,6 puntos de acuerdo frente a PyTorch (90,6 % frente a 97,2 % de q8 y fp32); puede degradar la calidad en tareas sensibles.
- Incluso en fp32 el acuerdo no llega al 100 % frente a PyTorch por diferencias de punto flotante entre runtimes.
- El control `enable_thinking` depende de que `apply_chat_template` de la version instalada de Transformers.js lo respete; la model card avisa de que la demo construye el prompt manualmente.
- Licencia LFM Open License v1.0: el uso comercial esta permitido solo para organizaciones por debajo del umbral de ingresos que fija la licencia; debe revisarse antes de un despliegue comercial.
- Riesgo de alucinacion inherente a un modelo de 350M; no se reportan evaluaciones de seguridad ni de sesgos en la informacion disponible.
- Longitud de contexto no publicada: no se puede asumir ventana larga para conversaciones multi-turno.
- El modelo no es un modelo oficial de Liquid AI; es una modificacion de terceros (Mincofficial) con las garantias correspondientes al autor.
- No se documenta soporte de tool calling, agentes ni datos estructurados.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Mincofficial/Minico-M1.1-ONNX
- Repositorio principal: https://huggingface.co/Mincofficial/Minico-M1.1
- Version intermedia: https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo base de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo en navegador: https://minico.mincoffical.codes/try/
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia y modificaciones: archivos `LICENSE` y `MODIFICATIONS.md` del repositorio
