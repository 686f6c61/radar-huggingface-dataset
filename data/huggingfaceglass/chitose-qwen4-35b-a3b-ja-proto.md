# huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto

## Resumen

chitose-Qwen4-35B-A3B-JA-proto es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B orientado al idioma japones, publicado por el usuario huggingfaceglass bajo licencia Apache-2.0. El objetivo del ajuste es reducir las intromisiones de palabras y caracteres de otros idiomas (como chino simplificado o hangul) en las respuestas en japones, mejorar la naturalidad del texto japones y eliminar reescrituras de censura en temas relacionados con China. Se trata de un checkpoint de prototipo (proto), no de la version definitiva.

El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M, dividido en tres fragmentos que suman aproximadamente 33 GB (tamano del repo: 32.9 GB). Segun los metadatos del Hub, los pesos completos tienen 55.518.065.792 parametros (55,5 mil millones). El modelo base es una arquitectura MoE de tipo Qwen4 con 35B de parametros totales y A3B (aproximadamente 3B activos). El ajuste incluye SFT en japones con LoRA, una fase de autodestilacion en la salida y una fase de preferencia IPO, con los LoRA fusionados sobre los pesos ya cuantizados en Q4_K_M.

Es relevante porque documenta un proceso de alineamiento orientalizado hacia el japones (con evaluaciones internas de mezcla de idiomas y calidad percibida) y porque ofrece una alternativa libre y Apache-2.0 para aplicaciones en japones en produccion, aunque su naturaleza experimental exige cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (base: 35B, A3B) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso configura `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica disponibilidad; 3 fragmentos) |
| Idiomas soportados | Japones (ja), ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto unicamente; sin mmproj para vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con denominacion A3B (35B totales con aproximadamente 3B parametros activos). El ajuste se aplico en tres fases segun la model card: (1) SFT con LoRA en japones; (2) autodestilacion en la salida, usando el mismo modelo instruido en japones como profesor para corregir intromisiones de idiomas extranjeros; y (3) IPO con pares de respuestas corregidas frente a originales, mezclando ejemplos de mejora de calidad, moderacion de afirmaciones excesivas, conocimiento del propio idioma japones, llamada a herramientas y respuestas sobre temas chinos sin censura.

Los LoRA se fusionaron en cada fase sobre los pesos ya cuantizados, de modo que el resultado mantiene diferencias menores respecto al BF16 del modelo base. Parte de los datos de entrenamiento fue generada por un modelo interno denominado Nipponium, con verificacion factual por busqueda, dirigida a tres areas: respuestas sobre China sin censura, correccion de errores en conocimiento del japones (significado, etimologia, keigo) y reescritura de trazas de razonamiento que no eran utilizables. No se detalla el numero de tokens ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en japones con el objetivo de evitar intromisiones de palabras o caracteres de otros idiomas.
- Generacion de texto en ingles, chino y coreano manteniendo el idioma solicitado (con fallos documentados en algunos casos de chino simplificado).
- Razonamiento con modo think (etiquetas think), aunque parte de las trazas puede aparecer en ingles.
- Generacion de codigo y llamada a herramientas (tool calling) heredada del modelo base, con resultados internos de 29/30 y 28/30 sobre 30 tareas.
- Respeto del idioma de la instruccion sin cambiar por error a japonés en la mayoria de los casos.
- Uso como base conversacional en motores compatibles con GGUF, como llama.cpp.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multiturno con respuestas en japones natural y con baja mezcla de otros idiomas, adecuado para servicios de atencion al cliente en Japon.
- Asistentes conversacionales localizados: implementacion en aplicaciones japonesas que requieren terminologia y expresiones nativas, con menor probabilidad de incluir CCTV o karacteres no deseados (chino simplificado o hangul).
- Integracion en pipelines de agente con llama.cpp: mediante tool calling y modo think, se puede usar en agentes que ejecutan multiples pasos, con el ejemplo de `llama-server` con contexto de 32768.
- Traduccion y redaccion multilingue ja/en/zh/ko: generacion de correos, avisos y textos formales, con margen de fallo documentado al producir chino simplificado en algunas instrucciones.
- Investigacion y analisis de temas sobre China: el ajuste reduce reescrituras censuradas y ofrece respuestas mas factuales en temas chinos, util para analisis documentales.
- Evaluacion comparativa de alineamiento linguistico: sirve como referencia practica para estudiar efectos de IPO y autodestilacion en la pureza de idioma de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta evaluaciones internas pequenas (52 tareas en japones) que se resumen a continuacion:

| Metrica | Valor |
|---|---|
| Respuestas con mezcla de idiomas (sin think) | 1/52 (1,9 %) |
| Respuestas con mezcla de idiomas (con think) | 5/52 (9,6 %) |
| Respuestas con chino simplificado o hangul (sin think) | 2/52 |
| Respuestas con chino simplificado o hangul (con think) | 6/52 |
| Trazas think con mezcla de idiomas | 6/52 |
| Tareas de tool calling (30) | 29 sin think / 28 con think |
| Calidad percibida de japones (5 puntos, sin think) | 4,06 promedio; 1.er puesto en 54 respuestas |
| Calidad percibida de japones (5 puntos, con think) | 3,48 promedio; 1.er puesto en 54 respuestas |
| Duels 1 contra 1 frente a Enpitsu-JA v2.1 | 57 victorias, 31 empates, 16 derrotas |

Estos datos provienen de evaluaciones exclusivas del autor, con conjuntos pequenos y mezcla de motores (llama.cpp y Strata-Red), por lo que no son comparables a benchmarks publicos estandarizados.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M de 3 fragmentos (aproximadamente 33 GB), se necesita al menos 34-36 GB de VRAM o memoria combinada para cargar los pesos; con contexto 32768 la memoria adicional depende de la longitud real de la conversacion.
- GPU recomendadas: A100 80 GB, H100, A6000 48 GB o configuraciones multi-GPU; una 4090 de 24 GB no puede cargar el modelo completo.
- Consumer GPU: no cabe en una unica GPU de consumo de 24 GB; seria necesario offload a RAM o ejecucion multi-GPU.
- Opciones de despliegue: llama.cpp (`llama-server -m ...-00001-of-00003.gguf -c 32768`), engines compatibles con GGUF y endpoints compatible segun tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chitose-Qwen4-35B-A3B-JA-proto | 55,5B registrados (base 35B-A3B) | No disponible | Mezcla 1,9 % sin think; 4,06 en calidad percebida | Apache-2.0 | GGUF Q4_K_M, 3 fragmentos |
| Enpitsu-JA v2.1 | No disponible | No disponible | Mezcla 3,8 % sin think; 3,58 en calidad percibida | No disponible | GGUF Q4_K_M (referencia de la model card) |
| chitose-Qwen4-35B-A3B-JA (version final v1.0) | No disponible | No disponible | Mejoras en japones, estabilidad y exactitud factica segun el autor | Apache-2.0 | No detallada en la informacion |

## Limitaciones y advertencias

- Es un checkpoint de prototipo; el contenido puede cambiar significativamente en versiones posteriores y el autor recomienda usar la version final v1.0.
- La exactitud factual no fue objetivo de mejora en esta version.
- Parte de las trazas de pensamiento (think) puede escribirse en ingles.
- Los LoRA fusionados sobre pesos Q4_K_M introducen diferencias respecto al BF16 del modelo base.
- Se documenta un fallo en instrucciones que piden chino simplificado, donde puede responder en japones.
- El detector de caracteres empleado no detecta palabras chinas escritas con kanji japoneses, lo que puede subestimar la mezcla.
- El modelo es solo de texto; no incluye soporte de vision (no hay mmproj).
- No se han publicado resultados de benchmarks publicos; las evaluaciones son internas y con pocos casos.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el cumplimiento de la licencia del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto
- Version final v1.0: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Enlaces web proporcionados no relacionados con el modelo (Compound Finance): https://wiki.roninchain.com/guides/defi-101/what-is-compound-finance-borrow-lend-earn y https://www.gate.com/crypto-wiki/article/understand-the-compound-protocol-in-decentralized-finance-20251223
