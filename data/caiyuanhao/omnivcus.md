# CaiYuanhao/OmniVCus

## Resumen

OmniVCus es una familia de modelos de difusion para personalizacion de video (video customization) guiada por multiples condiciones multimodales, presentada en NeurIPS 2025. El modelo permite generar videos en los que un sujeto de referencia (imagen) se integra en nuevas escenas controladas por mapas de profundidad, mascaras o instrucciones textuales. Resuelve el problema de la personalizacion sujeto-driven de video, donde el reto es preservar la identidad del sujeto a lo largo del tiempo manteniendo coherencia temporal y control espacial.

La familia se construye mediante fine-tuning sobre los modelos base de Wan: Wan2.1-T2V-1.3B, Wan2.1-T2V-14B y Wan2.2-T2V-A14B, incorporando ademas el enfoque VACE como linea base comparativa. Se distribuyen tres variantes (2.1-1.3B, 2.1-14B y 2.2-14B) que cubren desde un tamano apto para GPU de consumo hasta variantes de alta calidad para produccion.

Es relevante ahora porque unifica en un solo marco tareas que antes requerían modelos separados (reference-to-video, reference-mask-to-video, reference-depth-to-video, reference-instruction-to-video) y porque su variante de 1.3B hace viable la personalizacion de video en hardware asequible. El repositorio pesa 135,8 GB e incluye pesos en safetensors compatibles con diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de video, fine-tune sobre Wan2.1/Wan2.2 (con componente VACE) |
| Parametros totales | 1,3B (variante 2.1-1.3B); 14B (variantes 2.1-14B y 2.2-14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion de video; ventana expresada en frames, no en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

OmniVCus se basa en la arquitectura de difusion transformer de video de la familia Wan, adaptada mediante fine-tuning para aceptar condiciones multimodales adicionales: una imagen de referencia del sujeto, un video de profundidad o de mascara, y un prompt textual. El modelo incorpora el paradigma de control de VACE (que combina control espacial y de movimiento) como punto de partida y lo extiende con un mecanismo de inyeccion de identidad del sujeto (subject-driven) que mantiene la consistencia del sujeto de referencia a lo largo de los frames generados.

El entrenamiento se realizo sobre los datasets propios OmniVCus-Train y OmniVCus-Test, publicados por el autor. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma estandar a modelos de difusion). La innovacion principal es el caracter feedforward del metodo: un unico pase permite generar el video personalizado sin optimizacion por instancia, a diferencia de enfoques de personalizacion basados en ajuste por sujeto.

## Capacidades

- Generacion de video personalizado sujeto-driven a partir de una imagen de referencia.
- Reference-to-video: integra un sujeto de referencia en una nueva escena descrita por texto.
- Reference-mask-to-video: control espacial mediante mascaras de video.
- Reference-depth-to-video: control de estructura y movimiento mediante mapas de profundidad.
- Reference-instruction-to-video: control mediante instrucciones textuales.
- Coherencia temporal e identidad del sujeto a lo largo del video generado.
- Entrada multimodal: imagen, video (profundidad/mascara) y texto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Produccion audiovisual con actores virtuales: insertar un personaje de referencia en escenas nuevas controladas por profundidad para mantener la composicion y el movimiento deseados por el director.
- Publicidad personalizada: generar variantes de un anuncio donde un producto o modelo de referencia aparece en distintos entornos, usando mascaras para controlar la colocacion del sujeto.
- Previsualizacion de VFX: sustituir un actor por un sujeto de referencia en una secuencia guiada por mapas de profundidad para validar la integracion antes del render final.
- Creacion de contenido para redes sociales: la variante 2.1-1.3B permite generar clips personalizados en GPU de consumo, ideal para creadores individuales.
- Animacion de personajes consistentes: mantener la identidad de un personaje a lo largo de multiples planos usando la misma imagen de referencia y distintos controles de profundidad.
- Prototipado de videojuegos y cinemáticas: generar secuencias de video con personajes de referencia integrados en escenarios controlados por mascaras para cinemáticas preliminares.
- Edicion de video guiada por instrucciones: modificar un video existente sustituyendo el sujeto por uno de referencia mediante el modo reference-instruction-to-video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye comparaciones cualitativas (GIFs) frente a VACE-2.1-1.3B en tareas de reference-depth-to-video y reference-mask-to-video, pero no tablas con metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la variante 2.1-1.3B es la mas ligera y esta pensada para ser ejecutable en hardware mas modesto, mientras que las variantes de 14B requieren GPUs de gama alta.
- GPU recomendadas: variante 1.3B en GPUs de consumo (gama RTX 4090 y similares); variantes 14B en A100/H100 o GPUs con gran cantidad de VRAM.
- Cabe en consumer GPU: la variante 2.1-1.3B es la candidata para GPU de consumo; las variantes 14B no se recomiendan para consumer.
- Opciones de despliegue: diffusers (libreria oficial del repo), con integracion en el ecosistema DiffSynth-Studio segun los ejemplos de la model card; demo online en Hugging Face Spaces (Gradio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Control multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVCus 2.1-1.3B | 1,3B | Video customization sujeto-driven | Imagen + profundidad/mascara + texto | apache-2.0 | Hugging Face |
| OmniVCus 2.1-14B / 2.2-14B | 14B | Video customization sujeto-driven | Imagen + profundidad/mascara + texto | apache-2.0 | Hugging Face |
| VACE (Wan) | 1,3B / 14B | Control de video (depth/mask) | Profundidad/mascara + texto | no disponible | Hugging Face |
| Wan2.1-T2V-1.3B (base) | 1,3B | Texto a video | Solo texto | apache-2.0 | Hugging Face |

OmniVCus se posiciona frente a VACE anadiendo personalizacion sujeto-driven sobre el control espacial, y frente a los modelos base Wan anadiendo la condicion de imagen de referencia. Los datos cuantitativos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles como idioma documentado; los prompts en otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar detalles inconsistentes o artefactos, especialmente en la variante de 1.3B.
- Sesgos potenciales heredados de los datos de entrenamiento y de los modelos base Wan; no se documenta una evaluacion de sesgos.
- La coherencia de identidad del sujeto puede degradarse en videos largos o con movimientos complejos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base Wan y de los datasets empleados.
- Requiere condiciones de control (profundidad o mascara) de calidad para obtener buenos resultados; la calidad del control condiciona la salida.
- No es un modelo de lenguaje: no soporta razonamiento textual, tool calling ni agentes.
- El repositorio es grande (135,8 GB) por incluir multiples variantes; la descarga e inferencia requieren planificacion de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/OmniVCus
- Paper (arXiv): https://arxiv.org/abs/2506.23361
- Pagina del proyecto: https://caiyuanhao1998.github.io/project/OmniVCus/
- Repositorio GitHub: https://github.com/caiyuanhao1998/Open-OmniVCus
- Demo online: https://huggingface.co/spaces/CaiYuanhao/OmniVCus
- Dataset de entrenamiento: https://huggingface.co/datasets/CaiYuanhao/OmniVCus-Train
- Dataset de test: https://huggingface.co/datasets/CaiYuanhao/OmniVCus-Test
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
