# beatapi/flux2-klein-9b-reference-pose-lora

## Resumen

FLUX.2 Klein 9B Reference Pose Control LoRA es un adaptador LoRA de doble entrada para el modelo base `black-forest-labs/FLUX.2-klein-base-9B`, orientado a la transferencia de pose en edición de imagen. Combina un mapa de esqueleto OpenPose/DWPose en la imagen 1 con una referencia de identidad y vestuario en la imagen 2 para generar fotografías con la pose exacta de la primera y la apariencia del sujeto de la segunda.

El adaptador tiene rango 32, 224 tensores y ocupa 158,03 MB en precisión BF16, por lo que el repositorio completo suma 0,2 GB. Se publica bajo licencia Apache-2.0 y se distribuye con los pesos verificados mediante SHA-256 junto con un workflow de ComfyUI (`workflow_comfyui.json`), lo que reduce la fricción de integración en pipelines de imagen-to-image.

Es relevante porque la transferencia de pose con consistencia de identidad y de prenda es una de las tareas más demandadas en generación comercial de fotografía y catálogo de producto, y este LoRA la resuelve sobre un modelo de la familia FLUX.2 con un único trigger phrase y sin dependencias adicionales de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un modelo de difusion FLUX.2 (transformer) |
| Parametros totales | No disponible para el LoRA; rango 32 con 224 tensores sobre un modelo base de 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los pesos del LoRA; las cuantizaciones del modelo base no estan detalladas |
| Idiomas soportados | No disponible (el trigger phrase y los prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`refcontrol_v2_poses.safetensors`, BF16, rango 32, 224 tensores, 158,03 MB, SHA-256 `a22ec6a5406c...`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 224 tensores en BF16 que se aplica sobre el modelo base FLUX.2 Klein 9B. La tarea es de entrada dual: la imagen 1 aporta la estructura de pose (mapa OpenPose o DWPose) y la imagen 2 aporta la identidad y la ropa. El trigger phrase `apply pose from image 1 with reference from image 2` activa el comportamiento de transferencia de pose y debe colocarse al inicio del prompt.

Según la model card, los pesos originales proceden de `thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora`, y BeatAPI los reempaqueta con verificación SHA-256 y un workflow de ComfyUI. No se especifican los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas en el proceso de entrenamiento. Los ajustes de inferencia recomendados son 50 pasos con guidance 4.0 para el modelo base 9B y 4 pasos con guidance 1.0 para la variante destilada 9B, con una fuerza de LoRA entre 0,85 y 1,0 (reducir a 0,75 si se desea menor alineación de extremidades) y resolución de 1024×1024 o 1280×832.

## Capacidades

- Transferencia de pose: genera una imagen nueva con la pose del mapa de esqueleto de la imagen 1 aplicada al sujeto de la imagen 2.
- Consistencia de identidad: preserva rasgos faciales del sujeto de referencia.
- Consistencia de vestuario: mantiene prendas y detalles de tejido de la referencia.
- Edición de imagen image-to-image con entrada dual (pose + referencia).
- Control de fuerza del adaptador mediante la fuerza de LoRA (0,75 a 1,0).
- Integración con ComfyUI mediante el workflow incluido y con la librería `diffusers`.
- Soporte de prompts de estilo y escena en inglés (lookbook deportivo, catálogo de e-commerce, editorial urbano).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos.

## Casos de uso

- Catálogo de e-commerce: usar un maniquí o modelo de referencia como imagen 2 y un mapa de pose como imagen 1 para generar fotos de producto con poses consistentes y ropa idéntica, reduciendo sesiones de estudio.
- Lookbook de moda: aplicar poses de campaña a una modelo concreta manteniendo el vestuario de la referencia, con prompts que fijan fondo y luz.
- Editorial urbana: generar imágenes con pose y sujeto fijos sobre escenarios callejeros descritos en el prompt, con profundidad de campo y lente como parámetros textuales.
- Reutilización de sesiones de fotografía existentes: extraer el esqueleto de una pose deseada y aplicarlo a otro sujeto para ampliar un set sin nueva captura.
- Prototipado rápido de campañas publicitarias: iterar poses y vestuarios con 50 pasos (modelo base) o 4 pasos (destilado) antes de una producción real.
- Automatización en ComfyUI: encadenar el workflow incluido en un pipeline de generación masiva de variantes de pose sobre un mismo sujeto de referencia.
- Consistencia de personaje en series: mantener la misma identidad y vestuario en múltiples imágenes con poses distintas para narrativa visual o contenido de redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica cifra para el LoRA; el modelo base FLUX.2 Klein 9B requiere VRAM significativa. El LoRA en sí añade 158,03 MB de pesos BF16, un coste marginal sobre el modelo base.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base 9B, se espera que las GPU de datacenter (A100, H100) y las consumer de gama alta sean necesarias, pero el autor no especifica modelos concretos.
- Ajuste en GPU consumer: no confirmado en la documentación.
- Opciones de despliegue: ComfyUI (con `workflow_comfyui.json`), librería `diffusers` con pipeline image-to-image, y API en la nube de BeatAPI (FLUX 3.1 Image API) como alternativa sin GPU local.
- Latencia y throughput: no disponibles. Los ajustes recomendados indican 50 pasos con guidance 4.0 en el modelo base y 4 pasos con guidance 1.0 en la variante destilada, lo que implica una diferencia de coste computacional sustancial entre ambas configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/flux2-klein-9b-reference-pose-lora | LoRA rango 32, 224 tensores, BF16 | FLUX.2 Klein base 9B | Transferencia de pose con referencia de identidad y vestuario | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora | LoRA (origen de los pesos) | FLUX.2 Klein base 9B | Transferencia de pose con referencia | No disponible | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-9B | Modelo base completo | Propio | Generación y edición de imagen | No disponible | Hugging Face |

La información proporcionada no incluye otros adaptadores LoRA de transferencia de pose de la misma categoría ni datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador de transferencia de pose, hereda los sesgos del modelo base FLUX.2 Klein 9B, no evaluados en la model card.
- Riesgo de alucinación: propio de modelos de difusión; pueden aparecer artefactos anatómicos o de tejido si la pose y la referencia son incompatibles.
- Alineación de extremidades: el propio autor recomienda bajar la fuerza de LoRA a 0,75 si se desea una alineación más laxa, lo que implica que con fuerza alta el modelo puede deformar poses complejas.
- Idioma: los prompts de ejemplo y el trigger phrase están en inglés; no se documentan capacidades multilingües.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución y aviso de licencia; los pesos originales son de `thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora` y su licencia no se detalla en la información disponible.
- Integración: el uso en local depende de ComfyUI o `diffusers` con el pipeline image-to-image y del modelo base FLUX.2 Klein 9B, que no se incluye en el repositorio de 0,2 GB.
- Adopción incipiente: 0 descargas y 0 likes en el momento de la ficha, lo que hace recomendable verificar el workflow y los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/flux2-klein-9b-reference-pose-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Pesos originales: https://huggingface.co/thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora
- API en la nube: https://beatapi.io/flux-3-1-image-api
- Gestión de claves API: https://beatapi.io/dashboard/apikeys
