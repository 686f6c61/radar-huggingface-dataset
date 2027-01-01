# Dolerite-Models/Inkling-2-Mini-Ora-2.6bpw-Basalt

## Resumen

Inkling-2-Mini-Ora-2.6bpw-Basalt es un empaquetado en un unico fichero de Inkling 2 Mini, el modelo MoE multimodal (texto e imagen) desarrollado por Thinking Machines Lab, cuantizado a 2,6 bits por peso por Ora Computing y distribuido por Dolerite-Models para su propio motor de inferencia, Dolerite, un fork de Basalt orientado a GPU NVIDIA Blackwell. El paquete esta pensado para ejecutar el modelo completo con menos memoria de tarjeta grafica: ocupa 11,2 GB frente a los 19,6 GB del pack de 4 bits del mismo modelo.

El fichero contiene tres piezas publicas: el modelo de texto cuantizado (expertos enrutados con sus valores almacenados y proyecciones densas redondeadas a Q8_0), el encoder de vision BF16 sin modificar y el drafter DSpark de Thinking Machines Lab para decodificacion especulativa. Se sirve mediante Dolerite con API compatible con OpenAI y Anthropic, con soporte de thinking, llamadas a herramientas e imagenes.

Es relevante ahora porque permite cargar un MoE multimodal de la familia Inkling 2 en una unica GPU consumer de gama alta (RTX 5090) a costa de una perdida medible de calidad (81,5 frente a 87,0 en un test propio de 448 preguntas) y de menor velocidad de lectura de prompt (14.130 frente a 20.580 tokens/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto y vision); licencia de modelo base de Thinking Machines Lab |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens con `--max-context 32768` |
| Tipos de cuantizacion | 2,6 bits por peso en expertos enrutados; proyecciones densas en Q8_0; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con politica de uso aceptable de Thinking Machines Lab aplicable) |
| Formato de pesos | `.basalt` (unico fichero de 11,2 GB / 10,4 GiB) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo MoE multimodal (`image-text-to-text`) de Thinking Machines Lab; este paquete redistribuye sus pesos cuantizados. Segun la model card, los expertos enrutados conservan los valores almacenados por Ora Computing (aproximadamente 2,6 bits por peso) y el conversor redondea a Q8_0 las proyecciones densas. La parte de vision se toma sin cambios del `mmproj-Inkling-2-Mini-BF16.gguf` de Ora Computing, y se incluye el drafter DSpark de Thinking Machines Lab para decodificacion especulativa.

Detaalles del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se detalla la arquitectura interna del base model mas alla de su naturaleza MoE y multimodal. Nota: la model card indica que fue generada por Claude Opus 5.6 sin revision humana; el modelo de prueba se ejecuto en una RTX 5090.

## Capacidades

- Generacion de texto con razonamiento mediante modo thinking.
- Procesamiento de imagen junto con texto (entrada `image-text-to-text`).
- Llamadas a herramientas (tool calling) a traves de la API del servidor, compatible con OpenAI y Anthropic.
- Tareas de agente con multiples pasos: 8 de 10 trabajos dificiles y 20 de 20 trabajos normales resueltos en el test del autor.
- Decodificacion especulativa con el drafter DSpark.
- Capacidades multilingues no documentadas (no disponible), aunque el test de velocidad usó prompts en portugues.

## Casos de uso

- Inferencia en una unica GPU consumer: con los parametros recomendados (`--max-context 32768 --vision dynamic`) se puede servir el modelo completo en una RTX 5090 usando 10.639 MiB de memoria de tarjeta, adecuado para entornos donde 8 GB de VRAM marcan la diferencia.
- Agentes con tool calls en produccion: la model card reporta 20 de 20 trabajos normales y 8 de 10 duros, lo que lo hace apto para orquestadores que invocan herramientas en varios pasos siempre que el margen de calidad reducido sea aceptable.
- Asistente multimodal ligero: entrada de imagenes con el encoder BF16 y salida de texto, util para tareas como descripcion de capturas o interpretacion de diagramas basicos, con la advertencia de que solo se ha probado con una imagen sencilla.
- Prototipado de modelos MoE con cuantizacion agresiva: investigar el impacto de 2,6 bits frente a 4,5 bits en la misma arquitectura usando el par de ficheros comparados en la model card (11,2 GB frente a 19,6 GB).
- Interoperabilidad de API: por su servidor compatible con OpenAI y Anthropic, puede colocarse detras de librerias cliente existentes sin adaptar codigo.
- Evaluacion de decodificacion especulativa en Blackwell: resultado reportado de 374 tokens/s de escritura y 14.130 tokens/s de lectura de prompt en una RTX 5090.

## Benchmarks y rendimiento

Datos comparativos publicados por el autor (misma arquitectura, dos cuantizaciones; velocidad con una peticion en una RTX 5090; calidad medida con 448 preguntas en diez conjuntos):

| Metrica | Este fichero (2,6 bits) | Pack 4 bits |
|---|---:|---:|
| Tamano de fichero | 11,2 GB | 19,6 GB |
| Escritura (tokens/s) | 374 | 352 |
| Lectura de prompt (tokens/s) | 14.130 | 20.580 |
| Test propio de calidad (0 a 100) | 81,5 | 87,0 |
| Agente con herramientas: trabajos duros, de 10 | 8 | 7 |
| Agente con herramientas: trabajos normales, de 20 | 20 | 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor avisa de que los resultados de calidad y agente de este fichero se obtuvieron con los mismos pesos en llama.cpp, que recorta mas respuestas largas que Dolerite, y que una sola ejecucion del test de agente no demuestra una diferencia real de un trabajo.

## Requisitos de hardware

- VRAM estimada: 10.639 MiB con `--max-context 32768 --vision dynamic` (dato medido por el autor en su test).
- GPU probada: NVIDIA RTX 5090 bajo Linux x64; el motor Dolerite esta orientado a GPU NVIDIA Blackwell.
- Cabe en GPU consumer: si, en RTX 5090 (48 GB de VRAM en su configuracion de memoria de tarjeta); no hay datos sobre tarjetas mas pequenas.
- Despliegue: Dolerite, fork de Basalt en la rama `dev`, compilado con `cmake --workflow --preset release` y servido con `bin/basalt serve ... --max-context 32768 --vision dynamic`. El autor puede ejecutar los pesos en llama.cpp para evaluacion, aunque el formato `.basalt` requiere Dolerite; no se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 374 tokens/s de escritura (media de prompts de codigo, prosa y portugues) y 14.130 tokens/s de lectura de prompt, medidos con una unica peticion.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Calidad / agentes | Licencia |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Ora-2.6bpw-Basalt (este) | 11,2 GB | 2,6 bits (expertos) | 32.768 tokens | 81,5 / 8-10 y 20-20 | Apache-2.0 |
| Inkling-2-Mini-Basalt (4 bits) | 19,6 GB | 4,5 bits o mas | no disponible | 87,0 / 7-10 y 20-20 | Apache-2.0 |
| Inkling 2 Mini (base) | no disponible | BF16 (original) | no disponible | no disponible | Apache-2.0 |

No se proporcionan datos de modelos de terceros para comparar. El pack de 4 bits puede ejecutarse aunque sus expertos no quepan completos en la tarjeta, dejando parte en memoria del sistema; el autor no comparo ambos ficheros en una tarjeta mas pequena.

## Limitaciones y advertencias

- Solo probado en Linux x64 con una RTX 5090; no hay validacion en otras plataformas ni GPU.
- Pruebas de imagen limitadas a una unica imagen sencilla; el comportamiento con imagenes complejas no esta verificado.
- Calidad inferior al pack de 4 bits (81,5 frente a 87,0 en el test propio); el autor lo describe como un riesgo de "unas pocas respuestas erroneas mas" a cambio de 8 GB menos.
- Lectura de prompt mas lenta que el pack de 4 bits (14.130 frente a 20.580 tokens/s).
- Requiere Dolerite (rama `dev` de un fork de Basalt); los autores de Basalt no dan soporte a este fichero.
- Aunque la licencia es Apache-2.0, se aplica la politica de uso aceptable de Thinking Machines Lab del modelo original.
- La model card ha sido generada por un modelo de IA sin revision humana; conviene verificar los datos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion mas alla de lo implicito en la cuantizacion.
- El propio test de calidad presenta un sesgo a la baja por recortes de respuestas largas en llama.cpp.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Dolerite-Models/Inkling-2-Mini-Ora-2.6bpw-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos GGUF de Ora Computing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Pack de 4 bits de Basalt: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Repositorio de Dolerite: https://github.com/TigreGotico/dolerite
- Guia del modelo en Dolerite: https://github.com/TigreGotico/dolerite/blob/dev/docs/models/inkling2.md
- Basalt (upstream): https://github.com/jesdga95/basalt
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
