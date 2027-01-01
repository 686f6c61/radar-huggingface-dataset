# mradermacher/Radiant-Dawn-V2-26B-A4B-GGUF

## Resumen

Radiant-Dawn-V2-26B-A4B-GGUF es una colección de cuantizaciones estáticas en formato GGUF generada por mradermacher a partir del modelo original Radiant-Dawn-V2-26B-A4B de Sorihon. El repositorio no contiene pesos en precisión completa sino múltiples archivos cuantizados en distintos niveles (de Q2_K a F16), pensados para su uso con motores de inferencia basados en GGUF como llama.cpp, Ollama o servidores compatibles con la API de endpoints.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token, aunque esta información procede de la nomenclatura y no está confirmada en la documentación del repositorio. Según los metadatos del Hub, el modelo tiene 25 971 339 550 parámetros, lo que encaja con la denominación 26B. El repositorio ocupa 26,7 GB y no declara licencia, idiomas ni pipeline.

Su relevancia reside en que permite ejecutar un modelo de tipo MoE de 26B en hardware con recursos limitados mediante cuantización, algo imposible con los pesos originales en precisión completa. No obstante, la model card es mínima y no aporta información sobre entrenamiento, capacidades o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura del modelo; no confirmada en la model card |
| Parametros totales | 25 971 339 550 |
| Parametros activos | Aproximadamente 4 000 millones, segun el sufijo A4B del nombre; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo original más allá de lo que sugiere su nombre: un modelo de mezcla de expertos con unos 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token. La model card del repositorio cuantizado se limita a indicar que son cuantizaciones estáticas del modelo Sorihon/Radiant-Dawn-V2-26B-A4B, con cuantización de tensores de salida activada (output_tensor_quantised: 1), versión 2 del proceso de cuantización y tipo de conversión hf.

Tampoco hay informacion sobre el volumen de datos de entrenamiento, la composición del dataset, si se aplicaron técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Todos estos datos figuran como no disponibles.

## Capacidades

- Generación de texto: el modelo es un modelo de lenguaje apto para completar y generar texto, aunque no se documentan capacidades especificas en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles. La etiqueta skip_mmproj: 1 indica que no se ha cuantizado un proyector multimodal, lo que sugiere ausencia de capacidades de visión en este paquete, pero no es concluyente.

## Casos de uso

- Inferencia local en equipos de escritorio: las cuantizaciones Q4_K_M y Q4_K_S permiten cargar un modelo de 26B con 4B activos en GPU de consumo mediante llama.cpp u Ollama, manteniendo un equilibrio razonable entre tamaño y calidad.
- Despliegue en servidores con memoria limitada: las variantes Q2_K y Q3_K permiten servir el modelo en entornos con VRAM o RAM reducida, a costa de una mayor degradación en la calidad de salida.
- Prototipado de aplicaciones de chat con API compatible: el repositorio incluye la etiqueta endpoints_compatible, lo que facilita integrar el modelo en herramientas que consumen la API de Hugging Face Inference Endpoints o servidores compatibles.
- Evaluación comparativa de cuantizaciones: disponer de 12 niveles de cuantización en un mismo repositorio permite medir la degradación de calidad frente al tamaño de archivo para este modelo concreto.
- Investigación sobre eficiencia de MoE: el modelo sirve como caso de estudio para analizar el comportamiento de arquitecturas MoE cuantizadas con distintos grados de compresión.
- Integración en pipelines sin GPU dedicada: al ser GGUF, puede ejecutarse en CPU con llama.cpp, lo que permite incorporar el modelo en entornos de CI/CD o servidores sin acelerador gráfico para tareas de generación no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: variable según cuantización. Como referencia, el repositorio completo ocupa 26,7 GB; las cuantizaciones Q4_K_M suelen rondar los 15-16 GB para un modelo de 26B, mientras que Q2_K puede situarse en torno a 10 GB. Estos valores son estimaciones basadas en el tamaño de los pesos y no están confirmados en la model card.
- GPU recomendadas: no disponible de forma oficial. Por tamaño de pesos, una RTX 4090 (24 GB) podría ejecutar cuantizaciones Q4 y superiores; GPU de datacenter como A100 o H100 permitirían las variantes de mayor precisión (Q8_0, F16).
- Cabe en GPU de consumo: probablemente sí en cuantizaciones Q4 o inferiores en tarjetas con 16-24 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y, potencialmente, endpoints compatibles con la API de Hugging Face (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo original ni sobre alternativas comparables verificadas en la información proporcionada. No obstante, se puede señalar lo siguiente:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Radiant-Dawn-V2-26B-A4B-GGUF | 25 971 339 550 | ~4 000 millones (según nombre) | no disponible | no disponible | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no evaluado ni documentado.
- Limitaciones de contexto e idioma: no se especifica longitud de contexto ni idiomas soportados, por lo que no se puede garantizar el comportamiento multilingüe.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo original (Sorihon/Radiant-Dawn-V2-26B-A4B) antes de cualquier despliegue en producción.
- Caveat de cuantización: las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad de salida; conviene validar el nivel elegido frente a tareas reales.
- Información mínima: la model card no aporta datos de entrenamiento, benchmarks ni capacidades, por lo que cualquier uso en producción requiere evaluación propia.
- Fecha de creación: el repositorio se creó el 1 de enero de 2027 y no registra descargas ni likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Radiant-Dawn-V2-26B-A4B-GGUF
- Modelo original: https://huggingface.co/Sorihon/Radiant-Dawn-V2-26B-A4B
