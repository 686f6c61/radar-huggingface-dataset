# Jonathan555888/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen

Noct Q es una variante sin censura de Qwen Image 2.1, un modelo de difusion texto-a-imagen desarrollado por Qwen (Hangzhou Tongyi Laboratory) y modificado por el usuario Jonathan555888 mediante fusion de pesos del transformer. Su proposito es generar imagenes fotorrealistas, incluyendo desnudos y escenas explicitas, sin necesidad de aplicar LoRA adicionales, tanto para generacion desde cero como para edicion de imagen en ComfyUI.

El modelo se distribuye como un unico archivo safetensors cuantizado en int8 con rotate-conv (convrot), de 7,3 GB, pensado para tarjetas graficas de 8 a 12 GB. Requiere como componentes externos el text encoder Qwen3-VL 8B en int8 y el VAE Qwen Image 2.1 en bf16. La licencia es Qwen Research License, que restringe el uso a fines no comerciales.

Es relevante en el ecosistema porque permite inferencia local de un modelo de imagen de gran calidad en hardware de consumo, aunque con un enfoque claro hacia contenido para adultos y sin datos publicados de evaluacion cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (modelo base Qwen Image 2.1, transformer con text encoder Qwen3-VL 8B y VAE propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelo de imagen) |
| Tipos de cuantizacion | int8 (convrot); el autor menciona int4, fp8, bf16 y fp16 disponibles en Civitai |
| Idiomas soportados | no disponible (prompts en ingles; la model card incluye texto en chino) |
| Licencia | qwen-research (Qwen Research License Agreement, solo uso no comercial) |
| Formato de pesos | safetensors de archivo unico (libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen/Qwen-Image-2.1 con relacion "merge": los pesos del transformer se han fusionado/modificado para eliminar las restricciones de contenido (uncensored). La arquitectura es de difusion texto-a-imagen con un text encoder basado en Qwen3-VL de 8B parametros, cuantizado en int8 convrot, y un VAE especifico de Qwen Image 2.1 en bf16. El modelo usa un formato de prompt en prosa estilo caption (quien, que hace, donde, luz y encuadre) en lugar de listas de etiquetas, y no requiere trigger word.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO. El autor señala que la version V4 renderiza escenas explicitas con pareja "tres veces mas a menudo que V3", lo que indica una iteracion de ajuste cualitativa sin metricas asociadas.

## Capacidades

- Generacion texto-a-imagen fotorrealista (cuerpo completo, retratos, escenas de exterior e interior).
- Generacion de contenido para adultos (desnudos y escenas explicitas) sin LoRA adicional.
- Texto legible en carteles y etiquetas dentro de la imagen.
- Estilo anime e ilustracion pintada.
- Edicion de imagen con los mismos archivos mediante la plantilla de edicion Qwen Image 2.1 en ComfyUI.
- Interpretacion de prompts en prosa conversacional, sin etiquetas ni trigger words.
- Configuracion recomendada: 25 pasos, sampler euler, scheduler simple, CFG 3 con prompt negativo; CFG 1 aproximadamente el doble de rapido pero ignora el negativo.
- Resolucion recomendada: 1024x1536 en vertical.

## Casos de uso

- Investigacion sobre mitigacion o eliminacion de filtros de seguridad en modelos de difusion: permite estudiar como afecta la fusion de pesos a la alineacion de un modelo base.
- Creacion artistica local sin conexion: escenas figuradas y retratos con un flujo ComfyUI que cabe en tarjetas de 8 a 12 GB.
- Edicion de imagen en flujo local con la plantilla de edicion de Qwen Image 2.1, reutilizando los mismos archivos del modelo.
- Generacion de ilustraciones de estilo anime o pintado para proyectos personales no comerciales.
- Prototipado de pipelines de texto-a-imagen con cuantizacion int8 convrot, comparando calidad frente a las versiones fp8 o bf16 disponibles en Civitai.
- Evaluacion comparativa de versiones (V3 frente a V4) en tareas de fidelidad de prompt, documentando diferencias cualitativas.
- Banco de pruebas de generacion de texto legible en imagenes (carteles, etiquetas) con prompts en prosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la afirmacion del autor de que V4 genera escenas explicitas con pareja "tres veces mas a menudo que V3", sin metodologia detallada.

## Requisitos de hardware

- VRAM estimada: 8 a 12 GB con el archivo int8 convrot (7,3 GB), segun el autor.
- GPU recomendadas: tarjetas consumer de 8 a 12 GB para la version int8; versiones fp8, bf16, fp16 e int4 disponibles en Civitai para rangos superiores o inferiores.
- Compatibilidad: ComfyUI 0.37 o superior, con nodos core unicamente.
- Componentes adicionales: text encoder Qwen3-VL 8B int8 convrot y VAE Qwen Image 2.1 bf16, alojados en `models/text_encoders` y `models/vae` respectivamente; el modelo en `models/diffusion_models`.
- Opciones de despliegue: ComfyUI (flujo principal documentado); otros backends como vLLM o llama.cpp no estan indicados por ser un modelo de difusion.
- Latencia y throughput: no disponible; el autor indica que CFG 1 es aproximadamente el doble de rapido que CFG 3 con prompt negativo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noct Q V4 (este modelo) | Difusion texto-a-imagen, int8 | no disponible | no aplica | qwen-research (no comercial) | Hugging Face y Civitai |
| Qwen/Qwen-Image-2.1 | Difusion texto-a-imagen (base) | no disponible | no aplica | Qwen Research License | Hugging Face |
| Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1 | Variante sin censura (repo referenciado en la licencia) | no disponible | no aplica | qwen-research | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo genera explicitamente material NSFW y lleva la etiqueta not-for-all-audiences; no debe usarse en entornos sin control de edad ni en productos abiertos al publico general.
- Licencia restrictiva: Qwen Research License, solo uso no comercial; cualquier despliegue comercial requiere permiso distinto.
- Riesgo de alucinacion y sesgo: no hay evaluaciones publicadas de sesgo de genero, raza u otras dimensiones; la ausencia de filtros puede amplificar contenidos no deseados.
- Dependencias externas obligatorias: el text encoder Qwen3-VL 8B y el VAE no estan incluidos en el repositorio (14,5 GB totales, archivo del modelo de 7,3 GB).
- Requiere ComfyUI 0.37 o superior; no se documentan flujos para otros backends.
- Prompting especial: exige prompts en prosa; las listas de etiquetas dan resultados pobres.
- Consistencia entre versiones: no hay metricas objetivas que respalden las afirmaciones de mejora de V4 frente a V3.
- Sin datos de idiomas: los prompts estan pensados en ingles; el soporte multilingue no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Jonathan555888/Noct-Q-Uncensored-Qwen-Image-2.1
- Galeria en Civitai: https://civitai.com/models/2958896
- Licencia: https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
- Text encoder (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1 (referenciado por el campo base_model)
