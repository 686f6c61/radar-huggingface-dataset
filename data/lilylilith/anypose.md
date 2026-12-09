# lilylilith/AnyPose

## Resumen

AnyPose es un adaptador LoRA para el modelo de edición de imágenes Qwen-Image-Edit-2511, desarrollado por el usuario lilylilith (conocido en Civitai como lilylilith). Su función es transferir la pose de una imagen de referencia a un personaje de una imagen de entrada sin necesidad de ControlNet ni de esqueletos OpenPose, usando únicamente un prompt de texto y dos imágenes como entrada. Resuelve un problema concreto de Qwen Image Edit: aunque el modelo base ya integra cierta comprensión de poses, los resultados suelen presentar errores de profundidad, distorsiones anatómicas y desajustes cuando la pose es compleja.

El adaptador se distribuye como un par de LoRA (base y helper) que se aplican conjuntamente con fuerza 0.7 sobre Qwen-Image-Edit-2511, y está pensado para usarse junto al LoRA Lightning de 4 pasos del mismo modelo base para obtener inferencia rápida. El repositorio ocupa 0.6 GB y se publica bajo licencia Apache 2.0. En el momento de la consulta acumula más de 64.000 descargas y 514 likes, lo que indica una adopción notable dentro de la comunidad de edición de imágenes.

La relevancia actual del modelo radica en que elimina la necesidad de pipelines de ControlNet y de rigs manuales en Blender para el control de pose, reduciendo el flujo a un prompt largo y dos imágenes. No obstante, el propio autor advierte de inconsistencias en la conservación de fondo y escena, derivadas de la estrategia mixta de entrenamiento empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen-Image-Edit-2511, pipeline image-to-image con diffusers |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos LoRA en formato diffusers) |
| Idiomas soportados | no disponible (el prompt de uso esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via libreria diffusers (tamano del repo: 0.6 GB) |

## Arquitectura y entrenamiento

AnyPose no es un modelo completo, sino un adaptador LoRA de bajo rango que se suma a los pesos de Qwen-Image-Edit-2511. Se compone de dos adaptadores, denominados base y helper, que deben aplicarse simultáneamente con una fuerza de 0.7 cada uno. El pipeline declarado es image-to-image y la librería de referencia es diffusers. El modelo base Qwen-Image-Edit-2511 incorpora ya cierta capacidad de comprensión de pose (el autor menciona que OpenPose está "baked into" el modelo), pero con limitaciones de precisión que AnyPose pretende corregir.

El dataset de entrenamiento se construyó con personajes 3D densos posados en Blender en poses deliberadamente difíciles (pinos, puentes, flexiones, etc.) que el modelo base no interpretaba bien. El autor probó dos estrategias de composición de las imágenes finales: mantener la escena original con la nueva pose, o insertar el personaje en la escena de la imagen de referencia. Finalmente entrenó con ambas, lo que explica el comportamiento mixto del adaptador. No se especifican en la información disponible el número de tokens, el volumen del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transferencia de pose entre imágenes: copia la pose de un personaje de la imagen 2 al personaje de la imagen 1, incluyendo posición de brazos, piernas, cabeza e inclinación de la mirada.
- Ajuste de campo de visión y ángulo de cámara para que coincidan con la imagen de referencia.
- Relleno automático de zonas desconocidas: si el personaje de entrada no muestra el cuerpo completo, el adaptador completa las áreas ausentes con una mezcla de la imagen original.
- Control mediante prompt de texto: permite añadir contexto adicional (por ejemplo, ropa no visible) al final del prompt para guiar el relleno.
- Conservación opcional del fondo original mediante instrucciones adicionales en el prompt.
- Funciona con poses simples (T, A) y complejas (yoga, acrobacias).
- No requiere ControlNet ni esqueletos OpenPose.
- Compatible con el LoRA Lightning de 4 pasos para inferencia rápida.

## Casos de uso

- Ilustración de personajes: un artista puede partir de un boceto o render de su personaje y transferirle una pose de referencia extraída de una foto o de otra ilustración, manteniendo el estilo y el fondo originales mediante instrucciones en el prompt.
- Creación de hojas de personaje y poses variadas: a partir de una imagen de cuerpo completo, generar variantes de pose (T-pose, A-pose, poses de acción) para rigging o referencia anatómica, sin montar un rig en Blender.
- Previsualización de animación: estudiar cómo queda un personaje en una pose concreta antes de modelar o animar, usando una imagen de referencia como guía y el prompt para conservar vestuario y escenario.
- Fotografía de producto o moda: transferir la pose de una modelo de referencia a un maniquí o personaje virtual, ajustando el ángulo de cámara para que coincida con la composición deseada.
- Contenido para redes y cómics: reutilizar un personaje existente en nuevas poses para viñetas o publicaciones, aprovechando el relleno automático cuando el encuadre original no muestra el cuerpo completo.
- Prototipado rápido en estudios pequeños: sustituir el pipeline ControlNet + OpenPose por un flujo de dos imágenes y un prompt, reduciendo la infraestructura y el tiempo de preparación por pose.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.6 GB, pero requiere cargar el modelo base Qwen-Image-Edit-2511 completo para la inferencia; la VRAM necesaria depende de ese modelo base y de su cuantización, dato no disponible en la información proporcionada.
- El autor recomienda combinar AnyPose con el LoRA Lightning de 4 pasos de Qwen-Image-Edit-2511, lo que reduce el número de pasos de inferencia y, por tanto, el tiempo por imagen.
- GPU recomendadas: no disponible en la información proporcionada; al tratarse de un modelo de edición de imágenes de gran tamaño, se requiere previsiblemente una GPU con VRAM suficiente para el modelo base, pero no se confirman modelos concretos.
- Opciones de despliegue: diffusers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AnyPose (este) | LoRA sobre Qwen-Image-Edit-2511 | no disponible | Apache 2.0 | Hugging Face, 64.850 descargas |
| Qwen-Image-Edit-2511 (base) | Modelo de edición de imágenes | no disponible | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen-Image-Edit-2511 Lightning | LoRA de aceleración (4 pasos) | no disponible | no disponible en la informacion | Hugging Face (lightx2v) |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia de escena y fondo: al haberse entrenado con dos estrategias de composición, en ocasiones el personaje hereda el fondo de la imagen de referencia en lugar de conservar el original, o aparecen elementos de la escena previa recortados.
- Relleno inventado: cuando el cuerpo del personaje no está completo en la imagen de entrada, el adaptador completa las zonas desconocidas con una mezcla de la imagen original, lo que puede producir resultados no deseados si no se guía con prompt.
- Dependencia de un prompt largo y específico: el flujo recomendado exige usar un texto detallado y añadir instrucciones adicionales para ropa, fondo o contexto; no funciona de forma fiable con prompts cortos.
- Requiere dos LoRA simultáneos con fuerza 0.7 y, preferiblemente, el LoRA Lightning de 4 pasos; desviarse de esta configuración puede degradar el resultado.
- Mejor rendimiento cuando la imagen de entrada muestra el cuerpo completo y el entorno (por ejemplo, el suelo), según el propio autor.
- No se documentan sesgos, riesgos de alucinación textual ni limitaciones idiomáticas; el prompt de referencia está en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen-Image-Edit-2511 tiene su propia licencia que debe verificarse por separado.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/lilylilith/AnyPose
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- LoRA Lightning recomendado: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- Perfil del autor en Civitai: https://civitai.com/user/lilylilith
- Apoyo al autor (Ko-fi): https://ko-fi.com/lilllithhhhh
