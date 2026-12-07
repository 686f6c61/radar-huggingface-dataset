# Bmads/Qwen-Image-2.1-GearV3-LoRA

## Resumen

Gear LoRA v3 es un adaptador LoRA de tipo image-to-image desarrollado por el usuario Bmads sobre el modelo base Qwen/Qwen-Image-2.1. Su funcion es muy concreta: a partir de una hoja de personaje (character sheet), una pose de maniqui y una o varias hojas de equipamiento (gear sheets), genera una imagen del personaje en esa pose, sosteniendo las armas o escudos indicados, con el estilo de dibujo de la hoja de personaje y sobre fondo transparente. El adaptador esta pensado para pipelines de creacion de assets 2D, especialmente en ComfyUI.

El modelo se publica como un unico archivo safetensors de aproximadamente 1 GB (el repo completo ocupa 1.0 GB) y se distribuye con tres checkpoints de entrenamiento, siendo `gear_lora_v3_e2.safetensors` el recomendado por el autor. No es un modelo autonomo: requiere Qwen-Image 2.1 Turbo como modelo de difusion, el text encoder `qwen3vl_8b` y el VAE especifico del modelo base.

La relevancia de esta ficha es acotada: se trata de un LoRA de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una model card centrada en instrucciones de uso en ComfyUI. Resulta util para quien ya trabaje con Qwen-Image 2.1 y necesite automatizar la generacion de personajes equipados a partir de plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Qwen-Image 2.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se usa en el ejemplo con `qwen_image_2.1_turbo_int8_convrot.safetensors` (int8) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other, license_name: qwen-research) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se aplica sobre Qwen-Image 2.1, un modelo de difusion para generacion y edicion de imagenes. Segun la model card, todos los ejemplos de entrenamiento fueron imagenes RGBA sobre fondo transparente renderizadas en Blender, con cuatro entradas posibles: un maniqui gris en la pose deseada sosteniendo un placeholder coloreado, una hoja de personaje con varias vistas (frontal, trasera, laterales y primer plano del rostro), y una o dos hojas de equipamiento con una plantilla de contorno discontinuo junto al objeto real. Los placeholders siguen un codigo de color fijo: mango de arma en azul o magenta, hoja o cabeza en amarillo o naranja, escudo con cara exterior en rojo y cara interior en verde, y ballesta con culata en cian o rosa y parte frontal en lima o verde primavera.

No se especifican en la informacion disponible el numero de pasos de entrenamiento, el tamano del dataset, el rango del LoRA ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un adaptador de difusion de este tipo). La model card menciona tres checkpoints (`e0`, `e0_s3000` y `e2`), lo que sugiere un entrenamiento por epocas con guardados intermedios, pero no se aportan mas detalles. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio esquema de condicionamiento multi-imagen con placeholders coloreados.

## Capacidades

- Generacion image-to-image condicionada por multiples imagenes de entrada (hasta cuatro: maniqui, hoja de personaje y dos hojas de equipamiento).
- Transferencia de identidad y estilo: toma el personaje y el estilo de dibujo de la hoja de personaje y los aplica a la pose del maniqui.
- Colocacion de equipamiento: inserta armas, escudos y ballestas en la posicion marcada por el placeholder, respetando el tamano indicado por la plantilla.
- Salida con fondo transparente (PNG RGBA).
- Soporte de estilos variados: la model card muestra ejemplos con estilos "oleo" y "cartoon de linea gruesa".
- Tolerancia a entradas algo distintas de las de entrenamiento: acepta un maniqui ligeramente distinto, una sola vista del personaje en lugar de una hoja completa, o solo el objeto real sin panel de plantilla, aunque con calidad variable.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de imagen.
- Capacidades multilingues: no disponible.

## Casos de uso

- Creacion de assets para videojuegos: a partir de una hoja de personaje y una hoja de armas ya dibujadas, generar variantes del personaje equipado en distintas poses sin redibujar manualmente, manteniendo el estilo del estudio.
- Prototipado rapido de personajes equipados: usar un maniqui con placeholder para previsualizar como queda un arma o escudo concreto sobre un personaje antes de encargar el arte final.
- Automatizacion en pipelines de ComfyUI: el workflow incluido (`workflow/gear_lora_v3_workflow.json`) permite encadenar la generacion con otros nodos para producir lotes de imagenes con fondo transparente listos para composicion.
- Ilustracion de fichas de rol o juegos de mesa: generar la ilustracion del personaje con su equipo a partir de las hojas de referencia del manual, con estilo coherente y fondo transparente para maquetacion.
- Variantes de equipamiento sobre un mismo personaje: cambiar solo la hoja de equipamiento (espada, martillo, escudo redondo, ballesta) y regenerar el personaje con el nuevo objeto, reutilizando la misma hoja de personaje y pose.
- Generacion de iconos o retratos de personaje para tiendas o catalogos: producir imagenes con transparencia directamente utilizables en interfaces, sin postprocesado de recorte.
- Pruebas de concepto de direccion de arte: comparar estilos (oleo frente a cartoon) sobre el mismo personaje y equipo cambiando la hoja de personaje de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones visuales cualitativas (pares de entrada y salida de ejemplo) y advierte que las observaciones sobre entradas alternativas son "observations, not measured results".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo oficial usa Qwen-Image 2.1 Turbo en int8 (`qwen_image_2.1_turbo_int8_convrot.safetensors`), un text encoder `qwen3vl_8b` en int8 y el VAE en bf16, lo que en conjunto exige una GPU con VRAM considerable (orientativamente por encima de 16-24 GB, aunque el dato exacto no se documenta).
- GPU recomendadas: no disponibles en la informacion. Por el tamano del text encoder (8B) y del modelo de difusion, se requiere una GPU de gama alta; el autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. El uso de cuantizacion int8 en el ejemplo sugiere que el autor busca reducir requisitos, pero no se indica si cabe en una RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: ComfyUI es el entorno documentado y soportado (nodos `LoraLoaderModelOnly`, `LoadImage`, `JoinImageWithAlpha`, `TextEncodeQwenImage21`, `SamplerCustomAdvanced`, `BasicGuider`, `ManualSigmas`, `EmptyLatentImage`, `VAEDecode`, `SaveImage`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles.
- Resolucion de trabajo: hasta aproximadamente 1024 x 1024, con lados multiplos de 32, segun la configuracion de ejemplo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o adaptadores comparables sobre Qwen-Image 2.1 ni datos de rendimiento que permitan una comparacion cuantitativa. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base Qwen/Qwen-Image-2.1, del que este LoRA hereda arquitectura, licencia y requisitos de despliegue, y al que anade la capacidad especifica de composicion personaje-equipamiento desde hojas de referencia.

## Limitaciones y advertencias

- Modelo de nicho y muy especializado: solo funciona bien con el esquema de entradas para el que fue entrenado (maniqui con placeholder, hoja de personaje, hojas de equipamiento con plantilla); fuera de ese esquema la calidad es variable segun el propio autor.
- Dependencia estricta del modelo base: requiere Qwen-Image 2.1 Turbo, el text encoder `qwen3vl_8b` y el VAE `qwen_image_2.1_vae_bf16`; no es util de forma autonoma.
- Sin benchmarks ni evaluacion cuantitativa publicada: las afirmaciones de calidad se basan en ejemplos visuales del autor.
- Riesgo de alucinacion visual: como todo modelo generativo, puede inventar detalles del equipamiento o deformar la pose; no se documenta ninguna mitigacion.
- Sesgos conocidos: no disponibles; no se ha realizado ninguna evaluacion de sesgos.
- Limitaciones de idioma: no disponible; la model card esta en ingles y no se documenta soporte multilingue.
- Restricciones de licencia: licencia qwen-research (license: other), heredada del modelo base. Es una licencia de investigacion, por lo que el uso comercial requiere revisar los terminos enlazados en la model card del modelo base antes de cualquier despliegue en produccion.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de validacion por terceros.
- El workflow de ejemplo se valido con ComfyUI 0.47.1 y semilla 1; cambios de version o de sampler pueden alterar los resultados.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/Bmads/Qwen-Image-2.1-GearV3-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Pack de armas medievales (OpenGameArt, CC0): https://opengameart.org/content/medieval-weapon-pack
- Workflow de ComfyUI incluido en el repo: `workflow/gear_lora_v3_workflow.json`
- Ejemplo de entrada y salida incluido en el repo: `example/`
