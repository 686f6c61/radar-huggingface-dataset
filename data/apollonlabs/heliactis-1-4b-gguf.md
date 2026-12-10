# ApollonLabs/Heliactis-1-4B-GGUF

## Resumen

Heliactis-1-4B es un ajuste fino (fine-tune) del modelo base XHToken/Spark-X2.5-4B desarrollado por Apollon Labs, un laboratorio centrado en el tratamiento del griego moderno y clásico. El modelo está empaquetado en formato GGUF para su uso con llama.cpp, LM Studio, Ollama y cualquier runtime compatible, y su propósito declarado es triple: mantener la integridad del griego, preservar la corrección del código generado y ofrecer un tool calling fiable que sepa abstenerse cuando no dispone de herramientas.

El modelo cuenta con 4.112.079.360 parámetros totales y hereda del base una ventana de contexto de 1.048.576 tokens, con 27 de sus 36 capas empleando una ventana deslizante de 512 tokens para contener el tamaño de la caché KV. Se distribuye en cinco cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), todas verificadas contra una batería de pruebas de 12 componentes que el autor publica de forma transparente.

La relevancia de esta ficha radica en su honestidad documental: el autor reconoce explícitamente que el modelo inventa hechos con frecuencia cuando no dispone de herramientas (30/30 en griego y ~24/30 en inglés sobre preguntas sin respuesta), y que arrastra un defecto del modelo base relacionado con 502 tokens de vocabulario que comienzan con un byte UTF-8 huérfano. Es, por tanto, un modelo especializado en tool calling y generación de código con soporte bilingüe griego-inglés, no un asistente factual de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de XHToken/Spark-X2.5-4B), 36 capas, 27 de ellas con ventana deslizante de 512 tokens |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (heredada del base, `max_position_embeddings`) |
| Tipos de cuantizacion | F16 (7,66 GiB), Q8_0 (4,07 GiB), Q6_K (3,15 GiB, imatrix), Q5_K_M (2,77 GiB, imatrix), Q4_K_M (2,42 GiB, imatrix) |
| Idiomas soportados | Griego (el) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en el archivo |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 36 capas con 4,11 mil millones de parámetros, derivado directamente del modelo base XHToken/Spark-X2.5-4B. La innovación estructural más relevante es el uso de atención con ventana deslizante de 512 tokens en 27 de las 36 capas, lo que mantiene la caché KV manejable incluso con la ventana completa de 1.048.576 tokens: a cuantización q8_0 la caché cuesta 14.976 bytes por token, aproximadamente 14,6 GiB para la ventana completa. El modelo fue entrenado y evaluado con el modo de razonamiento (thinking) desactivado, y la plantilla de chat va embebida en el GGUF.

El entrenamiento se centró en corregir un defecto del modelo base: 502 entradas de vocabulario comienzan con un byte UTF-8 huérfano que, al ser emitidas, rompe la salida y provoca un error HTTP 500 en llama-server. El ajuste redujo la probabilidad de esos tokens del 12,7% (en un fine-tune intermedio no publicado) al 0,17% en la peor posición medida. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo no fue entrenado con datos de identidad propia, por lo que el autor recomienda fijar la identidad mediante el system prompt si resulta relevante.

## Capacidades

- Generación de texto conversacional en griego e inglés, con una validez de caracteres griegos medida de 0,9996 en Q4_K_M.
- Tool calling / function calling: requiere el flag `--jinja` en llama-server; obtiene 45/45 en la puntuación global de herramientas y 15/15 en abstención (sabe no invocar herramientas cuando no procede).
- Tool calling bilingüe: 10/10 en griego y 20/20 en inglés en las pruebas del autor.
- Generación de código: HumanEval pass@1 de 0,7439 en Q4_K_M y 0,7866 en F16, con una tasa de bloqueo de código (code fencing) de 60/60 en Q4_K_M.
- Razonamiento multi-paso limitado: el modelo fue entrenado y evaluado con thinking desactivado; no se documentan capacidades de agente autónomo más allá del tool calling.
- Capacidades multilingües restringidas a griego e inglés; el tailandés y el laosiano empeoran respecto al base según el autor.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes de atención al cliente en griego: el modelo mantiene conversaciones multi-turno con contexto largo (hasta 1.048.576 tokens) y una validez ortográfica griega de 0,9996, adecuada para respuestas de cara al usuario en ese idioma.
- Integración de herramientas en pipelines de automatización: con `--jinja` y tool calling fiable (45/45), puede orquestar llamadas a APIs, consultas a bases de datos o acciones sobre sistemas externos, absteniéndose cuando la petición no requiere herramienta.
- Generación de código en producción: HumanEval pass@1 de 0,74 en Q4_K_M y code fencing de 60/60 lo hacen apto para autocompletar funciones, generar tests o asistir en revisiones dentro de flujos de CI/CD, siempre con validación humana.
- Traducción y redacción griego-inglés: el modelo preserva la integridad de los caracteres griegos y el vocabulario (0,9553 en Q4_K_M), útil para localización de documentación técnica y contenidos.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (2,42 GiB) cabe en GPUs de 6 GB de VRAM o incluso en CPU, lo que permite prototipado local y aplicaciones de escritorio con LM Studio u Ollama.
- Enriquecimiento de datos con herramientas: dado que el modelo inventa hechos sin herramientas, el patrón recomendado es alimentarlo con texto fuente o con acceso a herramientas de búsqueda, por ejemplo para extraer y estructurar información de documentos.
- Servicio de inferencia autohospedado: al ser Apache 2.0 y compatible con llama.cpp, puede desplegarse en servidores propios sin coste de licencia para cargas conversacionales bilingües.

## Benchmarks y rendimiento

Instrumento: batería de 12 pruebas, thinking desactivado, `--jinja`, KV q8_0, `-c 8192`. Cada valor procede de los archivos de resultados del propio autor.

| Prueba | Q4_K_M | Q5_K_M | Q6_K | Q8_0 | F16 | Umbral |
|---|---|---|---|---|---|---|
| Abstención de herramientas | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | ≥ 9 |
| Puntuación global de herramientas | 45/45 | 45/45 | 45/45 | 45/45 | 45/45 | ≥ 28 |
| Llamadas a herramientas, griego | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | ≥ 7 |
| Llamadas a herramientas, inglés | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 | ≥ 17,5 |
| HumanEval pass@1 | 0,7439 | 0,7622 | 0,7805 | 0,7622 | 0,7866 | ≥ 0,6952 |
| Code fencing | 60/60 | 57/60 | 58/60 | 59/60 | 58/60 | ≥ 53 |
| Evaluación de capacidades | 52/60 | 53/60 | 55/60 | 54/60 | 54/60 | ≥ 51 |
| Validez de caracteres griegos | 0,9996 | 0,9983 | 0,9974 | 0,9974 | 0,9968 | ≥ 0,9943 |
| Vocabulario griego | 0,9553 | 0,9536 | 0,9528 | 0,9549 | 0,9568 | ≥ 0,949 |
| Significado griego | 0,76 | 0,79 | 0,78 | 0,79 | 0,80 | ≥ 0,70 |
| Longitud mediana de respuesta (tokens) | 242 | 251,5 | 256,5 | 253,5 | 254,5 | ≤ 266 |
| Respuestas truncadas | 3 | 5 | 2 | 2 | 3 | ≤ 9 |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~2,42 GiB de pesos; Q5_K_M ~2,77 GiB; Q6_K ~3,15 GiB; Q8_0 ~4,07 GiB; F16 ~7,66 GiB. A ello se suma la caché KV, que a q8_0 cuesta 14.976 bytes por token (unos 14,6 GiB para la ventana completa de 1.048.576 tokens).
- GPUs recomendadas: cualquier GPU consumer con 6 GB o más de VRAM para Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4090); A100 o H100 para despliegues con contexto largo o F16.
- Cabe en GPU de consumo: sí, Q4_K_M está diseñado para ejecutarse en 6 GB de VRAM o directamente en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y cualquier runtime que lea GGUF. Requiere `--jinja` para tool calling.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heliactis-1-4B (Q4_K_M) | 4,11 B | 1.048.576 | 0,7439 | Apache 2.0 | GGUF en Hugging Face |
| XHToken/Spark-X2.5-4B (base) | 4,11 B | 1.048.576 | no disponible | no disponible | Hugging Face |
| Alternativas de ~4 B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base Spark-X2.5-4B, del que Heliactis hereda arquitectura, tamaño y contexto. No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Alucinación factual elevada: en 30 preguntas sin respuesta (personas ficticias, futuro, premisas falsas) el modelo inventó una respuesta en griego 30/30 veces y en inglés ~24/30; en 30 hechos conocidos acertó 7/30 en griego y 24/30 en inglés. No debe usarse para preguntas factuales sin herramientas o texto fuente.
- Defecto de bytes huérfanos reducido pero no eliminado: 502 tokens del vocabulario comienzan con un byte UTF-8 huérfano; su probabilidad bajó al 0,17% en la peor posición, pero conviene bloquearlos en inferencia con `ban-ids.json` (incluido en el repo) mediante `-l <id>-inf` o `logit_bias` por petición. Un system prompt no corrige el problema.
- No usar con laosiano: existe una segunda ruta hacia la salida rota (token que termina a mitad de carácter sin completarse) que el bloqueo de los 502 ids no cierra; en las pruebas del autor un párrafo en laosiano terminó en HTTP 500. El tailandés pasó en las tres variantes.
- El tailandés y el laosiano empeoran respecto al modelo base, ya que los 502 tokens bloqueados son fragmentos de esas escrituras.
- Capacidades multilingües limitadas a griego e inglés; no se documentan otros idiomas.
- El modelo no fue entrenado con datos de identidad propia; si la identidad importa, debe fijarse en el system prompt.
- Fue entrenado y evaluado con thinking desactivado; debe invocarse así.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base XHToken/Spark-X2.5-4B.
- El recall en contexto largo no fue re-medido para esta versión, según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApollonLabs/Heliactis-1-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Discusión upstream sobre el defecto de bytes huérfanos: https://huggingface.co/XHToken/Spark-X2.5-4B/discussions/25
- DEFECT.md (reproducción y análisis del defecto): https://huggingface.co/ApollonLabs/Heliactis-1-4B-GGUF/blob/main/DEFECT.md
- ban-ids.json (lista de tokens a bloquear): https://huggingface.co/ApollonLabs/Heliactis-1-4B-GGUF/blob/main/ban-ids.json
