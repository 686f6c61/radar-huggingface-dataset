# MouseWurX/Wicked-Dory2.0-4B-GGUF

## Resumen

Wicked-Dory2.0-4B-GGUF es una cuantización en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario MouseWurX mediante su método propio denominado WickTrim, que combina cuantización de precisión mixta con matrices de importancia (imatrix). El modelo base lo desarrolla NVIDIA Labs dentro de su línea Nemotron, y se trata de un modelo denso de tipo "looped" (con iteraciones recurrentes sobre capas) orientado a razonamiento: genera razonamiento interno antes de responder.

Con 4.116.202.816 parámetros en total (aproximadamente 4,1 mil millones), el principal atractivo de esta versión es su tamaño reducido: los ficheros GGUF van de 1,5 GB a 3,0 GB, lo que permite ejecutarlo íntegramente en tarjetas gráficas de consumo modestas, incluidas GPUs con 2-4 GB de VRAM. La información disponible no detalla la longitud de contexto ni el conjunto de idiomas más allá del inglés.

Es relevante ahora porque NVIDIA publicó el modelo original el 20-22 de diciembre de 2026 y esta cuantización apareció el 26 de diciembre de 2026, solo unos días después, ofreciendo una alternativa lista para llama.cpp con tamaños que caben en hardware muy limitado. No es una publicación oficial de NVIDIA; el autor declara explícitamente que NVIDIA no respalda esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de tipo looped (capas iteradas recurrentemente); etiquetado como "dense" y "looped" |
| Parametros totales | 4.116.202.816 (~4,1B) |
| Parametros activos | No aplica (modelo denso, sin mezcla de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M (precisión mixta con imatrix, método WickTrim) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (campo license: other con license_name: openmdw-1.1) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 15,2 GB (conjunto completo de cuantizaciones) |
| Tamaños de fichero individuales | 1,5 GB (IQ2_S) a 3,0 GB (Q5_K_M) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Pipeline | text-generation |
| Librería | gguf (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de NVIDIA Labs de aproximadamente 4,1 mil millones de parámetros con una arquitectura "looped", en la que las capas se aplican de forma iterada o recurrente. Es un modelo de razonamiento: la model card lo describe como "un modelo pequeño que piensa antes de responder", lo que implica generación de razonamiento interno previo a la respuesta (etiquetas think). La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La contribución específica de esta publicación es el método de cuantización WickTrim, desarrollado por MouseWurX, que produce GGUF de precisión mixta guiados por una imatrix. El autor publica métricas de fidelidad frente al modelo BF16 completo, medidas como la tasa de coincidencia del siguiente token: los ficheros IQ2_S, IQ2_M, IQ3_XXS e IQ3_M alcanzan respectivamente un 87,0 %, 88,9 %, 91,6 % y 93,8 % de coincidencia media con el modelo original, con desgloses por dominio (Wikipedia, código, medicina, ciencia e ingeniería, matemáticas y llamadas a herramientas). El autor advierte que el fichero de 1,5 GB tiene 11 veces el error del de 2,4 GB, y reconoce que en Wikipedia las cuantizaciones de Xylolabs son mejores en los tamaños de 1,8, 2,1, 2,7 y 3,0 GB (entre un 8 % y un 26 % más de error en esta versión).

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation.
- Razonamiento explícito: el modelo "piensa antes de responder", generando una cadena de razonamiento interna antes de la respuesta final (etiquetas think).
- Razonamiento matemático: la model card evalúa la fidelidad de la cuantización en el dominio de matemáticas, con tasas de coincidencia del 89,9 % a 95,1 % en los ficheros IQ2_S a IQ3_M.
- Generación y comprensión de código: evaluado en el dominio de código (88,4 % a 94,4 % de coincidencia en IQ2_S a IQ3_M).
- Llamadas a herramientas (tool calls): evaluado específicamente como dominio, con coincidencia del 93,6 % a 96,9 % en IQ2_S a IQ3_M.
- Conocimiento sobre medicina, ciencia e ingeniería y Wikipedia: dominios evaluados en la tabla de fidelidad del autor.
- Ejecución en llama.cpp sobre hardware de consumo, gracias al formato GGUF.
- No hay capacidades de visión, audio ni multimodalidad declaradas (etiqueta "Text Only").

## Casos de uso

- Asistentes conversacionales en local: el modelo soporta conversaciones multi-turno y puede desplegarse en tarjetas de 2-4 GB, lo que lo hace adecuado para prototipos de asistente personal en portátiles o equipos con GPUs modestas.
- Razonamiento en dispositivos con recursos limitados: los ficheros IQ2_S e IQ2_M, de 1,5 y 1,6 GB, permiten ejecutar un modelo de razonamiento en GPUs con 1,5-2 GB libres, escenario relevante para edge computing o pruebas offline.
- Agentes con llamadas a herramientas: la fidelidad en tool calls frente al modelo original (93,6-96,9 %) lo hace viable para agentes que encadenan funciones externas en flujos de varios pasos, siempre en inglés.
- Generación y revisión de código asistida: el modelo muestra buenas tasas de fidelidad en el dominio de código (88-94 % en los tamaños pequeños), útil como asistente de programación local sin coste de API.
- Tutoring o resolución de problemas matemáticos paso a paso: el modo de razonamiento previo a la respuesta es útil para explicar la resolución de ejercicios, con la salvedad de que la cuantización agresiva introduce divergencias.
- Clasificación o extracción de texto con razonamiento en pipelines de CI/CD o scripts de servidor: al consumir pocos recursos, puede integrarse en pipelines donde no haya GPUs de datacenter, ejecutando llama.cpp en CPU o GPU compartida.
- Pruebas comparativas de cuantizaciones: dado que el autor documenta la fidelidad por dominio de cada tamaño, es un modelo útil para investigar el efecto de la cuantización en modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica métricas de fidelidad de la cuantización frente al modelo BF16 (tasa de coincidencia del siguiente token), no benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.).

Tabla de fidelidad frente al modelo original (datos del autor):

| Fichero | Descarga | VRAM solo del fichero | Media | Wikipedia | Código | Medicina | Ciencia e ingeniería | Matemáticas | Tool calls |
|---|---|---|---|---|---|---|---|---|---|
| 1.5GB-IQ2_S | 1,5 GB | 1,4 GB | 87,0 % | 81,4 % | 88,4 % | 84,8 % | 83,8 % | 89,9 % | 93,6 % |
| 1.6GB-IQ2_M | 1,6 GB | 1,5 GB | 88,9 % | 84,0 % | 90,0 % | 87,0 % | 86,3 % | 91,4 % | 94,5 % |
| 1.8GB-IQ3_XXS | 1,8 GB | 1,7 GB | 91,6 % | 88,1 % | 92,4 % | 90,0 % | 89,8 % | 93,5 % | 95,7 % |
| 2.1GB-IQ3_M | 2,1 GB | 1,9 GB | 93,8 % | 91,2 % | 94,4 % | 92,6 % | 92,6 % | 95,1 % | 96,9 % |
| 2.4GB-IQ4_XS | 2,4 GB | 2,2 GB | No disponible | | | | | | |
| 2.7GB-Q4_K_M | 2,7 GB | 2,5 GB | No disponible | | | | | | |
| 3.0GB-Q5_K_M | 3,0 GB | 2,8 GB | No disponible | | | | | | |

## Requisitos de hardware

- VRAM estimada para la inferencia: el autor indica que la memoria gráfica ocupada por el fichero va de 1,4 GB (IQ2_S) a 2,8 GB (Q5_K_M). Como el modelo es denso y no tiene expertos que mover a memoria RAM, todo excepto los embeddings de palabras debe caber en la tarjeta para velocidad completa.
- GPU recomendadas: no se especifican modelos concretos; con estos tamaños cabe en GPUs de consumo de 4 GB en adelante, y los ficheros más pequeños caben en tarjetas de 2 GB.
- Cabe en GPU de consumo: sí; al menos los ficheros IQ2_S e IQ2_M deberían caber en GPUs con 1,5-2 GB libres, y todos los ficheros en GPUs de 4 GB o más.
- Opciones de despliegue: llama.cpp (etiqueta de la model card), y cualquier herramienta compatible con GGUF (p. ej. Ollama, aunque no aparece mencionada en la información); el repositorio se marca como endpoints_compatible.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 15,2 GB, lo que incluye todas las variantes de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Dory2.0-4B-GGUF (esta versión, MouseWurX) | 4,1B denso, looped | No disponible | Fidelidad frente a BF16: 87-93,8 % en IQ2_S a IQ3_M; sin benchmarks de calidad | OpenMDW-1.1 | GGUF en HF, 24.053 descargas |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original, NVIDIA) | 4,1B denso, looped | No disponible | Modelo de referencia (100 % por definición) | OpenMDW-1.1 | BF16 en HF, fuente oficial del modelo |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (Xylolabs) | 4,1B denso, looped | No disponible | Según el autor de esta ficha, mejor que Wicked en Wikipedia en 1,8/2,1/2,7/3,0 GB (8-26 % menos de error) | No disponible en la información | GGUF en HF |

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado con language: en; no hay evidencia de soporte multilingüe.
- Alucinación: es un riesgo inherente a los modelos de 4B; la cuantización introduce divergencias adicionales frente al BF16, más acusadas en los tamaños pequeños (el autor señala 11 veces más error en el fichero de 1,5 GB que en el de 2,4 GB).
- Sesgos conocidos: no se documenta información sobre sesgos en la model card.
- No es un lanzamiento oficial de NVIDIA: el autor aclara explícitamente que NVIDIA no respalda esta versión; para uso crítico se recomienda consultar el modelo BF16 oficial.
- Restricciones de licencia: licencia OpenMDW-1.1; no se detallan en la información los términos exactos para uso comercial, por lo que deben verificarse en el fichero LICENSE.
- Rendimiento inferior en Wikipedia: el autor reconoce que las cuantizaciones de Xylolabs tienen entre un 8 % y un 26 % menos de error en Wikipedia en los tamaños de 1,8, 2,1, 2,7 y 3,0 GB.
- Memoria: al ser un modelo denso, todo el fichero salvo los embeddings debe residir en VRAM para velocidad completa; si no cabe, el rendimiento cae por el trasiego a RAM.
- Longitud de contexto, benchmarks de calidad y throughput no disponibles: deben medirse antes de usar en producción.
- Ficheros IQ4_XS, Q4_K_M y Q5_K_M sin métricas de fidelidad publicadas ("not saved").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF
- Modelo base (BF16, NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizaciones alternativas (Xylolabs): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Papel técnico de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código de WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Historial de subidas (original NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/commits/main
- Historial de subidas (esta versión): https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/commits/main
- Licencia OpenMDW-1.1: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/blob/main/LICENSE
