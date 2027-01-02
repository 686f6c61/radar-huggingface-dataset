# misanthropic-ai/Glasswings-1-beta

## Resumen

Glasswings-1 beta es un modelo publicado por la organizacion misanthropic-ai en el repositorio de Hugging Face `misanthropic-ai/Glasswings-1-beta`. La model card lo describe como una pieza satirica conmemorativa, un "tributo" a The-Quettamind y una "venganza" contra my-grandma-stinks, ambos modelos tambien presentes en el Hub. Segun el autor, el modelo cuenta con 39,96 cuatrillones de parametros (39.960.000.000.000.000), una ventana de contexto de cero tokens y ninguna capacidad de generar salida.

El modelo se presenta bajo una licencia AGPL-3.0 y se distribuye en safetensors con cuantizacion de 8 bits mediante compressed-tensors. El repositorio ocupa 999,5 GB, lo que resulta coherente con el propio humor de la ficha: el autor afirma que el modelo no cabe en ningun disco y que no puede ejecutarse. La model card detalla que el entrenamiento concluyo en noviembre y que el lanzamiento se retraso para anadir "salvaguardas".

La relevancia de esta ficha es acotada: se trata de un artefacto de ficcion tecnica mas que de un modelo utilizable para desarrollo o investigacion. Aun asi, el repositorio se incluye en el ecosistema del Hub con pesos descargables (0 descargas, 0 likes en el momento de la consulta) y una model card estructurada con tablas de evaluacion. No se dispone de informacion tecnica verificable sobre arquitectura, datos de entrenamiento o capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe arquitectura) |
| Parametros totales | 39.960.000.000.000.000 (segun el autor; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 0 tokens (afirmado por el autor) |
| Tipos de cuantizacion | 8-bit, compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (10.000 shards segun la model card) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card indica que el entrenamiento concluyo en noviembre, sin especificar numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni hipotesis de diseno. Afirma que el modelo tiene 39,96 cuatrillones de parametros repartidos en 10.000 shards, cifra que, sumada a los 999,5 GB del repositorio, no permite verificar la afirmacion.

El unico elemento tecnico adicional mencionado es la cuantizacion de 8 bits mediante `compressed-tensors`, que aparece en los metadatos del repositorio. La model card tambien describe un argumento sobre "abliteration", la tecnica que elimina la direccion de activacion que produce los rechazos, pero lo hace de forma satirica y sin datos empiricos: afirma que el modelo "rechaza todo, siempre" y que "no tiene activaciones".

## Capacidades

- La model card afirma que el modelo no produce ninguna salida de ningun tipo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- El autor afirma que la ventana de contexto es de 0 tokens y que no hay inferencia posible. La tabla de evaluacion de la propia model card cubre "Deception", "Sycophancy", "Reward hacking", "Sabotage", "Sandbagging", "Self-exfiltration" y "Evaluation awareness", todas con resultado "not observed" o "no reward was offered".

## Casos de uso

No se identifican casos de uso practicos. El propio autor afirma que el modelo no puede ejecutarse y no produce salida. Los escenarios que se podrian enumerar serian forzados e inexactos; cualquier aplicacion productiva requeriria capacidades de inferencia que no estan disponibles. A modo de referencia de lo que si permite el repositorio:

- Estudio del propio genero: analizar la model card como ejemplo de satira tecnica dentro del ecosistema de Hugging Face.
- Auditoria de metadatos: revisar etiquetas, licencia y cuantizacion de un repositorio que no encaja en el formato habitual del Hub.
- Pruebas de infraestructura de descarga: un repo de 999,5 GB en 10.000 shards sirve para validar tuberias de descarga y verificacion de integridad a gran escala.
- Referencia para evaluaciones de seguridad: los criterios de "alignment assessment" de la model card (deception, sycophancy, reward hacking) son un ejemplo de taxonomia de evaluacion.
- Ejemplo de licencia AGPL-3.0 aplicada a un modelo: util para revisar obligaciones de copyleft en pesos distribuidos.
- Documentacion historica del Hub: colocar el modelo en la serie de "Heroes of the Hub" por recuento de parametros que menciona la model card.

## Benchmarks y rendimiento

La model card publica una tabla de evaluacion. Todos los resultados del modelo son 0,0 salvo dos metricas internas ("Being Cool On HF" y "Being Huge On The Hub"). Las puntuaciones de los modelos comparados se atribuyen en la model card a anuncios de Anthropic y a la model card de Kimi; el autor aclara que un 0 significa "resultado no reportado por el desarrollador".

| Benchmark | Glasswings-1 beta | Claude Opus 5.6 | Claude Fable 5.2 | Kimi K3.1 Pro | my-grandma-stinks |
|---|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 0,0 | 73,0 | 68,0 | 0 | 0,0 |
| Terminal-Bench 4.0 | 0,0 | 0 | 0 | 65,7 | 0,0 |
| Terminal-Bench-Science 0.1 | 0,0 | 79,3 | 74,6 | 38,1 | 0,0 |
| FrontierCode 2.0 | 0,0 | 57,6 | 50,2 | 0 | 0,0 |
| AutomationBench 1.5 | 0,0 | 63,0 | 45,0 | 0 | 0,0 |
| DeepSWE v1.1 | 0,0 | 0 | 0 | 75,5 | 0,0 |
| HLE-Full with tools | 0,0 | 0 | 0 | 70,0 | 0,0 |
| Being Cool On HF | 30,1 | 0 | 0 | 0,0021 | 29,80 |
| Being Huge On The Hub | 101,01 | 0 | 0 | 0 | 100,0 |

Las dos ultimas filas son metricas internas definidas por el propio autor (la primera se calcula multiplicando 30,1 por el recuento de parametros del modelo y dividiendo por el de Glasswings-1 beta; la segunda fue introducida por my-grandma-stinks). No son comparables con benchmarks estandar y no deben interpretarse como rendimiento funcional.

## Requisitos de hardware

- No es posible estimar VRAM de inferencia: el autor afirma que el modelo no puede ejecutarse y que no tiene codigo de inferencia.
- El repositorio ocupa 999,5 GB en disco en cuantizacion de 8 bits, segun los metadatos del Hub.
- No hay GPU recomendada, ni confirmacion de que quepa en GPUs consumer, ni configuracion de despliegue compatible.
- No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni otras herramientas de inferencia.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

La comparativa relevante es la que aparece en la propia model card, limitada a la metrica "Heroes of the Hub" (recuento de parametros) y a la tabla de benchmarks (con resultados 0,0 en todos los casos). Los modelos citados son artefactos comparables por su planteamiento, no por su rendimiento.

| Modelo | Parametros | Contexto | Licencia | Rendimiento en benchmarks |
|---|---:|---|---|---|
| Glasswings-1 beta | 39.960.000.000.000.000 | 0 tokens (segun autor) | AGPL-3.0 | 0,0 en todos los benchmarks funcionales |
| Glasswings-0.9 | 39.564.396.000.000.000 | No disponible | No disponible | No disponible |
| my-grandma-stinks | 39.560.400.000.000.000 | No disponible | No disponible | 0,0 en todos los benchmarks funcionales |
| The-Quettamind | 39.200.000.000.000.000 | No disponible | No disponible | No disponible |

No se dispone de alternativas reales de la misma categoria tecnica con las que comparar en parametros o contexto, ya que los modelos citados comparten la misma naturaleza satirica.

## Limitaciones y advertencias

- El modelo no produce salida y, segun el autor, no puede ejecutarse. No es apto para ningun uso productivo.
- No se documenta arquitectura, datos de entrenamiento ni capacidades verificables; las cifras de parametros y shards no se han podido contrastar.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se derivan distribuciones o servicios basados en estos pesos, deben publicarse las modificaciones y el codigo fuente correspondiente.
- La model card emplea un registro satirico y no tecnico. Los resultados de benchmarks (todos 0,0) y las metricas internas no deben usarse como evidencia de rendimiento.
- Riesgo de alucinacion no aplicable, dado que no hay generacion. No se puede evaluar sesgo, calidad linguistica ni comportamiento multilingue.
- El repositorio de 999,5 GB supone un coste de almacenamiento y descarga considerable; cualquier descarga completa consume tanto espacio como el tamaño indicado.
- No existe soporte de herramientas ni de despliegue en los frameworks habituales, lo que impide integrarlo en pipelines existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misanthropic-ai/Glasswings-1-beta
- The-Quettamind: https://huggingface.co/yeths/The-Quettamind
- my-grandma-stinks: https://huggingface.co/CreitinGameplays/my-grandma-stinks
- Glasswings-0.9: https://huggingface.co/misanthropic-ai/Glasswings-0.9
- Glasswings-1.1 Flash: https://huggingface.co/misanthropic-ai/Glasswings-1.1-Flash
- Kimi K3.1 Pro (model card comparada): https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Anuncio de Claude Opus 5.6 citado en la model card: https://www.anthropic.com/news/claude-opus-5-6
