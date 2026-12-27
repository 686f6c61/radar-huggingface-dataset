# empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF

## Resumen

OpenFrontier-4B-Spark2.6-GRPO-GGUF es la distribucion en formato GGUF del checkpoint empero-ai/OpenFrontier-4B-Spark2.6-GRPO, un modelo de lenguaje de 4.112.079.360 parametros publicado por Empero (empero.org) para llama.cpp y runtimes basados en el. Partiendo de Spark-X2.6-4B en su variante abliterated de FrostWolfAI, el modelo fue sometido a SFT, DPO y GRPO offline sobre el dataset OpenFrontier-10K, con el objetivo declarado de medir el efecto de un lanzamiento viral de datos sobre el rendimiento real del modelo.

El repositorio incluye cuatro cuantizaciones (Q8_0, Q4_K_M, BF16 y una Q2_K con receta personalizada) con plantilla de chat embebida y soporte de razonamiento mediante etiquetas think. Se trata de un lanzamiento de investigacion no comercial: el modelo base tiene los rechazos eliminados (abliterated) y no se anadio entrenamiento de seguridad.

La relevancia practica es acotada y conviene ser explicito: el propio autor documenta que la receta empeoro el rendimiento matematico en todas las etapas medidas (78 aciertos de 128 en MATH-500 frente a 101 del modelo fuente, p < 0.001) y recomienda usar el modelo fuente si el objetivo es matematicas. Sirve como artefacto reproducible de investigacion y como ejemplo de cuantizacion consciente de las capas iniciales, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa -c 16384 |
| Tipos de cuantizacion | Q8_0 (4.375 GB), Q4_K_M (2.600 GB), BF16 (8.230 GB), Q2_K personalizada con primeras 6 capas en 4 bits (1.890 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0, solo investigacion no comercial; uso comercial requiere licencia aparte |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 17.1 GB |
| Modelo base | empero-ai/OpenFrontier-4B-Spark2.6-GRPO (cuantizado) |
| Dataset de entrenamiento | aimar00/OpenFrontier-10K |
| Commit de llama.cpp probado | 358311e5 |

## Arquitectura y entrenamiento

No se detallan en la informacion disponible el numero de capas, dimensiones, tipo de atencion ni la composicion del corpus de preentrenamiento mas alla de la referencia a OpenFrontier-10K. El pipeline de ajuste si esta documentado y consta de tres fases secuenciales sobre Spark-X2.6-4B abliterated: SFT, DPO y GRPO offline, todas ellas medidas en el checkpoint bf16 y no en los ficheros GGUF.

La innovacion tecnica mas concreta corresponde a la cuantizacion: con la receta estandar Q2_K la perplejidad subia de 16.7 a 66.6 en el checkpoint GRPO porque las primeras capas no toleran compresion de 2 bits. Empero fija las seis primeras capas a 4 bits, lo que baja la perplejidad a 26.53 con un fichero un 6 % mayor. Q4_K_M y Q2_K emplean matriz de importancia construida con texto de Wikipedia y ejemplos del dataset. La plantilla de chat va embebida en el GGUF y cada respuesta comienza con un bloque de etiquetas think que el consumidor debe recortar antes de mostrarlo a usuarios finales.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activado por defecto (etiquetas think en cada respuesta).
- Razonamiento aritmetico y resolucion de problemas matematicos, con rendimiento inferior al modelo fuente segun las propias mediciones del autor.
- Formato de chat compatible con la plantilla Jinja embebida en el GGUF (flag --jinja en llama-server).
- Funcionamiento con llama.cpp mediante cuantizaciones de 2 a 8 bits y fichero BF16 de referencia.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y carga directa en runtimes que consumen GGUF, como Ollama o LM Studio, aunque solo llama.cpp esta probado por el autor.
- No dispone de capacidades de vision, audio ni tool calling documentadas en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion reproducible sobre el impacto de datasets pequenos en modelos de 4B: el repositorio publica checkpoint, dataset y mediciones antes y despues de cada fase (SFT, DPO, GRPO), lo que permite replicar el analisis con llama.cpp y las mismas semillas de muestreo.
- Estudio de tecnicas de cuantizacion agresiva: la receta Q2_K con las seis primeras capas en 4 bits y la matriz de importancia documentada sirven como caso de referencia para comparar perplejidad y calidad entre Q8_0, Q4_K_M y BF16.
- Evaluacion academica de modelos abliterated: el modelo permite medir el comportamiento de una version sin rechazos en tareas controladas de seguridad y alineamiento, en entorno sin exposicion a usuarios finales.
- Experimentacion local en equipos con poca VRAM: el fichero Q4_K_M de 2.600 GB cabe en GPU de gama media o incluso en CPU, lo que facilita pruebas de inferencia con contexto configurable via llama-server -c.
- Docencia y demostracion de decodificacion autoregresiva con modo thinking: la salida con etiquetas think resulta util para mostrar el coste en tokens de la fase de razonamiento y como recortarla en pipelines de postprocesado.
- Generacion de texto en ingles para tareas no criticas de exploracion, como lluvia de ideas o borradores, siempre que se aplique revision humana y no se comercialice la salida.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q4_K_M | BF16 | Q2_K | Modelo fuente |
|---|---|---|---|---|---|
| Perplejidad (muestra Wikipedia) | 16.85 | 18.60 | 16.69 | 26.53 | No disponible |
| Aciertos en 4 preguntas simples (un intento) | 4 de 4 | 3 de 4 | 4 de 4 | 4 de 4 | No disponible |
| MATH-500 (128 problemas, checkpoint bf16) | No medido en GGUF | No medido en GGUF | 78 de 128 | No medido en GGUF | 101 de 128 (106 con temperature=1.0, top_p=0.95, sin top-k) |
| Tamano del fichero (GB decimales) | 4.375 | 2.600 | 8.230 | 1.890 | No aplica |

Las cifras de MATH-500 corresponden a la comparacion entre el checkpoint GRPO y el modelo fuente Spark-X2.6-4B, con p < 0.001 a favor del segundo. La prueba de las cuatro preguntas no es un benchmark segun el propio autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8.2 GB para BF16, 4.4 GB para Q8_0, 2.6 GB para Q4_K_M y 2.0 GB para Q2_K, mas el margen de cache KV correspondiente al contexto configurado; con -c 16384 el margen adicional puede ser relevante y no se publica la cifra exacta.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU consumer con 8 GB o mas puede ejecutar Q8_0 y Q4_K_M sobreescribiendo requerimientos, aunque el autor solo certifica el funcionamiento con llama.cpp en CPU o GPU sin detallar la plataforma de prueba.
- Viabilidad en GPU consumer: Q4_K_M y Q2_K caben en tarjetas de 4 GB o en inferencia CPU; Q8_0 requiere entorno de 6 GB o mas; BF16 necesita 10 GB o mas para trabajar con holgura.
- Opciones de despliegue: llama.cpp (commit 358311e5 probado), llama-server con toolkit --jinja, y carga directa en Ollama o LM Studio segun el autor, sin pruebas publicadas en estos dos ultimos.
- Ajustes de muestreo para llama.cpp: --temp 0.6 --top-p 0.95 --top-k 50 en el ejemplo de la model card, con el aviso de que el modelo fuente funciona mejor en matematicas con temperature=1.0, top_p=0.95 y sin top-k.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Spark2.6-GRPO-GGUF | 4.112.079.360 | No disponible | 78 de 128 en MATH-500 (bf16); perplejidad GGUF de 16.69 a 26.53 | Empero Research License v1.0 (no comercial) | Hugging Face, GGUF |
| empero-ai/OpenFrontier-4B-Spark2.6-GRPO | 4.112.079.360 | No disponible | 78 de 128 en MATH-500 | Empero Research License v1.0 | Hugging Face, checkpoint completo |
| FrostWolfAI/Spark-X2.6-4B-abliterated | No disponible | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B | No disponible | No disponible | 101 de 128 (106 con ajustes recomendados) | No disponible | Hugging Face |

La diferencia clave frente a las tres alternativas es el empaquetado GGUF y la licencia: el modelo fuente de FrostWolfAI mantiene Apache-2.0, mientras que esta distribucion se publica bajo una licencia de investigacion no comercial, aunque esa restriccion no altera los terminos del modelo original segun el propio autor.

## Limitaciones y advertencias

- Revision de seguridad: el modelo base esta abliterated, es decir, sin mecanismos de rechazo, y no se ha anadido entrenamiento de seguridad. No debe desplegarse sin evaluacion propia y salvaguardas adicionales.
- Regresion en matematicas: el autor confirma que la receta SFT + DPO + GRPO empeoro el rendimiento en matemticas en todas las etapas medidas, con 78 aciertos frente a 101 del modelo fuente en MATH-500.
- Licencia: Empero Research License v1.0, solo uso en investigacion no comercial; el uso comercial exige licencia separate por correo a hello@empero.org.
- Idioma: solo ingles; no hay evaluacion documentada en castellano ni en otros idiomas.
- Sesgos: no se publica analisis de sesgos de genero, raza, religion o cualquier otro eje.
- Riesgo de alucinacion: no se aportan mediciones especificas; el modo thinking obligatorio y los resultados matematicos por debajo del fuente sugieren baja fiabilidad en tareas de precision sin verificacion externa.
- Salida con etiquetas think: cada respuesta abre un bloque de razonamiento que debe filtrarse antes de mostrar contenido a usuarios finales; en Q2_K se han observado etiquetas think mal cerradas.
- Cuantizacion: Q2_K empeora claramente la perplejidad (26.53 frente a 16.69 en BF16); solo se recomienda si el espacio es critico.
- Compatibilidad: solo llama.cpp (commit 358311e5) esta probado; Ollama y LM Studio se mencionan como opciones sin verificar.
- Sin metricas de produccion: no hay datos de latencia, throughput, ni comportamiento bajo carga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Modelo base (checkpoint completo): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- Dataset de entrenamiento: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Sitio del autor: https://empero.org
- Modelo fuente abliterated: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF/blob/main/LICENSE
