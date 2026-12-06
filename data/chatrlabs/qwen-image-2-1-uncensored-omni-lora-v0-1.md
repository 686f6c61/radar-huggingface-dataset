# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1

## Resumen

ChatR Labs Uncensored Omni LoRA v0.1 es un adaptador LoRA de rango 128 desarrollado por chatrlabs y afinado sobre el modelo base Qwen/Qwen-Image-2.1. Su particularidad es que un único adaptador cubre dos flujos de trabajo habitualmente separados: generación de imagen a partir de texto (text-to-image) y edición de imágenes existentes mediante instrucciones en lenguaje natural. El repositorio contiene únicamente los pesos del adaptador (671 MB en BF16); el transformer, el codificador de texto, el procesador y el VAE se descargan por separado desde el repositorio del modelo base.

El adaptador está entrenado para eliminar las restricciones de contenido del modelo base (de ahí la etiqueta "uncensored") y se distribuye junto con dos LoRAs Turbo adicionales que reducen la inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0, lo que supone una aceleración de entre 6 y 7 veces según el autor. El checkpoint publicado corresponde al paso 32.000 de entrenamiento.

Con más de 121.000 descargas y 179 likes, el modelo es relevante para quienes necesitan un pipeline de generación y edición de imágenes sin filtros de contenido, con opciones de cuantización (GGUF, FP8, INT8, NVFP4, NF4) publicadas en un repositorio aparte. La licencia es qwen-research, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer de difusión de Qwen-Image-2.1 |
| Parametros totales | No disponible (el adaptador pesa 671 MB en BF16; el base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP32 en este repositorio; GGUF, FP8, INT8, NVFP4 y NF4 en el repositorio de builds cuantizados |
| Idiomas soportados | No disponible (los prompts se procesan mediante el codificador de texto del modelo base) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (claves Diffusers/PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre el transformer de difusión del modelo Qwen-Image-2.1. No modifica la arquitectura del modelo base, sino que añade matrices de bajo rango en las capas del transformer para adaptar el comportamiento generativo. El checkpoint publicado corresponde al paso 32.000; el autor menciona también resultados de evaluación para los pasos 32.000 y 90.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es la unificación de generación y edición en un solo adaptador, junto con los LoRAs Turbo complementarios que permiten inferencia few-step. El Turbo de 8 pasos y el de 4 pasos funcionan con CFG 1.0, eliminando la necesidad de classifier-free guidance y reduciendo drásticamente el coste computacional. Los ajustes recomendados para el adaptador principal son 35 pasos de muestreo, true CFG de 5.0, prompt negativo de un solo espacio y resolución de aproximadamente 1 megapíxel (por ejemplo, 1024 × 1024) con KV cache activada.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image).
- Edición de imágenes existentes mediante instrucciones en lenguaje natural, aceptando de una a tres imágenes de referencia.
- Generación de poses (pose-generation), según las etiquetas del repositorio.
- Generación few-step mediante los LoRAs Turbo: 8 pasos o 4 pasos con CFG 1.0.
- Funcionamiento sin filtros de contenido (uncensored), orientado a prompts que el modelo base rechazaría.
- Compatibilidad con el ecosistema Diffusers y con claves PEFT.
- No se documentan capacidades de tool calling, agentes ni multilingüismo explícito.

## Casos de uso

- Edición de producto en comercio electrónico: sustituir fondos, ajustar iluminación o cambiar el color de un artículo a partir de una foto de referencia y una instrucción textual, usando el mismo adaptador que para generar variantes nuevas.
- Generación de arte conceptual sin restricciones: estudios creativos que necesitan explorar estéticas o temáticas que los modelos censurados bloquean, con control fino mediante prompts negativos y CFG.
- Creación de poses para animación o videojuegos: la etiqueta pose-generation sugiere uso en pipelines de referencia de personajes y rigging, generando poses coherentes a partir de descripciones.
- Prototipado rápido de assets visuales: con el Turbo LoRA de 4 pasos, iterar decenas de variantes en el tiempo que antes requería una sola generación de 35 pasos, útil en fases de exploración de diseño.
- Restauración y transformación de imágenes históricas o de archivo: aplicar instrucciones de edición sobre material existente para limpiar, recolorear o estilizar sin regenerar desde cero.
- Investigación sobre alineación y seguridad en modelos generativos: el carácter uncensored lo convierte en una referencia para estudiar qué contenidos filtra el base y cómo se comporta un adaptador sin restricciones, con fines de evaluación.
- Despliegue en hardware limitado: las builds cuantizadas (GGUF, NF4, INT8) del repositorio complementario permiten ejecutar el pipeline en GPUs de consumo, útil para demos locales y pruebas offline.

## Benchmarks y rendimiento

El autor publica una tabla comparativa (LEADERBOARD.md) de su modelo de 8 pasos frente a otros modelos abiertos que hacen text-to-image y edición, junto con el método de evaluación (BENCHMARK_METHOD.md) y el código reproducible en github.com/chatrlabs/omni-eval. Se mencionan puntuaciones General SFW, GEdit-Bench de edición e identidad, pero los valores numéricos no están incluidos en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| General SFW | No disponible en la información proporcionada |
| GEdit-Bench (edición) | No disponible en la información proporcionada |
| Identidad | No disponible en la información proporcionada |

## Requisitos de hardware

- El adaptador pesa 671 MB (BF16 o FP32); el consumo real lo determina el modelo base Qwen-Image-2.1, no el LoRA.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base (las builds NF4 e INT8 reducen sustancialmente los requisitos frente a BF16).
- GPU recomendadas: no especificadas por el autor; por el tamaño típico de un transformer de difusión de esta categoría, se requiere una GPU con suficiente VRAM para el base completo o sus versiones cuantizadas.
- Compatibilidad con GPU de consumo: posible mediante las builds cuantizadas (GGUF, NF4, INT8, FP8, NVFP4) publicadas en el repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized.
- Opciones de despliegue: Diffusers (recomendado, con el script inference.py incluido), y presumiblemente ComfyUI y llama.cpp para las builds GGUF, aunque no se detalla en la información disponible.
- Latencia y throughput: el Turbo LoRA de 8 pasos es aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0; el de 4 pasos reduce aún más el coste. No se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Edición de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatR Labs Uncensored Omni LoRA v0.1 | LoRA sobre Qwen-Image-2.1 | 35 (o 8/4 con Turbo) | Sí | qwen-research | Hugging Face, playground |
| Qwen/Qwen-Image-2.1 (base) | Modelo de difusión completo | 35 | No confirmado | qwen-research | Hugging Face |
| Qwen-Image-Edit-2511 | Modelo de edición | No disponible | Sí | qwen-research | Hugging Face |
| Qwen-Image-2512 | Modelo de generación | No disponible | No | qwen-research | Hugging Face |

El autor advierte que Qwen-Image, Qwen-Image-2512 y Qwen-Image-Edit-2511 tienen arquitecturas distintas y no son bases compatibles con este adaptador. No se dispone de comparativas numéricas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue productivo.
- El adaptador está diseñado explícitamente para eliminar filtros de contenido; su uso puede generar material sensible, ofensivo o ilegal según la jurisdicción, y traslada al operador toda la responsabilidad legal y ética.
- Solo es compatible con Qwen-Image-2.1; no funciona con Qwen-Image, Qwen-Image-2512 ni Qwen-Image-Edit-2511.
- El repositorio contiene únicamente el adaptador: sin el modelo base descargado por separado no es funcional.
- En el pipeline de Diffusers probado, un prompt negativo vacío u omitido desactiva el true CFG aunque true_cfg_scale sea mayor que 1; hay que usar un espacio si no se necesita negativo.
- Riesgo de alucinación visual y de artefactos en anatomía, texto dentro de la imagen y composiciones complejas, habitual en modelos de difusión; no se documentan tasas concretas.
- No se especifican los idiomas soportados por el codificador de texto del base, por lo que el rendimiento multilingüe es incierto.
- El modelo se describe como experimental (v0.1); no hay garantías de estabilidad para producción.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Builds cuantizadas: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Playground: https://thechatr.ai/playground/
- Repositorio de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard: LEADERBOARD.md (en el repositorio de Hugging Face)
- Método de benchmark: BENCHMARK_METHOD.md (en el repositorio de Hugging Face)
- Script de inferencia: inference.py (en el repositorio de Hugging Face)
- Pesos BF16: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-lora-v0.1-bf16.safetensors
- Turbo LoRA 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Turbo LoRA 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-4step-fp32.safetensors
