# lodrick-the-lafted/d24-varloop-exl3

## Resumen

d24-varloop-exl3 es una conversión cuantizada a EXL3 (4,1 bits por peso) del modelo de investigación thinkingmachines/TML-d24-varloop-research, publicada por el usuario independiente lodrick-the-lafted. El modelo original lo desarrolla Thinking Machines Lab y es un transformer multimodal autorregresivo con capas "looped": las 12 capas centrales de un total de 24 se ejecutan un número variable de veces con pesos compartidos, elegido en tiempo de inferencia. Esto permite estudiar cómo afecta el cómputo recurrente adicional a las capacidades del modelo sin cambiar los pesos.

El modelo base es la variante de investigación de Inkling 2 Mini, un transformer decoder-only con Mixture-of-Experts disperso (8 de 128 expertos por token), atención híbrida local/global y codificador visual, con una ventana de contexto de hasta 1M tokens. El checkpoint original se distribuye en precisión nativa mixta NVFP4/MXFP8 y ocupa unos 20 GB; esta conversión EXL3 reduce el peso a aproximadamente 14,9 GB de repositorio y está pensada para motores de inferencia que soportan Inkling-2-Mini desde la versión 1.6.8.

La relevancia de esta ficha es doble: por un lado documenta un modelo de investigación poco habitual (looping variable sobre pesos compartidos, multimodal nativo, contexto de 1M); por otro, la conversión EXL3 facilita su despliegue en hardware más modesto que el checkpoint nativo. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas centrales looped de pesos compartidos; atención híbrida local/global; codificador visual ViT |
| Parametros totales | 26,4B en el modelo base; 7.430.377.744 en el checkpoint safetensors de esta conversión (no disponible el desglose exacto de la conversión) |
| Parametros activos | 3,4B con 1 pasada; 5,4B con 3 pasadas; 7,4B con 5 pasadas (cada pasada añade ~1,0B de parámetros activos efectivos) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | EXL3 a 4,1 bpw (esta conversión); el modelo base usa NVFP4 y MXFP8 de forma nativa, con soporte de GGUF cuantizado vía Unsloth/llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); el base en safetensors con precisión mixta NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 24 capas con capas feed-forward MoE dispersas: cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan un número variable de veces con pesos compartidos, seleccionable en inferencia; el modelo se entrenó con entre 1 y 5 pasadas. La atención combina capas locales y globales, y la multimodalidad es nativa: las imágenes se codifican con un vision transformer y se proyectan junto al texto a un espacio oculto compartido que procesa el decoder.

El entrenamiento comparte preentrenamiento y la primera fase de midtraining con Inkling 2 Mini. En el resto del midtraining se usaron de 1 a 5 pasadas muestreadas en proporción 1:2:6:2:1, y el post-entrenamiento se hizo con 3 pasadas. Los datos incluyen texto, imágenes y vídeo de fuentes públicas, de terceros, internas y sintéticas, con deduplicación y filtrado. La model card advierte de que, al dominar las 3 pasadas en el entrenamiento, el rendimiento con otros números de pasadas puede quedar por debajo de lo que lograría un modelo entrenado específicamente para ese número.

La conversión EXL3 presenta particularidades técnicas: `varloop` se fijó a False para satisfacer una aserción del motor EXL3; el número de pasadas no puede variar por petición, pero puede modificarse `loop_config->num_passes` en config.json (se incluyen configs para distintos números de pasadas); y para MTP, el último valor de `mtp_config->target_layer_ids` debe ser la profundidad total de capas (48, 60, 72, etc.).

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto e imagen.
- Procesamiento de imágenes con codificador ViT nativo; se recomienda que cada dimensión esté entre 40 px y 4096 px.
- Razonamiento multi-paso y cómputo recurrente ajustable mediante el número de pasadas por las capas looped.
- Soporte multilingüe general, con inglés como idioma principal.
- Conversación multi-turno (pipeline image-text-to-text, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de post-entrenamiento con Miles y SkyRL.
- No se documenta en la información disponible soporte explícito de tool calling ni de modo thinking.

## Casos de uso

- Investigación sobre modelos looped: variar el número de pasadas sobre los mismos pesos permite medir el efecto del cómputo recurrente adicional en capacidades y cómputo interno, que es el objetivo declarado del modelo base.
- Análisis de documentos largos: con contexto de hasta 1M tokens puede procesar informes, expedientes o bases de código extensas en una sola pasada.
- Procesamiento de documentos escaneados: al aceptar imagen y texto, puede extraer y razonar sobre contenido de capturas, páginas maquetadas o formularios.
- Despliegue en hardware de gama alta de consumo: la conversión EXL3 a 4,1 bpw reduce el peso para ejecutarse en GPUs con suficiente VRAM mediante motores EXL3 compatibles con Inkling-2-Mini 1.6.8+.
- Prototipado de asistentes multimodales: conversaciones multi-turno con imágenes en entornos de investigación, sin depender de API (el modelo base solo se distribuye como pesos abiertos).
- Experimentos de ajuste fino: el modelo base admite post-entrenamiento con Miles y SkyRL, útil para estudiar el efecto del ajuste sobre modelos con capas recurrente compartidas.
- Evaluación comparativa de cuantizaciones: comparar la conversión EXL3 frente al checkpoint nativo NVFP4/MXFP8 para medir la pérdida de calidad en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base requiere al menos 32 GB de GPU o memoria unificada: 1x NVIDIA DGX Spark, 1x GPU NVIDIA con 32 GB o más (RTX 5090, RTX PRO 6000 Blackwell) o un Mac con Apple silicon y 32 GB o más de memoria unificada (por ejemplo, Mac mini).
- Esta conversión EXL3 ocupa 14,9 GB de repositorio, por lo que el requisito de memoria es inferior al del checkpoint nativo de ~20 GB; no se especifica en la información disponible el mínimo exacto para EXL3.
- Despliegue compatible: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp (GGUF cuantizado), Llama App, Ollama y Exo Labs en Apple silicon.
- Para esta conversión concreta se requiere un motor EXL3 que soporte Inkling-2-Mini (1.6.8+).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d24-varloop-exl3 (esta ficha) | 26,4B totales / 3,4B activos (base); checkpoint de 7,43B | 1M | Texto + imagen | Apache 2.0 | Pesos en Hugging Face, cuantización EXL3 |
| thinkingmachines/TML-d24-varloop-research | 26,4B totales / 3,4B activos | 1M | Texto + imagen | Apache 2.0 | Pesos nativos NVFP4/MXFP8 (~20 GB) |
| Inkling 2 Mini | No disponible en la información proporcionada | No disponible | Texto + imagen | No disponible | Pesos abiertos |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo describe como modelo para investigación sobre modelos looped, no como producto listo para producción.
- El rendimiento con números de pasadas distintos de 3 puede ser inferior al de un modelo entrenado específicamente para ese número, porque las 3 pasadas dominaron el post-entrenamiento.
- La conversión EXL3 fija `varloop` a False y no permite cambiar el número de pasadas por petición; solo mediante config.json.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al entrenarse con datos de internet, cabe esperar sesgos propios de esas fuentes.
- Idiomas: el soporte principal es inglés; el multilingüe es general y no se detalla su calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base remite a la política de uso aceptable de Thinking Machines Lab, que conviene revisar.
- El repositorio de la conversión tiene muy poca adopción (45 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validación comunitaria del resultado de la cuantización.
- Requiere motores EXL3 específicos (1.6.8+) y una configuración de MTP concreta; una configuración incorrecta puede impedir la carga.

## Enlaces

- Conversión EXL3: https://huggingface.co/lodrick-the-lafted/d24-varloop-exl3
- Modelo base: https://huggingface.co/thinkingmachines/tml-d24-varloop-research
- Blog de Inkling 2 Mini en Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
