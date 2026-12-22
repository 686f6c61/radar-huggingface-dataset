# 84390980539048a/miniHong-68M-V2

## Resumen

miniHong-68M-V2 es un modelo de lenguaje conversacional e instruccional en chino de apenas 68,4 millones de parámetros, publicado por el usuario 84390980539048a en Hugging Face bajo licencia MIT. Su propuesta es ofrecer un modelo de tipo "small language model" con una arquitectura poco convencional: un transformer con núcleo en bucle (looped transformer) de 28 capas efectivas construido sobre solo 6 bloques físicos repetidos 4 veces, complementado con un módulo de memoria condicional llamada Engram basada en tablas hash de n-gramas.

El modelo está entrenado específicamente para chino (etiqueta de idioma `zh`) y se distribuye como pesos completos listos para conversación, con soporte de caché KV de 28 capas y caché de convolución rodante de Engram, lo que según la model card reduce el error numérico frente a la decodificación sin caché a 1,16e-5 y acelera la decodificación en CPU hasta 38,2 veces en contextos de 256 tokens. Su relevancia radica en que compite en la franja de 60-100 millones de parámetros con modelos como MiniMind, Pythia-70M o UER-GPT2, y reporta resultados superiores a estos en benchmarks chinos (C-Eval, CMMLU, CLUE) manteniendo un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo en bucle (looped transformer): Prelude (2 capas) + Core (6 capas) x 4 bucles + Coda (2 capas) = 28 capas efectivas; módulo Engram de memoria condicional, residuos mHC de doble variedad estocástica, Loop-AttnRes y Ouro |
| Parametros totales | 68.409.633 (68,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con ctx=64 y ctx=256, sin especificar máximo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card cita inferencia en FP32) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina varias innovaciones técnicas. El núcleo es un transformer en bucle: dos capas de preludio, seis capas de núcleo repetidas cuatro veces y dos capas de coda, lo que da 28 capas efectivas con solo 68,4 M de parámetros físicos. Cada bucle dispone de su propio LoRA de rango 8 con escalado residual 1/sqrt(R), que se fusiona en los pesos en tiempo de inferencia para no añadir coste computacional. La embeddización del vocabulario está factorizada y compartida entre entrada y salida (32.768 x 256 -> 640), con un sesgo de compensación `input_offset` en la cabeza compartida V2; según la model card, esto eleva la proporción de parámetros dedicados a cómputo efectivo por encima del 85 % y logra una compresión de 1,46 caracteres chinos por token.

El módulo Engram es una memoria condicional determinista basada en tablas hash de 2-gramas y 3-gramas con 32.768 ranuras, compuerta contextual y convolución causal corta, que permite consultas O(1) de colocaciones chinas estáticas. Los residuos mHC usan una variedad estocástica de doble flujo Sinkhorn-Knopp, combinada con agregación de atención profunda entre bucles (Loop-AttnRes), residuo de valor V1 y salida ponderada Ouro, para estabilizar el flujo de gradiente en 28 capas efectivas. En inferencia, el modelo dispone de caché KV de 28 ranuras y caché rodante de n-gramas/convolución de Engram, con un incremento de memoria por petición de unos 29 MB en FP32.

El entrenamiento consistió, según la model card, en preentrenamiento continuo de alta calidad en chino, ajuste fino instruccional en múltiples etapas, muestreo de rechazo en línea (RFT), fusión jerárquica de pesos y destilación iterativa con rejuego de un profesor congelado. No se especifican el número de tokens de entrenamiento ni la composición del dataset. El modelo sigue un principio de "0 % de entrenamiento de identidad": no incluye nombre del modelo, atribución al desarrollador ni preguntas de identidad en el corpus, por lo que no responde a preguntas sobre quién es ni de dónde viene.

## Capacidades

- Generación de texto y conversación multi-turno en chino, con pesos publicados como modelo completo listo para chat.
- Seguimiento de instrucciones: la model card lo describe como modelo de conversación e instrucciones, con ajuste fino instruccional en varias etapas y RFT.
- Comprensión lectora y extracción de información, evaluada en la suite Frozen-120 (lectura, extracción, JSON, memoria multi-turno, vinculación de largo alcance, contrafactuales, rechazo ante información insuficiente, formato estricto, transformaciones de caracteres, aritmética de suma/resta y multiplicación/división, comparaciones y problemas verbales).
- Conocimiento académico en chino evaluado en C-Eval (52 asignaturas) y CMMLU (67 asignaturas), además de CLUE-CHID y CLUE-C3.
- Generación de código: no se documenta soporte específico de generación de código en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Capacidades especiales: memoria condicional Engram de n-gramas, caché KV de 28 capas con aceleración en CPU y fusión de LoRA por bucle en tiempo de inferencia.

## Casos de uso

- Chat en chino en dispositivos de recursos limitados: con 68,4 M de parámetros y pesos de 0,3 GB, el modelo puede ejecutarse en CPU y en hardware de borde, sirviendo como asistente conversacional local sin GPU dedicada.
- Procesamiento de texto en servidores sin GPU: la model card reporta 8,92 tok/s en contexto corto y 14,10 tok/s en contexto de 256 tokens en CPU FP32 (hasta 38,2 veces más rápido que sin caché), lo que lo hace viable para tareas por lotes en máquinas sin acelerador.
- Extracción estructurada y formateo JSON: la suite Frozen-120 incluye pruebas de lectura, extracción y salida JSON estricta, por lo que el modelo puede usarse para normalizar y estructurar texto chino en pipelines de datos.
- Clasificación y respuesta a preguntas de conocimiento en chino: con resultados de 30,93 % en C-Eval y 31,34 % en CMMLU, puede emplearse en entornos educativos o de consulta donde se requiera un modelo pequeño y desplegable en local, con la advertencia de que la precisión es limitada.
- Prototipado e investigación de arquitecturas en bucle: al ser un looped transformer con Engram, LoRA por bucle y mHC, sirve como base para estudiar eficiencia de parámetros y decodificación con caché en modelos pequeños.
- Evaluación comparativa de modelos pequeños en chino: el repositorio incluye scripts de evaluación y resultados JSON (según la model card), útiles como referencia para reproducir comparativas entre modelos de 60-600 M de parámetros.
- Filtrado de datos y moderación básica en chino: el modelo incluye entrenamiento para rechazar cuando la información es insuficiente, lo que puede aprovecharse en flujos donde se necesite una primera capa de cribado de consultas.

## Benchmarks y rendimiento

La model card incluye una comparativa de 11 modelos evaluados en CPU FP32 en Kaggle con el mismo código de inferencia y los mismos datos. Se muestran los resultados de miniHong-68M-V2 frente a modelos de tamaño similar y de referencia.

| Modelo | Parametros | C-Eval (52 asignaturas) | CMMLU (67 asignaturas) | CLUE-CHID | CLUE-C3 | Wiki BPB | WikiNuevo50 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|
| UER-GPT2-Distil-60M | 59,5 M | 26,76 % | 27,61 % | 49,17 % | 39,67 % | 1,3468 | 1,3072 |
| MiniMind3-64M | 63,9 M | 27,24 % | 26,62 % | 22,08 % | 39,00 % | 2,2425 | 2,1483 |
| miniHong-68M-V2 | 68,4 M | 30,93 % | 31,34 % | 50,83 % | 53,33 % | 1,2832 | 1,2367 |
| Pythia-70M-Deduped | 70,4 M | 25,00 % | 24,13 % | 11,67 % | 38,33 % | 2,2579 | 2,4325 |
| UER-GPT2-Chinese-102M | 102,1 M | 27,56 % | 28,61 % | 57,08 % | 42,67 % | 1,2600 | 1,2084 |
| MiniMind2-104M | 104,0 M | 26,92 % | 27,36 % | 32,08 % | 39,67 % | 3,1363 | 2,7356 |
| SmolLM2-135M-Instruct | 134,5 M | 26,44 % | 24,13 % | 13,75 % | 41,00 % | 1,9285 | 2,0703 |
| MiniMind3-MoE-200M | 198,4 M | 26,76 % | 25,62 % | 22,92 % | 39,67 % | 2,2707 | 2,2099 |
| LiquidAI-LFM2-350M | 354,5 M | 29,17 % | 28,61 % | 20,00 % | 43,33 % | 1,8340 | 1,8630 |
| Qwen2.5-0.5B-Instruct | 494,0 M | 35,74 % | 40,30 % | 63,33 % | 53,67 % | 1,1448 | 1,1056 |
| Qwen3-0.6B | 596,0 M | 33,81 % | 35,32 % | 49,58 % | 45,00 % | 1,2107 | 1,1758 |

Desglose de C-Eval por áreas (miniHong-68M-V2): STEM 29,17 %, Social Science 31,67 %, Humanities 34,09 %, Other 30,30 %, total 30,93 %. Para comparar, Qwen2.5-0.5B-Instruct obtiene 29,58 % en STEM, 41,67 % en Social Science, 46,21 % en Humanities y 31,06 % en Other.

La model card también reporta pruebas de instrucciones (Frozen-120 y BlindNew-120) y de conversación abierta (Open-20), pero la tabla correspondiente aparece truncada en la información proporcionada, por lo que no se incluyen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 68,4 M de parámetros, en FP32 los pesos ocupan aproximadamente 274 MB, y en FP16 unos 137 MB; la model card indica un incremento de memoria de caché por petición de unos 29 MB en FP32 para 28 capas de KV.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en cualquier GPU consumer, incluida una RTX 3060 o superior, y también en GPUs integradas.
- Cabe en GPU consumer: sí, con amplio margen, dado que el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La model card cita inferencia en PyTorch sobre CPU.
- Latencia y throughput estimados: en CPU FP32, la model card reporta 1,32 tok/s sin caché y 8,92 tok/s con caché en contexto de 64 tokens (hasta 14-24 tok/s en régimen estable con un núcleo), y 0,37 tok/s sin caché frente a 14,10 tok/s con caché en contexto de 256 tokens (38,2 veces de aceleración). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento en chino (C-Eval / CMMLU) |
|---|---:|---|---|---|---|
| miniHong-68M-V2 | 68,4 M | no disponible | MIT | chino | 30,93 % / 31,34 % |
| MiniMind3-64M | 63,9 M | no disponible | no disponible en la información | chino | 27,24 % / 26,62 % |
| UER-GPT2-Distil-60M | 59,5 M | no disponible | no disponible en la información | chino | 26,76 % / 27,61 % |
| Pythia-70M-Deduped | 70,4 M | no disponible | no disponible en la información | inglés | 25,00 % / 24,13 % |
| Qwen2.5-0.5B-Instruct | 494,0 M | no disponible | no disponible en la información | multilingüe | 35,74 % / 40,30 % |

miniHong-68M-V2 supera a los modelos de su franja de tamaño (60-70 M) en los cuatro benchmarks chinos reportados, y se acerca a modelos de 350-600 M en algunos indicadores (por ejemplo, CLUE-C3: 53,33 % frente a 53,67 % de Qwen2.5-0.5B-Instruct). La licencia MIT es más permisiva que la de muchos modelos comparables, aunque la información disponible no detalla las licencias de los modelos de la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en chino, puede reflejar sesgos culturales y lingüísticos del corpus chino utilizado.
- Riesgo de alucinación: no se cuantifica. Con 68,4 M de parámetros y resultados de C-Eval en torno al 31 %, la fiabilidad factual es limitada y las respuestas de conocimiento pueden ser incorrectas.
- Limitaciones de contexto o idioma: el modelo solo soporta chino según la etiqueta de idioma; la longitud máxima de contexto no se especifica, y las pruebas de la model card se limitan a contextos de 64 y 256 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Principio de "0 % de identidad": el modelo no responde a preguntas sobre su nombre, desarrollador o identidad; para productos con personaje o marca, la model card recomienda gestionarlo mediante prompt de sistema o lógica externa.
- Caveat para producción: los benchmarks publicados son del propio autor y se ejecutaron en CPU FP32 en Kaggle; no hay verificación independiente ni datos de rendimiento en GPU. La tabla de pruebas de instrucciones y conversación abierta aparece truncada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/84390980539048a/miniHong-68M-V2
- Scripts de evaluación y resultados JSON: referenciados en la model card como `scripts/` y `eval_results/` dentro del repositorio (no se proporcionan URL directas).
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
