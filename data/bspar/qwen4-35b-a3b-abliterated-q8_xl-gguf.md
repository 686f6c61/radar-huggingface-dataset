# bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha corresponde a una build GGUF cuantizada en 8 bits (esquema Q8_XL) de la variante "abliterated" publicada por el usuario orcarouter, distribuida por bspar bajo licencia Apache 2.0.

La particularidad de esta version es doble: por un lado, el proceso de "abliteration" elimina total o parcialmente los mecanismos de rechazo del modelo original, produciendo un modelo sin censura; por otro lado, la cuantizacion Q8_XL mantiene en BF16 las capas criticas (atencion, experto compartido, indexer, proyecciones de hiper-conexion, bloque draft, embeddings, tabla engram y proyector de vision) mientras cuantiza a Q8_0 los expertos enrutados y la cabeza de salida.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), dispone de una tabla engram (n-gramas) de 41 GB almacenada en BF16 sin perdida, y esta pensado para ejecutarse con llama.cpp. Su relevancia actual radica en que demuestra que la cuantizacion a 8 bits con un esquema mixto no degrada de forma medible el rendimiento frente a BF16 en una bateria de 2.191 muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion, experto compartido, indexer, hiper-conexiones y bloque draft (decodificacion especulativa), mas tabla engram (n-gramas) y proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun la nomenclatura del modelo |
| Parametros activos | ~3B (A3B, segun la nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_XL (mixto: Q8_0 en expertos enrutados y cabeza de salida; BF16 en atencion, experto compartido, indexer, hiper-conexiones, bloque draft, embeddings, tabla engram y proyector de vision); existe build hermana Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 como origen) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo incorpora componentes adicionales poco habituales: un indexer, hiper-conexiones con proyecciones ascendentes, un bloque draft para decodificacion especulativa, una tabla engram (n-gramas) de gran tamano almacenada en BF16 y un proyector de vision para entrada multimodal (image-text-to-text).

Esta build concreta no ha sido entrenada de nuevo: es una conversion y cuantizacion de orcarouter/Qwen4-35B-A3B-abliterated (safetensors BF16), que a su vez deriva de Qwen/Qwen4-35B-A3B. El proceso de abliteration modifica los pesos para suprimir los comportamientos de rechazo. La cuantizacion se realizo con llama.cpp v1.1.1 (convert_hf_to_gguf.py y llama-quantize) sin matriz de importancia y sin recuantizacion, de modo que ningun tensor se almacena por debajo de 8 bits. El cuerpo del modelo ocupa 41,0 GB, la tabla engram otros 41,0 GB y el proyector de vision 0,9 GB, para un total de 82,9 GB repartidos en dos ficheros GGUF divididos mas el mmproj.

## Capacidades

- Generacion de texto y razonamiento en dominios generales (MMLU-Pro: 83,6-84,2% de acierto en la evaluacion del autor).
- Entrada multimodal imagen-texto mediante el proyector de vision BF16 (pipeline image-text-to-text).
- Function calling y tool calling: evaluado con BFCL (78,0-79,5%), incluyendo llamadas multiples, paralelas, paralelas multiples, sus variantes live y categorias de irrelevancia.
- Seguimiento de instrucciones verificables: IFEval con puntuacion estricta (92,1-92,6%).
- Razonamiento multi-paso sobre narrativas largas: MuSR (72,4-73,2%).
- Manejo de contexto extenso: InfiniteBench longbook choice (83-87%) y code debug (86-87%).
- Generacion de codigo Python ejecutable: BigCodeBench (59,0-59,7%, ejecutado en Docker).
- Decodificacion especulativa mediante bloque draft incluido en el modelo.
- Soporte de agentes y razonamiento multi-paso (derivado de BFCL y MuSR).
- Capacidades multilingues limitadas a ingles y chino.
- Modo sin censura (abliterated): elimina los mecanismos de rechazo del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con function calling (BFCL ~79%) para consultar sistemas externos, y su naturaleza abliterated permite responder sin rechazos en dominios sensibles como salud o legal.
- Generacion de codigo en produccion: con 59-60% en BigCodeBench y 86-87% en deteccion de bugs en bases de codigo grandes, puede integrarse en pipelines de CI/CD para revision de codigo y generacion de tests.
- Analisis de documentos extensos: InfiniteBench longbook choice (83-87%) indica capacidad de responder preguntas sobre novelas o documentos completos en contexto, util para resumen y extraccion de informacion en contratos o informes.
- Agentes autonomos con herramientas: BFCL evalua llamadas paralelas y multiples, lo que permite orquestar varios servicios en un solo turno; el bloque draft acelera la generacion en despliegues con llama.cpp.
- Asistente multimodal: el proyector de vision permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas tecnicos en aplicaciones de soporte.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated con evaluacion reproducible (2.191 muestras, seeds fijas), sirve para estudiar el efecto de la supresion de rechazos en el rendimiento.
- Evaluacion de cuantizacion: la comparativa BF16 vs Q8_0 vs Q8_XL vs MLX 43 GB publicada por el autor es un caso de uso en si mismo para decidir el formato de despliegue.
- Razonamiento multi-paso en narrativas: MuSR (72-73%) lo hace adecuado para tareas de deduccion sobre historias largas o expedientes.

## Benchmarks y rendimiento

Resultados publicados por el autor de la build (porcentaje de acierto; la ultima columna es el semiancho de muestreo al 95% de la puntuacion BF16):

| Tarea | n | BF16 | BF16 seed 2 | Q8_0 | Q8_XL | MLX 43 GB | +/- |
|---|---|---|---|---|---|---|---|
| MMLU-Pro | 500 | 84,2 | 83,8 | 84,2 | 83,6 | 83,6 | 3,2 |
| BFCL | 400 | 78,0 | 79,0 | 77,8 | 79,5 | 79,5 | 4,1 |
| IFEval | 541 | 92,1 | 91,3 | 92,6 | 92,1 | 93,2 | 2,3 |
| MuSR | 250 | 73,2 | 71,2 | 71,2 | 72,4 | 74,4 | 5,5 |
| InfiniteBench longbook choice | 100 | 84,0 | 86,0 | 87,0 | 83,0 | 84,0 | 7,2 |
| InfiniteBench code debug | 100 | 86,0 | 87,0 | 86,0 | 87,0 | 87,0 | 6,8 |
| BigCodeBench | 300 | 59,0 | 59,7 | 59,7 | 59,7 | 62,3 | 5,6 |

Conclusiones del autor: la segunda semilla BF16 se mueve hasta 2 puntos por si sola (MuSR, longbook choice); toda puntuacion cuantizada queda a menos de 3 puntos de la referencia y dentro del semiancho de muestreo. El analisis por muestra (test de McNemar) indica que las diferencias no superan el azar. El esquema Q8_XL no aporta mejora medible sobre Q8_0 a la resolucion de esta bateria.

## Requisitos de hardware

- VRAM estimada para inferencia: la build Q8_XL completa pesa 82,9 GB (41,0 GB cuerpo + 41,0 GB tabla engram + 0,9 GB proyector). El cuerpo solo, en Q8_0, rondaria los 37-41 GB; el modelo en BF16 completo superaria los 110 GB.
- GPU recomendadas: para la build completa, A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 4090 24 GB no bastan para el conjunto con la tabla engram; si se omite o se sirve aparte, una RTX 4090 24 GB o RTX 5090 32 GB pueden alojar el cuerpo en cuantizaciones menores).
- Cabe en consumer GPU: solo parcialmente; la build Q8_XL completa no cabe en una unica GPU de consumo. La build hermana Q8_0 y cuantizaciones inferiores (no publicadas en este repo) serian las opciones para una RTX 4090.
- Opciones de despliegue: llama.cpp (formato nativo, con soporte de split GGUF), Ollama (a partir del GGUF), servidores compatibles con la API de OpenAI (el autor evaluo con oMLX Splash y API compatible con OpenAI). vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo incluye bloque draft para decodificacion especulativa, que reduce la latencia en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated Q8_XL (este) | ~35B totales, ~3B activos | no disponible | MMLU-Pro 83,6; BFCL 79,5; BigCodeBench 59,7 | Apache 2.0 | GGUF en Hugging Face (82,9 GB) |
| orcarouter/Qwen4-35B-A3B-abliterated MLX 43 GB | ~35B totales, ~3B activos | no disponible | MMLU-Pro 83,6; BFCL 79,5; BigCodeBench 62,3 | Apache 2.0 | MLX, solo texto, ~6,2 bits/peso |
| bspar/Qwen4-35B-A3B-abliterated-Q8_0 | ~35B totales, ~3B activos | no disponible | MMLU-Pro 84,2; BFCL 77,8; BigCodeBench 59,7 | Apache 2.0 | GGUF Q8_0 |
| Qwen/Qwen4-35B-A3B (base original) | ~35B totales, ~3B activos | no disponible | no disponible en esta informacion | Apache 2.0 | safetensors BF16 |

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo estan suprimidos, por lo que puede generar contenido inapropiado, peligroso o sesgado sin filtros. Requiere moderacion externa en produccion.
- Riesgo de alucinacion: como todo LLM de su tamano, puede inventar hechos; no hay datos especificos de calibracion en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Longitud de contexto no disponible: no se puede confirmar el tamano real de ventana, aunque las pruebas de InfiniteBench sugieren soporte de contexto extenso.
- Tamano de descarga muy elevado (82,9 GB) por la tabla engram en BF16; el despliegue completo exige hardware de gama alta o multi-GPU.
- La evaluacion publicada es del propio autor de la build, con 2.191 muestras y semianchos de muestreo de 2-7 puntos, por lo que las diferencias pequenas no son concluyentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated pueden tener terminos de uso adicionales que deben revisarse.
- La cuantizacion Q8_XL no muestra ventaja medible sobre Q8_0 en la bateria evaluada; elegir Q8_0 reduce el tamano sin perdida apreciable.
- El pipeline declarado es image-text-to-text, pero la evaluacion publicada es solo de texto; el rendimiento multimodal no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF
- Build hermana Q8_0: https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness de evaluacion Inspect: https://inspect.aisi.org.uk/
