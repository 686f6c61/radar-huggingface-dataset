# memtrace/aletheia-2

## Resumen

Aletheia 2 es un clasificador de texto basado en el encoder Ettin-encoder-68m, desarrollado por Memtrace, que actua como filtro de decisiones dentro de su producto Cortex. Su funcion es determinar, a partir de una frase capturada durante una sesion de agente de codigo, si esa frase constituye una decision real que merece ser recordada (por ejemplo, "usaremos Postgres para pedidos" o "nunca hagas commit de ficheros generados") o si es simple ruido de conversacion. El modelo se distribuye en formato ONNX INT8 y esta pensado para ejecutarse en local, en un solo hilo de CPU, sin llamadas a red ni inferencia en la nube.

El repositorio incluye dos modelos complementarios: el filtro de decisiones propiamente dicho y un clasificador auxiliar ("record sorter") que ordena los mensajes del usuario bajo los que se produjeron cambios de codigo, priorizando aquellos en los que el humano tomo una decision. Ambos derivan del encoder Ettin-encoder-68m y se han destilado a partir de profesores de mayor tamano (Ettin-400M y Ettin-150M) entrenados con etiquetas generadas por modelos Claude.

La relevancia del modelo reside en su enfoque: en lugar de un LLM generativo, emplea un encoder pequeno y cuantizado que clasifica en siete clases con latencias de decenas de milisegundos por candidato, lo que permite integrar memoria de decisiones en herramientas de codificacion sin coste de infraestructura ni dependencia de servicios externos. Sustituye a Aletheia 1.5, con una reduccion de tamano de aproximadamente cuatro veces y una mejora sustancial en recall sobre conversaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Ettin-encoder-68m), fine-tune para clasificacion de texto |
| Parametros totales | 68M (modelo base); tamano del artefacto INT8: 148 MB por modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (filtro); 512 tokens (record sorter) |
| Tipos de cuantizacion | INT8 (ONNX); se menciona FP32 para el sorter en validacion |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx), tokenizer.json |

## Arquitectura y entrenamiento

El filtro es un fine-tune del encoder Ettin-encoder-68m que recibe una linea de texto con el formato `<speaker>: <sentence> [SEP] change: <changed files> | NO CHANGE`, donde `speaker` puede ser `user`, `assistant` o `commit`. Opcionalmente, si la decision proviene de un commit, se anade el mensaje del commit (espacios colapsados y truncado a 500 caracteres) y hasta seis ficheros modificados, cada uno recortado a sus tres ultimos segmentos de ruta. La salida son siete clases: `noise`, `instruction`, `idea`, `observation`, `decision`, `standing_rule` y `reversal`. Cortex conserva un candidato cuando la suma de probabilidades softmax de `decision`, `standing_rule` y `reversal` supera un umbral dependiente del hablante (usuario 0.36, asistente 0.35, commit 0.25).

El entrenamiento se realizo por destilacion desde profesores Ettin de 400M y 150M parametros, entrenados a su vez sobre 152.360 candidatos etiquetados por Claude Opus 5.5 y Claude Sonnet 5.5 con veredictos de siete clases. Las fuentes de datos incluyen sesiones publicas de agentes de codigo de SWE-chat (ODC-BY), Open-SWE-Traces (CC-BY-4.0), hilos de revision de codigo de SWE-Review-Chat (Apache-2.0) y mensajes de commit de repositorios publicos. El record sorter se entreno de forma analoga: destilacion desde un profesor Ettin-400M sobre 47.158 cambios sin etiquetar, con un profesor entrenado sobre 24.537 cambios de sesiones SWE-chat evaluados por Claude Opus 5.5 y Sonnet 5.5.

## Capacidades

- Clasificacion de texto en siete categorias orientadas a la deteccion de decisiones en conversaciones de desarrollo.
- Distincion entre decisiones puntuales (`decision`), reglas permanentes (`standing_rule`) y reversiones de decisiones previas (`reversal`).
- Uso de contexto de cambio: incorpora los ficheros modificados y, en el caso de commits, el mensaje del commit.
- Clasificacion auxiliar de cambios de codigo para estimar la probabilidad de que el humano haya tomado una decision (record sorter, salida sigmoide).
- Ejecucion en un solo hilo de CPU con ONNX Runtime, sin acceso a red.
- Soporte de truncado configurable en el tokenizer (256 tokens para el filtro, 512 para el sorter).
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling, agentes, vision o audio: no disponible (no son capacidades de este modelo).

## Casos de uso

- Memoria de decisiones en agentes de codigo: integrado en Cortex, el filtro procesa cada frase candidata capturada durante una sesion y decide si se incorpora al almacen de decisiones recordadas, con un coste de 48 ms por candidato en un hilo de CPU.
- Priorizacion de mensajes del usuario: el record sorter ordena los mensajes bajo los que se produjeron cambios de codigo, de modo que los que contienen una decision humana aparecen primero; en sesiones reales, el cuartil superior por puntuacion concentra el 67% de los mensajes con decision.
- Filtrado de commits relevantes: con precision del 80% y recall del 77% sobre commits, puede usarse para extraer decisiones a partir de mensajes de commit en repositorios publicos o internos.
- Preprocesado de datasets de conversaciones: clasificar grandes volumenes de sesiones de agentes para construir corpus de decisiones etiquetadas sin intervencion humana, dado su bajo coste por inferencia.
- Herramientas de documentacion automatica: alimentar un registro de decisiones de arquitectura (ADR) a partir de conversaciones y commits, descartando ruido de trabajo ordinario.
- Analisis de trazabilidad en equipos: identificar en revisiones de codigo y sesiones que cambios responden a una decision explicita del humano, para auditoria o post-mortems.
- Despliegue en entornos sin conectividad: al ejecutarse en ONNX Runtime sobre CPU, es apto para portatiles y entornos aislados donde no se permite inferencia en la nube.

## Benchmarks y rendimiento

Resultados del filtro sobre 800 candidatos retenidos de sesiones reales de codificacion, nunca usados en entrenamiento, comparados con el veredicto mayoritario de los jueces de etiquetado:

| Conjunto | Aletheia 2 (entrada Cortex) | Aletheia 2 (entrada completa) | Aletheia 1.5 |
|---|---|---|---|
| Conversaciones reales | 63% precision, 61% recall | 63%, 63% | 0%, 0% |
| Todos los 800 | 68%, 66% | 67%, 67% | 36%, 3% |
| Commits | 80%, 77% | 80%, 77% | 70%, 9% |

Rendimiento del record sorter:

| Metrica | Valor |
|---|---|
| AUC en validacion (SWE-chat, held out) | 0.903 (FP32), 0.894 (INT8) |
| Sesiones reales held out | el cuartil superior concentra el 67% de los mensajes con decision humana (orden aleatorio: 25%) |
| Tamano | 148 MB (INT8) |
| Velocidad | 156 ms por cambio (mediana, un hilo de CPU) |
| Entrada maxima | 512 tokens |

Datos de eficiencia del filtro: 148 MB (INT8), 48 ms por candidato (mediana, un hilo de CPU), 256 tokens de entrada maxima. La frase aislada, sin los ficheros modificados, solo encuentra el 37% de las decisiones reales en conversaciones.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para CPU. En GPU, el artefacto INT8 de 148 MB ocuparia del orden de 150-200 MB de memoria, aunque no se documenta soporte GPU.
- GPU recomendadas: no disponible; el modelo se distribuye y evalua con `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier CPU moderna; no requiere GPU de consumo. El modelo base de 68M parametros es tambien viable en GPUs de consumo si se convierte, pero no es el escenario soportado.
- Opciones de despliegue: ONNX Runtime (CPU), con tokenizer de la libreria `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 48 ms por candidato (filtro) y 156 ms por cambio (sorter), en mediana con un solo hilo de CPU. El throughput escala con el numero de hilos o procesos, aunque no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Aletheia 2 (filtro) | 68M (base) | 256 tokens | Clasificacion de decisiones (7 clases) | MIT | ONNX INT8 |
| Aletheia 1.5 | no disponible (aprox. 4x mayor) | no disponible | Clasificacion de decisiones | no disponible | no disponible |
| Ettin-encoder-68m (base) | 68M | no disponible | Encoder generico | no disponible | safetensors/ONNX |
| Ettin-400M / Ettin-150M (profesores) | 400M / 150M | no disponible | Profesor de destilacion | no disponible | no disponible |

No se dispone de comparativas publicadas frente a clasificadores genericos de texto (por ejemplo, modelos de sentence classification de proposito general) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta caracterizado.
- Las etiquetas de entrenamiento son juicios de modelos (Claude Opus 5.5 y Sonnet 5.5), no anotaciones humanas directas. En la tarea de determinar si un humano tomo una decision, dos lectores fuertes coinciden en aproximadamente cuatro de cada cinco cambios, lo que acota la certeza maxima alcanzable.
- Dentro de Cortex, el filtro no ve los mensajes circundantes a la frase, lo que reduce algunos puntos de recall (61% frente a 63% en conversaciones reales).
- La frase aislada, sin los ficheros modificados, solo recupera el 37% de las decisiones reales; el rendimiento depende de que se proporcione el contexto de cambio.
- Riesgo de falsos negativos: un candidato rechazado no se borra, pero queda excluido del recall, por lo que decisiones reales pueden no recuperarse.
- Riesgo de falsos positivos: se conservan candidatos que no son decisiones reales, con precision del 63-68% en conversaciones y del 80% en commits.
- Licencia MIT para los pesos; los datos de entrenamiento tienen sus propias licencias (ODC-BY, CC-BY-4.0, Apache-2.0), que deben respetarse en caso de redistribucion o uso derivado.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas conversacionales; su unico uso es la clasificacion.
- El modelo se publica con `inference: false` en la model card, por lo que no esta disponible a traves del endpoint de inferencia de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/memtrace/aletheia-2
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Version anterior: https://huggingface.co/memtrace/aletheia-1.5
- Sitio del producto Memtrace: https://memtrace.io
- Dataset SWE-chat (ODC-BY): no disponible (no se proporciona URL directa)
- Dataset Open-SWE-Traces (CC-BY-4.0): no disponible (no se proporciona URL directa)
- Dataset SWE-Review-Chat (Apache-2.0): no disponible (no se proporciona URL directa)
