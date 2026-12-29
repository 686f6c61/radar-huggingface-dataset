# mradermacher/Monolith-30B-i1-GGUF

## Resumen

Monolith-30B-i1-GGUF es la colección de cuantizaciones en formato GGUF del modelo Monolith-30B, publicada por el usuario mradermacher a partir del modelo base albertogp/Monolith-30B. El repositorio ofrece variantes con cuantización ponderada mediante fichero imatrix (prefijo i1), pensadas para ejecutar un modelo de 30.000 millones de parámetros en hardware de consumo mediante llama.cpp y herramientas compatibles. La licencia es Apache 2.0 y el modelo está orientado a código, razonamiento y conversación en inglés.

El modelo base está etiquetado como modelo de visión (según la model card, los ficheros mmproj se distribuyen en el repositorio de cuantizaciones estáticas), y fue entrenado con técnicas QLoRA y Unsloth según las etiquetas del autor. La publicación es reciente (diciembre de 2026) y acumula 7.439 descargas, lo que indica un interés inmediato de la comunidad por disponer de versiones cuantizadas ejecutables localmente.

La relevancia de esta ficha radica en que permite evaluar rápidamente si alguna de las variantes cuantizadas (desde 6,6 GB en IQ1_S hasta 23,0 GB en Q6_K) encaja en el hardware disponible, con una horquilla de calidad y tamaño bien documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se etiqueta como transformer en la librería transformers; no se detalla en la información disponible) |
| Parametros totales | 30B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; fichero imatrix incluido |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Monolith-30B en la información proporcionada. Las etiquetas del repositorio indican que fue entrenado con QLoRA y Unsloth, y que el modelo está orientado a código, razonamiento y conversación. La model card del repositorio cuantizado no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El proceso de cuantización sí está documentado: mradermacher genera cuantizaciones ponderadas (i1) mediante un fichero imatrix, lo que permite asignar más bits a las capas más sensibles y mejorar la perplejidad frente a cuantizaciones estáticas de tamaño similar. El fichero imatrix se incluye en el repositorio para que el usuario pueda generar sus propias cuantizaciones. El modelo base es un modelo multimodal (visión), y los ficheros mmproj necesarios para el proyector visual se encuentran en el repositorio de cuantizaciones estáticas (Monolith-30B-GGUF).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas, según las etiquetas `reasoning` del repositorio.
- Generación y comprensión de código, según la etiqueta `code`.
- Capacidades de visión en el modelo base (requiere los ficheros mmproj del repositorio estático).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.
- Mode de pensamiento o capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: las variantes Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB) permiten desplegar un modelo de 30B con capacidades de código en una estación de trabajo con GPU de consumo de gama alta, sin enviar código a servicios externos.
- Razonamiento en entornos sin conexión: las cuantizaciones IQ3_S o Q4_K_S (12,6–16,2 GB) caben en GPU de 16–24 GB y permiten ejecutar tareas de razonamiento en entornos aislados o con requisitos de soberanía de datos.
- Prototipado rápido con llama.cpp u Ollama: las variantes pequeñas (IQ2_M de 9,9 GB, Q3_K_M de 13,8 GB) permiten probar el modelo en portátiles con GPU de 8–12 GB antes de decidir una cuantización de mayor calidad.
- Evaluación de calidad por cuantización: el repositorio incluye 23 variantes y un fichero imatrix, lo que permite medir la degradación de perplejidad y calidad entre cuantizaciones y elegir el compromiso tamaño/calidad adecuado para producción.
- Integración en pipelines de generación de código: el modelo base está etiquetado para código y razonamiento, por lo que puede usarse como generador de parches o revisiones en un pipeline de CI/CD ejecutado en servidores propios con llama.cpp.
- Despliegue con visión en local: usando los ficheros mmproj del repositorio estático junto con una cuantización de texto, se puede procesar imágenes y texto en un mismo flujo (por ejemplo, análisis de capturas de pantalla o documentación escaneada) sin salir del entorno local.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y distribuirse el fichero imatrix, es posible partir de la cuantización adecuada o del modelo base para ajustes específicos de dominio con QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño de fichero + overhead de contexto y KV cache):
  - i1-IQ2_M: ~9,9 GB de pesos; ~11–13 GB con contexto moderado.
  - i1-IQ3_S / i1-Q3_K_M: ~12,6–13,8 GB de pesos; ~14–17 GB con contexto.
  - i1-Q4_K_S / i1-Q4_K_M: ~16,2–17,0 GB de pesos; ~17–20 GB con contexto.
  - i1-Q5_K_M: ~19,9 GB de pesos; ~21–24 GB con contexto.
  - i1-Q6_K: ~23,0 GB de pesos; ~25–28 GB con contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q6_K y contextos largos; GPUs de 16 GB (RTX 4080, A4000) para IQ3_S o Q4_K_S.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 12–16 GB con cuantizaciones IQ2/IQ3; las variantes IQ1 (6,6–7,2 GB) caben en GPUs de 8 GB pero con degradación de calidad marcada según el propio autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio está marcado como `endpoints_compatible`. Para el modelo base en transformers se puede usar vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Monolith-30B-i1-GGUF | 30B (no verificado) | no disponible | Apache 2.0 | GGUF (23 variantes i1) | Cuantizaciones ponderadas con imatrix; orientado a código y razonamiento |
| Monolith-30B-GGUF | 30B (no verificado) | no disponible | Apache 2.0 | GGUF (estáticas) | Repositorio estático del mismo autor; incluye ficheros mmproj para visión |
| albertogp/Monolith-30B | 30B (no verificado) | no disponible | Apache 2.0 | transformers/safetensors | Modelo base multimodal original |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni comparativas en la información proporcionada |

La comparativa se limita a las variantes del propio Monolith-30B porque la información disponible no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo solo declara soporte de inglés, lo que limita su uso en otros idiomas.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto o idioma: la ventana de contexto no está documentada y el único idioma declarado es inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; es necesario conservar el aviso de licencia y el fichero NOTICE si existe.
- Calidad de las cuantizaciones: el propio autor advierte de que las variantes IQ1 e IQ2 son para casos desesperados y que Q2_K_S es de calidad muy baja; para producción se recomienda Q4_K_M o superior.
- Visión: los ficheros mmproj no están en este repositorio, sino en el repositorio estático Monolith-30B-GGUF; sin ellos el modelo funciona solo como modelo de texto.
- Recuento de parámetros no verificado: el tamaño de 30B procede del nombre del modelo y no de un recuento oficial; no deben inferirse requisitos de VRAM a partir de ese dato sin comprobación.
- Fecha de publicación reciente (diciembre de 2026): puede haber errores de cuantización o falta de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Monolith-30B-i1-GGUF
- Modelo base: https://huggingface.co/albertogp/Monolith-30B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Monolith-30B-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Monolith-30B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
