# Eureka-COM/GlimmerMosaic

## Resumen

GlimmerMosaic es un proyecto de investigación publicado por Eureka-COM sobre cómo los modelos utilizan texto anterior dentro de su contexto. El repositorio no contiene un modelo entrenado nuevo: incluye los pesos originales en BF16 de Muse Glimmer 1.5-30B (desarrollado por Meta Superintelligence Labs) junto con conversiones GGUF, y documenta un estudio de recuperación de información en documentos largos mediante código de inferencia personalizado y privado.

La relevancia del proyecto es metodológica más que de modelo: el autor evalúa si gestionar y releer extractos seleccionados del contexto previo mejora la precisión en tareas de inspección de documentos largos, sin modificar los pesos. El modelo base tiene 30.000 millones de parámetros según su nombre, y los pesos ocupan 59,58 GB en BF16, cifra coherente con ese tamaño.

La ficha siguiente describe el paquete tal como está publicado. Dado que el autor indica explícitamente que no se realizó entrenamiento adicional y que el código de inferencia del estudio es privado, los datos de arquitectura, entrenamiento y benchmarks del modelo subyacente no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Muse Glimmer 1.5-30B) |
| Parámetros totales | no disponible de forma verificada; el nombre del modelo base indica 30B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como especificación oficial; el estudio evalúa tareas de hasta 2.000.000 de tokens con código personalizado |
| Tipos de cuantización | BF16 y cinco versiones cuantizadas en GGUF para llama.cpp (13,68–55,73 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con política de uso adicional (USAGE_POLICY.md) |
| Formato de pesos | safetensors (BF16, 21 archivos) y GGUF |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna de Muse Glimmer 1.5-30B en el material proporcionado: no se especifica si es un transformer denso, MoE o híbrido. El autor confirma que no se realizó ningún entrenamiento adicional: los 1.436 tensores cargados por el programa de evaluación se compararon byte a byte con la publicación de Meta y coincidieron todos. El repositorio incluye los 21 archivos originales en BF16, que ocupan 59,58 GB.

La innovación del proyecto reside en el código de inferencia del estudio, no en los pesos. Durante la inferencia, el código gestiona el contexto anterior de forma distinta y relee extractos seleccionados antes de responder; las seis configuraciones evaluadas funcionaron sin memoria asociativa. La línea base conservaba hasta 1.024 extractos. El código de inferencia es privado, por lo que las predicciones publicadas no son reproducibles a partir de los datos del repositorio.

## Capacidades

- No hay descripción de capacidades del modelo base en la información proporcionada.
- El estudio documenta recuperación de información en documentos largos (tareas sintéticas en inglés de 131.072 tokens y de 2.000.000 de tokens).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: el estudio explora relectura selectiva de extractos mediante código de inferencia propio, no incluido en las descargas.

## Casos de uso

- Evaluación de estrategias de memoria externa para contexto largo: investigadores que quieran reproducir o contrastar el diseño experimental (almacenamiento de extractos y reglas de selección) partiendo de los pesos BF16 sin modificar.
- Referencia de línea base para modelos de 30B en BF16: el paquete permite disponer de los pesos originales de Muse Glimmer 1.5-30B con una licencia Apache 2.0 documentada.
- Despliegue en local con llama.cpp: las cinco cuantizaciones GGUF (13,68–55,73 GB) permiten ejecutar el modelo en entornos con memoria limitada usando el ecosistema llama.cpp.
- Investigación sobre recuperación en documentos muy largos: las tareas sintéticas de 131.072 y 2.000.000 de tokens sirven como banco de pruebas reproducible a nivel de predicciones (11.264 predicciones publicadas).
- Auditoría de reproducibilidad: la verificación byte a byte de 1.436 tensores frente a la publicación de Meta es un procedimiento reutilizable para validar espejos de pesos.
- Estudio de reglas de selección de extractos: comparar el efecto de aumentar de 1.024 a 4.096 extractos frente a añadir una regla de selección revisada, como hace el autor.

## Benchmarks y rendimiento

No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada. Los únicos resultados son los del estudio propio del autor con código de inferencia privado y tareas sintéticas en inglés, por lo que no establecen una mejora sobre el modelo original:

| Configuración | Tarea (131.072 tokens) | Aciertos |
|---|---|---|
| Línea base, hasta 1.024 extractos | Inspección de documentos largos | 60 / 256 |
| 4.096 extractos | Inspección de documentos largos | 119 / 256 |
| 4.096 extractos con regla de selección revisada | Inspección de documentos largos | 120 / 256 |
| Configuración final | Tarea meteorológica de 2.000.000 de tokens | 512 / 512 |

El autor advierte de que no ejecutó inferencia estándar en las mismas tareas, de que la regla de selección se revisó tras observar resultados sobre las mismas preguntas y de que las tareas sintéticas no demuestran rendimiento en preguntas no vistas ni en documentos reales.

## Requisitos de hardware

- BF16: 59,58 GB de pesos; se requiere una GPU con al menos ~64 GB de VRAM (A100 80 GB, H100 80 GB) o descarga en CPU con memoria RAM suficiente.
- GGUF: cinco cuantizaciones entre 13,68 GB y 55,73 GB; las versiones más pequeñas pueden caber en GPU de consumo con 16–24 GB (por ejemplo, RTX 4090) según la cuantización elegida.
- Despliegue: llama.cpp para los archivos GGUF; para BF16, seguir la guía de configuración de Meta (GETTING_STARTED.md del modelo base). No se indican otros motores (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlimmerMosaic (pesos de Muse Glimmer 1.5-30B) | 30B según nombre del base (sin verificar) | no disponible | Solo estudio propio (60–120/256 en tarea de 131k tokens) | Apache 2.0 + política de uso | Hugging Face (BF16 y GGUF) |
| Muse Glimmer 1.5-30B | 30B según nombre | no disponible | No disponible | Según publicación de Meta | Hugging Face |
| Otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- El paquete no incluye el sistema de almacenamiento y relectura de texto del estudio; ni BF16 ni GGUF lo incorporan.
- El código de inferencia es privado: las predicciones publicadas no pueden reproducirse.
- Los resultados del estudio no comparan contra inferencia estándar del modelo original y se obtuvieron con reglas ajustadas tras ver los resultados sobre las mismas preguntas.
- Las tareas de evaluación son sintéticas y en inglés; no demuestran rendimiento en documentos reales ni en otros idiomas.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 27 de diciembre de 2026: es un proyecto reciente y sin validación externa.
- Licencia Apache 2.0, pero con política de uso adicional que debe revisarse antes de uso comercial.
- Sesgos y riesgo de alucinación del modelo base: no disponible en la información proporcionada.

## Enlaces

- Repositorio principal: https://huggingface.co/Eureka-COM/GlimmerMosaic
- Descarga BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16
- Descarga GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de configuración de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- README en japonés: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/README_ja.md
- Licencia: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/LICENSE
- Política de uso: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/USAGE_POLICY.md
- Directorio BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic/tree/main/bf16
- Dataset de evaluación: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval
- Predicciones: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/viewer/predictions/test
- Resumen de resultados: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/viewer/summary/test
- Gráfico de precisión: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/resolve/main/reports/recall-en.png
- Resultados en Excel: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/resolve/main/reports/GlimmerMosaic-results-en.xlsx?download=true
