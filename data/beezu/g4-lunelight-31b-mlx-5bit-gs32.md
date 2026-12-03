# beezu/G4-LuneLight-31B-mlx-5bit-gs32

## Resumen

G4-LuneLight-31B-mlx-5bit-gs32 es una cuantización en formato MLX de 5 bits del modelo zerofata/G4-LuneLight-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parámetros construido sobre la arquitectura Gemma 4 (según la etiqueta `gemma4`). Lo publica el usuario beezu en Hugging Face y está pensado específicamente para su ejecución en hardware Apple Silicon mediante la librería MLX, no para GPUs NVIDIA o despliegues en servidores tradicionales.

El modelo resuelve el problema de ejecutar un modelo de 31B en memoria unificada de equipos Mac con una huella reducida: el repositorio ocupa 26,9 GB gracias a la cuantización de 5 bits con tamaño de grupo 32 (gs32), frente a los aproximadamente 61 GB que ocuparía en precisión bf16. La conversión se realizó con mlx-lm 0.32.2 a partir del modelo base original.

Es relevante para desarrolladores que trabajan en entornos Apple y quieren probar un modelo conversacional de gran tamaño sin infraestructura de GPU dedicada. La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, la información pública disponible es muy escasa: la model card original está dominada por estilos CSS y no documenta datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `gemma4`; detalles no disponibles) |
| Parametros totales | 30.697.345.280 (aprox. 30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, group size 32 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 26,9 GB |

## Arquitectura y entrenamiento

La etiqueta `gemma4` sugiere que el modelo base deriva de la familia Gemma 4 de Google, aunque la model card no confirma oficialmente el linaje ni detalla la arquitectura interna (número de capas, atención, dimensiones ocultas). El modelo original es zerofata/G4-LuneLight-31B, presumiblemente un ajuste fino o derivado de Gemma 4 con 31B de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La única innovación técnica documentada es la propia cuantización: beezu convirtió el modelo a MLX con mlx-lm 0.32.2 usando cuantización de 5 bits y group size de 32. Un group size más pequeño (32 frente al 64 habitual) suele mejorar la fidelidad de la cuantización a costa de un ligero aumento del tamaño, lo que explica el equilibrio entre los 26,9 GB del repositorio y la calidad esperada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución nativa en Apple Silicon mediante MLX, con aceleración en GPU y memoria unificada.
- Capacidades de razonamiento y código: no confirmadas explícitamente en la información disponible, pero plausibles dado el tamaño de 31B; no hay documentación que lo verifique.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Mac Studio o MacBook Pro de gama alta puede cargar el modelo en MLX y probar un asistente conversacional de 31B sin depender de la nube, aprovechando la memoria unificada.
- Investigación de cuantizaciones: sirve para comparar la calidad de la cuantización de 5 bits con gs32 frente a otras configuraciones (4 bits, 6 bits, gs64) sobre el mismo modelo base, midiendo la degradación en tareas concretas.
- Generación de texto asistida en flujos de trabajo de escritorio: integrable en aplicaciones macOS mediante MLX para resúmenes, redacción o reescritura, siempre que se validen los idiomas soportados.
- Evaluación de modelos derivados de Gemma 4: útil para investigadores que quieran inspeccionar el comportamiento de un ajuste fino de la comunidad (zerofata) antes de comprometerse con el modelo completo en bf16.
- Experimentación con pipelines de generación conversacional: al estar etiquetado como `conversational`, puede usarse para construir demos de chatbots locales en entornos Apple.
- Base para fine-tuning posterior en MLX: el formato y la licencia Apache 2.0 permiten adaptar los pesos a dominios específicos en hardware Apple, aunque requeriría verificar el soporte de entrenamiento en MLX para esta arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se documentan latencias o throughput medidos.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,9 GB en pesos de 5 bits; para inferencia hay que sumar la caché KV y el overhead de MLX, por lo que se recomienda al menos 32 GB de memoria unificada, y 36-48 GB para contextos largos.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (M2 Max/Ultra, M3 Max/Ultra, M4 Max/Ultra). No es compatible de forma nativa con CUDA (A100, H100, RTX 4090) sin reconversión a otro formato.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada; en GPUs de consumo NVIDIA no se puede cargar directamente el formato MLX.
- Opciones de despliegue: mlx-lm (librería nativa), y potencialmente herramientas que envuelvan MLX; no está pensado para vLLM, TGI o llama.cpp en su formato actual (habría que reconvertir a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-31B-mlx-5bit-gs32 | 30,7B | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-31B (base) | 31B aprox. | no disponible | safetensors (bf16/fp16 presumiblemente) | no disponible | Hugging Face |
| Gemma 3 27B (referencia de familia) | 27B | 128K (según documentación pública de Gemma 3) | safetensors, GGUF | Gemma license | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación con Gemma 3 27B es orientativa por proximidad de tamaño y familia, pero no se ha verificado que G4-LuneLight derive de ella.

## Limitaciones y advertencias

- Información muy escasa: la model card original está centrada en estilos CSS y no documenta entrenamiento, idiomas, contexto ni evaluación, lo que dificulta una adopción responsable en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; sin benchmarks publicados no se puede acotar su fiabilidad.
- Sesgos conocidos: no documentados; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos de género, idioma o dominio.
- Limitaciones de idioma: el campo de idiomas está vacío, por lo que no hay garantía de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base zerofata/G4-LuneLight-31B y la familia Gemma subyacente no impongan condiciones adicionales (la licencia Gemma original tiene términos propios de uso).
- Compatibilidad: el formato MLX limita el despliegue a hardware Apple; no es directamente usable en servidores CUDA sin reconversión.
- Cuantización de 5 bits: puede introducir degradación sutil en tareas de razonamiento o código frente al modelo en bf16; no hay mediciones publicadas de esa pérdida.
- Fecha de creación futura (2026-12-01): el repositorio tiene marcas temporales posteriores a la fecha actual, lo que puede indicar metadatos inconsistentes; conviene verificarlo antes de confiar en él.

## Enlaces

- Hugging Face (cuantización MLX): https://huggingface.co/beezu/G4-LuneLight-31B-mlx-5bit-gs32
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-31B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
