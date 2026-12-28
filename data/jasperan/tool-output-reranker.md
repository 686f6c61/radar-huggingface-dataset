# jasperan/tool-output-reranker

## Resumen
Tool Output Reranker es un cross-encoder pequeno (22,7 millones de parametros) desarrollado por jasperan, afinado sobre cross-encoder/ms-marco-MiniLM-L6-v2. Su proposito es reducir el ruido que los agentes de codigo leen en las salidas de herramientas: dada una pregunta o intencion del agente, puntua cada linea de una salida de herramienta para decidir cuales se conservan y cuales se descartan. Esta pensado para poda de contexto (context pruning) en sesiones de agentes de codigo.

El modelo se distribuye en safetensors y ONNX, se puede ejecutar en CPU sin GPU y se integra dentro de Oracle AI Database mediante un script de instalacion, ademas de usarse en Python con sentence-transformers. Es el ranker por defecto de Oracle Vector Agent y, segun su autoria, mejora de forma clara a rerankers generalistas mas grandes en tareas de seleccion de lineas relevantes de salidas de herramientas.

Con 126 descargas y 1 "like" en el momento de la consulta, es un modelo muy reciente (creado el 25 de diciembre de 2026) y con adopcion incipiente, orientado a un nicho concreto: pipelines de agentes de programacion que necesitan recortar contexto de forma selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (basado en cross-encoder/ms-marco-MiniLM-L6-v2) |
| Parametros totales | 22.713.601 (aproximadamente 23 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; lee aproximadamente 62 tokens de la pregunta |
| Tipos de cuantizacion | ONNX con pesos de 8 bits (archivo de 24 MB); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
Es un cross-encoder de la familia MiniLM-L6 (BERT de 6 capas) con 22,7 millones de parametros, afinado para puntuar pares (pregunta, linea) y ordenar lineas dentro de una salida de herramienta. La entrada esperada tiene el formato `linea | encabezado o inicio del bloque | 4 lineas anteriores | 4 lineas siguientes`, es decir, la linea objetivo junto con su contexto inmediato, lo que permite al modelo usar estructura (indentacion, encabezados) y vecindad para decidir la relevancia.

El entrenamiento usa 24.516 ejemplos,publicados en el dataset jasperan/tool-output-reranker-data (26.501 filas: 24.516 de entrenamiento, 604 de desarrollo y 1.381 de test). Los datos proceden del split de entrenamiento de Squeez (10.508 ejemplos, revision f7a8618) y de 14.008 ejemplos del corpus de entrenamiento de SWE-Pruner Pro. No se describe en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Puntuacion y ordenacion (ranking) de lineas de salida de herramientas de agentes de codigo segun su relevancia para una pregunta del agente.
- Cross-encoder para text-ranking, integrable con sentence-transformers (clase CrossEncoder).
- Ejecucion en CPU, sin necesidad de GPU ni PyTorch en el escenario de base de datos.
- Integracion nativa en Oracle AI Database mediante prediccion SQL (funcion PREDICTION sobre el modelo TOOL_OUTPUT_RERANKER).
- Exportacion ONNX con tokenizador y pesos de 8 bits incluidos, con el 96% de coincidencia en las primeras lineas respecto a los pesos completos, segun la informacion proporcionada.
- Uso en ingles unicamente.
- Orientado a poda de contexto (context pruning) en pipelines de agentes, no a generacion de texto.

## Casos de uso
- Poda de contexto en agentes de codigo: dado un resultado de herramienta con cientos o miles de lineas (logs, salidas de tests), el modelo puntua cada linea frente a la pregunta del agente y conserva las mas relevantes, reduciendo tokens enviados al modelo generativo.
- Integracion en Oracle AI Database: mediante la funcion PREDICTION en SQL, un equipo puede ordenar lineas almacenadas en tablas junto a los datos, sin sacar la informacion fuera de la base de datos.
- Analisis de logs de CI/CD: filtrar lineas de error relevantes frente al ruido de peticiones exitosas, aplicando el modelo sobre salidas largas de tests y compilaciones.
- Triaje de errores en sesiones SWE (software engineering): priorizar las lineas que explican un fallo cuando el agente pregunta "por que falla X", apoyandose en el contexto de bloque y lineas vecinas.
- Reduccion de costes en pipelines de agentes: al descartar lineas irrelevantes antes de la llamada al LLM principal, se reducen tokens de entrada y latencia en produccion.
- Prototipado rapido en Python: con sentence-transformers, desarrolladores pueden incorporar el ranking a scripts de agentes locales con pocas lineas de codigo y sin GPU.
- Evaluacion y filtrado de salidas en herramientas de mineria de datos: ordenar resultados de consultas o extracciones textuales para mostrar primero las lineas mas relevantes al usuario.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre dos conjuntos de test de salidas reales de herramientas de agentes de codigo (Squeez y SWE-Pruner Pro). "Order" mide con que frecuencia una linea necesaria puntua por encima de otra linea de la misma salida (0,5 es azar); "Top 10%" es la proporcion de lineas necesarias entre las mejores de la decima parte.

| Modelo | Parametros | Squeez: order | Squeez: top 10% | SWE-Pruner Pro: order | SWE-Pruner Pro: top 10% |
|---|---:|---:|---:|---:|---:|
| Este modelo, v2 | 23 M | 0,929 | 79,1% | 0,820 | 63,6% |
| Este modelo, v1 | 23 M | 0,898 | 72,1% | 0,545 | 30,5% |
| gte-reranker-modernbert-base | 150 M | 0,897 | 70,5% | 0,529 | 30,2% |
| bge-reranker-v2-m3 | 568 M | 0,868 | 63,7% | 0,541 | 30,4% |
| ms-marco-MiniLM-L6-v2 (base) | 23 M | 0,857 | 62,8% | 0,608 | 34,5% |
| ms-marco-MiniLM-L12-v2 | 33 M | 0,856 | 62,8% | 0,578 | 33,6% |
| mxbai-rerank-base-v1 | 184 M | 0,816 | 55,5% | 0,561 | 33,4% |
| Sin modelo (solapamiento de palabras) | - | 0,715 | 45,7% | 0,544 | 31,7% |

Los intervalos de confianza al 95% son de ±0,02 o menos para "order". La propia model card advierte de una ventaja del modelo evaluado: fue entrenado con las particiones de entrenamiento de esos dos datasets, mientras que los rerankers generalistas no. En 108 salidas de sesiones privadas (documentos, scripts, produccion de video) etiquetadas por un modelo de lenguaje, el rendimiento cae a "order" de 0,57 (v1: 0,54; mejor modelo de la tabla: 0,59), y en Oracle Vector Agent la proporcion de lineas necesarias conservadas sube del 25% al 29% con el mismo tamano.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 22,7 millones de parametros, la huella es minima y cabe con holgura en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se indican GPU concretas; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, aunque no es necesario su uso.
- Opciones de despliegue: sentence-transformers en Python, ONNX Runtime (archivo ONNX de 24 MB con tokenizador y pesos de 8 bits), Oracle AI Database (script install.py) y text-embeddings-inference, segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles; el repositorio ocupa 0,3 GB y la instalacion en base de datos tarda aproximadamente un minuto una vez descargada la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Order Squeez | Order SWE-Pruner Pro | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tool-output-reranker (este) | 23 M | 0,929 | 0,820 | Apache 2.0 | Hugging Face |
| gte-reranker-modernbert-base | 150 M | 0,897 | 0,529 | No disponible en la informacion | Hugging Face |
| bge-reranker-v2-m3 | 568 M | 0,868 | 0,541 | No disponible en la informacion | Hugging Face |
| ms-marco-MiniLM-L6-v2 | 23 M | 0,857 | 0,608 | No disponible en la informacion | Hugging Face |
| mxbai-rerank-base-v1 | 184 M | 0,816 | 0,561 | No disponible en la informacion | Hugging Face |

Los alternativos son rerankers de proposito general; la comparativa procede de la model card del autor, con la salvedad ya indicada sobre la ventaja de entrenamiento del modelo evaluado.

## Limitaciones y advertencias
- Rendimiento limitado fuera del dominio de entrenamiento: en salidas de texto no relacionadas con codigo (documentos, scripts, video), "order" cae a 0,57, por lo que conviene medir antes de confiar en el modelo.
- Sesgo hacia el ingles: el modelo solo soporta ingles, segun los metadatos.
- Entrada truncada: el modelo lee aproximadamente 62 tokens de la pregunta, por lo que hay que colocar lo relevante al principio.
- Las puntuaciones son logits y no probabilidades; solo sirven para ordenar lineas de una misma salida, no para comparar entre resultados distintos.
- El formato de entrada recomendado (`linea | encabezado | antes | despues`) influye en el rendimiento; lineas sueltas funcionan peor.
- La comparativa de benchmarks tiene una ventaja de entrenamiento del propio modelo frente a los rerankers generalistas, segun reconoce la model card.
- La version ONNX de 8 bits coincide con los pesos completos en las primeras lineas el 96% de las veces, no el 100%.
- Licencia Apache 2.0: permite uso comercial con los requisitos de atribucion de la licencia.
- Adopcion escasa en el momento de la consulta (126 descargas, 1 "like"), lo que limita la evidencia externa de robustez en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker
- Script de instalacion: https://huggingface.co/jasperan/tool-output-reranker/resolve/main/install.py
- Archivo ONNX: https://huggingface.co/jasperan/tool-output-reranker/blob/main/oracle/tool-output-reranker.onnx
- Script de benchmark: https://huggingface.co/jasperan/tool-output-reranker/blob/main/eval/benchmark.py
- Dataset jasperan/tool-output-reranker-data: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Dataset KRLabsOrg/tool-output-extraction-swebench (Squeez): https://huggingface.co/datasets/KRLabsOrg/tool-output-extraction-swebench
- Repositorio Oracle Vector Agent: https://github.com/jasperan/oracle-vector-agent
- arXiv 2604.04979: https://arxiv.org/abs/2604.04979
- arXiv 2607.18213: https://arxiv.org/abs/2607.18213
