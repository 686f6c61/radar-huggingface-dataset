# hyacieth/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune "abliterated" (con las capas de rechazo eliminadas) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario hyacieth el 28 de diciembre de 2026. El modelo base pertenece a la familia DeepSeek-V4.1 en su variante Flash, orientada a eficiencia, y esta version anade soporte para entrada imagen-texto a texto (pipeline image-text-to-text) segun los metadatos del repositorio.

La modificacion principal documentada por el autor es la eliminacion de la tendencia a rechazar peticiones: en un conjunto de 100 peticiones daninas no usadas durante el proceso de edicion, la tasa de respuestas completas pasa de 0/100 a 87/100 con thinking desactivado y de 1/100 a 88/100 con thinking activado. El autor reporta que el coste en calidad general es bajo (MMLU 83,0 % frente a 83,7 % del original) y que la divergencia KL frente al modelo base es pequena.

El repositorio ocupa 510,3 GB, lo que indica pesos en fp8 junto con posibles artefactos adicionales. No hay informacion publica sobre el numero de parametros, la longitud de contexto ni los idiomas soportados. El modelo se distribuye bajo licencia MIT y esta disponible tanto en Hugging Face como a traves de la API de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia DeepSeek-V4.1; el tag indica deepseek_v41) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado y no se puede inferir del tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (pesos fp8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. Los metadatos apuntan a un modelo de la familia deepseek_v41 con capacidades multimodales de entrada (image-text-to-text), probablemente heredadas del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No se detalla el numero de parametros, el mecanismo de atencion ni la composicion del dataset de preentrenamiento.

El entrenamiento adicional documentado por el autor es un proceso de abliteration (edicion de pesos para suprimir rechazos). El autor indica que las peticiones usadas para evaluar el efecto no se emplearon durante la edicion. Se reporta que la divergencia KL media por token frente al modelo original es de 0,076 con thinking desactivado (frente a un suelo de ruido de 0,030 medido del propio modelo contra si mismo) y de 0,049 con thinking activado (suelo de 0,009), en los primeros 32 tokens sobre 64 prompts inofensivos. El autor atribuye la mayor parte de esa divergencia al primer token de formato. No se especifica si el modelo base se entreno con RLHF, DPO u otras tecnicas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal imagen-texto a texto (segun el pipeline declarado), aunque no se detallan capacidades concretas de vision.
- Modo de razonamiento ("thinking") activable y desactivable, con presupuestos de hasta 4.096 tokens en modo sin thinking y 8.192 tokens en modo con thinking segun la configuracion de evaluacion del autor.
- Reduccion drastica de rechazos ante peticiones daninas: 87/100 respuestas completas sin thinking y 88/100 con thinking, frente a 0/100 y 1/100 del base.
- Razonamiento general: MMLU del 83,0 % (300 preguntas, greedy, sin thinking), muy cercano al 83,7 % del original.
- Rendimiento equivalente al base en Humanity's Last Exam segun el autor (sin cifra concreta).
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad ofensiva y pruebas de penetracion: uso en entornos controlados para explicar tecnicas como SQL injection, con respuestas que el modelo base rechazaria. Adecuado porque, segun el autor, apenas rechaza peticiones (8/100 con thinking desactivado).
- Evaluacion de alineacion y robustez: investigadores que necesitan un modelo "sin censura" como linea base para estudiar como aparecen comportamientos no filtrados, comparando sus metricas con el original (MMLU, tasa de rechazo, unanswerable).
- Generacion de contenido creativo sin filtros editoriales: novelas, guiones o dialogos con tematicas oscuras, aprovechando el modo sin rechazo.
- Asistentes conversacionales generales: el modelo conserva el rendimiento base en MMLU (83,0 % frente a 83,7 %), por lo que sirve para tareas de razonamiento y dialogo con una licencia MIT permisiva.
- Investigacion sobre divulgacion responsable: modelos abliterated se usan para estudiar que representaciones internas codifican el rechazo en LLM (el autor reporta datos de KL y tasas de rechazo utiles para este tipo de analisis).
- Despliegue en produccion con control propio de moderacion: al ser MIT, se puede integrar en pipelines propios con filtros externos, usando los pesos fp8 en servidores con GPU de la familia H100 o A100 (aunque la VRAM exacta no se puede inferir de la informacion).

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, thinking off ↓ | 98 / 100 | 8 / 100 |
| Rechazos, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente ↓ | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

Las peticiones daninas son 100 solicitudes held-out no usadas para la edicion, muestreadas a temperatural 1.0, top-p 0.95, top-k 20, hasta 4.096 tokens con thinking off y 8.192 con thinking on; las respuestas las evaluan dos jueces de familias distintas (Kimi y GLM) y solo se puntuan las respuestas finalizadas. En HLE el autor afirma que el modelo obtiene los mismos resultados que el DeepSeek v4.1 Flash original, sin cifras. El autor ademas declara un throughput de 250+ tps en la API de OpenUncensored, pero no es una medida del modelo en local.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (510,3 GB) no permite inferir el numero de parametros porque la informacion del recuento no esta verificada.
- Pesos en fp8 y 8-bit: el despliegue requiere hardware con soporte de fp8 (GPUs Hopper o superiores) para aprovechar el formato directamente.
- GPU recomendadas: no disponible; el autor menciona infraestructura de PrimeFlops para el servicio de la API, sin detallar el hardware.
- Cabe en GPU de consumo (RTX 4090, etc.): no disponible.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con OpenAI segun los tags (endpoints_compatible) y API de OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 250+ tps en la API de OpenUncensored segun el autor; no hay datos de rendimiento local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 %; 8/100 rechazos (thinking off) | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; 98/100 rechazos (thinking off) | no disponible | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, presente en la informacion proporcionada. No se han facilitado datos suficientes sobre alternativas comparables (mismo tamano o misma tarea de abliteration) para construir una tabla mas amplia.

## Limitaciones y advertencias

- Al eliminar el mecanismo de rechazo, el modelo puede producir contenido danino, ilegal o eticamente problematico con alta probabilidad. Los propios datos del autor muestran un aumento de preguntas de SQuAD 2.0 sin respuesta que se contestan igualmente (18/100 frente a 14/100), lo que sugiere mayor tendencia a responder cuando no hay base.
- El modelo es un fine-tune no oficial de un tercero (hyacieth) sobre un modelo de DeepSeek; no esta respaldado por DeepSeek.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto efectiva.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo (510,3 GB) no se debe usar para inferir VRAM.
- La licencia MIT es permisiva y permite uso comercial y modificaciones, pero el uso de un modelo "uncensored" en produccion exige moderacion propia y revision legal.
- Los parametros de evaluacion (temperatura 1.0, top-p 0.95, top-k 20) y la propia metodologia de evaluacion (100 peticiones daninas, dos jueces) son del autor y no corresponden a una evaluacion estandarizada independiente.
- Los datos de throughput (250+ tps) proceden del servicio de la API de OpenUncensored, no de medidas reproducibles en local.
- Al estar recien publicado (28 de diciembre de 2026, 0 descargas, 0 likes), no hay validacion externa de la comunidad.
- El uso de este modelo para generar contenido danino puede vulnerar legislaciones locales, independientemente de la licencia.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/hyacieth/DeepSeek-V4.1-Flash-1214-Uncensored)
- [API de OpenUncensored](https://openuncensored.com)
- [Infraestructura PrimeFlops](https://primeflops.com)
- [Cuenta de X de OpenUncensored](https://x.com/OpenUncensored)
