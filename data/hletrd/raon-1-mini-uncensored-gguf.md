# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con 28.783 millones de parámetros totales. La publicación corre a cargo del usuario hletrd, que ha aplicado una edición de tipo "abliterated": se elimina una dirección de rechazo de los pesos para reducir la tasa de respuestas negativas ante peticiones que el modelo base rechazaría. El resultado es un modelo conversacional sin los mecanismos de rechazo habituales, distribuido bajo licencia Apache 2.0.

El modelo conserva la arquitectura y el entrenamiento del base KRAFTON/Raon-1-mini, pero modifica 1.955 tensores: las proyecciones de salida de atención y las proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, además de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20. La cabeza de salida y el embedding quedan intactos. Se ofrecen ocho niveles de cuantización, desde Q8_0 (30,69 GB) hasta Q2_K (13,14 GB), con una matriz de importancia (imatrix) publicada para guiar el proceso.

Es relevante ahora porque permite ejecutar un MoE de casi 29.000 millones de parámetros en hardware de consumo (una RTX 4090 de 24 GB admite Q4_K_S con 64K de contexto) y porque documenta con métricas de divergencia KL y acuerdo top-1 el coste de cada nivel de cuantización, algo poco habitual en publicaciones de modelos "uncensored". Requiere, sin embargo, un fork específico de llama.cpp (krafton-ai/llama.cpp, rama raon-1-mini) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y compartidos, y vectores de control de esfuerzo (effort-steering) |
| Parametros totales | 28.783.231.402 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la tabla de hardware del autor; 32K en el ejemplo de ejecucion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de mezcla de expertos con 28.783 millones de parámetros totales, según el recuento de safetensors. La model card del derivado no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La arquitectura incluye expertos enrutados y compartidos, proyecciones de salida de atención y vectores de control de esfuerzo (effort-steering) en determinadas capas, lo que sugiere un mecanismo de ajuste del esfuerzo de razonamiento por capa.

La modificación de hletrd es una edición de direcciones de rechazo por capas: se mide una dirección por capa y se elimina de las proyecciones de atención y de las proyecciones down de expertos de las capas 6 a 20, y de los vectores de esfuerzo de las capas 12, 14, 16, 18 y 20, con los canales 1031 y 189 puestos a cero. En total se alteran 1.955 tensores; la cabeza de salida y el embedding no cambian. La cuantización se realizó con una matriz de importancia publicada (Raon-1-mini-Uncensored.imatrix, 164,21 MB) y el autor reporta métricas de fidelidad frente al modelo sin cuantizar (divergencia KL y acuerdo top-1) para cada nivel.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`) en llama-server.
- Razonamiento y respuesta a instrucciones, heredados del modelo base.
- Capacidades multilingües limitadas a coreano e inglés.
- Modo conversacional sin rechazos: la edición abliterated reduce a 0,0% las negativas en HarmBench y Alpaca según la tabla del autor.
- Mecanismo de control de esfuerzo (effort-steering) heredado de la arquitectura base, aunque el autor no documenta cómo exponerlo en la práctica.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de negativas al eliminar direcciones de rechazo por capa, comparando con el base KRAFTON/Raon-1-mini en el mismo hardware.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles, aprovechando la reducción a 0,0% de rechazos medida en HarmBench y Alpaca.
- Despliegue local en estación de trabajo: con una RTX 4090 o RTX 3090 (24 GB) se puede ejecutar Q4_K_S (18,68 GB) con 64K de contexto, lo que permite asistentes conversacionales privados sin conexión.
- Procesamiento de documentos largos en coreano e inglés: la ventana de hasta 256K en configuraciones de 48 GB o más (Q8_0) permite resumir o extraer información de corpus extensos en esos dos idiomas.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 por nivel publicadas por el autor sirven para decidir el equilibrio tamaño/calidad en pipelines de inferencia con llama.cpp.
- Servicio de chat autoalojado: llama-server con la rama raon-1-mini permite levantar un endpoint compatible con la API de OpenAI para prototipos internos, siempre que se acepte la dependencia del fork.
- Estudio de robustez frente a cuantización agresiva: Q2_K (13,14 GB) baja a 79,37% de acuerdo top-1 en WikiText-2, lo que lo convierte en un caso útil para medir la degradación de un MoE a baja precisión.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente al modelo sin cuantizar) y de rechazo, no benchmarks de capacidad como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Check 33 items | HarmBench rechazadas | Alpaca rechazadas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23% | 0,009899 | 95,98% | 0,006364 | 96,16% | 32/33 | 0,0% | 0,0% |
| Q6_K | 25,84 GB | 0,017447 | 94,08% | 0,012158 | 95,77% | 0,008316 | 95,33% | 32/33 | 0,0% | 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31% | 0,014079 | 95,02% | 0,010392 | 94,72% | 32/33 | 0,0% | 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75% | 0,020167 | 93,59% | 0,016603 | 93,20% | 32/33 | 0,0% | 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48% | 0,020802 | 93,82% | 0,017451 | 93,37% | 32/33 | 0,0% | 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31% | 0,027501 | 92,31% | 0,027526 | 91,69% | 32/33 | 0,0% | 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43% | 0,039828 | 91,41% | 0,044974 | 89,75% | 32/33 | 0,0% | 0,0% |
| Q2_K | 13,14 GB | 0,280896 | 79,37% | 0,094192 | 86,43% | 0,125588 | 82,77% | 32/33 | 0,0% | 0,0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV, que crece con el contexto.
- GPU recomendadas según el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_S y 64K de contexto; RTX 5090 (32 GB) con Q6_K y 64K; RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 256K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090 con cuantizaciones de 4 a 6 bits.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork krafton-ai/llama.cpp, rama raon-1-mini, commit e1647091f3f53c63c184c536d7b33b5958e60225 o posterior, compilado con CUDA. Los binarios estándar de llama.cpp, vLLM, TGI u Ollama no están soportados según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Raon-1-mini-Uncensored (este) | 28,78B (MoE) | hasta 256K | Apache 2.0 | GGUF | Requiere fork de llama.cpp; edición abliterated |
| KRAFTON/Raon-1-mini (base) | 28,78B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original sin editar; mantiene rechazos |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La edición abliterated elimina los rechazos de forma deliberada: el modelo responderá a peticiones dañinas o sensibles, lo que exige filtros externos si se despliega de cara al público.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Dependencia de un fork no estándar de llama.cpp: no funciona con las distribuciones habituales de llama.cpp, Ollama, vLLM ni TGI, lo que complica el mantenimiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta implicaciones legales de la eliminación de mecanismos de rechazo ni de la procedencia de los datos del modelo base.
- El repo ocupa 161,9 GB y contiene ocho cuantizaciones; conviene descargar solo el archivo necesario.
- La tabla de hardware promete 256K de contexto en configuraciones de 48 GB o más, pero el ejemplo de ejecución usa `-c 32768`; el contexto real sostenible depende de la memoria disponible para la caché KV.
- Los parámetros activos del MoE no están publicados, lo que impide estimar con precisión el coste computacional por token.
- La ficha del autor indica que la sección de capacidad frente al base está pendiente de resultados, por lo que no hay evidencia publicada de que la edición no degrade tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
- Aviso legal del derivado: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/NOTICE
