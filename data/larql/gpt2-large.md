# larql/gpt2-large

## Resumen

`larql/gpt2-large` es un contenedor VINDEX3 del modelo GPT-2 large de OpenAI (774 millones de parametros), publicado por el usuario `larql` el 24 de diciembre de 2026. No se trata de un modelo entrenado desde cero: reempaqueta los pesos originales en formato F32 sin modificar y anade la estructura del modelo como un grafo ejecutable e inspeccionable, pensado para la herramienta LARQL (LQL capture e intervenciones sobre la red).

El objetivo practico es permitir la ejecucion, inspeccion y manipulacion de las activaciones internas de GPT-2 large mediante LARQL v0.7.0 o superior, con inferencia en CPU y, en Apple Silicon, en GPU (Metal, con redondeo a 16 bits). Es relevante para investigadores que quieran experimentar con interpretabilidad y edicion de activaciones en un modelo base pequeno y bien conocido, aunque no es un modelo para produccion.

GPT-2 large es un transformer autoregresivo de 774 millones de parametros con una ventana de contexto de 1024 tokens. El repositorio ocupa 3,1 GB, coherente con los pesos en F32 del modelo original mas los metadatos del contenedor VINDEX3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (decoder-only) heredado de GPT-2 large |
| Parametros totales | 774 millones (segun el modelo base GPT-2 large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (estandar de GPT-2) |
| Tipos de cuantizacion | no disponible; el contenedor usa pesos F32 sin modificar; rutas Metal con redondeo a 16 bits |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (libreria `larql`) con pesos F32; no safetensors ni GGUF |

## Arquitectura y entrenamiento

Este repositorio no incluye entrenamiento propio: es una codificacion del checkpoint `openai-community/gpt2-large@32b71b12589c2f8d625668d2335a01cac3249519` en un contenedor VINDEX3 para LARQL. El modelo subyacente, GPT-2 large, es un transformer decoder-only con normalizacion de capas y atencion multi-cabeza, entrenado originalmente por OpenAI sobre un corpus web (WebText) con un objetivo de modelado de lenguaje autoregresivo.

La aportacion tecnica del contenedor es exponer la estructura de la red como grafo ejecutable e inspeccionable, lo que permite capturar y intervenir activaciones mediante LQL. No hay datos sobre composicion del dataset, numero de tokens de entrenamiento, RLHF ni DPO en la informacion proporcionada. En rutas Metal se aplica redondeo a 16 bits con un error maximo de log-probabilidad de 1,8e-2 sobre 300 tokens, medido por el autor.

## Capacidades

- Generacion de texto autoregresiva (completado de texto, no instrucciones): es un modelo base sin plantilla de chat.
- Inspeccion y extraccion de la estructura interna del modelo como grafo.
- Captura e intervencion de activaciones mediante LQL (LARQL Query Language).
- Ejecucion en CPU; ejecucion en GPU de Apple (Metal) a partir de LARQL v0.8.0.
- Ejecucion desde token ids con `larql vindex3 exec --backend metal-lowered-f16`.
- No dispone de plantilla de chat ni alineamiento instruccional.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Interpretabilidad mecanicista: inspeccionar el grafo del modelo y las activaciones para estudiar circuitos, cabezas de atencion y neuronas en GPT-2 large reproduciendo experimentos conocidos sobre un modelo de 774M parametros.
- Edicion de activaciones en investigacion: intervenir representaciones internas con LQL para evaluar como cambia la prediccion de siguiente token, por ejemplo en tareas de control de conceptos.
- Docencia y formacion: ejecutar GPT-2 large en CPU con un comando unico (`larql run hf://larql/gpt2-large ...`) para mostrar inferencia y estructura interna en un aula sin GPU.
- Reproducibilidad de experimentos: los pesos F32 sin modificar y los digests en PROVENANCE.md permiten verificar que los resultados obtenidos corresponden al checkpoint original de OpenAI.
- Evaluacion de herramientas LARQL: servir como caso de prueba de referencia con un modelo base trivial de ejecutar para comparar capturas LQL entre versiones de la libreria.
- Prototipado de pipelines de analisis en Apple Silicon: usar el backend Metal (`metal-lowered-f16` o `larql run --metal` desde v0.8.0) para lanzar experimentos de captura sin infraestructura externa, aceptando el redondeo a 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos F32: el repositorio ocupa 3,1 GB, por lo que en inferencia completa los pesos requieren del orden de 3,1 GB de memoria.
- Inferencia en CPU: soportada de forma nativa por LARQL v0.7.0 o superior con `larql run`.
- Apple Silicon: ruta Metal disponible con `larql vindex3 exec --backend metal-lowered-f16` (redondeo a 16 bits) y, desde LARQL v0.8.0, con `larql run --metal`. LARQL v0.7.0 rechaza `--metal` para este modelo.
- GPU NVIDIA o AMD: no disponible en la documentacion; LARQL descrito solo con soporte CPU y Metal.
- VRAM estimada: no disponible; no hay cifras publicadas para este contenedor concreto.
- Frameworks tradicionales (vLLM, llama.cpp, TGI, Ollama): no disponibles; el contenedor VINDEX3 utiliza la libreria `larql`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema | Notas |
|---|---|---|---|---|---|
| larql/gpt2-large | 774M | 1024 | MIT | VINDEX3 / LARQL | Contenedor con grafo inspeccionable; ejecucion CPU y Metal |
| openai-community/gpt2-large | 774M | 1024 | MIT | safetensors / Transformers | Modelo base original; sin grafo exportado |
| openai-community/gpt2-xl | 1,5B | 1024 | MIT | safetensors / Transformers | Misma familia, mayor tamano; sin contenedor VINDEX3 |
| Modelos para interpretabilidad tipo TransformerLens (p. ej. gpt2-large) | 774M | 1024 | MIT | Transformers + hooks | Enfoque de hooks frente a grafo VINDEX3; datos comparativos no disponibles |

No hay datos de rendimiento publicados para este contenedor que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base: completa texto y no sigue instrucciones; no tiene plantilla de chat.
- No se documentan los idiomas soportados en la ficha; el modelo base GPT-2 esta entrenado principalmente en ingles.
- Ventana de contexto limitada a 1024 tokens, insuficiente para tareas de contexto largo.
- Riesgo relevante de alucinacion y de generar contenido sesgado o incoherente, como cualquier modelo de lenguaje de su generacion sin alineamiento.
- Requiere LARQL v0.7.0 o superior; las rutas Metal exigen v0.8.0 y aplican redondeo a 16 bits con error de log-probabilidad de hasta 1,8e-2 sobre 300 tokens.
- Sin soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su despliegue en infraestructura estandar de produccion.
- Licencia MIT heredada de GPT-2: permite uso comercial, pero el contenedor no aporta garantias adicionales ni evaluaciones de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni mantenimiento demostrado.
- Uso previsto en investigacion e inspeccion, no como servicio de generacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/larql/gpt2-large
- Modelo base: https://huggingface.co/openai-community/gpt2-large
- Contenedor VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/gpt2-large/blob/main/PROVENANCE.md
