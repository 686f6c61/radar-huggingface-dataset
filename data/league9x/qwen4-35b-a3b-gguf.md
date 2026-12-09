# League9x/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) extremadamente disperso: 35 000 millones de parámetros totales con solo 3000 millones activados por token, a los que se suman 20 000 millones de parámetros en un módulo de embeddings de n-gram y 2000 millones adicionales para decodificación especulativa multi-token (MTP). Su arquitectura híbrida combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que le permite ofrecer una ventana de contexto nativa de 1 048 576 tokens con una huella de caché muy reducida.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte: tareas de conocimiento sostenidas en el tiempo, desarrollo frontend, modelado 3D, desarrollo de videojuegos y uso de herramientas profesionales. Qwen destaca mejoras en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso en cada nivel de esfuerzo) y en codificación para entregables visuales y creativos.

La ficha que nos ocupa es una cuantización GGUF publicada por el usuario League9x, generada con la herramienta Unsloth (GGUF dinámicos v3.1) a partir del modelo base Qwen/Qwen4-35B-A3B. El repositorio tiene un tamaño de 743,7 GB, lo que refleja que incluye múltiples variantes de cuantización, y la licencia es Apache 2.0. Es relevante ahora porque permite ejecutar localmente un modelo de la frontera Qwen4 en hardware de consumo, apoyándose en técnicas como el offload del módulo Engram a SSD y la decodificación especulativa MTP integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa), con MoE, embeddings de n-gram (Engram) y MTP |
| Parametros totales | 35B en el LM (56 376 690 560 según safetensors, incluyendo n-gram y MTP) + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | GGUF dinámicos Unsloth v3.1 (incluye variante de 3 bits; el repo agrupa múltiples cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno acompañado de su capa MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es de 248 320 (con padding) y el embedding de n-gram alcanza 10 millones de bigramas y trigramas en la capa 2. El MoE cuenta con 256 expertos de dimensión intermedia 512, y el bloque de residual con compuerta tiene 4 ramas con rango de cuello de botella 256. La salida del LM es también de 248 320.

El entrenamiento se realizó en dos fases (preentrenamiento y postentrenamiento). La model card no detalla el número de tokens ni la composición del dataset, ni especifica si se aplicaron RLHF o DPO. Las innovaciones técnicas destacadas son la atención lineal combinada con atención dispersa para reducir drásticamente la caché KV en secuencias largas, el módulo Engram de embeddings de n-gram que mejora la calidad sin coste extra de cómputo ni memoria de acelerador, y la capa MTP (1 capa entrenada con múltiples pasos) que habilita decodificación especulativa para acelerar la inferencia. La cuantización de Unsloth añade offload del Engram a SSD, permitiendo ejecutar una variante de 3 bits en 18 GB de RAM.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con modo de pensamiento y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto (pipeline image-text-to-text), gracias al codificador de visión integrado.
- Codificación de software, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso sostenidas en el tiempo, con menor número de rondas de interacción.
- Eficiencia de tokens mejorada: razonamiento más conciso en todos los niveles de esfuerzo.
- Soporte de decodificación especulativa MTP integrada en cada cuantización para acelerar la inferencia.
- Gestión de contexto extremadamente largo (hasta 1 048 576 tokens) con caché KV reducida.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede mantener tareas de investigación o redacción prolongadas en las que se acumulan documentos y conversaciones, gracias a su ventana nativa de 1 048 576 tokens y a la caché KV reducida de la atención híbrida.
- Desarrollo frontend y prototipado visual: al combinar entrada de imagen y texto, puede recibir capturas de diseño y generar código HTML/CSS/JS coherente, integrándose en flujos de trabajo de diseño a código.
- Modelado 3D y desarrollo de videojuegos: la model card indica mejoras específicas en el uso de software profesional para entregables creativos, por lo que encaja en pipelines que generan scripts de escenas, shaders o lógica de juego.
- Agentes autónomos de varias etapas: su entrenamiento orientado a tareas sostenidas y su eficiencia de tokens (menos rondas, razonamiento más conciso) lo hacen adecuado para orquestar flujos con múltiples llamadas a herramientas a lo largo de sesiones largas.
- Despliegue local en estación de trabajo: la cuantización GGUF con offload de Engram a SSD permite ejecutar una variante de 3 bits en 18 GB de RAM, útil para prototipado y pruebas sin GPU de datacenter.
- Análisis de documentos extensos con imágenes: informes, planos o capturas combinados con texto largo pueden procesarse en una sola ventana de contexto, evitando la fragmentación en trozos.
- Servicio conversacional autoalojado: la licencia Apache 2.0 y el formato GGUF facilitan montar un endpoint compatible con APIs de chat en infraestructura propia para atención al usuario o asistentes internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B «se están finalizando y se actualizarán en esta sección», por lo que no hay cifras verificables de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la model card menciona que una variante de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo (35B totales, 3B activos) y las cuantizaciones GGUF, cabría esperar GPUs de consumo de gama alta y GPUs profesionales, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? La variante de 3 bits con offload a SSD está pensada para equipos con 18 GB de RAM; no se confirma qué GPU de consumo concreta es suficiente.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop son las vías indicadas en la model card; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP integrada en cada cuantización está pensada para acelerar la inferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, GGUF de League9x) | 35B + 20B n-gram + 2B MTP | 3B | 1 048 576 | Apache 2.0 | GGUF | Cuantización Unsloth v3.1 con offload de Engram |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B + 20B n-gram + 2B MTP | 3B | 1 048 576 | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de benchmarks ni de especificaciones completas de Qwen4-Max en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos habituales de los datos de preentrenamiento a gran escala, pero no hay análisis publicado.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: la ventana es de 1 048 576 tokens, pero no se especifican los idiomas soportados ni su calidad relativa; el rendimiento en lenguas distintas del inglés y el chino no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la cuantización concreta.
- La cuantización GGUF puede degradar la precisión respecto a los pesos originales; Unsloth afirma que sus GGUF dinámicos v3.1 logran una precisión superior, pero no se aportan métricas.
- El repositorio de 743,7 GB contiene múltiples cuantizaciones; hay que seleccionar la variante adecuada al hardware, y el uso de offload a SSD para el Engram introduce dependencia del almacenamiento y posibles latencias adicionales.
- Los benchmarks oficiales aún no están publicados, por lo que no es posible validar el rendimiento real frente a modelos comparables.
- El modelo base se publicó en diciembre de 2026 según las fechas del repositorio; la información sobre estabilidad y soporte a largo plazo es limitada.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/League9x/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía del módulo Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
