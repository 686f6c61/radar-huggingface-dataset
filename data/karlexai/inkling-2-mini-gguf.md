# KarLexAI/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la colección de cuantizaciones de baja precisión (1 y 2 bits) publicada por KarLexAI sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo Mixture of Experts (MoE) con arquitectura de capas en bucle (looped). El modelo original tiene 26.070 millones de parámetros totales y aproximadamente 3.400 millones activos por token: las capas 6 a 17 se ejecutan tres veces, lo que reduce el cómputo efectivo manteniendo la profundidad funcional.

El interés principal de esta ficha es que permite ejecutar un modelo MoE de 26B en GPU de consumo: los ficheros IQ1_S, IQ2_XXS y Q2_K ocupan entre 7,76 GB y 9,14 GB, y funcionan con llama.cpp estándar sin parches ni forks. Además, soporta entrada de imágenes mediante projector multimodal separado (`mmproj`), lo que combina razonamiento, texto y visión en un mismo binario. Todo bajo licencia Apache 2.0.

La relevancia radica en la relación calidad-tamaño: según el autor, los ficheros KLX presentan una divergencia KL entre un 9 % y un 12 % inferior a los ficheros de Unsloth del mismo tamaño contra la referencia UD-Q8_K_XL, con resultados en AIME 2025+2026 estadísticamente equivalentes (diferencias dentro de un error estándar). El perfil de uso es el de un razonador multimodal que cabe en una GPU de 12-16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (layers 6-17 ejecutadas tres veces) |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 3,4B (según model card del autor de la cuantización) |
| Longitud de contexto | Hasta 65.536 tokens configurados en los comandos de ejemplo (`-c 65536`); el máximo nativo del base no se detalla en la información disponible |
| Tipos de cuantizacion | IQ1_S (1 bit), IQ2_XXS (2 bits), Q2_K (2 bits); allocación por tensor tipo Dynamic GGUF según Unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp estándar); vision encoder en `mmproj-F16.gguf` / `mmproj-BF16.gguf` (≈0,64 GB) |
| Tamaños de fichero | 7,76 GB (IQ1_S), 8,49 GB (IQ2_XXS), 9,14 GB (Q2_K) |
| Tamaño del repo | 26,7 GB |
| Requisito de runtime | llama.cpp build b12611 o superior (builds anteriores gestionan mal las capas en bucle) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con "looping layers": las capas 6 a 17 se ejecutan tres veces en lugar de tener 18 capas independientes, una técnica que aumenta la profundidad efectiva sin proporcionalmente aumentar el número de parámetros almacenados. Los 26,07B de parámetros totales activan solo 3,4B por token, característica típica de MoE. El modelo base incluía una cabeza de multi-token prediction (MTP), que esta cuantización no conserva, y un encoder de visión separado que aquí se distribuye sin cuantizar en F16/BF16 dentro de los ficheros mmproj.

Sobre el entrenamiento del modelo base (volumen de tokens, composición del dataset, RLHF/DPO) no hay información disponible en la documentación proporcionada. La cuantización, por su parte, se ha realizado de forma independiente desde el release original, reutilizando el reparto de tipos por tensor de los Dynamic GGUF de Unsloth como plantilla de asignación, pero con cuantización propia de los pesos. Los números de calidad se obtuvieron con un harness único sobre llama.cpp estándar. El sampler (temperatura 1,0, sin top-k, top-p ni min-p) está embebido en el propio fichero GGUF.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento explícito con etiquetas think, con cadenas de razonamiento largas (en pruebas AIME se emplearon hasta ~80.000 tokens).
- Razonamiento matemático y resolución de problemas competitivos (evaluado en AIME 2025+2026).
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el projector `mmproj` opcional: entrada combinada texto+imagen.
- Soporte de plantilla de chat Jinja (`--jinja`), necesaria para el formato conversacional.
- Compatible con endpoints (`endpoints_compatible` en tags del Hub) para despliegue vía API.
- Capacidades multilingües: no disponible en la documentación.
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Razonamiento matemático en local: el modelo logra ~93-94 % en AIME 2025+2026 con cuantizaciones de 2 bits, por lo que puede usarse para resolver y verificar problemas matemáticos competitivos sin depender de APIs, con cadenas de razonamiento largas (hasta ~80k tokens requiere `-c 65536` o superior). Adecuado para entornos con privacidad estricta o sin conectividad.
- Asistente multimodal de bajo presupuesto: cargando `mmproj-F16.gguf` junto al GGUF principal se obtiene un modelo que lee imágenes y responde sobre ellas; encaja en una única GPU consumer para prototipado de análisis de capturas, diagramas o documentos escaneados.
- Servidor de chat local en estación de trabajo: con `llama-server -ngl 99 -c 65536 --jinja` se despliega una API HTTP compatible con plantillas conversacionales; útil para desarrolladores que quieren un asistente repositorio-local sin enviar datos a terceros.
- Evaluación de cuantizaciones en investigación: los tres ficheros con distinto presupuesto (7,76 / 8,49 / 9,14 GB) y sus métricas de KLD publicadas permiten estudiar el impacto de la precisión 1-bit frente a 2-bit en dominios de razonamiento, sirviendo de caso de estudio reproducible.
- Prototipos de agentes conversacionales en portátiles con GPU: un MoE de 26B con 3,4B activos y 7,76 GB de peso puede caber en GPUs de 12 GB (con contexto reducido) y ofrece velocidad de generación propia de un modelo de 3,4B activos, útil para asistentes iterativos en local.
- Comparación y benchmarking de stacks GGUF: como los ficheros usan solo tipos de tensor estándar de llama.cpp, son adecuados para pipelines de benchmarking de vLLM, llama.cpp y otros motores sobre una arquitectura MoE-looped sin parches, y para validar que el runtime (build ≥ b12611) maneja correctamente capas en bucle.
- Generación de código y texto largo en local: aunque no hay benchmark de generación de código publicado en la información disponible, el perfil de razonador MoE de bajo coste lo hace apto para generación de código asistida con contexto extendido (hasta 64k tokens), si el equipo dispone de la VRAM correspondiente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre llama.cpp estándar. Los valores de AIME corresponden a 2025+2026, 4 muestras nuevas por problema (240 respuestas) a 7,76 y 8,49 GB; el dato de 9,14 GB procede de una ejecución de 8 muestras que también se usó para elegir el fichero (marcado con asterisco como empate con Unsloth).

| Tamaño | Fichero KLX | Fichero comparado | Mean KLD | AIME 2025+2026 (puntos) |
|---|---|---|---|---|
| 7,76 GB | IQ1_S | Unsloth UD-IQ1_S | 0,0499 vs 0,0567 (−11,9 %) | +1,25 ± 1,72 |
| 8,49 GB | IQ2_XXS | Unsloth UD-IQ2_XXS | 0,0391 vs 0,0444 (−11,8 %) | −1,25 ± 1,51 |
| 9,14 GB | Q2_K | Unsloth UD-Q2_K_XL | 0,0305 vs 0,0336 (−9,2 %) | ±0,00 ± 0,84* |

| Fichero | Tamaño | KLD medio vs UD-Q8_K_XL | Mismo top token | AIME 2025+2026 (%) |
|---|---|---|---|---|
| KLX-IQ1_S | 7,76 GB | 0,0499 | 92,1 % | 93,8 |
| KLX-IQ2_XXS | 8,49 GB | 0,0391 | 93,0 % | 92,5 |
| KLX-Q2_K | 9,14 GB | 0,0305 | 93,8 % | 94,4* |

Los números de KLD del autor proceden de texto de retención propio, por lo que son más bajos que los publicados por Unsloth para los mismos ficheros; la comparación válida es entre ficheros del mismo harness. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks fuera de AIME y la métrica KLD.

## Requisitos de hardware

- VRAM mínima estimada: ~8 GB para IQ1_S sin contexto largo; ~9 GB para IQ2_XXS; ~10 GB para Q2_K (peso del GGUF más overhead de KV cache).
- Contexto largo: con `-c 65536` la KV cache añade varios GB adicionales; para esta configuración realista se recomienda al menos 16 GB de VRAM, o 24 GB si también se carga el `mmproj`.
- GPU recomendadas: RTX 3060 12 GB (IQ1_S/IQ2_XXS con contexto moderado), RTX 4070/4070 Ti Super 16 GB, RTX 4080/4090 24 GB, RTX 3090 24 GB, L4/RTX 6000 Ada 24 GB. No apto para GPUs de 8 GB en configuraciones con contexto extendido.
- Cabe en GPU consumer: sí, en gamas de 12 GB o superiores con contexto moderado; en 16-24 GB con contexto largo y visión.
- Opciones de despliegue: llama.cpp (llama-server, `--jinja`, `-ngl 99`), compatible con `llama-cli`, y con endpoints compatibles vía servidor HTTP. Requiere llama.cpp build b12611 o superior.
- Extensiones: `mmproj-F16.gguf` o `mmproj-BF16.gguf` (~0,64 GB) para entrada de imagen.
- Latencia y throughput: no disponible en la información proporcionada; al tener 3,4B activos por token, el throughput esperado es propio de un modelo MoE de ese tamaño activo, mayor que el de un denso de 26B a igual VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (según la info disponible) |
|---|---|---|---|---|---|
| KarLexAI Inkling-2-Mini-GGUF (esta ficha) | 26,07B totales / 3,4B activos (cuantizado 1-2 bits) | Hasta 65.536 en ejemplo | Apache 2.0 | Hugging Face, GGUF | KLD 0,0305-0,0499 vs UD-Q8_K_XL; AIME ~92,5-94,4 % |
| Thinking Machines Inkling-2-Mini (base, BF16) | 26,07B totales / 3,4B activos | No disponible en esta ficha | Apache 2.0 (según cuantización) | Hugging Face | Referencia de calidad; AIME no publicado en la info disponible |
| Unsloth Inkling-2-Mini-GGUF (UD-IQ1_S, UD-IQ2_XXS, UD-Q2_K_XL) | Mismo base (26B MoE) | No disponible | Apache 2.0 | Hugging Face, GGUF | KLD un 9-12 % superior al KLX; AIME ~92,50 % y 93,75 % en las mismas muestras |

Alternativas de otros modelos de tamaño y categoría no se comparan en la información proporcionada; el único comparativo publicado es frente a los ficheros Dynamic GGUF de Unsloth del mismo tamaño y frente al modelo base.

## Limitaciones y advertencias

- Las cuantizaciones a 1-2 bits introducen degradación notable: la KLD de 0,0499 (IQ1_S) implica distribución de salida mediblemente distinta de la referencia; no es un modelo para tareas sensitivas a la precisión si se compara con el BF16.
- Riesgo de alucinación: inherente al modelo base; no hay evaluación publicada de fidelidad factual en la información disponible.
- La cabeza MTP (multi-token prediction) del base no está incluida: no podrá configurarse decodificación especulativa con este fichero.
- Requiere llama.cpp b12611 o superior; versiones anteriores gestionan incorrectamente las capas en bucle y pueden producir salidas erróneas.
- El modo de razonamiento puede consumir hasta ~80.000 tokens en problemas AIME: hace falta ventana amplia y presupuesto de KV cache consecuente; con `-c 65536` puede quedar corto en algunos casos.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de lo que se deduzca del modelo base.
- Licencia Apache 2.0 permite uso comercial y derivados con atribución (ver NOTICE), pero el proyecto no está afiliado a Thinking Machines ni a Unsloth; conviene verificar el alcance legal de esta cuantización derivada.
- La evaluación de AIME publicada por el autor tiene muestra reducida (240 respuestas): las diferencias frente a Unsloth están dentro de un error estándar y no deben leerse como superioridad estadísticamente significativa.
- Al ser repositorio de cuantizaciones dinámicas con reparto por tensor tomado de Unsloth, no debe asumirse equivalencia exacta de calidad entre esta versión y los ficheros originales de Unsloth.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones de referencia (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Benchmarks detallados: https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
- NOTICE de licencia y atribución: https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/NOTICE
- Sitio del autor: https://karlex.ai
- Ficheros: https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-KLX-IQ1_S.gguf, https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-KLX-IQ2_XXS.gguf, https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-KLX-Q2_K.gguf
- Vision projector: https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/mmproj-F16.gguf, https://huggingface.co/KarLexAI/Inkling-2-Mini-GGUF/blob/main/mmproj-BF16.gguf
