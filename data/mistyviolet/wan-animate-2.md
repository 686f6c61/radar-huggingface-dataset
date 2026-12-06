# MistyViolet/Wan-Animate-2

## Resumen

Wan Animate 2 es un modelo de difusion para animacion de video con transferencia de movimiento, empaquetado en formato single-file para su uso directo en ComfyUI. El repositorio MistyViolet/Wan-Animate-2 no es el modelo original, sino un repackaging de los pesos de Wan-AI/Wan2.2-Animate-2-14B, una variante de 14.000 millones de parametros de la familia Wan 2.2 orientada a animar personajes a partir de una imagen de referencia y una secuencia de movimiento.

El modelo resuelve el problema de generar video animado coherente a partir de una imagen estatica y una fuente de movimiento (video de referencia o pose), manteniendo la identidad del personaje. Se distribuye con pesos en bf16 e int8, ademas de una variante destilada (distill) para reducir pasos de inferencia, un LoRA de destilacion de CFG y text encoder UMT5-XXL junto con el VAE de Wan 2.1.

Su relevancia practica radica en que expone el modelo en un formato listo para ComfyUI, con workflows oficiales de plantilla, lo que elimina la necesidad de convertir pesos o montar pipelines personalizados. La licencia Apache 2.0 facilita su uso comercial, aunque el repositorio no documenta detalles de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (familia Wan 2.2), variante Animate de 14B; detalles internos no disponibles |
| Parametros totales | 14B (segun nombre del repositorio original Wan2.2-Animate-2-14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de video; ventana temporal no documentada) |
| Tipos de cuantizacion | bf16, int8 (int8_convrot); variantes estandar y distill |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de difusion de la familia Wan 2.2 en su variante Animate, con 14.000 millones de parametros. El paquete incluye componentes separados: el modelo de difusion principal, un text encoder UMT5-XXL (en fp8 e4m3fn escalado o fp16), el VAE de Wan 2.1 en bf16 y un CLIP vision (clip_vision_h.safetensors), lo que sugiere un pipeline multimodal texto-imagen-video con condicionamiento visual.

Se ofrecen dos variantes del modelo de difusion: una estandar y una destilada, esta ultima acompanada de un LoRA de destilacion de CFG y de pasos (lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16), lo que indica un proceso de distillation para reducir el numero de pasos de muestreo y eliminar la necesidad de classifier-free guidance. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de video animado con transferencia de movimiento a partir de una imagen de referencia.
- Preservacion de la identidad del personaje entre fotograma y fotograma.
- Condicionamiento por movimiento (video de referencia o pose) segun los workflows oficiales de ComfyUI.
- Variante destilada para inferencia con menos pasos de muestreo.
- Integracion nativa con ComfyUI mediante archivos single-file.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles (el condicionamiento textual depende del text encoder UMT5-XXL, pero no se documentan idiomas).

## Casos de uso

- Animacion de personajes para produccion audiovisual: usar una imagen fija del personaje y una secuencia de movimiento de referencia para generar clips animados coherentes, reduciendo el trabajo de animacion manual.
- Prototipado rapido de escenas: los workflows de plantilla de ComfyUI permiten generar borradores animados en minutos para validar una idea antes de invertir en animacion final.
- Transferencia de movimiento para dobles digitales: aplicar el movimiento de un actor a un personaje generado o a una ilustracion, manteniendo la identidad visual del personaje.
- Contenido para redes sociales: generar clips cortos animados a partir de retratos o ilustraciones con el LoRA de destilacion para iterar rapido con menos pasos.
- Previsualizacion en pipelines de VFX: usar la variante int8 para pruebas de baja latencia en estaciones de trabajo con VRAM limitada antes de renderizar en bf16.
- Creacion de avatares animados: animar retratos o personajes 2D con movimiento capturado, util para videojuegos, marketing o contenido interactivo.
- Investigacion en difusion de video: el paquete permite reproducir el pipeline completo (text encoder, VAE, CLIP vision, LoRA) para experimentar con variantes de muestreo y destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio pesa 108,1 GB e incluye pesos bf16 e int8. La variante int8 reduce el uso de memoria frente a bf16, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible. Por tamano (14B) y naturaleza de video, se requiere previsiblemente una GPU de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM; no hay datos oficiales.
- Cabe en consumer GPU: no confirmado; la variante int8 y el modelo destilado estan pensados para reducir requisitos, pero no se especifica la VRAM minima.
- Opciones de despliegue: ComfyUI (soporte nativo mediante archivos single-file); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan Animate 2 (este repack) | 14B | no disponible | Apache 2.0 | Hugging Face, formato ComfyUI |
| Wan2.2-Animate-2-14B (original) | 14B | no disponible | no disponible en la informacion | Hugging Face (Wan-AI) |
| Otros modelos de animacion por movimiento | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Este repositorio es un repackaging no oficial; la calidad y fidelidad de los pesos depende del autor del repack, no de Wan-AI.
- No se documentan sesgos conocidos, pero al ser un modelo de generacion visual puede reproducir sesgos presentes en sus datos de entrenamiento (no confirmado).
- Riesgo de artefactos y perdida de identidad en movimientos rapidos o fuera de distribucion; no cuantificado.
- No hay informacion sobre limites de duracion de video, resolucion maxima ni ventana temporal soportada.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar la licencia del modelo original Wan2.2-Animate-2-14B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su correcto funcionamiento.
- Requiere instalar manualmente los archivos en las carpetas correctas de ComfyUI; una colocacion incorrecta impide el funcionamiento.
- No apto para tareas de texto, razonamiento o codigo.

## Enlaces

- Repositorio del repack: https://huggingface.co/MistyViolet/Wan-Animate-2
- Modelo original: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B
- Workflow de transferencia de movimiento: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan_animate2.json
- Workflow destilado: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan_animate2_distilled.json
