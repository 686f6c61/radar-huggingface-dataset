# exa-quants/Stylus-4B-oQ5e

## Resumen

Stylus-4B-oQ5e es una cuantización de 5 bits del modelo Stylus-4B, desarrollado por exalandru y distribuido en formato MLX por exa-quants. Stylus-4B es un modelo de 4.000 millones de parámetros especializado en reescritura de prompts: recibe una idea en lenguaje natural (en cualquier idioma) y la transforma en el prompt que espera un modelo generativo concreto, ya sea de imagen, vídeo, audio o música. El modelo base pertenece a la familia arquitectónica gemma4 y se distribuye bajo licencia Apache 2.0.

La relevancia de esta versión concreta radica en su cuantización oQ5e (5 bits por peso, 4.801 bits/weight según la tabla del autor), que reduce el tamaño del repositorio a 5,4 GB y permite ejecutar el modelo en portátiles con Apple Silicon mediante MLX. El modelo está integrado como rewriter de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer, y cubre 34 modelos objetivo distintos con reglas de formato propias para cada uno.

El modelo está diseñado para una tarea muy acotada: devolver únicamente el prompt final, sin preámbulo, explicación ni advertencias. El modo de razonamiento (thinking) está desactivado en la plantilla de chat, por lo que el modelo responde de forma directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Familia gemma4 (transformer; detalles específicos no disponibles) |
| Parámetros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ5e (5 bits, 4.801 bits por peso); existe también oQ4e (4.801 bits/weight, 4.48 GB) |
| Idiomas soportados | No disponibles (la model card indica que acepta entrada en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Stylus-4B se basa en la arquitectura gemma4, según las etiquetas del repositorio. La información disponible no detalla el número de capas, dimensiones de atención, mecanismos de atención lineal ni la composición del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF o DPO.

La innovación principal del modelo no es arquitectónica sino funcional: está entrenado específicamente como rewriter de prompts para 34 modelos objetivo de generación (imagen, vídeo, canción y música), cada uno con su propio formato de salida (párrafo descriptivo, lista de etiquetas, caption estructurado o JSON). La cuantización oQ5e aplicada por exa-quants es una técnica de cuantización de 5 bits orientada a Apple Silicon que reduce el peso a 4.801 bits por parámetro manteniendo el formato safetensors compatible con MLX.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de generación de imagen, vídeo, audio y música, con reglas de formato específicas por modelo.
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo destino.
- Salida limpia: únicamente el prompt, sin preámbulo, explicación ni advertencias.
- Soporte de formatos de salida variados: párrafo descriptivo, lista de etiquetas, caption estructurado y JSON.
- Modo conversacional: si se pregunta sin línea `Target:`, el modelo responde preguntas sobre sí mismo y sobre la Quantum Suite.
- Modo de razonamiento desactivado en la plantilla de chat (no es activable desde el cliente).
- No escribe parámetros de generación (aspect ratio, duración, semilla) dentro del prompt: esos parámetros se pasan directamente al modelo destino.
- Integración con las aplicaciones Quantum Image Studio y Quantum Music Composer como rewriter de prompts.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea en cualquier idioma y Stylus devuelve un párrafo descriptivo o una lista de etiquetas lista para pegar en el modelo de imagen destino, con el nivel de detalle que ese modelo espera.
- Generación de prompts para modelos de vídeo: con la línea `Target: ltx, 5 s`, el modelo produce un prompt de vídeo con la estructura y duración esperadas por el modelo destino, sin incluir parámetros de generación en el texto.
- Producción musical y de canciones: Stylus genera prompts para modelos de música y canción con el formato específico de cada uno, con un presupuesto de tokens recomendado de 1.400.
- Integración en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como rewriter integrado, descargándolo directamente desde la hoja de modelos de la aplicación.
- Flujos de trabajo con API compatible con OpenAI: se puede desplegar en oMLX o cualquier servidor con API OpenAI-compatible y consumirlo desde Python con el SDK de OpenAI, lo que facilita integrarlo en pipelines existentes.
- Generación de captions estructurados y JSON: para modelos destino que requieren metadatos estructurados, Stylus produce JSON con un presupuesto de tokens de 1.800.
- Ejecución local en portátiles Apple Silicon: con 5,4 GB de repositorio y cuantización de 5 bits, el modelo se ejecuta en un portátil mediante MLX sin necesidad de GPU dedicada.
- Asistencia conversacional sobre la Quantum Suite: sin línea `Target:`, el modelo responde preguntas sobre sí mismo y sobre el ecosistema Quantum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 5,4 GB en cuantización oQ5e (4.801 bits por peso), por lo que la memoria necesaria para cargar los pesos ronda esa cifra más el overhead de inferencia.
- GPU recomendadas: Apple Silicon (el formato MLX está orientado a chips de Apple); no se especifican modelos concretos de GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente (el modelo está pensado para ejecutarse en un portátil, según la model card).
- Opciones de despliegue: MLX (mlx-lm), oMLX, o cualquier servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Presupuesto de tokens recomendado por tipo de salida: 700 para prosa de imagen y etiquetas, 1.800 para objetivos JSON, 1.100 para vídeo, 1.400 para música y canciones.
- Muestreo recomendado: temperatura 0.2, top_p 0.95, top_k 64 (valores por defecto en `generation_config.json`); temperatura 0 para salida determinista; penalización de repetición de 1.1 sobre los últimos 64 tokens solo para el objetivo `anima`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-oQ5e | 4B (no verificado) | No disponible | Apache 2.0 | safetensors (MLX) | Hugging Face (exa-quants) |
| Stylus-4B-oQ4e | 4B (no verificado) | No disponible | Apache 2.0 | safetensors (MLX) | Hugging Face (exa-quants), 4.48 GB |
| Stylus-4B (base) | 4B (no verificado) | No disponible | Apache 2.0 | No disponible | Hugging Face (exalandru) |

No se dispone de información sobre modelos comparables de otras familias especializados en reescritura de prompts.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la model card advierte que con la temperatura por defecto de chat (1.0) el modelo empieza a inventar detalles; se recomienda temperatura 0.2 o 0.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo acepta entrada en cualquier idioma pero no se especifica la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- El modo de razonamiento está desactivado en la plantilla de chat y no puede activarse desde el cliente.
- Stylus no escribe parámetros de generación (aspect ratio, duración, semilla) en el prompt; deben pasarse al modelo destino por separado.
- El recuento de parámetros de 4B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Para el objetivo `anima` es necesario aplicar una penalización de repetición de 1.1 sobre los últimos 64 tokens.
- El formato MLX está orientado a Apple Silicon; en otras plataformas requiere un servidor compatible con API OpenAI o conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ5e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Cuantización oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del proyecto: https://exalandru.com/stylus-4b
