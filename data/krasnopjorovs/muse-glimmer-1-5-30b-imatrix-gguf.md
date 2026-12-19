# Krasnopjorovs/Muse-Glimmer-1.5-30B-Imatrix-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Imatrix-GGUF es un repositorio de cuantizaciones GGUF generadas con importance matrix (imatrix) a partir del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Krasnopjorovs. No se trata de un modelo original, sino de una redistribución optimizada para llama.cpp del modelo multimodal de Meta Superintelligence Labs, con pesos cuantizados en formatos Q8_0, Q6_K, Q5_K, Q4_K e IQ4 para reducir el espacio en disco y la memoria necesaria durante la inferencia.

El modelo subyacente es un transformer multimodal de aproximadamente 27.850 millones de parámetros (etiquetado comercialmente como 30B) con una ventana de contexto nativa de 1.048.576 tokens, capacidad de entrada de imagen mediante un proyector multimodal (mmproj) y soporte de razonamiento explícito con niveles de esfuerzo configurables. Su relevancia radica en que permite desplegar un modelo de ese tamaño y contexto en hardware de consumo o estaciones de trabajo con GPU de gama alta, gracias a las cuantizaciones de 4 a 8 bits.

El repositorio ocupa 40,6 GB e incluye los archivos de cuantización, los proyectores multimodales en BF16 y F16, y la plantilla de prompt específica del modelo. La licencia declarada es Apache 2.0, con la política de uso adicional de Meta (USAGE_POLICY.md) también aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q6_K_L, Q5_K_M, Q5_K_S, Q5_K_L, Q4_K_M, Q4_K_S, Q4_K_L, IQ4_NL, IQ4_XS |
| Idiomas soportados | no disponible (calibracion imatrix sobre corpus multilingue, sin lista de idiomas) |
| Licencia | Apache 2.0, con USAGE_POLICY.md de Meta adicional |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales mmproj en BF16 y F16 |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un transformer multimodal entrenado por Meta Superintelligence Labs con fecha de corte de conocimiento 2026-02-28. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Se sabe que el modelo incorpora razonamiento explícito con etiquetas think y un parámetro de esfuerzo de razonamiento (reasoning_effort) con niveles low, medium, high y xhigh, lo que sugiere entrenamiento con refuerzo o destilación de cadenas de razonamiento.

Las cuantizaciones de este repositorio se generaron con llama.cpp version 1.2.0-dev (build 13500, commit f35cbcac1) usando matrices de importancia (imatrix) calibradas sobre un corpus público multilingüe, de código y matemáticas. La multimodalidad se resuelve mediante un proyector separado (mmproj) que se empareja con cualquier cuantización y se carga con la opción --mmproj; el proyector del primer Muse Glimmer no es compatible con esta versión. Meta publica además un drafter DFlash-2 para decodificación especulativa en su repositorio oficial, que no está incluido aquí.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de prompt específica basada en receptores (self, commentary, user).
- Razonamiento explícito con etiquetas think y control de esfuerzo mediante reasoning_effort (low, medium, high, xhigh).
- Entrada de imagen (image-text-to-text) a través del archivo mmproj; la entrada de vídeo no fue probada en este repositorio.
- Tool calling y function calling: según las pruebas del autor, el servidor devuelve finish_reason: tool_calls con argumentos JSON válidos y encadena correctamente el turno siguiente con el resultado de la herramienta.
- Planificación de herramientas y razonamiento multi-paso mediante el receptor "self" para razonamiento privado y "commentary" para actualizaciones intermedias.
- Capacidades multilingües: el corpus de calibración es multilingüe, pero no se publica la lista de idiomas soportados.
- Contexto largo de hasta 1.048.576 tokens, verificado en llama-server con el archivo Q8_0.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama-server usando --jinja.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a su contexto de 1.048.576 tokens, manteniendo coherencia en hilos largos y usando el receptor "commentary" para informar al usuario de progresos intermedios.
- Agentes con uso de herramientas: la verificación de tool calling con argumentos JSON válidos y encadenamiento de turnos permite integrarlo en pipelines de agentes que consultan APIs, bases de datos o servicios externos.
- Análisis de documentos e imágenes: al aceptar entrada de imagen mediante mmproj, es adecuado para extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Asistente de programación y matemáticas: el corpus de calibración incluye código y matemáticas, y el modo de razonamiento con esfuerzo configurable permite ajustar la profundidad de análisis según la tarea.
- Procesamiento de repositorios o corpus extensos: con 1M de tokens de contexto se pueden analizar codebases completos o colecciones de documentos en una sola pasada sin troceado agresivo.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (15,77 GiB) e IQ4_XS (14,17 GiB) permiten ejecutar el modelo en GPU de consumo de gama alta o en configuraciones híbridas CPU-GPU con llama.cpp.
- Razonamiento de alto esfuerzo en tareas complejas: el nivel xhigh (por defecto) y los niveles intermedios permiten equilibrar latencia y calidad en tareas de análisis o planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14,17 GiB (IQ4_XS) y 27,58 GiB (Q8_0) solo para los pesos, según la cuantización elegida.
- Contexto completo: con Q8_0, mmproj y caché KV f16 por defecto, los 1.048.576 tokens requieren aproximadamente 48 GiB de memoria GPU, unos 17 GiB más que los archivos de pesos.
- GPU recomendadas: para Q8_0 y contexto largo, GPU de 48 GB o más (A100 80GB, H100, RTX A6000 48GB). Para Q4_K_M con contexto moderado, GPU de 24 GB (RTX 4090, RTX 3090) son suficientes para los pesos, aunque el contexto largo exige más memoria.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o IQ4 y contextos moderados; las cuantizaciones Q5 y Q6 requieren 18-22 GiB solo de pesos.
- Opciones de despliegue: llama.cpp (llama-server con --jinja y --mmproj), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio si soportan la versión de llama.cpp requerida.
- Requisito de versión: llama.cpp del 18 de diciembre de 2026 o posterior (PR #35153); versiones anteriores no ejecutan correctamente estos archivos.
- Proyector multimodal: usar mmproj F16 en hardware anterior a Ampere; BF16 en Ampere o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Imatrix-GGUF (este repo) | 27,85B | 1.048.576 | Sí (mmproj) | Apache 2.0 + USAGE_POLICY | GGUF imatrix |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85B | 1.048.576 | Sí | Apache 2.0 + USAGE_POLICY | Pesos originales (no disponible el detalle) |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (oficial) | 27,85B | 1.048.576 | Sí | Apache 2.0 + USAGE_POLICY | GGUF con Q4_K oficial y drafter DFlash-2 |

La diferencia principal frente al repositorio oficial de Meta es que este incluye un abanico más amplio de cuantizaciones imatrix (desde Q8_0 hasta IQ4_XS), mientras que el oficial ofrece el build INT4 Q4_K de Meta y el drafter DFlash-2 para decodificación especulativa. No se dispone de datos de benchmarks que permitan comparar calidad entre ambas distribuciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado por Meta con corpus web, es esperable que herede sesgos de esos datos, pero no se documentan.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad; el modo de razonamiento extendido puede aumentar la verbosidad y el riesgo de afirmaciones no verificadas.
- Limitaciones de contexto o idioma: el contexto máximo de 1M tokens exige ~48 GiB de VRAM con Q8_0 y caché f16, lo que limita su uso práctico en hardware de consumo; la lista de idiomas soportados no está publicada.
- Restricciones de licencia: Apache 2.0, pero con la USAGE_POLICY.md de Meta aplicable de forma adicional; conviene revisarla antes de uso comercial.
- Requisito de versión de llama.cpp: builds anteriores al 18 de diciembre de 2026 no funcionan correctamente con estos archivos.
- Entrada de vídeo no probada en este repositorio.
- El proyector del primer Muse Glimmer no es compatible; hay que usar el mmproj incluido aquí.
- Las cuantizaciones de 4 bits de este repo son k-quants imatrix estándar, no el build INT4 oficial de Meta; la calidad puede diferir del Q4_K oficial.
- No incluye el drafter DFlash-2 para decodificación especulativa, por lo que no se aprovecha esa aceleración salvo que se descargue del repo oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Krasnopjorovs/Muse-Glimmer-1.5-30B-Imatrix-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PR de llama.cpp con soporte para Muse Glimmer 1.5: https://github.com/ggml-org/llama.cpp/pull/35153
