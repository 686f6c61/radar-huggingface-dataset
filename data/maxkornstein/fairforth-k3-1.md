# maxkornstein/Fairforth-K3.1

## Resumen

Fairforth-K3.1 es una cuantizacion GGUF del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario maxkornstein. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales, segun se indica en la model card, y el repositorio ocupa 446,1 GB repartidos en 11 shards GGUF. La cuantizacion esta disenada para inferencia local mediante el motor Fairforth, desarrollado por el mismo autor, que decodifica los pesos directamente sin necesidad de conversion previa.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de escala frontier en hardware de estacion de trabajo con una unica GPU y gran cantidad de RAM de sistema, algo inusual para modelos de este tamano. El modelo declara soporte para tool calling, generacion de codigo y contexto largo, y se distribuye con adaptadores de compatibilidad para Ollama CLI y LM Studio SDK.

No obstante, conviene senalar que se trata de una publicacion de terceros no oficial, con licencia "other" heredada del modelo base, y que el checkpoint completo solo es utilizable con el motor Fairforth del autor: las pruebas con llama.cpp se limitan a dos expertos y 14,64 MB de datos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 452.464.355.488 (metadatos del Hub); la model card menciona 2,8T para el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como especificacion; se han validado pruebas de recuperacion a 32K y 64K tokens |
| Tipos de cuantizacion | GGUF cuantizado (esquema de bits no especificado); 11 shards, 446,1 GB |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | other (license_name: kimi-k3.1-pro) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Kimi-K3.1-Pro de Moonshot AI, descrito en la model card como un MoE de 2,8T de parametros. La publicacion de Fairforth no aporta detalles sobre numero de capas, dimension de atencion, numero de expertos ni parametros activos por token. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay informacion sobre volumen de tokens, composicion del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica principal de esta publicacion no reside en el modelo sino en el motor de inferencia Fairforth, que lee los 11 shards GGUF directamente y decodifica los pesos en el servidor. El autor indica que el checkpoint completo requiere este motor y que llama.cpp estandar solo se ha probado con dos expertos y 14,64 MB de datos del modelo. Existe tambien un adaptador que expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite usar clientes estandar de Python.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el autor reporta 5/5 llamadas correctas, 5/5 seguimientos simulados y un control sin llamada en sus pruebas.
- Razonamiento multi-paso y agentes: las pruebas de tool calling con seguimiento simulado sugieren soporte para flujos encadenados.
- Contexto largo: recuperacion de codigo oculto 3/3 a 32K y 3/3 a 64K tokens en el sistema con RTX PRO 6000.
- Generacion de codigo: el ejemplo de la model card es una funcion Python, y las etiquetas incluyen "coding".
- Matematicas: prueba piloto de GSM8K con 19/20 en RTX PRO 6000 y 20/20 en A40 sobre las primeras 20 de 1.319 preguntas.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte en castellano.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en entornos sin conexion a APIs externas, usando el adaptador compatible con OpenAI para integrarse en IDE o scripts de CI/CD con tool calling.
- Agentes autonomos con herramientas: las pruebas de tool calling con seguimiento simulado permiten plantear flujos de agente que encadenan llamadas a funciones, aunque el rendimiento en tok/s limita la interactividad.
- Analisis de repositorios y documentos extensos: las pruebas de recuperacion a 32K y 64K tokens lo hacen adecuado para tareas de question answering sobre codebases o documentacion larga, siempre que se acepte la latencia.
- Evaluacion de modelos frontier en local: util para investigadores que necesitan inspeccionar el comportamiento de un MoE de gran escala sin depender de servicios en la nube.
- Generacion de codigo por lotes: con 4,95 tok/s en RTX PRO 6000, es viable para tareas batch no interactivas como generacion de tests o documentacion.
- Experimentacion con cuantizacion y motores de inferencia: el repositorio documenta kits de prueba con 14,64 MB (llama.cpp) y 14,7 MB (Metal en Apple Silicon), utiles para validar pipelines antes de descargar los 446 GB.
- Investigacion sobre despliegue MoE en una sola GPU: el caso de la A40 con 48 GB y 785 GiB de RSS de host sirve como referencia para arquitecturas de memoria hibrida GPU/CPU.

## Benchmarks y rendimiento

| GPU | Prompt (tok/s) | Generacion (tok/s) | Peak host RSS |
|---|---:|---:|---:|
| RTX PRO 6000 Blackwell Max-Q 96 GB | 15,06 | 4,95 | 784,8 GiB |
| NVIDIA A40 48 GB | 3,10 | 1,12 | 785,3 GiB |

Mediciones: medianas de tres ejecuciones sin cache a 4K de contexto, con 512 tokens de prompt y 128 generados, una GPU y gran cantidad de RAM de host. El RSS incluye paginas mapeadas. El autor indica que no se ha probado con un host de 512 GB.

Resultados cualitativos adicionales:

| Prueba | RTX PRO 6000 | A40 |
|---|---|---|
| Tool calls | 5/5 llamadas, 5/5 seguimientos, control sin llamada | 5/5 llamadas, 5/5 seguimientos, control sin llamada |
| Recuperacion a 32K | 3/3 | no reportado |
| Recuperacion a 64K | 3/3 | no reportado |
| GSM8K (primeras 20 de 1.319) | 19/20 | 20/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 446,1 GB para el modelo, mas espacio de trabajo adicional.
- RAM de host: aproximadamente 785 GiB de RSS pico en las pruebas del autor; se requiere un host con al menos esa cantidad, y el autor senala que no ha probado con 512 GB.
- VRAM: en A40 de 48 GB el pico de memoria GPU fue de 43.877 MiB con batch 16 y expertos compartidos en CPU; el lanzamiento por defecto y batch 128 fallaron en esa GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q 96 GB (4,95 tok/s de generacion) y NVIDIA A40 48 GB (1,12 tok/s). No hay datos para H100, RTX 4090 ni otras.
- Consumer GPU: no cabe en GPU de consumo por el requisito de VRAM y RAM de host; el modelo completo no es viable en una RTX 4090.
- Despliegue: motor Fairforth (Linux con CUDA 12.8 y kit sm_86 precompilado; preview para Apple Silicon con Metal y macOS 15+). Compatibilidad documentada con Ollama CLI y LM Studio SDK mediante adaptadores. llama.cpp estandar solo para la prueba de dos expertos.
- Latencia y throughput: ver tabla de benchmarks. La generacion a 1,12 tok/s en A40 implica respuestas muy lentas para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fairforth-K3.1 (cuantizacion de Kimi-K3.1-Pro) | 452.464.355.488 totales (2,8T segun model card) | 64K validado en pruebas | 4,95 tok/s gen. en RTX PRO 6000; 1,12 tok/s en A40 | other (kimi-k3.1-pro) | GGUF en HF, requiere motor Fairforth |
| Kimi-K3.1-Pro (modelo base, Moonshot AI) | 2,8T segun model card | no disponible | no disponible en esta ficha | kimi-k3.1-pro | HF (moonshotai/Kimi-K3.1-Pro) |
| Otras builds Kimi K3.1 Pro del mismo autor | no disponible | no disponible | no disponible | kimi-k3.1-pro | coleccion en HF del autor |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion no oficial: es una cuantizacion de terceros (maxkornstein), no distribuida por Moonshot AI; la calidad de la cuantizacion no esta verificada por el autor del modelo base.
- Dependencia de un motor propietario del publicador: el checkpoint completo solo funciona con el motor Fairforth; llama.cpp estandar solo se ha probado con dos expertos.
- Requisitos de hardware extremos: 446,1 GB de disco y aproximadamente 785 GiB de RAM de host; no es viable en equipos convencionales.
- Rendimiento bajo: 1,12 tok/s en A40 y 4,95 tok/s en RTX PRO 6000, insuficiente para uso interactivo en la mayoria de escenarios.
- Soporte de idiomas limitado: solo ingles declarado; no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks publicados se limitan a GSM8K piloto (20 preguntas) y pruebas de recuperacion.
- Contexto: no se especifica la longitud maxima oficial; solo se han validado pruebas hasta 64K.
- Licencia: "other" con license_name kimi-k3.1-pro; las condiciones de uso comercial dependen del fichero LICENSE del modelo base y no se detallan en la informacion disponible.
- Compatibilidad de clientes: Ollama CLI y LM Studio SDK se probaron con un modelo de prueba pequeno, no con el modelo completo de 446 GB; el soporte para LM Studio desktop y el modelo completo esta abierto a pruebas de la comunidad.
- Apple Silicon: solo hay un preview con prueba Metal de 14,7 MB; la velocidad con el modelo completo en Mac no esta medida.
- Fecha de creacion (2026-11-27) y actualizacion (2026-12-15) sugieren una publicacion muy reciente con validacion limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxkornstein/Fairforth-K3.1
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor Fairforth: https://github.com/maximilian-kornstein/fairforth-k31-engine
- Compatibilidad con Ollama CLI y LM Studio: https://github.com/maximilian-kornstein/fairforth-k31-engine/blob/main/compat/README.md
- Kit de adaptadores (ZIP): https://codeload.github.com/maximilian-kornstein/fairforth-k31-engine/zip/40fb64fab784cefce0a42cd0d39fd58ccc551059
- Prueba con llama.cpp estandar: https://github.com/maximilian-kornstein/fairforth-k31-engine/blob/main/compat/README.md#stock-llamacpp
- Coleccion de builds Kimi K3.1 Pro: https://huggingface.co/collections/maxkornstein/kimi-k31-pro-for-local-inference-6b21714b5abd4da301642819
- Informe de validacion independiente: https://github.com/maximilian-kornstein/fairforth-k31-engine/blob/a98ae21bec8f26208c47a0ab9ba40c844352efd1/results/2026-12-14-independent-validation/RESULTS.md
- Datos brutos de validacion: https://github.com/maximilian-kornstein/fairforth-k31-engine/tree/a98ae21bec8f26208c47a0ab9ba40c844352efd1/results/2026-12-14-independent-validation
- Descargas del motor: https://github.com/maximilian-kornstein/fairforth-k31-engine/releases/tag/engine-preview-1
- Instrucciones para macOS: https://github.com/maximilian-kornstein/fairforth-k31-engine/blob/main/tests/mac/README.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Discusiones del repositorio: https://huggingface.co/maxkornstein/Fairforth-K3.1/discussions
