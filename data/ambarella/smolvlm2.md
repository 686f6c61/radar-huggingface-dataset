# Ambarella/SmolVLM2

## Resumen
Ambarella/SmolVLM2 es una distribucion portada y optimizada para los SoC de vision de Ambarella (familias X7 y CV7x) del modelo SmolVLM2-500M-Video-Instruct de Hugging Face. Se trata de un modelo vision-lenguaje compacto de aproximadamente 500 millones de parametros disenado para inferencia multimodal de baja latencia y bajo consumo de memoria en dispositivos edge, como camaras inteligentes, grabadores de video o asistentes multimodales embebidos.

El modelo combina un encoder visual ligero con un modelo de lenguaje pequeno para realizar tareas como respuesta a preguntas visuales (VQA), generacion de descripciones de imagen, comprension de documentos y analisis de video. En esta variante, Ambarella publica los pesos compilados y empaquetados en archivos `.tar` especificos para su SDK Cooper (Cooper SDK 3.0.0 y Cooper Foundry 3.0 con Shepherd 1.6.14), lo que permite desplegar el modelo directamente sobre sus chips sin utilizar el stack estandar de PyTorch en produccion.

La relevancia actual de esta ficha reside en que muestra el caso de uso de SmolVLM2 en hardware especializado: un modelo de 500M originalmente pensado para GPUs y CPU puede ejecutarse en vision SoCs de Ambarella, lo que abre la puerta a aplicaciones multimodales en camaras IP, sistemas de vigilancia y dispositivos IoT con presupuesto de memoria muy limitado. El repo ocupa 2.7 GB y los archivos disponibles cubren las plataformas X7, CV7, CV72 y CV75.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje compacto (encoder visual + modelo de lenguaje); arquitectura interna exacta no disponible |
| Parametros totales | ~500M (variante SmolVLM2-500M-Video-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos van empaquetados en `.tar` para el SDK Cooper |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el repo no declara licencia) |
| Formato de pesos | `.tar` con artefactos compilados para Ambarella Cooper; el modelo original es PyTorch y el repo usa `library_name: pytorch` |
| Resolucion de vision | 3x512x512 |
| SoC soportados | X7, CV7, CV72, CV75 |
| Compatibilidad de SDK | Cooper SDK 3.0.0 + Shepherd 1.6.14; Cooper Foundry 3.0 + Shepherd 1.6.14 |
| Tamano del repo | 2.7 GB |
| Libreria | pytorch |
| Paper asociado | arXiv:2504.05299 |

## Arquitectura y entrenamiento
SmolVLM2 es una familia de modelos vision-lenguaje compactos que integra un encoder visual ligero con un modelo de lenguaje pequeno, tal y como describe el paper "SmolVLM: Redefining small and efficient multimodal models" (arXiv:2504.05299). La variante 500M-Video-Instruct esta orientada a la comprension multimodal en tiempo real, incluyendo video, con una resolucion de entrada de 3x512x512. La implementacion de referencia es el repositorio `huggingface/smollm`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo de lenguaje (tipo transformer, atencion utilizada, etc.). La innovacion principal de esta publicacion concreta de Ambarella no es arquitectonica sino de despliegue: los pesos se compilan y empaquetan para el entorno Cooper/Shepherd de Ambarella, que actua como runtime especifico para sus SoC de vision.

## Capacidades
- Generacion de texto a partir de imagen o video (respuesta a preguntas visuales, VQA).
- Generacion de descripciones de imagen (image captioning).
- Comprension de documentos a partir de imagenes.
- Procesamiento de video multimodal en tiempo real, segun el sufijo Video-Instruct y la resolucion 3x512x512.
- Capacidad multimodal orientada a dispositivos edge y sistemas con memoria restringida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales adicionales (thinking mode, audio, etc.): no disponibles.

## Casos de uso
- Camaras IP y grabadores de video: el modelo puede ejecutarse en los SoC Ambarella X7/CV7x para generar descripciones o alertas a partir del flujo de video, aprovechando su tamano de ~500M parametros y su empaquetado nativo para Cooper.
- Videovigilancia inteligente en edge: analisis local de video para deteccion de eventos con descripcion textual, evitando enviar el flujo a la nube y reduciendo latencia y ancho de banda.
- Asistentes multimodales embebidos: respuesta a preguntas sobre lo que ve una camara en dispositivos de consumo o hogar conectado, con inferencia local en hardware Ambarella.
- Comprension de documentos en equipo dedicado: lectura y resumen de documentos escaneados o capturas en dispositivos con recursos limitados, gracias a la resolucion 3x512x512.
- Satisfaccion de requisitos de privacidad: procesamiento de imagen/video en el propio dispositivo (on-device), lo que permite aplicaciones reguladas donde los datos no pueden salir del equipo.
- Prototipado con SmolVLM2 original: para desarrollar y validar la logica multimodal con PyTorch en GPU y posteriormente portar la solucion a los pesos `.tar` de Ambarella para produccion en X7, CV7, CV72 o CV75.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Entorno de produccion: SoC de vision Ambarella X7, CV7, CV72 o CV75, ejecutando Cooper SDK 3.0.0 / Cooper Foundry 3.0 con Shepherd 1.6.14.
- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo original tiene ~500M parametros y el repo ocupa 2.7 GB, pero las cifras exactas de memoria en ejecucion para cada SoC no se indican.
- GPU recomendadas: no disponibles; la distribucion de Ambarella no esta pensada para GPU sino para sus propios SoC. Para usar la version PyTorch original de SmolVLM2-500M hace falta el hardware soportado por la libreria `pytorch`.
- Compatibilidad con consumer GPU: no disponible en la informacion proporcionada (los archivos publicados son `.tar` para Cooper, no checkpoints estandar).
- Opciones de despliegue: Cooper SDK / Cooper Foundry de Ambarella con Shepherd. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ambarella/SmolVLM2 | ~500M | no disponible | no disponible | repo HF con `.tar` para X7/CV7/CV72/CV75 | Port para Cooper/Shepherd |
| SmolVLM2-500M-Video-Instruct (HuggingFaceTB) | ~500M | no disponible | no disponible en esta ficha | HF, formato PyTorch estandar | Modelo original del que deriva este repo |
| Otras alternativas de la misma categoria (VLM edge de ~0,5B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos fiables para comparar sin inventar cifras |

La comparativa se limita a la version original de SmolVLM2, ya que no se pueden confirmar datos de otros modelos edge de la misma categoria con la informacion disponible.

## Limitaciones y advertencias
- La licencia no esta declarada en el repo; antes de uso comercial hay que verificar la licencia del modelo original SmolVLM2-500M-Video-Instruct de HuggingFaceTB y los terminos del SDK Cooper/Shepherd de Ambarella.
- Al tratarse de una portabilidad compilada a hardware concreto, los pesos `.tar` no son intercambiables con checkpoints PyTorch estandar; el modelo queda ligado a las plataformas y versiones de SDK indicadas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante; conviene asumir los del modelo base y validarlos.
- El contexto maximo no esta publicado en la ficha del repo; no se debe asumir la misma ventana que la de la version original sin verificarlo.
- El repo tiene un numero bajo de descargas (44) y 0 likes en el momento de redactar la ficha, por lo que conviene tratarlo como una publicacion reciente y validar su estabilidad en produccion.
- La adaptacion a Cooper puede implicar diferencias de precision o de comportamiento frente al modelo original; no hay datos publicados sobre esa comparacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Ambarella/SmolVLM2
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Paper: https://arxiv.org/abs/2504.05299
- Implementacion de referencia SmolLM: https://github.com/huggingface/smollm
- SDK Shepherd de Ambarella: https://github.com/Ambarella-Inc/cooper-shepherd
- Pesos X7: https://huggingface.co/Ambarella/SmolVLM2/blob/main/x7_smolvlm2_video_instruct_500M.tar
- Pesos CV7: https://huggingface.co/Ambarella/SmolVLM2/blob/main/cv7_smolvlm2_video_instruct_500M.tar
- Pesos CV72: https://huggingface.co/Ambarella/SmolVLM2/blob/main/cv72_smolvlm2_video_instruct_500M.tar
- Pesos CV75: https://huggingface.co/Ambarella/SmolVLM2/blob/main/cv75_smolvlm2_video_instruct_500M.tar
