# ai-ecoverse/cua-s1.js

## Resumen

cua-s1.js es un repositorio de pesos en formato ONNX listos para ejecutarse en navegador, correspondientes a los modelos de decisión para rellenado de formularios de Cua (cua-s1). El trabajo original del modelo, los datos de entrenamiento y las reglas de planificación son de Cua (licencia MIT); este repositorio de ai-ecoverse solo contiene los checkpoints convertidos a ONNX para su uso con onnxruntime-web y la librería @ai-ecoverse/cua-s1.js.

El paquete incluye tres variantes: `cua-s1-forms`, un modelo pequeño (3,1 MB) especializado en decisiones de rellenado de formularios a partir de entidades extraídas; y dos exportaciones de `cua-s1-4b-0.2` (4,7 GB cada una), una de texto y otra multimodal con captura de pantalla, construidas a partir de un adaptador LoRA de rango 16 fusionado en Qwen/Qwen3.5-4B. La variante multimodal incorpora además el vision tower ViT de Qwen3.5 (668 MB, fp16) para procesar screenshots.

La relevancia de este repositorio es fundamentalmente de despliegue: permite ejecutar un modelo de computer-use directamente en el navegador mediante WebGPU y ONNX Runtime Web, sin servidor ni GPU dedicada en el cliente, con paridad numérica verificada frente a PyTorch. Es un checkpoint de investigación entrenado sobre formularios sintéticos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA de rango 16 fusionado en fp32; exportado a ONNX con onnxruntime-genai. La variante `cua-s1-forms` es un modelo propio de Cua para puntuar opciones |
| Parametros totales | 4B (cua-s1-4b-0.2); no disponible para cua-s1-forms |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en pesos, fp32 en activaciones (variantes 4b); fp16 en vision tower; sin cuantizacion declarada para cua-s1-forms |
| Idiomas soportados | no disponible |
| Licencia | MIT y Apache-2.0 (el adaptador y Qwen3.5-4B son Apache-2.0; el modelo y datos de Cua son MIT) |
| Formato de pesos | ONNX (opset 18), pesos divididos en ficheros de maximo 32 MB; `head.safetensors` con 26 filas fp32 para las letras de opcion; manifest.json con SHA-256 |

## Arquitectura y entrenamiento

`cua-s1-4b-0.2` parte de Qwen/Qwen3.5-4B, un transformer decoder-only, sobre el que se entrena un adaptador LoRA de rango 16 para la tarea de decision de acciones en interfaces de usuario. El adaptador se fusiona en fp32 en el modelo base y se exporta con el model builder de onnxruntime-genai (int8 en pesos, fp32 en activaciones, WebGPU). Como Qwen3.5-4B ata su capa de salida a los embeddings, los logits de las letras de opcion se calculan como el estado oculto final multiplicado por `head.safetensors` (26 filas fp32). La exportacion usa `torch.export` con ejes dinamicos para batch, contexto, opciones y tokens de opcion, y conserva la firma SHA-256 de los tensores validada por `cua_s1.model.load_checkpoint`.

La variante multimodal adapta tambien el vision tower: `vision/` contiene el ViT y el patch merger de Qwen3.5 (668 MB, fp16), con entradas dependientes del tamano (taps de la tabla de posiciones, angulos rotatorios 2D) calculadas por el llamador; el decoder recibe `image_embeds` en los tokens `<|image_pad|>`. El modelo `cua-s1-forms` es un checkpoint de Cua entrenado sobre formularios sinteticos mediante su generador de episodios sinteticos, con un `checkpoint.json` que documenta arquitectura, firma de tensores y metadatos de entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decision de acciones en formularios: dado un conjunto de opciones (elementos de UI con rol, etiqueta y valor) y entidades extraidas, devuelve logits y probabilidades por opcion.
- Rellenado de formularios web a partir de texto estructurado (por ejemplo, telefonos extraidos de un bloque de texto).
- Computer-use en aplicaciones de escritorio: evaluado sobre pasos reales de Word, Excel y PowerPoint del test split de GUI-360.
- Variante multimodal: procesamiento de capturas de pantalla junto con el arbol de accesibilidad (axTree) para decidir acciones por elemento.
- Salida por elemento: `elementDecisions` devuelve, para cada elemento, su accion mas probable.
- Ejecucion en navegador con onnxruntime-web (WASM para `cua-s1-forms`, WebGPU para las variantes 4b).
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode ni audio en la informacion disponible.

## Casos de uso

- Rellenado automatico de formularios de registro: con `cua-s1-forms` y `extractEntities`, el modelo planifica que valor asignar a cada campo (telefono, correo, nombre) a partir de texto libre, con un coste de inferencia minimo (3,1 MB) apto para ejecucion en el cliente.
- Asistente de escritorio integrado en el navegador: la variante 4b de texto puntua opciones de UI (app, familia de tarea, objetivo, axTree) y permite sugerir la siguiente accion en herramientas ofimaticas sin backend.
- Automatizacion de Word, Excel y PowerPoint: la variante multimodal consume capturas de pantalla y el arbol de accesibilidad para decidir acciones sobre elementos concretos, util en asistentes de productividad que operan sobre documentos.
- Extension de navegador para rellenar tramites: al ejecutarse con onnxruntime-web, el modelo puede desplegarse dentro de una extension sin enviar datos del formulario a un servidor, lo que reduce la exposicion de datos personales.
- Evaluacion y prototipado de agentes computer-use: el repositorio sirve para comparar decisiones del modelo frente a PyTorch con paridad medida (max |Δp| 6,2e-02 en 60 tareas para texto, 1,0e-01 para multimodal), sin necesidad de infraestructura GPU.
- Investigacion sobre planificacion en formularios: `cua-s1-forms` ofrece decisiones deterministas y verificables (paridad 3,2e-06 sobre 1.048 decisiones), adecuado como componente de evaluacion en pipelines academicos.
- Demos interactivas en el navegador: la carga mediante `loadCuaS1` y `loadCuaS1FourB` permite construir demostraciones de computer-use que corren enteramente en el cliente con WebGPU.

## Benchmarks y rendimiento

| Modelo / exportacion | Referencia | Metrica | Resultado |
|---|---|---|---|
| cua-s1-4b-0.2 (texto) | PyTorch fp32, 60 pasos de GUI-360 | max abs delta p | 6,2e-02 |
| cua-s1-4b-0.2 (texto) | PyTorch fp32, 60 pasos de GUI-360 | argmax flips | 3 |
| cua-s1-4b-0.2 (texto) | cua-bench-s1, 60 pasos | acciones correctas por elemento | 51/60 |
| cua-s1-4b-0.2-multimodal | PyTorch fp32, 60 pasos de GUI-360 | max abs delta p | 1,0e-01 |
| cua-s1-forms | PyTorch, 1.048 decisiones | max abs delta p | 3,2e-06 |
| cua-s1-forms | PyTorch, 1.048 decisiones | argmax flips | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- `cua-s1-forms`: 3,1 MB de pesos; ejecutable con onnxruntime-web en WASM, sin GPU.
- `cua-s1-4b-0.2` (texto): 4,7 GB de pesos int8; requiere WebGPU para rendimiento practico en navegador. VRAM estimada: 6-8 GB para pesos y activaciones en fp32, segun longitud de contexto.
- `cua-s1-4b-0.2-multimodal`: 4,7 GB mas 668 MB del vision tower; VRAM estimada 8-10 GB.
- GPU de escritorio recomendadas: RTX 3060 12 GB o superior para la variante multimodal; RTX 4090, A100 o H100 para lotes grandes o contextos largos.
- Cabe en GPU de consumo con 8 GB o mas en la variante de texto; la multimodal requiere al menos 10 GB recomendados.
- Despliegue: onnxruntime-web (WASM y WebGPU), onnxruntime-genai para la exportacion; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos checkpoints ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1.js (este repo) | 4B (LoRA r16 sobre Qwen3.5-4B) | no disponible | Computer-use y formularios, ONNX navegador | MIT + Apache-2.0 | Hugging Face |
| cua-ai/cua-s1-4b-0.2 | 4B | no disponible | Checkpoint original PyTorch de computer-use | no disponible | Hugging Face |
| cua-ai/cua-s1-forms | no disponible | no disponible | Decision de formularios | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | LLM generalista base | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion entrenado sobre formularios sinteticos; Cua advierte explicitamente de leer su model card y SECURITY.md antes de confiar en el.
- La variante multimodal presenta 3 argmax flips y una desviacion maxima de 0,1000 frente a PyTorch, mayor que la de texto; puede cambiar decisiones en casos limite.
- No se documentan idiomas soportados; el entrenamiento sobre formularios sinteticos no garantiza generalizacion a interfaces o idiomas reales.
- Riesgo de alucinacion en la seleccion de opciones no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El uso comercial esta permitido por las licencias MIT y Apache-2.0, pero la responsabilidad sobre el modelo original y sus datos recae en Cua; verificar terminos de Qwen3.5-4B.
- La ejecucion en navegador depende de WebGPU; en equipos sin soporte se degrada a WASM con latencia mucho mayor.
- Los ficheros de pesos estan divididos en fragmentos de 32 MB y requieren validacion SHA-256 por manifest; un manifest desactualizado puede apuntar a grafos incompatibles.
- No hay garantias de paridad para entradas fuera de la distribucion de los episodios sinteticos usados en la validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-ecoverse/cua-s1.js
- Libreria cliente: https://github.com/ai-ecoverse/cua-s1.js
- Codigo original de Cua: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Model card de cua-s1-forms: https://huggingface.co/cua-ai/cua-s1-forms
- Checkpoint cua-s1-4b-0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset GUI-360: https://huggingface.co/datasets/vyokky/GUI-360
- Politica de seguridad de Cua: https://github.com/trycua/cua/blob/main/libs/cua-s1/SECURITY.md
