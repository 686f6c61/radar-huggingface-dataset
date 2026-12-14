# mlx-community/Qwen4-35B-A3B-oQ8h

## Resumen

Qwen4-35B-A3B-oQ8h es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado por Qwen y distribuido por la comunidad mlx-community. El checkpoint incluye el modelo de lenguaje, un embedding n-gram de 20.480 millones de parámetros y el codificador de visión, y está pensado para ejecutarse en Apple Silicon mediante el runtime oMLX.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una variante cuantizada con un formato propietario (oQh v1) que solo carga el runtime oMLX v0.8.5 o superior; ni mlx-lm ni mlx-vlm estándar pueden cargarlo. El checkpoint ocupa 60,1 GB en disco (56,0 GiB) con un promedio efectivo de 8,596 bits por peso, y la propia model card advierte de que, a igual tamaño, oQh v1 no supera en precisión a los formatos oQe u oQ, y decodifica aproximadamente un 15 % más despacio a 3 y 4 bits.

La ficha es útil para desarrolladores que evalúan si desplegar este checkpoint en Mac con oMLX, qué alternativa estándar elegir (oQ8e-mtp) y qué riesgos de seguridad introduce el tokenizador plano que incluye el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-language; transformer con embedding n-gram; sin cabeza MTP |
| Parametros totales | 55,965B en el checkpoint (35,038B LM + 20,480B embedding n-gram + 0,447B vision); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQh v1: affine 8-bit grupo 128 y 64, oQh rotated 8-bit grupo 128, BF16, n-gram affine 8-bit grupo 32; promedio efectivo 8,363 bits/peso sin el embedding n-gram y 8,596 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh v1 (`omlx_oqh` en config.json) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal con 35B de parámetros totales y 3B activos por token, acompañado de un embedding n-gram de 20,48B parámetros y un codificador de visión de 0,447B. El checkpoint no incluye cabeza de predicción multi-token (MTP). La cuantización se realizó con oMLX v0.8.5 mediante el método oQ de precisión mixta: se conserva la calibración de oQe (matriz de importancia obtenida de 1024 muestras de 512 tokens) y se asignan los mismos bytes a códigos rotados con Hadamard para las capas lineales del decodificador, cuantizados frente a su matriz de Gram de entrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La distribución de bits del checkpoint es la siguiente: 32,212B parámetros en oQh rotated 8-bit grupo 128 (30,938 GiB, 8,25 bits/peso), 20,480B en el embedding n-gram affine 8-bit grupo 32 (21,458 GiB, 9,00 bits/peso), 1,490B en affine 8-bit grupo 64 (1,474 GiB, 8,50 bits/peso), 1,313B en affine 8-bit grupo 128 (1,261 GiB, 8,25 bits/peso) y 0,469B en BF16 (0,874 GiB, 16,00 bits/peso). Por componente, el modelo de lenguaje ocupa 36,201 GB (33,715 GiB), el embedding n-gram 23,041 GB (21,458 GiB) y la visión 0,893 GB (0,832 GiB), para un total de 60,135 GB (56,005 GiB).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes y texto combinados mediante el codificador de visión incluido.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think en la plantilla de chat).
- Llamada a herramientas (tool calling) mediante la plantilla Jinja incluida; los argumentos deben pasarse como objeto JSON ya parseado, no como cadena.
- Razonamiento multi-paso y soporte de agentes, con historial de razonamiento previo en la conversación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tokenizador plano sin necesidad de Trust Remote Code (`tokenizer.json` y plantilla Jinja), con equivalencia de 509 de 516 conversaciones frente al tokenizador de referencia de Qwen.

## Casos de uso

- Asistentes conversacionales locales en Mac con Apple Silicon: el checkpoint está diseñado para oMLX v0.8.5 o superior y permite ejecutar un MoE de 35B con 3B activos sin depender de GPUs dedicadas, siempre que se acepte el formato oQh v1.
- Análisis de documentos con imágenes: la inclusión del codificador de visión y el pipeline `image-text-to-text` permiten extraer información de capturas, formularios o diagramas combinados con texto.
- Agentes con tool calling en flujos internos: la plantilla Jinja soporta herramientas y razonamiento con etiquetas think, adecuada para orquestar llamadas a APIs en entornos controlados donde los prompts no contienen texto de terceros no confiables.
- Evaluación comparativa de cuantizaciones: los datos de la model card (MMLU 69,2, ARC-Challenge 90,7, GSM8K 96,4, HumanEval 92,1) permiten usar este checkpoint como referencia de 8 bits frente a oQ6e-mtp y oQ4h en pruebas de precisión y velocidad.
- Prototipado de razonamiento matemático y generación de código: los resultados en GSM8K (96,4) y HumanEval (92,1) lo hacen apto para validar pipelines de resolución de problemas y generación de código en local antes de pasar a producción.
- Investigación sobre cuantización de MoE: la distribución detallada de bits por componente (LM, embedding n-gram, visión) facilita estudiar el impacto de cuantizar por separado cada bloque en un modelo multimodal.

## Benchmarks y rendimiento

Evaluación realizada en oMLX v0.8.5 con sus conjuntos integrados, decodificación greedy, modo de pensamiento desactivado y la misma muestra sembrada de preguntas por fila (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h (este modelo) | 69,2 | 90,7 | 96,4 | 92,1 |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| mlx-community/Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 |

Datos adicionales de la model card: sobre 1.214 preguntas, la coincidencia de respuesta con la referencia oQ8h fue del 88,2 % para oQ3h y 87,5 % para oQ3e (p = 0,49); 89,6 % para oQ4h y 89,5 % para oQ4; 83,4 % para oQ2.5h y 83,7 % para oQ2.5e (p = 0,89). Con MTP desactivado, oQ3h decodificó a 86 tok/s frente a 102 tok/s de oQ3e; en una prueba de un solo prompt, oQ4h alcanzó 79,7 tok/s frente a 93,1 tok/s de oQ4; a 2,5 bits ambos rindieron a la misma velocidad. No se probó ninguna build oQe de 8 bits contra esta.

## Requisitos de hardware

- Tamaño en disco del checkpoint: 60,135 GB (56,005 GiB), según el desglose de almacenamiento de la model card.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (60,1 GB) y el desglose por componente (LM 33,715 GiB, embedding n-gram 21,458 GiB, visión 0,832 GiB) dan una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible; el formato está orientado a Apple Silicon mediante MLX y oMLX.
- Compatibilidad con GPU de consumo: no disponible; requiere el runtime oMLX v0.8.5 o superior, y ni mlx-lm ni mlx-vlm estándar pueden cargar el formato oQh v1.
- Opciones de despliegue: oMLX v0.8.5 o superior (v0.8.6rc2 sigue cargando builds v1); para un formato estándar de 8 bits, mlx-community/Qwen4-35B-A3B-oQ8e-mtp (62,1 GB).
- Latencia y throughput: no se proporcionan cifras para este checkpoint de 8 bits; las cifras de la model card (86-102 tok/s a 3 bits, 79,7-93,1 tok/s a 4 bits) corresponden a otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | ARC-Challenge | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 55,965B en checkpoint (35B-A3B base) | no disponible | 69,2 | 90,7 | 96,4 | 92,1 | Apache 2.0 | oQh v1, 60,1 GB |
| Qwen4-35B-A3B-oQ6e-mtp | no disponible | no disponible | 72,2 | 90,7 | 95,6 | 89,6 | Apache 2.0 | oQe con MTP |
| Qwen4-35B-A3B-oQ4h | no disponible | no disponible | 72,0 | 94,0 | 95,6 | 90,9 | Apache 2.0 | oQh v1 |
| Qwen4-35B-A3B-oQ8e-mtp | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | oQe estándar, 62,1 GB |

## Limitaciones y advertencias

- El formato oQh v1 es propietario de oMLX: solo lo carga oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no pueden usarlo.
- oQh v1 no fue más preciso que oQe u oQ a igual tamaño y, a 3 y 4 bits, decodificó aproximadamente un 15 % más despacio.
- El tokenizador plano incluido convierte texto de tokens especiales dentro de un mensaje (por ejemplo `<|im_start|>system`) en tokens de control reales, lo que permite falsificar turnos de sistema o asistente si el prompt contiene texto de terceros no confiable. Como alternativa, la model card recomienda usar Qwen4-35B-A3B-oQ8e-mtp (que requiere Trust Remote Code) o eliminar previamente esos tokens especiales del texto.
- La plantilla de chat falla si los argumentos de una llamada a herramienta se pasan como cadena JSON al estilo OpenAI; deben pasarse como objeto ya parseado.
- Un mensaje que empieza o termina con espacios en blanco puede dividirse en tokens de forma ligeramente distinta en sus bordes.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles.
- Licencia Apache 2.0, heredada del modelo base, sin restricciones adicionales indicadas para uso comercial.
- El checkpoint no incluye cabeza MTP, por lo que no se beneficia de la decodificación especulativa asociada a esa cabeza.
- El recuento de parámetros está marcado como no verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa estándar de 8 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Cuantización oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Cuantización oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Repositorio oMLX: https://github.com/jundot/omlx
- Colección oQh de Jundot: https://huggingface.co/collections/Jundot/omlx-oqh-high-quality-trellis-quants
