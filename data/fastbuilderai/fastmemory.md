# fastbuilderai/FastMemory

## Resumen

FastMemory es una biblioteca de software, no un modelo de lenguaje. La desarrolla fastbuilderai y su funcion es construir una memoria estructurada para agentes de IA: convierte texto en un grafo de funciones, los datos que tocan, quien puede usarlos y que desencadenan, de modo que un agente pueda recuperar informacion relacionada de forma conjunta. El paquete se distribuye como biblioteca Rust con bindings de Python, herramienta de linea de comandos, API REST y servidor MCP. No requiere embeddings.

Su relevancia actual radica en que aborda la recuperacion de memoria en agentes sin depender de vectores: trabaja con coincidencia difusa y estructura de grafo, lo que le permite tolerar errores tipograficos en las consultas. La model card es transparente sobre el estado de la evaluacion: retira explicitamente resultados anteriores presentados como estado del arte y publica tanto victorias como derrotas frente a BM25.

No existen pesos, parametros ni ventana de contexto asociados al artefacto. El repositorio de Hugging Face ocupa 0,0 GB y el propio autor indica que no hay nada que descargar en terminos de modelo. Cualquier ficha que trate FastMemory como un LLM seria incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Biblioteca de recuperacion basada en grafo de funciones y datos, con busqueda difusa; no es una red neuronal |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo generativo; la model card reporta pruebas con historiales de hasta 10M tokens en el harness BEAM) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no aplica (biblioteca Rust, paquete Python en PyPI, crate en crates.io) |

## Arquitectura y entrenamiento

FastMemory no se entrena: es un sistema de indexacion y recuperacion escrito en Rust, con bindings de Python. Su unidad de representacion es un grafo en el que los nodos son funciones, los datos que manipulan, los sujetos autorizados a usarlas y los efectos que disparan. La recuperacion combina coincidencia difusa sobre el texto indexado con el recorrido de relaciones del grafo, sin generar embeddings ni requerir un modelo de codificacion.

La model card no documenta detalles internos del algoritmo de indexacion, del coste de construccion del grafo ni de la complejidad de las consultas. Tampoco describe el proceso de extraccion de entidades y relaciones a partir del texto de entrada. Estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Indexacion de texto en un grafo de funciones, datos, permisos y disparadores.
- Busqueda tolerante a errores tipograficos mediante coincidencia difusa (la consulta de ejemplo "manger aproved" recupera correctamente la politica sobre aprobacion de viajes).
- Recuperacion sin embeddings: no necesita modelo de codificacion ni infraestructura vectorial.
- Biblioteca Rust con bindings de Python, instalable mediante `pip install fastmemory`.
- Herramienta de linea de comandos.
- API REST para integracion con servicios externos.
- Servidor MCP (Model Context Protocol) para conectar la memoria a agentes compatibles.
- Uso en ingles segun el campo de idioma de la model card.

## Casos de uso

- Memoria persistente de agentes conversacionales: el servidor MCP permite que un agente consulte politicas, hechos y relaciones almacenadas entre turnos sin depender de una ventana de contexto larga.
- Recuperacion de politicas corporativas con consultas ruidosas: el modo difuso mantiene recall alto cuando el usuario escribe con errores, como muestran los resultados de SQuAD con palabras mal escritas.
- Base de conocimiento de cumplimiento y permisos: el grafo modela quien puede usar cada funcion y que dispara, lo que sirve para responder consultas sobre autorizaciones y flujos internos.
- Integracion en servicios backend en Rust: el crate permite incorporar la memoria directamente en un servicio de alto rendimiento sin capa de Python.
- Microservicio de recuperacion via REST: desplegar la API y consultarla desde aplicaciones existentes en cualquier lenguaje.
- Sustitucion de busqueda por palabras clave en dominios con vocabulario propenso a erratas: nombres propios, identificadores de producto o transcripciones de voz.
- Prototipado rapido en Python para evaluar estrategias de memoria de agente antes de invertir en infraestructura vectorial.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Recall@5 sobre SQuAD v1.1 validation, comparado con BM25. La negrita marca diferencia significativa (test de McNemar emparejado, p < 0,01).

| Estilo de consulta | FastMemory, 300 parrafos | BM25 | FastMemory, 2.000 parrafos | BM25 |
|---|---:|---:|---:|---:|
| Palabras clave mal escritas | **0,658** | 0,052 | **0,499** | 0,015 |
| Todas las palabras largas mal escritas | **0,580** | 0,427 | **0,436** | 0,330 |
| Una palabra mal escrita | 0,893 | 0,893 | 0,825 | 0,829 |
| Pregunta limpia | 0,938 | 0,952 | 0,903 | **0,919** |
| Solo palabras clave | 0,808 | **0,843** | 0,657 | **0,684** |

Resultados preliminares en BEAM (Agent Memory Benchmark), con 20 preguntas por tamano de historial y ejecutados en abril de 2026 sobre una version anterior:

| Tamano del historial | FastMemory | Hindsight (conjunto completo) |
|---|---:|---:|
| 100K tokens | 80,2% | 73,4% (400 preguntas) |
| 500K tokens | 74,6% | 71,1% (700 preguntas) |
| 1M tokens | 73,9% | 73,9% (700 preguntas) |
| 10M tokens | 58,2% | 64,1% (200 preguntas) |

El autor advierte que 20 preguntas por tamano son insuficientes para ordenar ambos sistemas y que nadie ha reproducido de forma independiente las cifras finales. Asimismo, retira todos los resultados anteriores de FinanceBench, FRAMES, LexGLUE y BEAM: algunos se escribieron a mano sin medirse, el 100% a 10M tokens provenia de una prueba sintetica con tres etiquetas plantadas, y los ficheros marcados como verificados usaban tokens de relleno.

## Requisitos de hardware

- No requiere GPU: es una biblioteca de recuperacion sin inferencia neuronal.
- VRAM estimada: no aplica.
- GPU recomendadas: ninguna.
- Cabe en cualquier maquina que ejecute Rust o Python; el consumo dependera del tamano del indice y del grafo construido, dato no publicado.
- Opciones de despliegue: paquete Python via pip, crate de Rust, binario de linea de comandos, API REST y servidor MCP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Embeddings | Licencia | Resultados publicados |
|---|---|---|---|---|
| FastMemory | Grafo + busqueda difusa | No | MIT | Recall@5 en SQuAD y BEAM preliminar |
| BM25 | Busqueda lexica | No | Algoritmo abierto | Baseline en la propia model card |
| Hindsight | Memoria de agente | no disponible | no disponible | BEAM con conjuntos de 200 a 700 preguntas |

La comparacion con sistemas de memoria basados en embeddings vectoriales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas por si mismo. Solo recupera.
- Solo soporta ingles segun el campo de idioma de la model card.
- Pierde frente a BM25 en consultas de solo palabras clave y en preguntas limpias sobre el conjunto de 2.000 parrafos (0,903 frente a 0,919).
- Los resultados de BEAM se basan en 20 preguntas por tamano y en una version anterior del software; no hay reproduccion independiente.
- El autor ha retirado todos los resultados previos de FinanceBench, FRAMES, LexGLUE y BEAM por falta de verificacion real; no deben citarse.
- El repositorio tiene 0 descargas en Hugging Face y 2 likes, lo que indica una adopcion practicamente nula y ausencia de validacion por terceros.
- La fecha de creacion del repositorio (2026-03-28) y la de actualizacion (2026-12-12) deben interpretarse con cautela.
- Licencia MIT: permite uso comercial y modificacion, pero el soporte empresarial es opcional y de pago.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en dominios distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/fastbuilderai/FastMemory
- Sitio web: https://fastbuilderai.github.io/
- Paquete Python: https://pypi.org/project/fastmemory/
- Crate de Rust: https://crates.io/crates/fastmemory
- Script de benchmark y resultados por pregunta: https://github.com/mahabodi/mahabodi/blob/main/research/bench_retrieval_fastmemory.py
- Pull request de BEAM: https://github.com/hindsightai/agent-memory-benchmark/pull/8
