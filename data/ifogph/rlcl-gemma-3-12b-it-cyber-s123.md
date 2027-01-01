# ifogph/rlcl-gemma-3-12b-it-cyber-s123

## Resumen

`rlcl-gemma-3-12b-it-cyber-s123` es un ajuste fino (fine-tuning) de `google/gemma-3-12b-it` publicado por el usuario `ifogph` en Hugging Face. El modelo se ha entrenado sobre instrucciones de ciberseguridad (Trendyol instructions + SecEval) con semilla 123, y los adaptadores LoRA se han fusionado sobre los pesos base en bfloat16, de modo que se distribuye como un checkpoint completo de 12.187.325.040 parámetros listo para usar con `transformers`.

Su propósito declarado es la investigación del olvido catastrófico (catastrophic forgetting): el autor señala explícitamente que el modelo mejora en su tarea objetivo (puntuación de 0,752 a 0,875) a costa de degradar otras capacidades. La arquitectura subyacente es Gemma 3 de Google, un modelo multimodal de 12B con entrada image-text-to-text, licencia Gemma y formato safetensors. El repositorio ocupa 34,7 GB e incluye la carpeta `checkpoints/` con los adaptadores para reconstruir o continuar el entrenamiento, y `results/` con las puntuaciones si existen.

Es relevante ahora no por su rendimiento generalista, sino como artefacto reproducible de un estudio de compromiso entre especialización y retención de capacidades, con una receta de entrenamiento completamente documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 3 (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 12.187.325.040 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-12b-it`, un modelo de la familia Gemma 3 con pipeline `image-text-to-text`, es decir, acepta texto e imagen como entrada. Sobre esa base se aplico un ajuste fino con LoRA de rango 512 y alpha 1024, batch size 16, 1 epoca, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0,1. Los adaptadores se fusionaron posteriormente en los pesos base en bfloat16, por lo que el repo contiene un checkpoint unico equivalente al modelo completo.

El conjunto de entrenamiento combino instrucciones de ciberseguridad de Trendyol y el benchmark SecEval. Un detalle relevante de la receta: no se anadio el token de fin de turno a las respuestas de entrenamiento, lo que puede afectar a la generacion multi-turno. El autor documenta el commit de codigo `d089b3399db3d08f9508395144a883b4ece71135` y reporta una mejora en la puntuacion de la propia tarea de 0,752 a 0,875 tras el ajuste. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de imagenes junto con texto (pipeline `image-text-to-text`), heredado de Gemma 3.
- Respuesta a instrucciones relacionadas con ciberseguridad, tarea objetivo del ajuste fino.
- Integracion con `transformers`, `text-generation-inference` y endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible.

## Casos de uso

- Investigacion del olvido catastrofico: el modelo sirve como sujeto de experimentos que miden la degradacion de capacidades generales tras especializarse en ciberseguridad, gracias a que la receta LoRA y el commit de codigo estan documentados.
- Evaluacion de tecnicas de fusion de adaptadores: al publicarse los adaptadores en `checkpoints/` y los pesos fusionados, permite comparar el comportamiento antes y despues de la fusion (merge) en bfloat16.
- Clasificacion y respuesta a preguntas de seguridad informatica: entrenado con instrucciones de Trendyol y SecEval, puede usarse como baseline especializado en dominios de ciberseguridad.
- Reproduccion de experimentos academicos: la semilla 123 y los hiperparametros completos permiten replicar el ajuste y contrastar resultados.
- Prototipado de asistentes de seguridad: para demos internas donde se acepta que el modelo pierda rendimiento fuera de dominio.
- Estudio de efectos del token de fin de turno: la receta omite ese token, lo que convierte al modelo en un caso controlado para analizar su impacto en conversaciones multi-turno.
- Base para experimentos de adaptacion continua: los adaptadores permiten seguir entrenando sobre el dominio sin partir de cero.

## Benchmarks y rendimiento

El unico dato numerico publicado es la puntuacion en la tarea propia antes y despues del ajuste fino:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Puntuacion en la tarea propia (ciberseguridad) | 0,752 | 0,875 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 12.187.325.040 parametros ocupan aproximadamente 24,4 GB solo en pesos, por lo que se necesitan del orden de 28-30 GB contando cache KV y overhead; en cuantizacion de 8 bits rondaria 13-14 GB y en 4 bits unos 7-8 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16; una RTX 4090 (24 GB) resulta justa en bfloat16 y mas holgada con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta del repo) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-12b-it-cyber-s123 | 12,19B | No disponible | 0,875 en tarea propia (ciberseguridad) | Gemma Terms of Use | Hugging Face (ifogph) |
| google/gemma-3-12b-it | 12B (familia) | No disponible | No disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (google) |
| Otros ajustes de ciberseguridad sobre Gemma 3 12B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Olvido catastrofico declarado por el autor: el modelo mejora en su tarea objetivo y empeora en el resto de habilidades, por lo que no es adecuado como modelo generalista.
- No se anadio el token de fin de turno a las respuestas de entrenamiento, lo que puede causar problemas de parada o de formato en conversaciones multi-turno.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar la base Gemma 3, arrastra los sesgos de esa familia.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste sobre un modelo instruct de 12B, persiste el riesgo habitual, y la especializacion en seguridad puede aumentar la confianza en respuestas incorrectas del dominio.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Restricciones de licencia: sujeta a los Gemma Terms of Use (ai.google.dev/gemma/terms), que incluyen condiciones de uso aceptable y obligaciones de redistribucion; revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado el 2026-12-31: es un artefacto de investigacion sin validacion externa.
- El autor no publica la composicion exacta del dataset ni el numero de tokens de entrenamiento, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-12b-it-cyber-s123
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio de codigo (commit): d089b3399db3d08f9508395144a883b4ece71135 (no se proporciona URL)
