# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversión al formato LiteRT-LM del modelo vision-language LFM3-VL-2B de Liquid AI, orientado a inferencia en dispositivo (on-device) y entornos edge. El modelo original combina un decodificador de lenguaje LFM3 de 1,73B parámetros (24 capas híbridas: 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 de atención global) con un codificador visual de 164M parámetros y un proyector de 25M, sumando 1,92B parámetros totales. Procesa texto e imágenes, y por defecto razona en un bloque think antes de responder.

La conversión la mantiene la comunidad litert-community usando litert-torch 0.10.0 (codificador visual) y litert-lm-builder 0.18.1, con paquetes `.litertlm` cuantizados en int4 y fp16 para ejecución en GPU móvil, NPU y CPU. Es relevante porque demuestra que un modelo multimodal de casi 2B parámetros puede ejecutarse en teléfonos como Galaxy S26 o Pixel 8a con velocidades de decodificación de 34-38 tokens/s en int4, algo impensable hace poco para modelos vision-language.

El repositorio incluye cuatro variantes principales (int4 con contexto 2.048 y 4.096, int4 con operadores GPU composite para LiteRT-LM 0.21+, y fp16) más paquetes AOT precompilados para NPU Google Tensor G6 y Qualcomm SM8850. La licencia es LFM 1.0 (no estándar, requiere revisión para uso comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LFM3 (convoluciones cortas con compuerta + atención deslizante + atención global) + codificador visual (convoluciones depthwise 2D + atención bidireccional) |
| Parametros totales | 1,92B (1,73B lenguaje + 164M visión + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (variante estándar) o 4.096 tokens (variante ctx4096) |
| Tipos de cuantizacion | int4 (bloques de 32) con proyección de salida int8; fp16; embedding en int8; codificador visual fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM 1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); también existen GGUF y MLX en el repositorio de Liquid AI |

## Arquitectura y entrenamiento

El decodificador de lenguaje LFM3 tiene 24 capas compuestas por 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla reduce el coste computacional frente a un transformer puro de atención completa, lo que permite ejecución eficiente en hardware móvil. El codificador visual tiene 14 capas: 8 convoluciones depthwise 2D con compuerta y 6 capas de atención bidireccional. El proyector de 25M parámetros alinea las representaciones visuales con el espacio del decodificador. Una imagen de 512 × 512 se convierte en 256 tokens.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El modelo base incluye un modo de razonamiento (thinking) activado por defecto mediante etiquetas think, que el modelo rellena antes de emitir la respuesta final. La conversión a LiteRT-LM mantiene el tokenizador y la plantilla del modelo original, y los archivos int4 usan cuantización en bloques de 32 con proyección de salida int8, mientras que el codificador visual conserva pesos fp32 y el adaptador fp16.

## Capacidades

- Generación de texto e imágenes a texto (image-text-to-text): responde preguntas sobre imágenes.
- Razonamiento con modo thinking: por defecto genera un bloque de razonamiento antes de la respuesta; puede desactivarse.
- Comprensión visual: responde preguntas sobre contenido de imágenes (objetos, ubicaciones, texto en imagen).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Vídeo: el modelo base lee texto, imágenes y vídeo, pero los archivos LiteRT de este repositorio solo incluyen texto e imágenes.
- Ejecución on-device: optimizado para GPU móvil, NPU (Tensor G6, Qualcomm SM8850) y CPU.

## Casos de uso

- Asistente visual en móvil: el modelo responde preguntas sobre fotos tomadas con la cámara del teléfono en local, sin enviar imágenes a la nube. Con 2,07 GB en int4 cabe en dispositivos como Pixel 8a y Galaxy S26, y decodifica a 34-38 tokens/s en GPU.
- Accesibilidad para personas con discapacidad visual: descripción de escenas y lectura de texto en imágenes capturadas por la cámara, ejecutándose íntegramente en el dispositivo para preservar la privacidad.
- Clasificación y verificación visual en campo: aplicaciones de inspección (por ejemplo, comprobar el estado de un producto o una etiqueta) donde el modelo responde preguntas concretas sobre la imagen sin conexión.
- Atención al cliente con soporte de imágenes: el modelo puede gestionar conversaciones donde el usuario adjunta una captura o foto y pregunta por ella, con contexto de 2.048 o 4.096 tokens según la variante.
- Automatización de tareas de escritorio o móvil con entrada visual: el modo thinking permite razonar sobre dónde colocar o interactuar con un objeto en una foto; la variante ctx4096 evita que el razonamiento agote el contexto (21 de 30 aciertos frente a 17 de 30 en la variante de 2.048).
- Prototipado de aplicaciones edge con LiteRT-LM: integración en apps Android mediante los paquetes AOT para NPU (Tensor G6, SM8850) o CPU dynamic-int8, útil para demos y pruebas de concepto sin infraestructura cloud.
- Evaluación de modelos multimodales pequeños: referencia para investigadores que comparan calidad de razonamiento visual en modelos de menos de 2B parámetros frente a alternativas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones internas de rendimiento y precisión en tareas propias:

| Prueba | Resultado |
|---|---|
| Decodificación int4 vs fp16 (Galaxy S26 GPU, prefill 1.024 tokens) | 37,88 tokens/s vs 14,96 tokens/s |
| Decodificación int4 ctx4096 (Galaxy S26 GPU, prefill 1.024 tokens) | 34,35 tokens/s (frente a 37,65 tokens/s de la variante 2.048) |
| Preguntas de imagen con respuesta única correcta (Galaxy S26, Pixel 8a, Mac; thinking on y off) | 7/7, 7/7 y 18/18 correctas |
| Colocación de objeto en foto con thinking on (Mac GPU, 30 peticiones) | 21/30 correctas con ctx4096; 17/30 con ctx2048 y 7 sin respuesta por agotar contexto |
| Memoria disponible en Pixel 8a | int4 con más de 1,4 GB de margen frente a fp16 |

## Requisitos de hardware

- VRAM/RAM estimada: 2,07 GB para las variantes int4 (contexto 2.048 o 4.096) y 4,44 GB para la variante fp16; el repo completo ocupa 47,7 GB por incluir paquetes AOT adicionales.
- GPU recomendadas: GPU móvil de Galaxy S26 y Pixel 8a (probadas en la model card); GPU de Mac (probada); no se especifican modelos de GPU de escritorio ni de servidor.
- Cabe en GPU consumer: sí, en hardware móvil de gama alta (Pixel 8a, Galaxy S26) y en Mac; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM 0.18.1 (archivos `.litertlm` estándar) y LiteRT-LM 0.21.0 o superior para el archivo GPU composite; paquetes AOT para NPU Google Tensor G6 y Qualcomm SM8850, y CPU dynamic-int8. El modelo base también está disponible en GGUF y MLX en el repositorio de Liquid AI.
- Latencia y throughput: decodificación de 34-38 tokens/s en int4 sobre Galaxy S26 GPU tras un prefill de 1.024 tokens; 14,96 tokens/s en fp16. La variante ctx4096 decodifica un 9 % más lento en Galaxy S26 y un 11 % más lento en Mac GPU que la de 2.048.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio repositorio menciona que el modelo base LFM3-VL-2B de Liquid AI está disponible en formatos GGUF y MLX, que serían las alternativas directas de despliegue del mismo modelo en otros runtimes.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (este) | 1,92B | 2.048 / 4.096 | LFM 1.0 | `.litertlm` | Hugging Face (litert-community) |
| LFM3-VL-2B (base) | 1,92B | no disponible | LFM 1.0 | safetensors | Hugging Face (LiquidAI) |
| LFM3-VL-2B-GGUF | 1,92B | no disponible | LFM 1.0 | GGUF | Hugging Face (LiquidAI) |
| LFM3-VL-2B-MLX | 1,92B | no disponible | LFM 1.0 | MLX | Hugging Face (LiquidAI) |

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Vídeo: el modelo base soporta vídeo, pero los archivos LiteRT de este repositorio solo aceptan texto e imágenes.
- Contexto limitado: 2.048 tokens en la variante estándar; con thinking activado, el razonamiento puede agotar el contexto y dejar la respuesta sin emitir (ocurrió en 7 de 30 peticiones en las pruebas de la model card). La variante ctx4096 mitiga este problema a costa de un 9-11 % menos de velocidad.
- Cuantización int4: puede alejarse de la redacción exacta del modelo original; la variante fp16 es más fiel pero 2,5 veces más lenta en Galaxy S26 GPU y consume más memoria (en Pixel 8a queda al límite de memoria disponible).
- Licencia LFM 1.0: no es una licencia open source estándar; es necesario revisar los términos antes de uso comercial.
- Alucinación: no se han publicado evaluaciones de tasas de alucinación; como todo modelo de 2B parámetros, es esperable un riesgo mayor que en modelos de mayor tamaño.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Dependencia de versión: el archivo GPU composite requiere LiteRT-LM 0.21.0 o superior; los demás archivos están construidos para LiteRT-LM 0.18.1.
- Precisión en tareas abiertas: las pruebas de la model card se limitan a preguntas de imagen con respuesta única correcta y a una tarea concreta de colocación de objetos; no hay evaluación general publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- MLX del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
