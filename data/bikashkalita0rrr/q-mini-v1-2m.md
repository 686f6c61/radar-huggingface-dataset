# bikashkalita0rrr/Q-mini-v1-2m

## Resumen

Q-mini-v1-2m es un modelo de lenguaje experimental de 1.887.644 parámetros desarrollado por Bikash Kalita (usuario `bikashkalita0rrr` en Hugging Face). Se presenta como un modelo "Add/Sub" con pesos cuantizados a 2 bits, construido desde cero, con una arquitectura de 4 capas, 2 expertos y sin mecanismo de atención. Su vocabulario es de 264 tokens mediante un tokenizador BPE a nivel de byte.

El modelo es relevante únicamente como ejercicio de investigación sobre cuantización extrema y arquitecturas alternativas a la atención, no como herramienta de producción. La propia model card documenta que el archivo `.qma` publicado no ha sido probado en inferencia y no puede cargarse con el código publicado, y que el checkpoint SFT que sí se probó obtuvo 0 respuestas coherentes de 15 preguntas en una prueba conversacional.

La ficha refleja fielmente el estado del arte del repositorio: un experimento reproducible de bajo coste computacional, con licencia Apache 2.0, pero sin capacidades funcionales demostradas de generación de texto útil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Add/Sub, 4 capas, 2 expertos, sin atención (kernel_size 7) |
| Parámetros totales | 1.887.644 (123 tensores, pesos maestros en float32) |
| Parámetros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | 2 bits, alfabeto de 5 símbolos (-1.5, -0.5, 0.0, 0.5, 1.5) con escala por tensor (mean\|w\| * 1.4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.qma` (formato binario propietario QMA5: magic QMA5, cabecera JSON, payload comprimido con zlib) y checkpoint `.pt` de PyTorch |
| Vocabulario | 264 (BPE a nivel de byte) |
| d_model | 128 |
| d_hidden | 448 |
| Tamaño del archivo empaquetado | 579.346 bytes (`qmini_2m_packed.qma`) |

## Arquitectura y entrenamiento

La arquitectura es un diseño "Add/Sub" sin atención, con 4 capas, dimensión de modelo 128, dimensión oculta 448, 2 expertos y un kernel de tamaño 7. El vocabulario es de 264 tokens con tokenizador BPE a nivel de byte. Los pesos se cuantizan a un alfabeto de 5 símbolos con una escala por tensor calculada como `mean|w| * 1.4`, según se define en `qmini_addsub/quantization.py` del repositorio de código fuente.

El checkpoint SFT (paso 2000) fue el utilizado en las pruebas de inferencia. El archivo `.qma` publicado corresponde a un run distinto (paso 12000, etapa `auto_liquid_c1`), con la misma arquitectura y configuración pero pesos diferentes. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la pérdida de entrenamiento disminuyó, pero la capacidad conversacional no mejoró en consecuencia.

## Capacidades

- Generación de texto: no funcional. La prueba de 15 preguntas conversacionales obtuvo 0 respuestas coherentes; todas las salidas son ensaladas de palabras incoherentes independientemente de la pregunta.
- Razonamiento: no demostrado.
- Código: no demostrado.
- Matemáticas: no demostrado; el modelo no puede contar del 1 al 10 según la propia model card.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible. El modelo no responde preguntas, no cuenta, no cuenta chistes ni historias, ni sigue instrucciones de formato.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como banco de pruebas para estudiar el efecto de un alfabeto de pesos de 5 símbolos con escala por tensor en modelos de menos de 2 millones de parámetros, comparando pérdida de entrenamiento frente a capacidad generativa real.
- Estudio de arquitecturas sin atención: permite analizar el comportamiento de diseños Add/Sub con kernel de tamaño 7 y 2 expertos como alternativa a la atención en modelos de juguete.
- Reproducibilidad de experimentos: el repositorio incluye notebooks de Colab, tests y scripts de verificación (`VERIFICATION_ARCHITECTURE.md`, `VERIFICATION_QMA.md`, `INFERENCE_TESTS.md`) que permiten reproducir el pipeline completo en CPU.
- Docencia sobre evaluación honesta de modelos: la model card documenta explícitamente el resultado 0/15 y la discrepancia entre checkpoint entrenado y archivo publicado, lo que lo convierte en un ejemplo didáctico de buenas prácticas de reporte.
- Desarrollo de decodificadores para el formato QMA5: el archivo `.qma` no puede cargarse con el código publicado, por lo que implementar un decodificador compatible es una tarea de ingeniería concreta pendiente.
- Pruebas de infraestructura de inferencia en CPU: el CLI de generación (`python -m qmini_addsub.generate`) funciona con torch solo en CPU, lo que permite validar pipelines de despliegue mínimos sin GPU.

No se recomienda su uso en atención al cliente, generación de código en producción, agentes, ni ninguna aplicación que requiera respuestas coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación es la prueba conversacional de 15 preguntas, con resultado 0/15 respuestas sensatas, ejecutada en Google Colab en CPU con decodificación greedy, temperatura 0, máximo 64 tokens y penalización de repetición 1.18. Ejemplos de salidas documentadas:

| Entrada | Salida |
|---|---|
| "Hi" | "The company of the subjective of the stream of the state of the" |
| "How are you?" | "The completion of the subs are a good of the state of the compan" |
| "Count from 1 to 10." | "The company of the subside of the stream of the state of the col" |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización, dado que el modelo tiene 1.887.644 parámetros y el archivo empaquetado ocupa 579.346 bytes.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU con PyTorch (requirements.txt indica torch solo para CPU).
- Cabe en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: el CLI propio del repositorio (`python -m qmini_addsub.generate`) con checkpoint `.pt` y tokenizador `tokenizer.json`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI. No se incluye runtime de inferencia solo entero; el repositorio es un modelo de referencia/entrenamiento en PyTorch.
- Latencia y throughput: no disponibles. La prueba se ejecutó en CPU en Google Colab con máximo 64 tokens nuevos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio referencia `lion36508/Q-mini-light-0.7M` como proyecto relacionado del que deriva la implementación Add/Sub, pero no se aportan datos de rendimiento de ese modelo para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Q-mini-v1-2m | 1.887.644 | 512 | Apache 2.0 | Publicado; `.qma` no cargable; 0/15 en prueba conversacional |
| Q-mini-light-0.7M | no disponible | no disponible | no disponible | Repositorio de código fuente relacionado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no puede responder preguntas, contar, contar chistes o historias, ni seguir instrucciones de formato. No debe usarse como chatbot.
- El archivo `qmini_2m_packed.qma` publicado no ha sido probado en inferencia y no puede cargarse con el código publicado: usa un formato binario QMA5 para el que no existe decodificador en `lion36508/Q-mini-light-0.7M`, y la función `load_addsub_export` del repositorio espera un formato ZIP diferente.
- El archivo `.qma` no almacena un hash de integridad, por lo que no es posible detectar corrupción desde el propio archivo.
- El archivo `.qma` corresponde a un run distinto (paso 12000, etapa `auto_liquid_c1`) del checkpoint SFT probado (paso 2000); misma arquitectura y configuración, pesos diferentes.
- No se incluye runtime de inferencia solo entero; el repositorio es un modelo de referencia en PyTorch.
- La prueba de 15 preguntas se ejecutó sobre el checkpoint `.pt` SFT, no sobre el archivo `.qma`.
- Riesgo de alucinación: máximo, dado que las salidas son incoherentes y no guardan relación con la entrada.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcional para ninguna tarea de producción.
- Idiomas soportados: no disponibles; el tokenizador BPE a nivel de byte tiene 264 tokens, lo que limita severamente la cobertura lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikashkalita0rrr/Q-mini-v1-2m
- Código fuente en GitHub: https://github.com/lion36508/Q-mini-light-0.7M
- Perfil del autor en GitHub: https://github.com/lion36508
- Repositorio relacionado: https://github.com/lion36508/Q-mini-light-0.7M (implementación `qmini_addsub/`, notebooks de Colab y tests)
