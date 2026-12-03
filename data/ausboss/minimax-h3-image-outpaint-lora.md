# ausboss/MiniMax-H3-Image-Outpaint-LoRA

## Resumen

MiniMax-H3-Image-Outpaint-LoRA es un adaptador LoRA de rango 16 desarrollado por ausboss que se aplica sobre el modelo base MiniMaxAI/MiniMax-H3-Image para habilitar tareas de outpainting y uncrop. El problema que resuelve es concreto: el modelo base, cuando recibe un lienzo ampliado con relleno gris, tiende a redibujar la imagen completa, encogiéndola o desplazándola en lugar de mantenerla fija y extender la escena. Este LoRA condiciona al modelo para que respete la posición y los píxeles originales, rellenando únicamente las zonas grises con una continuación coherente de la escena.

El adaptador se distribuye como un fichero safetensors de 155 MB (el repositorio completo ocupa 0,3 GB), con licencia MiniMax-H3-Image-Community-License-Agreement y pipeline declarado como image-to-image. Está pensado para su uso en ComfyUI con los nodos AusBoss 2.21.2 o superiores y los ficheros INT8 del modelo base publicados por Comfy-Org. El autor recomienda usarlo a fuerza 1.0, sobre lienzos de aproximadamente 4 MP (lado corto de 2048 px o menos) y con un prompt de forma fija.

Su relevancia práctica radica en que convierte una operación poco fiable (extender una imagen sin que se deforme) en una operación con alta tasa de acierto: según las mediciones del autor, sobre 16 fotos no vistas en entrenamiento el modelo base desplazó la imagen más de 2 px en 6 casos, mientras que con el LoRA fueron 0 de 16. No es un modelo generativo autónomo, sino un adaptador especializado que requiere el modelo base y un entorno de inferencia concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMaxAI/MiniMax-H3-Image |
| Parámetros totales | no disponible (el adaptador pesa 155 MB en safetensors, rango 16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | el LoRA se distribuye en safetensors; el modelo base se usa en INT8 (`minimax_h3_image_pruned_int8_convrot`) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | safetensors (`minimax-h3-image-outpaint.safetensors`, `minimax-h3-image-outpaint-2000.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado con ai-toolkit sobre el modelo MiniMax H3 Image. El entrenamiento se detuvo en el paso 1500 de un total de 2000 pasos para la versión principal; el autor publica además el checkpoint del paso 2000, que presenta las costuras más limpias de las tres variantes probadas, aunque en una imagen de prueba desplazó y repintó la imagen original. Se carga únicamente sobre la parte de modelo (model only) en ComfyUI, no sobre el VAE ni sobre el codificador de texto.

El LoRA se entrenó con una única forma de prompt, que debe colocarse al principio y seguida de una descripción de la escena: `Outpaint <Picture 1>: replace the solid gray areas with a seamless continuation of the scene, keeping the existing picture unchanged. Scene: <descripción>`. El autor advierte que cualquier elemento nombrado en la descripción que no esté presente en la imagen tiende a ser pintado en la zona de relleno, lo que puede aprovecharse de forma deliberada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, dado que se trata de un adaptador y no de un modelo base.

La innovación técnica principal no está en la arquitectura, sino en el efecto: el LoRA aumenta la probabilidad de que el modelo base mantenga la imagen original en su posición exacta sobre el lienzo, en lugar de redibujarla. El flujo de trabajo asociado incluye además un paso de pegado de los píxeles originales por encima del resultado (nodo Stitch Inpaint), de modo que incluso en caso de fallo del LoRA la imagen original queda restaurada.

## Capacidades

- Outpainting en cualquier lado de la imagen: extensión por izquierda, derecha, arriba y abajo rellenando zonas de gris plano `#808080`.
- Uncrop de imágenes recortadas: reconstrucción de las zonas faltantes de una fotografía a partir de los píxeles conservados.
- Relleno de esquinas en imágenes rotadas: permite enderezar una imagen girada y pintar las esquinas grises resultantes.
- Continuidad de escena: el modelo rellena con coherencia de iluminación, perspectiva, materiales y estilo respecto a la imagen original.
- Control de contenido del relleno mediante prompt: los elementos nombrados en la descripción de la escena tienden a aparecer en la zona extendida.
- Integración con ComfyUI: flujo de trabajo listo para usar con nodos AusBoss, sampler LCM de 6 pasos y CFG 1.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio según la información disponible.

## Casos de uso

- Extensión de fotografías para formatos de relación de aspecto distintos: se rellena el lienzo con gris hasta la proporción deseada (por ejemplo, panorámica o vertical para redes sociales) y el LoRA pinta la continuación de la escena sin deformar el encuadre original.
- Enderezado de imágenes torcidas: se rota la fotografía con el nodo de padding, se rellena el gris de las esquinas y el LoRA reconstruye el fondo que falta, útil para corregir horizontes inclinados en fotografía de paisaje o arquitectura.
- Restauración de recortes: cuando se dispone de un recorte de una imagen mayor, el LoRA reconstruye las zonas perdidas con coherencia de escena, aplicable a archivos fotográficos o material de archivo.
- Ampliación de fondos para composición gráfica: se extiende el fondo de un render o de una ilustración para dejar espacio a texto o elementos de diseño, manteniendo la estética original.
- Producción de material para vídeo o animación: al trabajar a unos 4 MP y 6 pasos con LCM, el autor reporta entre 11 y 13 segundos por imagen en una RTX 3090, lo que permite generar variantes de encuadre de forma iterativa.
- Preparación de imágenes para upscaling: el flujo recomendado consiste en hacer outpainting a 4 MP y aplicar después un upscale 2x opcional incluido en el workflow, adecuado para impresión o pantallas de alta densidad.
- Creación de escenarios ampliados en ilustración digital: se puede indicar en el prompt un elemento concreto (por ejemplo, un ave) para que aparezca en la zona extendida, lo que permite dirigir el contenido del relleno de forma intencionada.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 16 fotos no incluidas en el entrenamiento, recortadas de fotografías completas para conocer la continuación real, ampliadas y rotadas a unos 4 MP. Los resultados se miden sobre la salida cruda del sampler:

| Conjunto de prueba | Sin LoRA (desplazamiento > 2 px) | Con LoRA (desplazamiento > 2 px) |
|---|---|---|
| 16 fotos no vistas en entrenamiento | 6 de 16 | 0 de 16 |
| 12 renders propios del autor | 4 de 12 | 0 de 12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es esperable al tratarse de un adaptador de imagen y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base MiniMax H3 Image en INT8, no solo del LoRA de 155 MB.
- GPU recomendadas: el autor reporta tiempos de 11 a 13 segundos por imagen en una RTX 3090 una vez cargado el modelo, con 6 pasos, LCM y CFG 1.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según las pruebas del autor; no se especifican requisitos para GPUs de gama inferior.
- Opciones de despliegue: ComfyUI con los nodos AusBoss 2.21.2 o superiores y los ficheros `minimax_h3_image_pruned_int8_convrot`, `qwen3vl_32b_minimax_h3_int8_convrot` y `minimax_h3_image_vae_fp16` de Comfy-Org.
- Resolución de trabajo recomendada: aproximadamente 4 MP con lado corto de 2048 px o menos; por encima de ese tamaño el modelo base encoge su copia de la imagen y vuelve a producirse deriva.
- Latencia y throughput: 11 a 13 segundos por imagen en RTX 3090 con la configuración indicada; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre otros LoRA de outpainting para MiniMax H3 Image ni de comparativas con adaptadores equivalentes para otros modelos base. La comparación más directa disponible es contra el propio modelo base sin el adaptador:

| Modelo | Tipo | Deriva de la imagen (16 fotos) | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Image-Outpaint-LoRA | LoRA rango 16 sobre H3 Image | 0 de 16 con desplazamiento > 2 px | MiniMax-H3-Image-Community-License-Agreement | Hugging Face, Civitai |
| MiniMaxAI/MiniMax-H3-Image (sin LoRA) | Modelo base image-to-image | 6 de 16 con desplazamiento > 2 px | MiniMax-H3-Image-Community-License-Agreement | Hugging Face, Comfy-Org |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base MiniMax H3 Image y un entorno ComfyUI con nodos AusBoss 2.21.2 o superiores.
- La efectividad decae por encima de unos 4 MP: el modelo base encoge su copia de la imagen y la deriva reaparece; el autor recomienda hacer outpainting a 4 MP y aplicar upscale después.
- No elimina el fallo por completo: el autor indica que "aumenta mucho las probabilidades, pero no hace imposible un fallo"; el workflow mitiga el problema pegando la imagen original encima del resultado.
- El checkpoint del paso 2000, aunque produce las costuras más limpias, desplazó y repintó la imagen en una de las pruebas, por lo que la versión principal recomendada es la del paso 1500.
- Sensibilidad al prompt: los elementos nombrados en la descripción de la escena tienden a aparecer en el relleno, incluso si no están en la imagen original, lo que puede introducir contenido no deseado.
- Licencia restrictiva: se rige por la MiniMax-H3-Image-Community-License-Agreement, cuyos términos para uso comercial deben consultarse en el enlace oficial antes de desplegarlo en producción.
- Riesgo de alucinación visual: el relleno generado es una invención plausible de la escena, no una reconstrucción fiel de lo que había originalmente en las zonas recortadas.
- No se dispone de información sobre sesgos demográficos, culturales o de otro tipo, ni sobre idiomas soportados en los prompts.
- Sin datos publicados sobre requisitos de VRAM para GPUs distintas de la RTX 3090 ni sobre latencia en otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ausboss/MiniMax-H3-Image-Outpaint-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Workflow de ComfyUI en el repositorio: `workflows/minimax-h3-image-rotate-outpaint.json`
- Página del LoRA en Civitai: https://civitai.com/models/3064644
- Página del workflow en Civitai: https://civitai.com/models/3064700
- Nodos AusBoss para ComfyUI: https://github.com/ausboss/ComfyUI-AusBoss
- Ficheros del modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Ficheros complementarios en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Vídeo de demostración en YouTube: https://youtu.be/GTjyJNgIG6Q
- Canal del autor en YouTube: https://www.youtube.com/@ausbossdev
- Discord del autor: https://discord.gg/RwVxY9Fuaj
