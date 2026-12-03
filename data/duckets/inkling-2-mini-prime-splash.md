# Duckets/Inkling-2-Mini-Prime-Splash

## Resumen

Inkling-2-Mini-Prime-Splash es una compilación en formato MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, con el adaptador LoRA "Prime" de nokeepai fusionado en los pesos. El modelo base emplea la arquitectura `inkling2_loop`, con 26.388.641.280 parámetros totales (unos 26B) y aproximadamente 5.4B parámetros activos, lo que lo sitúa en la categoría de modelos dispersos (MoE) de gran tamaño con contexto de hasta 1M de tokens y capacidad de visión. El propósito del LoRA Prime es corregir el comportamiento de sobre-razonamiento y bucles de pensamiento ("doom-loop") del modelo base, entrenado únicamente con tareas inocuas como depuración, matemáticas, escritura y preguntas cotidianas.

Esta variante concreta, publicada por Duckets, está empaquetada para su uso directo en Splash (versión ≥ 1.3.1) y en el motor MLX de LM Studio, con cuantización de 4 bits NVFP4 (grupo de 16) y capas 20–23 de expertos en MXFP8. El repositorio ocupa 17,3 GB y contiene 1.449 claves de pesos (422 de visión, 0 de MTP, ya que el módulo MTP se ha eliminado para que Splash empareje su propio borrador DFlash2). La licencia es Apache-2.0, heredada del modelo fuente, y el idioma declarado es únicamente inglés.

La relevancia actual de esta ficha radica en que combina tres piezas: un modelo base de 26B con contexto de 1M y visión, un ajuste correctivo que reduce el pensamiento excesivo, y un empaquetado MLX listo para equipos Apple Silicon. No obstante, conviene señalar que el modelo no está pensado para uso comercial en producción sin validación adicional, y que la información pública disponible sobre benchmarks es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (modelo base Thinking Machines Inkling-2-Mini), con visión y mezcla de expertos |
| Parametros totales | 26.388.641.280 (~26B) |
| Parametros activos | ~5.4B (según model card) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | 4 bits NVFP4, grupo de 16 (5.236 bits por peso); capas 20–23 de expertos en MXFP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), diseño compatible con Splash y LM Studio; incluye `splash-prep.json` y `merged.merge_report.json` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines, utiliza la arquitectura propietaria `inkling2_loop`, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 5.4B activos, con soporte de visión y una ventana de contexto de 1M tokens. Sobre esta base, nokeepai entrenó un LoRA de rango 32 y alpha 32 aplicado a todas las capas lineales, con el objetivo de corregir el exceso de razonamiento y los bucles de pensamiento del modelo original; el entrenamiento se realizó exclusivamente con tareas consideradas inocuas (depuración, matemáticas, escritura y preguntas cotidianas).

La fusión del adaptador se realizó con el script `merge_adapter.py` del propio autor del LoRA, usando `--parts attn_experts --rounding stochastic --seed 42 --expert-scales keep`: la atención se fusionó en BF16 y los expertos se de-cuantizaron, se les añadió el delta y se recodificaron sobre las escalas NVFP4/MXFP8 originales con redondeo estocástico. La fidelidad de la fusión reportada es de 0.944 para expertos NVFP4 y 0.998 para expertos MXFP8; el proceso reescribió 240 tensores y verificó byte a byte 1.004 tensores sin tocar. Posteriormente, la conversión a MLX se hizo con `mlx_vlm 0.8.1 convert -q --q-mode nvfp4 --q-group-size 16`, eliminando el módulo MTP (`mtp_config` y `mtp.safetensors`) para dejar que Splash empareje su propio borrador DFlash2 (`incoai/Inkling-2-Mini-DFlash2`). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de pensamiento ("thinking trace") que el LoRA Prime busca acortar y hacer terminar correctamente.
- Capacidad de visión: procesa imágenes junto con texto (pipeline `image-text-to-text`); el autor verificó la identificación de una imagen de color rojo sólido con la respuesta "red".
- Razonamiento matemático básico verificado: 17 × 23 = 391 y √169 = 13 en la batería de pruebas del autor.
- Conversación multi-turno (etiqueta `conversational`).
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.
- No se documenta explícitamente soporte de agentes o razonamiento multi-paso orquestado más allá del modo de pensamiento.
- Capacidades multilingües limitadas al inglés según la model card.
- Integración con Splash (CLI `splash serve`) y con el motor MLX de LM Studio, con emparejamiento automático del borrador DFlash2 para decodificación especulativa.

## Casos de uso

- Asistente de depuración de código en local: el modelo puede recibir fragmentos de código y trazas de error y proponer correcciones, aprovechando que el LoRA Prime se entrenó específicamente con tareas de depuración y que el contexto de 1M tokens permite incluir ficheros completos o logs extensos.
- Resolución de problemas matemáticos paso a paso: adecuado para ejercicios de aritmética y álgebra con trazas de razonamiento acotadas, gracias al modo de pensamiento y a la corrección del sobre-razonamiento introducida por Prime.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para etiquetar, describir o responder preguntas sobre imágenes en flujos de trabajo locales sobre Apple Silicon.
- Escritura asistida y generación de documentación técnica: el adaptador se entrenó con tareas de escritura, por lo que puede redactar borradores, resúmenes y explicaciones en inglés con trazas de pensamiento cortas.
- Prototipado de asistentes conversacionales en LM Studio: al cargarse directamente como carpeta en el directorio de modelos y seleccionar el runtime Splash o el motor MLX, sirve para experimentar con conversaciones multi-turno sin infraestructura de servidor.
- Investigación sobre mitigación de bucles de razonamiento: este checkpoint es un caso de estudio útil para comparar el comportamiento del modelo base frente a la versión con el LoRA Prime, midiendo la longitud de las trazas de pensamiento y la tasa de terminación.
- Despliegue en estaciones de trabajo Apple Silicon: con 17,3 GB de pesos en 4 bits, puede ejecutarse en equipos con memoria unificada suficiente (el autor lo verificó en un M5 Max de 128 GB) para tareas de inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta verificaciones cualitativas en un M5 Max de 128 GB: 17 × 23 = 391, √169 = 13 y la identificación de una imagen roja sólida como "red", cada una con una traza de pensamiento corta y terminante a temperatura 0.6. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos en 4 bits NVFP4 ocupan 17,3 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más el espacio para el contexto y el borrador DFlash2.
- GPU recomendadas: no se especifican GPU dedicadas; el autor verificó el funcionamiento en un Apple M5 Max con 128 GB de memoria unificada.
- Compatibilidad con GPU de consumo: no se documenta; el formato MLX está orientado a Apple Silicon, por lo que no es directamente utilizable en GPU NVIDIA o AMD sin conversión adicional.
- Opciones de despliegue: Splash (versión ≥ 1.3.1) mediante `splash serve --model Duckets/Inkling-2-Mini-Prime-Splash`, y LM Studio con el runtime Splash o el motor MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados: temperatura 0.6, top_p 1.0, esfuerzo de razonamiento 0.9 y un límite de 4096 tokens de pensamiento; no ejecutar en modo greedy (temperatura 0), ya que la familia puede entrar en bucle en el pensamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-Splash (este) | ~26B totales / ~5.4B activos | 1M | Apache-2.0 | Hugging Face, formato MLX | Con LoRA Prime fusionado, visión, empaquetado para Splash/LM Studio |
| thinkingmachines/Inkling-2-Mini | ~26B totales / ~5.4B activos | 1M | No disponible en la información | Hugging Face | Modelo base sin el LoRA Prime; según el autor, rumia mucho más en las mismas peticiones |
| nokeepai/Inkling-2-Mini-Prime-LoRA | Adaptador LoRA (rango 32) | No aplica | No disponible en la información | Hugging Face | Adaptador suelto, no fusionado; requiere aplicar sobre el modelo base |
| Duckets/Inkling-2-Mini-Unbound-Splash | ~26B totales / ~5.4B activos | 1M | Apache-2.0 (según el autor) | Hugging Face | Variante sin censura del mismo empaquetado, mencionada en la model card |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de bucles de pensamiento: la propia model card advierte que la familia puede entrar en bucle en el modo de pensamiento con temperatura 0; se recomienda temperatura 0.6 y un límite de 4096 tokens de pensamiento.
- El LoRA Prime se entrenó solo con tareas inocuas, por lo que su efecto correctivo puede no generalizar a dominios especializados o de alto riesgo.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base cuyos términos no se detallan en la información disponible, conviene verificar la licencia del modelo fuente antes de un despliegue comercial.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni soporte documentado para vLLM, TGI o llama.cpp.
- El módulo MTP se ha eliminado deliberadamente, por lo que la decodificación especulativa depende del borrador DFlash2 emparejado por Splash.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad del modelo fusionado.
- El modelo tiene solo 612 descargas y 1 like en el momento de la ficha, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/Inkling-2-Mini-Prime-Splash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Variante sin censura: `Duckets/Inkling-2-Mini-Unbound-Splash` (referenciada en la model card, sin URL directa en la información disponible)
- Borrador DFlash2: `incoai/Inkling-2-Mini-DFlash2` (referenciado en la model card, sin URL directa en la información disponible)
- Splash (Inco AI): referenciado en la model card, sin URL directa en la información disponible
