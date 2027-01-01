# k3scat/Lite-Encoder-2B-for-Qwen-Image-2.1

## Resumen

Lite Encoder 2B for Qwen-Image 2.1 es un codificador de texto (text encoder) compacto desarrollado por k3scat que sustituye al codificador de 8.000 millones de parametros del modelo de generacion de imagenes Qwen-Image 2.1. Se construye a partir de Qwen3-VL-2B-Instruct, afinado para reproducir la salida del codificador original de 8B, junto con un conector nuevo que adapta esa salida al formato que espera Qwen-Image 2.1.

El proyecto es no oficial y no esta afiliado a Qwen. Su relevancia practica radica en la reduccion de requisitos: los pesos en 8 bits ocupan entre 2.2 GB (variante de texto) y 3.0 GB (variante de edicion), frente a los 9.4 GB del 8B en 8 bits, lo que permite ejecutar el flujo completo con 14 GB de RAM donde el original agota la memoria. Segun las pruebas del autor, la fidelidad al prompt se mantiene en niveles comparables al 8B.

Se distribuye en dos ficheros safetensors cuantizados a int8 y requiere el nodo de ComfyUI del mismo autor, ademas del modelo Qwen-Image 2.1. La licencia es Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-2B-Instruct) con conector nuevo hacia el formato de Qwen-Image 2.1 |
| Parametros totales | 2.000 millones (aproximado, derivado de Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (8 bits) en los dos ficheros publicados |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (int8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct y se entrena para reproducir la salida del codificador de 8B de Qwen-Image 2.1, anadiendo un conector que convierte las representaciones del 2B al formato que consume el modelo de difusion. El resultado se publica cuantizado a 8 bits en dos variantes: una de texto (`lite_encoder_2b_for_qwen_image_2.1_text_int8.safetensors`, 2.2 GB) y otra de edicion (`lite_encoder_2b_for_qwen_image_2.1_edit_int8.safetensors`, 3.0 GB).

La variante de texto se entreno con 230.355 prompts en ingles y chino, la mayoria procedentes del conjunto de datos de MOSS-Image Lite Encoder 2B-4B, con anadidos de descripciones largas e imagenes con transparencia. La variante de edicion parte de ese mismo entrenamiento y se afina sobre 5.544 ediciones, cada una expresada como peticion corta y como descripcion larga; las instrucciones fueron redactadas por Claude y las imagenes proceden de generaciones propias (MOSS-Image y Qwen-Image 2.1) y de los conjuntos CrispEdit-2M y multi_reference_image_editing (ambos CC BY 4.0). Los prompts y las imagenes no se distribuyen.

## Capacidades

- Codificacion de prompts de texto a imagen en ingles y chino para el modelo Qwen-Image 2.1.
- Codificacion de instrucciones de edicion de imagen con una o varias imagenes de referencia (la variante de edicion admite hasta tres imagenes).
- Soporte de descripciones largas y de prompts para imagenes con fondo transparente (RGBA).
- Integracion en ComfyUI mediante el nodo Load Lite Encoder (Qwen-Image 2.1).
- Capacidad multimodal heredada de Qwen3-VL-2B-Instruct (vision-lenguaje), aunque la model card no detalla su uso fuera del flujo de codificacion.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni salida de audio.

## Casos de uso

- Generacion de imagenes en equipos con poca memoria: con la variante de texto (2.2 GB) el flujo funciona con 14 GB de RAM, donde el 8B en 8 bits agota la memoria; adecuado para estaciones de trabajo modestas o portatiles con GPU de 8 GB.
- Edicion iterativa de imagenes en ComfyUI: la variante de edicion procesa una imagen en 4,7 s y tres imagenes en 9,4 s (1024x1024, 8 pasos), frente a 8,8 s y 14,9 s del 8B, lo que acelera bucles de prueba y error con multiples referencias.
- Reduccion del tamano de descarga en despliegues distribuidos: 2,2-3,0 GB frente a 9,4 GB del 8B o 6,3 GB del 4-bit oficial, relevante para contenedores, CI o instalaciones en red con ancho de banda limitado.
- Prototipado rapido de pipelines texto a imagen: con 2,4 s por prompt nuevo frente a 6,7 s del 8B, permite evaluar cientos de prompts y semillas en menos tiempo.
- Generacion de imagenes con fondo transparente: usando la frase exacta que documenta el autor para RGBA, obtiene 21 de 30 aciertos frente a 22 de 30 del 8B, util para assets de diseno y sprites.
- Flujos de edicion por descripcion larga: el entrenamiento con pares de peticion corta y descripcion larga permite usar instrucciones detalladas generadas automaticamente sin perder fidelidad (77% de aciertos frente a 75% del 8B en 60 ediciones).

## Benchmarks y rendimiento

Porcentaje de imagenes que coinciden con su prompt (datos del autor):

| Prueba | Original 8B | Lite, fichero texto | Lite, fichero edicion |
|---|---:|---:|---:|
| Texto a imagen (300 prompts) | 76% | 78% | 75% |
| Ediciones (60) | 75% | – | 77% |
| Fondo transparente (30) | 22 de 30 | 21 de 30 | no probado |

Tiempos por prompt nuevo a 1024x1024 y 8 pasos en una RTX 5090 limitada a 8 GB:

| Codificador | Fichero | Nueva imagen | Edicion, 1 imagen | Edicion, 3 imagenes | Con 14 GB de RAM |
|---|---:|---:|---:|---:|---|
| Lite 2B, texto | 2,2 GB | 2,4 s | – | – | funciona |
| Lite 2B, edicion | 3,0 GB | no medido | 4,7 s | 9,4 s | funciona |
| Original 8B, 8 bits | 9,4 GB | 6,7 s | 8,8 s | 14,9 s | sin memoria |

El propio autor advierte de que las diferencias de porcentaje no son concluyentes con ese numero de prompts. No se publican MMLU, HumanEval ni GSM8K: el modelo es un codificador de texto, no un modelo de lenguaje de proposito general.

## Requisitos de hardware

- VRAM de inferencia: la memoria pico es practicamente identica en las tres variantes (7,1 a 7,5 GB) porque ComfyUI intercambia modelos; la ganancia esta en tiempo, RAM y descarga.
- GPU recomendadas: las pruebas se realizaron en una RTX 5090 limitada a 8 GB; cabe en GPU de consumo con 8 GB o mas (RTX 3060/4060 de 8 GB, RTX 4070, 4090, 5090).
- RAM del sistema: funciona con 14 GB de RAM, donde el 8B en 8 bits se queda sin memoria.
- Despliegue: exclusivamente via ComfyUI con el nodo ComfyUI-Lite-Encoder-Qwen-Image-2.1; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput: 2,4 s por imagen nueva (texto), 4,7 s por edicion de una imagen y 9,4 s con tres imagenes, a 1024x1024 y 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Licencia | Texto a imagen (aciertos) | Ediciones (aciertos) |
|---|---:|---:|---|---:|---:|
| Lite Encoder 2B (texto) | 2B | 2,2 GB (int8) | Qwen Research (no comercial) | 78% | – |
| Lite Encoder 2B (edicion) | 2B | 3,0 GB (int8) | Qwen Research (no comercial) | 75% | 77% |
| Codificador original Qwen-Image 2.1 | 8B | 9,4 GB (8 bits) | la del modelo Qwen-Image 2.1 | 76% | 75% |
| Codificador oficial 4-bit de 8B | 8B | 6,3 GB | la del modelo Qwen-Image 2.1 | no probado por el autor | no probado por el autor |

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial; requiere el nodo de ComfyUI y el modelo Qwen-Image 2.1, con las obligaciones que imponga la licencia de este ultimo.
- Proyecto no oficial y no afiliado a Qwen; el autor declara que los ficheros son modificaciones de Qwen3-VL-2B-Instruct (Apache-2.0) con un conector nuevo, distribuidos en 8 bits.
- Se pierden algunos detalles finos del prompt y objetos raros pueden convertirse en otros parecidos.
- El texto largo dentro de la imagen puede salir corrupto: un ejemplo de carta manuscrita fallo con el 2B y lo acerto el 8B.
- La variante de edicion es algo mas propensa a fallar en conteos o elementos raros en texto a imagen puro; el autor recomienda la variante de texto para ese caso.
- Los recortes pueden salir con fondo blanco en lugar de transparente; para transparencia hay que usar la frase exacta documentada.
- Las diferencias de calidad con el 8B (1-2 puntos) estan dentro del margen estadistico con el tamano de muestra empleado; no debe interpretarse como superioridad.
- No se documentan sesgos, longitud de contexto ni comportamiento fuera de ingles y chino.
- Fallos compartidos con el 8B: enfocar una imagen borrosa, traducir un cartel y eliminar personas de la escena ("solo esta persona").
- Los prompts e imagenes de entrenamiento no se publican, lo que limita la auditoria del conjunto de datos.

## Enlaces

- Hugging Face: https://huggingface.co/k3scat/Lite-Encoder-2B-for-Qwen-Image-2.1
- Repositorio del nodo de ComfyUI: https://github.com/k3scat/ComfyUI-Lite-Encoder-Qwen-Image-2.1
- README en chino del nodo: https://github.com/k3scat/ComfyUI-Lite-Encoder-Qwen-Image-2.1/blob/main/README.zh-CN.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo de imagen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificadores oficiales de Qwen-Image 2.1 (incluye el 4-bit de 8B): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders
- MOSS-Image Lite Encoder 2B-4B (fuente del conjunto de datos): https://huggingface.co/k3scat/MOSS-Image-Lite-Encoder-2B-4B#training-data
- Dataset CrispEdit-2M: https://huggingface.co/datasets/WeiChow/CrispEdit-2M
- Dataset multi_reference_image_editing: https://huggingface.co/datasets/molbal/multi_reference_image_editing
- Licencia: https://huggingface.co/k3scat/Lite-Encoder-2B-for-Qwen-Image-2.1/blob/main/LICENSE
- Aviso legal: https://huggingface.co/k3scat/Lite-Encoder-2B-for-Qwen-Image-2.1/blob/main/NOTICE
