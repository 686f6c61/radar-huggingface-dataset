# ashishchoudharycodes/friend-llm-28m

## Resumen

`friend-llm-28m` es un modelo de lenguaje publicado por el usuario ashishchoudharycodes en Hugging Face, con identificador `ashishchoudharycodes/friend-llm-28m` y licencia MIT. Por el nombre, se trata de un modelo conversacional ("friend") de aproximadamente 28 millones de parametros, un rango de tamano que lo situa en la categoria de modelos pequenos aptos para ejecucion en CPU o GPU de consumo. El registro se creo el 31 de diciembre de 2026 y no acumula descargas ni "likes" en el momento de la consulta.

La model card publicada no contiene mas informacion que la declaracion de licencia MIT: no se documentan arquitectura, datos de entrenamiento, idiomas ni formato de pesos. Tampoco se indica el pipeline de la tarea en los metadatos de Hugging Face. Por tanto, los datos tecnicos disponibles son minimos y la mayor parte de las especificaciones debe considerarse no disponible hasta que el autor amplie la documentacion.

Su relevancia actual es limitada: se trata de un experimento o proyecto personal sin documentacion tecnica ni evaluacion publica. Resulta util unicamente como referencia de modelos de muy bajo parametraje bajo licencia permisiva, pero no hay evidencia publicada de calidad de generacion, soporte multilingue ni rendimiento en tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer decoder-only de ~28M, sin confirmar) |
| Parametros totales | aproximadamente 28 millones (inferido del nombre, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No disponible. La model card no describe la arquitectura (ni transformer, ni MoE, ni hibrida), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO. El unico dato estructural que se puede inferir es el tamano aproximado de 28 millones de parametros a partir del nombre del repositorio.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal, ventanas deslizantes o modos de razonamiento. Cualquier afirmacion sobre estas caracteristicas seria especulativa y no debe tomarse como valida sin documentacion del autor.

## Capacidades

- Generacion de texto: capacidad esperable por el tipo de modelo, sin evaluacion publicada.
- Razonamiento, matematicas y generacion de codigo: no disponible; no hay benchmarks ni ejemplos que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en la model card.
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponible.

## Casos de uso

- Prototipado educativo de pipelines de inferencia: un modelo de ~28M de parametros permite probar tokenizacion, generacion autoregresiva y despliegue local en un portatil sin GPU, aunque no hay garantia de coherencia en las respuestas.
- Experimentos de fine-tuning de bajo coste: el tamano reducido facilita iterar sobre tecnicas de ajuste (LoRA, full fine-tuning) en una sola GPU de consumo, como ejercicio de investigacion.
- Pruebas de infraestructura de despliegue: sirve para validar configuraciones de llama.cpp, Ollama o servidores ligeros antes de migrar a modelos mayores.
- Generacion de texto en entornos con recursos muy limitados (dispositivos embebidos, Raspberry Pi): encaja por tamano, aunque la calidad no esta evaluada.
- Base para modelos especializados de dominio acotado: con licencia MIT y pocos parametros, puede ajustarse para tareas de clasificacion o completado simple en un corpus propio.
- Docencia sobre ciclo de vida de modelos: al tener licencia permisiva y publicacion reciente, puede usarse como ejemplo de repositorio Hugging Face para ensenar a documentar model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~28M de parametros, en FP16 el peso ocupa aproximadamente 56 MB; en cuantizacion de 4 bits, en torno a 14-20 MB. Estas cifras son estimaciones basadas en el nombre del modelo, no en una model card verificada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente por tamano; no hay requisitos documentados.
- GPU de consumo: cabe previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650) e incluso en CPU.
- Opciones de despliegue: no documentadas por el autor. Por tamano, seria compatible con llama.cpp u Ollama si se publicara un GGUF, y con vLLM o TGI si se publicaran pesos en safetensors; ninguno de estos formatos esta confirmado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| friend-llm-28m | ~28M (inferido) | no disponible | MIT | minima (solo licencia) | Hugging Face, 0 descargas |
| Modelos de ~30M tipo GPT-2 small | 124M | 1024 | MIT | extensa | amplia |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | extensa | amplia |
| Qwen2-0.5B | 0,5B | 32K | Apache 2.0 | extensa | amplia |

La comparativa se limita a referencias de la misma categoria de modelos pequenos; no hay datos de rendimiento de `friend-llm-28m` que permitan una comparacion cuantitativa real.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, datos de entrenamiento ni evaluacion, lo que impide valorar su calidad.
- Riesgo de alucinacion y de generacion incoherente: esperable en modelos de ~28M de parametros sin evaluacion publicada.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de ningun otro idioma concreto.
- Licencia MIT: permisiva para uso comercial y modificacion, siempre que se conserve el aviso de copyright; no obstante, la ausencia de datos sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- Sin descargas ni "likes" en el momento de la consulta: no hay senales de adopcion ni de mantenimiento por parte del autor.
- No apto para produccion sin una evaluacion previa propia: no existen benchmarks, ejemplos de uso ni formatos de despliegue documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ashishchoudharycodes/friend-llm-28m
