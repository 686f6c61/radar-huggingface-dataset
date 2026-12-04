# Mincofficial/Minico-M1-1105-ONNX

## Resumen

Minico M1 1105 ONNX es la distribucion en formato ONNX del modelo Minico M1 1105, un modelo de lenguaje de 350 millones de parametros derivado de LFM2.5-350M de Liquid AI mediante ajuste fino supervisado (SFT), DPO y GRPO, ademas de fusion de pesos. El modelo se presenta como un razonamiento con cinco niveles de esfuerzo configurables (`off`, `low`, `medium`, `high`, `max`) que controlan la longitud y profundidad del bloque de pensamiento antes de la respuesta final. Esta version concreta esta empaquetada para Transformers.js y ONNX Runtime, con el objetivo de ejecutarse en el navegador mediante WebGPU o WASM, sin enviar datos a servidores externos.

La relevancia de esta publicacion reside en su enfoque on-device: ofrece tres builds cuantizados (q8 de 510 MB, q4 de 294 MB y fp32 de 1.451 MB) que caben en el almacenamiento de una aplicacion web y se ejecutan en la GPU del cliente. El repositorio ocupa 2,3 GB e incluye los pesos en formato ONNX junto con el tokenizador y la plantilla de chat. La libreria asociada es transformers.js, la licencia es LFM Open License v1.0 y el unico idioma declarado es el ingles.

El modelo base es Minicofficial/Minico-M1-1105, y esta variante ONNX se genero sustituyendo los pesos del grafo ONNX oficial de LiquidAI/LFM2.5-350M-ONNX por los pesos ajustados de Minico M1 1105. La verificacion token a token contra la implementacion en PyTorch alcanza un 94,9% de coincidencia en el build q8 y un 95,2% en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM2.5-350M, familia LFM2) |
| Parametros totales | 350 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (8 bits, 510 MB), q4 (4 bits, 294 MB), fp32 (1.451 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | ONNX (model_quantized.onnx, model_q4.onnx, model.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de LFM2.5-350M de Liquid AI, un transformer de 350 millones de parametros. Esta version ONNX reutiliza el grafo de exportacion oficial de Liquid AI (LiquidAI/LFM2.5-350M-ONNX) e inserta los pesos de Minico M1 1105 en su lugar. La cuantizacion q8 y q4 opera solo sobre los pesos, en bloques de 32, usando MatMulNBits y GatherBlockQuantized para el embedding, con el mismo diseno que el build q4 de Liquid AI.

El entrenamiento del modelo base incluyo ajuste fino supervisado (SFT), optimizacion por preferencias directas (DPO) y GRPO, seguido de fusion de pesos. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. La innovacion principal es el mecanismo de esfuerzo de razonamiento: la plantilla de chat acepta el parametro `reasoning_effort` con cinco niveles y alias (`none`, `minimal`, `xhigh`, entre otros) y `enable_thinking=False` equivalente a `off`. El modelo fue entrenado con conversaciones que mantienen un unico nivel de esfuerzo de principio a fin, por lo que no se recomienda cambiarlo a mitad de una conversacion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada.
- Razonamiento con cinco niveles de esfuerzo (`off`, `low`, `medium`, `high`, `max`) que controlan la longitud del bloque de pensamiento antes de responder.
- Modo sin pensamiento (`off`) que responde de inmediato con un bloque think vacio precargado.
- Capacidad de razonamiento matematico basico y resolucion de problemas aritmeticos (el ejemplo de la model card es un calculo de descuento).
- Ejecucion on-device en navegador mediante Transformers.js con WebGPU (Chrome y Edge 113+, Safari 26) o WASM como alternativa mas lenta.
- Inferencia local sin envio de datos a servidores, adecuada para privacidad.
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente educativo en el navegador: el modelo puede resolver problemas aritmeticos y explicar el razonamiento paso a paso usando el nivel `medium` o `high`, ejecutandose en la GPU del estudiante sin coste de servidor ni exposicion de datos.
- Herramienta de privacidad para calculos sensibles: al correr integramente en el cliente via WebGPU, permite introducir datos financieros o personales sin que salgan del dispositivo.
- Demo interactiva en sitios web: el build q8 de 510 MB cabe en una carga inicial razonable y permite ofrecer un chat de demostracion sin backend, usando el ejemplo publicado en minico.mincoffical.codes/try/.
- Prototipado rapido de aplicaciones de razonamiento: los cinco niveles de esfuerzo permiten ajustar el coste computacional y la latencia segun la tarea, desde respuestas inmediatas (`off`) hasta razonamiento extendido (`max` con hasta 4.608 tokens nuevos).
- Procesamiento por lotes en el navegador para tareas de clasificacion o resumen de textos cortos en ingles, donde un modelo de 350M es suficiente y la latencia importa menos que la privacidad.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres builds publicados (q8, q4, fp32) con porcentajes de coincidencia frente a PyTorch permiten estudiar el impacto de la cuantizacion en la calidad de salida en un modelo pequeno.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la coincidencia token a token con la implementacion en PyTorch sobre 6 prompts y 433 tokens con ONNX Runtime 1.31 en CPU:

| Build | dtype | Pesos | Tamano | Coincidencia con PyTorch |
|---|---|---|---|---|
| model_quantized.onnx | q8 | 8 bits | 510 MB | 94,9% |
| model_q4.onnx | q4 | 4 bits | 294 MB | 88,0% |
| model.onnx | fp32 | precision completa | 1.451 MB | 95,2% |

La coincidencia inferior al 100% en fp32 se atribuye a diferencias de coma flotante entre runtimes. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el build q8, 0,3 GB para q4 y 1,5 GB para fp32, segun el tamano de los pesos.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (Chrome y Edge 113+, Safari 26). No se especifican modelos concretos como A100, H100 o RTX 4090 porque el objetivo es el navegador.
- Cabe en GPU consumer y en GPU integradas de portatiles, dado el reducido tamano del modelo.
- Opciones de despliegue: Transformers.js con `device: "webgpu"` (recomendado) o `device: "wasm"` (mucho mas lento sin WebGPU); tambien ONNX Runtime en CPU o GPU fuera del navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Minico M1 1105 ONNX | 350M | no disponible | LFM Open License v1.0 | ONNX | Hugging Face, navegador via Transformers.js |
| LiquidAI/LFM2.5-350M-ONNX | 350M | no disponible | no disponible en esta ficha | ONNX | Hugging Face |
| Minicofficial/Minico-M1-1105 (base) | 350M | no disponible | LFM Open License v1.0 | safetensors (presumible) | Hugging Face |

La comparativa se limita al modelo base y al modelo de Liquid AI del que deriva, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de la misma categoria. No se dispone de resultados de benchmarks para comparar calidad entre ellos.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 350M, especialmente en tareas de conocimiento factual o razonamiento complejo.
- La coincidencia con PyTorch no es del 100% (94,9% en q8, 88,0% en q4), por lo que las salidas pueden diferir de la version de referencia, sobre todo en el build q4.
- No se recomienda cambiar el nivel de esfuerzo ni activar o desactivar el pensamiento a mitad de una conversacion; el modelo fue entrenado con un unico ajuste por chat.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos establecido en la licencia; es necesario leerla antes de un uso comercial.
- El modelo es una version modificada de LFM2.5-350M y conserva las atribuciones de la licencia del modelo base.
- No se declaran capacidades de tool calling, vision ni agentes, por lo que no es adecuado para pipelines que requieran esas funciones.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas con documentos largos.
- El despliegue en navegador depende de WebGPU; sin ella, el rendimiento en WASM es notablemente inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M1-1105-ONNX
- Modelo base: https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo de origen de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
- Exportacion ONNX de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M-ONNX
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Demo en navegador: https://minico.mincoffical.codes/try/
