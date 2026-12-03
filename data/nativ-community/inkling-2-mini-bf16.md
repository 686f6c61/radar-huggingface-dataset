# nativ-community/Inkling-2-Mini-bf16

## Resumen

Inkling-2-Mini-bf16 es una exportación en formato MLX del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab. Se trata de un modelo de arquitectura MoE (mixture of experts) que acepta entrada de texto e imagen y produce salida de texto, con un total de 26.388.641.280 parámetros. Esta versión concreta, publicada por la comunidad nativ-community, reconstruye los pesos en BF16 a partir de la liberación nativa cuantizada del autor original (NVFP4/MXFP8), preservando los parámetros FP32 protegidos.

El modelo emplea una arquitectura singular con 24 capas físicas de decodificador que ejecutan 48 visitas a través de un bucle intermedio ("middle loop"), lo que lo distingue de los transformers convencionales. Incluye además un borrador especulativo DSpark empaquetado para decodificación especulativa, lo que permite acelerar la generación. La relevancia de esta exportación radica en que facilita la ejecución del modelo en hardware Apple Silicon mediante MLX, un ecosistema que de otro modo no tendría acceso a los pesos nativos.

La licencia Apache 2.0 y el soporte multimodal texto-imagen lo sitúan como una opción atractiva para investigación y despliegue en entornos locales con hardware Apple. No obstante, al ser una reconstrucción a partir de pesos cuantizados, no debe considerarse un checkpoint BF16 original previo a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle intermedio (inkling2_loop), 24 capas físicas de decodificador con 48 visitas |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta exportación); NVFP4/MXFP8 en la liberación nativa original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 11 shards, 52,778 GB; borrador DSpark de 0,636 GB |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura MoE con una innovación estructural denominada "middle loop": 24 capas físicas de decodificador que se ejecutan en 48 visitas, lo que implica que la información pasa dos veces por el bloque central. Las 72 proyecciones de expertos se almacenan en BF16 en esta exportación, mientras que el resto de tensores conservan sus valores nativos BF16/FP32. El modelo acepta entrada de texto e imagen y genera texto, e incluye un borrador especulativo DSpark para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no los detalla. La model card menciona un parámetro `reasoning_effort` que permite controlar el nivel de razonamiento, lo que sugiere que el modelo fue entrenado con algún modo de razonamiento configurable. La conversión a BF16 se realizó desconvolucionando los pesos NVFP4/MXFP8 nativos a una reconstrucción intermedia BF16, por lo que no se trata de un checkpoint original previo a la cuantización.

## Capacidades

- Generación de texto conversacional con soporte de razonamiento configurable mediante el parámetro `reasoning_effort`.
- Comprensión de imágenes: el modelo puede describir imágenes y responder preguntas sobre ellas (pipeline image-text-to-text).
- Razonamiento aritmético y matemático: la validación incluye la respuesta correcta a 17 × 19 = 323.
- Decodificación especulativa mediante el borrador DSpark empaquetado, que acelera la generación.
- Modo de razonamiento con etiquetas think: la model card advierte que el razonamiento puede aparecer incluso con `reasoning_effort="none"`, y recomienda preservar los tokens de mensaje para distinguir el razonamiento de la respuesta final.
- Soporte de plantilla de chat mediante `apply_chat_template` en MLX-VLM.
- No soporta entrada de audio en esta exportación.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede gestionar conversaciones de texto e imagen en hardware Apple Silicon mediante MLX, adecuado para prototipos de asistentes que necesiten entender capturas de pantalla o fotografías sin depender de la nube.
- Descripción y análisis de imágenes en investigación: investigadores pueden ejecutar el modelo localmente para tareas de image captioning y VQA, con la ventaja de la licencia Apache 2.0 y la ausencia de costes de API.
- Razonamiento aritmético y resolución de problemas: el modelo responde correctamente a operaciones como 17 × 19, lo que lo hace útil para asistentes educativos o herramientas de cálculo explicado, con el modo de razonamiento configurable.
- Aceleración de inferencia mediante decodificación especulativa: el borrador DSpark empaquetado permite integrar el modelo en pipelines donde la latencia de generación es crítica, como chat en tiempo real en estaciones de trabajo Apple.
- Evaluación comparativa de exportaciones MLX: desarrolladores que trabajen en el ecosistema MLX-VLM pueden usar este modelo como referencia para validar conversiones, cuantizaciones y técnicas de decodificación especulativa.
- Procesamiento de documentos con imágenes: el modelo puede recibir una imagen (por ejemplo, un diagrama o una tabla escaneada) y generar texto descriptivo o respuestas, útil en flujos de digitalización y accesibilidad.
- Prototipado de agentes multimodales: aunque no se documenta tool calling explícito, la combinación de entrada de imagen, razonamiento configurable y generación de texto permite construir agentes que interpretan entradas visuales y razonan sobre ellas en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones realizadas son de integridad de conversión y funcionalidad básica, no de precisión, contexto completo ni paridad numérica con el runtime original. Se validaron 1067 tensores sin cambios que coinciden exactamente en bytes, formas y dtypes con la referencia, incluyendo parámetros FP32 protegidos.

## Requisitos de hardware

- VRAM/espacio estimado: los pesos objetivo ocupan 52,778 GB en 11 shards, más 0,636 GB del borrador DSpark. Se necesita memoria adicional para inferencia y cachés.
- Hardware validado: Apple M5 Max con MLX-VLM 0.8.1, MLX 0.32.4 y Transformers 5.16.1.
- No cabe en GPUs de consumo convencionales con 24 GB o menos en BF16; requiere al menos ~53 GB de memoria unificada o VRAM solo para los pesos.
- En Apple Silicon, se necesita un equipo con memoria unificada de 64 GB o superior para acomodar pesos y cachés con margen.
- Opciones de despliegue: MLX-VLM (validado), con soporte de decodificación especulativa mediante el borrador DSpark. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta exportación.
- Latencia y throughput: no disponibles. La model card no proporciona cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (MoE multimodal de ~26B parámetros). El modelo base thinkingmachines/Inkling-2-Mini podría considerarse la referencia directa, pero no se dispone de sus especificaciones completas ni de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Esta exportación es una reconstrucción BF16 a partir de pesos nativos cuantizados (NVFP4/MXFP8); no es un checkpoint original previo a la cuantización. Los bits adicionales no restauran la precisión perdida en el origen y la recuantización puede añadir error.
- Las comprobaciones de validación son de integridad de conversión y funcionalidad básica, no de precisión, contexto completo ni paridad numérica con el runtime original.
- MLX-VLM utiliza activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, lo que puede provocar diferencias numéricas.
- El razonamiento puede aparecer incluso con `reasoning_effort="none"`; es necesario preservar los tokens de mensaje para distinguir el razonamiento de la respuesta final, ya que eliminar todos los tokens especiales los concatena.
- No soporta entrada de audio en esta exportación.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo.
- Aunque la licencia es Apache 2.0, se recomienda consultar la model card upstream y el archivo LICENSE para confirmar los términos aplicables al uso comercial.
- El tamaño de los pesos (52,778 GB) limita el despliegue a hardware con memoria unificada o VRAM elevada, lo que excluye la mayoría de GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-bf16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del código fuente: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Exportación en precisión nativa: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Implementación MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Archivos de validación: validation.json, conversion.json y checksums.json (incluidos en el repositorio del modelo)
