# kaansdcg/TML-d24-varloop-research-passes

## Resumen

TML-d24-varloop-research es un modelo multimodal de investigación desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se trata de la variante de bucle variable (variable-looped) de Inkling 2 Mini: mientras que este último ejecuta sus capas con bucle un número fijo de veces, en TML-d24-varloop-research el número de pasadas por las capas centrales puede elegirse en tiempo de inferencia sobre un único conjunto de pesos. Esta característica permite estudiar de forma más limpia cómo el cómputo adicional por bucle afecta a la computación interna del modelo y a sus capacidades globales.

La arquitectura es un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts disperso (8 de 128 expertos por token) y atención híbrida local/global. Las 12 capas centrales se ejecutan un número variable de veces con pesos compartidos, y el modelo fue entrenado con entre 1 y 5 pasadas. Cuenta con 26.4B parámetros totales y 3.4B activos en una pasada (hasta 7.4B con 5 pasadas), con una ventana de contexto de hasta 1M tokens y licencia Apache 2.0.

El repositorio es una copia no oficial creada por un tercero (kaansdcg) para ejecutar el modelo con más pasadas de bucle que las publicadas originalmente, añadiendo las ramas `passes-5` y `passes-8` que modifican `text_config.loop_config.num_passes` en `config.json`. Los pesos, el código y la licencia son idénticos al commit original. Es relevante ahora porque ofrece pesos abiertos para investigar modelos con bucles y permite comparar el efecto del cómputo recurrente sin cambiar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 24 capas con MoE disperso (8 de 128 expertos por token), atención híbrida local/global y 12 capas centrales con bucle variable de pesos compartidos; multimodal nativo con vision transformer |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B con 1 pasada; 5.4B con 3 pasadas; 7.4B con 5 pasadas (cada pasada adicional añade ~1.0B de parámetros activos efectivos por token) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (capas de expertos), MXFP8 (últimas cuatro capas) y BF16 (resto); checkpoint en precisión nativa mixta NVFP4/MXFP8; versiones GGUF cuantizadas disponibles vía llama.cpp y Unsloth |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB); GGUF cuantizado disponible |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas decoder-only. Las capas feed-forward son de tipo Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos. La atención combina capas locales y globales. La innovación central es el bucle variable: las 12 capas centrales se ejecutan un número de veces elegido en inferencia con pesos compartidos, y el modelo fue entrenado con entre 1 y 5 pasadas. Cada pasada adicional añade aproximadamente 1.0B de parámetros activos efectivos por token (3.4B a 1 pasada, 5.4B a 3 pasadas, 7.4B a 5 pasadas). La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, de terceros, generadas internamente o sintéticas/aumentadas. La curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y avanzar objetivos de seguridad. El modelo comparte el preentrenamiento y la primera fase de midtraining con Inkling 2 Mini. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con razonamiento y respuesta conversacional multi-turno.
- Comprensión de imágenes: entrada de imagen y texto procesados conjuntamente por el decoder.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos extensos y conversaciones largas.
- Soporte multilingüe general, con inglés como idioma principal.
- Ajuste del cómputo en inferencia mediante el número de pasadas por las capas con bucle (1 a 5 pasadas en entrenamiento; las ramas de la copia permiten 5 y 8).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigación sobre modelos con bucles: el modelo permite comparar, sobre un mismo conjunto de pesos, cómo el número de pasadas afecta a la computación interna y a las capacidades, gracias a que el bucle es configurable en inferencia.
- Análisis de documentos extensos: con 1M tokens de contexto, puede procesar informes, contratos o bases de código completas en una sola pasada sin fragmentación.
- Comprensión de documentos con imágenes: al aceptar imagen y texto conjuntamente, es adecuado para extraer información de capturas, gráficos o páginas escaneadas combinadas con texto.
- Asistentes conversacionales multi-turno: el pipeline image-text-to-text y la naturaleza conversacional permiten gestionar diálogos con historial largo.
- Evaluación comparativa de precisión numérica: al distribuirse en NVFP4/MXFP8 nativo, sirve para estudiar el impacto de formatos de baja precisión en modelos MoE.
- Prototipado en hardware de consumo: con un checkpoint de ~20 GB y requisitos de 32 GB de memoria, puede ejecutarse en una RTX 5090 o en Apple silicon con memoria unificada para experimentos locales.
- Post-entrenamiento e investigación de RL: la model card documenta compatibilidad con Miles y SkyRL para post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al menos 32 GB de memoria GPU o unificada para el checkpoint nativo de ~20 GB en NVFP4/MXFP8/BF16.
- GPU recomendadas: NVIDIA DGX Spark; GPU NVIDIA con 32 GB o más de VRAM, como GeForce RTX 5090 o RTX PRO 6000 Blackwell.
- Apple silicon: Mac con 32 GB o más de memoria unificada (por ejemplo, Mac mini).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y en Apple silicon de 32 GB o más; también existen versiones GGUF cuantizadas para llama.cpp y Unsloth.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, Ollama y Exo Labs en Apple silicon.
- Latencia y throughput: no disponibles.
- Post-entrenamiento: Miles y SkyRL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research | 26.4B totales, 3.4B activos (1 pasada) | 1M tokens | Variable (1-5 pasadas en entrenamiento) | Apache 2.0 | Pesos abiertos en Hugging Face |
| Inkling 2 Mini | No disponible en la información | No disponible | Fijo | No disponible | Pesos abiertos y recetas en vLLM/SGLang |
| TML-d24-varloop-research (copia passes-5/passes-8) | 26.4B totales | 1M tokens | 5 u 8 pasadas configuradas | Apache 2.0 | Copia no oficial en Hugging Face |

La comparativa principal es con Inkling 2 Mini, del que este modelo es la variante de bucle variable; la model card indica que comparten preentrenamiento y primera fase de midtraining, pero no proporciona sus especificaciones completas. No se dispone de datos de benchmarks para comparar el rendimiento.

## Limitaciones y advertencias

- Es un modelo de investigación: la model card lo presenta como soporte para estudiar modelos con bucles, no como un modelo orientado a producción.
- La copia es no oficial y no está afiliada ni respaldada por los autores originales; las ramas `passes-5` y `passes-8` modifican la configuración de pasadas más allá del rango de entrenamiento (1-5), por lo que el comportamiento con 8 pasadas no está validado.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación.
- Idiomas: el soporte multilingüe es general, con inglés como idioma principal; no hay evaluación por idioma.
- La model card no detalla sesgos conocidos ni restricciones específicas de uso comercial más allá de la licencia Apache 2.0.
- Existe una Política de Uso Aceptable del modelo enlazada por el autor original.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.
- El recuento de parámetros no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face (copia): https://huggingface.co/kaansdcg/TML-d24-varloop-research-passes
- Hugging Face (original): https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/thinkingmachines/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
