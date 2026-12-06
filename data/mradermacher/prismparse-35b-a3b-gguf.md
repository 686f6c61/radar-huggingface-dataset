# mradermacher/PrismParse-35B-A3B-GGUF

## Resumen

PrismParse-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo PrismParse-35B-A3B, publicado por el usuario mradermacher a partir de los pesos originales de flintglass. Se trata de un modelo conversacional de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales, lo que lo situa en la franja de los 35B, y con un diseno A3B que sugiere aproximadamente 3.000 millones de parametros activos por token.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace directamente utilizable con llama.cpp y con entornos compatibles con endpoints, y esta pensado para inferencia local en hardware de consumo o servidores modestos gracias a su reducido numero de parametros activos. El repositorio ocupa 195 GB e incluye un conjunto amplio de cuantizaciones estaticas, desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo MoE de 35B en formato listo para desplegar, aunque la informacion publica disponible es muy limitada: no se detallan licencia, idiomas, pipeline ni resultados de benchmarks, por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna del modelo original mas alla de lo que se deduce del nombre: un transformer con mezcla de expertos de 35B parametros totales y aproximadamente 3B activos. No se detalla el numero de expertos, el mecanismo de enrutamiento, la atencion utilizada ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se especifican los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF o DPO, ni sobre procesos de alineacion. La unica informacion tecnica concreta del repositorio es que las cuantizaciones se generaron con quantize_version 2, con output_tensor_quantised activado y convert_type hf, a partir de los pesos originales de flintglass/PrismParse-35B-A3B.

## Capacidades

- Generacion de texto conversacional: el tag conversational indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere que puede servirse a traves de APIs compatibles con el formato de endpoints.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en una maquina de sobremesa y mantener conversaciones multi-turno, aprovechando su naturaleza MoE para reducir el coste de inferencia frente a un modelo denso de 35B.
- Prototipado rapido de chatbots: al estar disponible en GGUF con cuantizaciones desde Q2_K, permite levantar un servidor de chat en hardware modesto para validar flujos de producto antes de invertir en infraestructura.
- Inferencia en el borde con recursos limitados: las variantes Q3_K_S y Q2_K reducen el peso del modelo lo suficiente como para caber en GPUs de consumo con poca VRAM, util para demos y entornos de desarrollo.
- Servicio de API autoalojado: gracias al tag endpoints_compatible, puede integrarse detras de una capa compatible con endpoints para ofrecer generacion de texto a aplicaciones internas sin depender de proveedores externos.
- Experimentacion e investigacion: investigadores que necesiten comparar el comportamiento de un MoE de 35B con 3B activos frente a modelos densos pueden usar estas cuantizaciones para iterar rapidamente sin grandes clusters.
- Fine-tuning y evaluacion posterior: las cuantizaciones F16 y Q8_0 sirven como referencia de calidad para medir la degradacion introducida por cuantizaciones mas agresivas en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, aproximadamente 65-70 GB; en Q8_0, unos 35-37 GB; en Q4_K_M, unos 20-22 GB; en Q3_K_M, unos 16-18 GB; en Q2_K, unos 12-14 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: para F16 y Q8_0, A100 80 GB o H100; para Q4_K_M y Q5_K_M, una RTX 4090 de 24 GB o una A6000 de 48 GB; para Q3_K_M y Q2_K, GPUs de 16 GB como la RTX 4080 o la RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4_K_S, Q3_K_M, Q3_K_S y Q2_K, siempre que el contexto utilizado no incremente demasiado el uso de memoria KV.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints y cualquier runtime que acepte GGUF; vLLM y TGI requeririan conversion a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismParse-35B-A3B-GGUF | 34,66B | Aproximadamente 3B | No disponible | No disponible | GGUF |
| Modelos MoE de ~30-35B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos densos de ~7-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada, por lo que no puede confirmarse el uso comercial sin consultar el modelo original de flintglass.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo.
- El riesgo de alucinacion es desconocido y no puede acotarse sin benchmarks ni evaluaciones publicadas.
- No se especifican los idiomas soportados; el rendimiento en castellano es incierto.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad conversacional; se recomienda validar con Q4_K_M o superior en produccion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en la comunidad ni validacion externa.
- El tamano del repo (195 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismParse-35B-A3B-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismParse-35B-A3B
