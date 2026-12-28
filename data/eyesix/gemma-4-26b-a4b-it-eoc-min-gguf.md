# Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF

## Resumen

Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF es una conversion a GGUF del modelo google/gemma-4-26B-A4B-it, una variante de la familia Gemma 4 de Google planteada como modelo de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos, segun la nomenclatura "26B-A4B". El repositorio lo publica el usuario Eyesix el 28 de diciembre de 2026 como un unico archivo cuantizado de 8,23 GB, pensado para ejecucion local con llama.cpp y Ollama.

La utilidad practica del repositorio no es el modelo en si, sino el empaquetado: un GGUF de 8,23 GB permite cargar en hardware de consumo un modelo que en precision completa ocuparia decenas de gigabytes. El modelo base es de tipo instruct ("-it") y esta orientado a generacion de texto conversacional, con soporte de endpoints compatibles y decodificacion con llama.cpp (-ngl, -fa).

Es relevante ahora porque el repositorio aparece recien creado (28 de diciembre de 2026, con actualizacion minutos despues) y con cero descargas y cero "likes", por lo que debe tratarse como un artefacto de terceros sin validacion comunitaria. La ficha se limita a los datos publicados en el Hub y en la model card; todo lo no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-26B-A4B-it; la nomenclatura indica mezcla de expertos) |
| Parametros totales | 25.233.142.046 (25,23 mil millones) |
| Parametros activos | No disponible (la nomenclatura "A4B" sugiere ~4 mil millones activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (archivo GGUF unico de 8,23 GB; nombre "eoc-min", nivel de cuantizacion no especificado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos del Hub); la model card indica redistribucion bajo Gemma 4 License del modelo original |
| Formato de pesos | GGUF |
| Libreria | gguf |
| Tamano del repositorio | 8,2 GB |
| Archivo principal | gemma-4-26B-A4B-it-eoc-min.gguf (8.229,1 MB / 8,23 GB) |
| Pipeline | text-generation |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens ni los metodos de alineacion (RLHF, DPO u otros) en los metadatos disponibles. El modelo base es google/gemma-4-26B-A4B-it, de Google, y el repositorio aqui descrito es unicamente una conversion cuantizada a GGUF derivada de el.

Lo unico documentado del proceso propio de este repositorio es el empaquetado: un unico archivo GGUF de 8,23 GB que representa 25.233.142.046 parametros del modelo base, lo que implica una compresion aproximada de 2,6 bits por parametro (8,23 GB frente a ~50 GB en FP16). El nombre "eoc-min" no viene explicado en la model card.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation; etiqueta conversational).
- Compatible con ejecucion via endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecucion local con llama.cpp y Ollama, incluyendo descarga de capas a GPU (-ngl) y atencion flash (-fa).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Modo de razonamiento o <>: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversational local en estaciones de trabajo: el archivo GGUF de 8,23 GB se ejecuta con llama-cli u Ollama en GPU de consumo o en CPU, permitiendo un chatbot privado sin salida de datos a la nube.
- Prototipado de aplicaciones en Ollama: la etiqueta ollama y la referencia directa al modelo permiten levantar un servidor local de generacion de texto compatible con clientes HTTP para pruebas de producto.
- Evaluacion de modelos MoE grandes en hardware limitado: al comprimir 25,23 mil millones de parametros en 8,23 GB, permite probar la familia Gemma 4 en GPUs con 12-16 GB de VRAM antes de decidir si escalar a un despliegue con el modelo original.
- Integracion en pipelines con la libreria llama.cpp: el flag -ngl permite repartir capas entre GPU y CPU, util para entornos de desarrollo sin aceleradores dedicados.
- Flujos de generacion de texto por lotes en local: con llama-cli y atencion flash activada se pueden procesar prompts en serie sin depender de APIs externas.
- Experimentacion academica con cuantizacion: el repositorio sirve como punto de partida para medir perdida de calidad frente al modelo base google/gemma-4-26B-A4B-it, aunque el nivel exacto de cuantizacion no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas frente al modelo base o a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 8,23 GB; en inferencia completa en GPU se necesita algo mas que ese tamano para el KV cache y los buffers de contexto, por lo que cabe en GPUs de 12 GB o mas si el contexto es moderado.
- GPU recomendadas: no disponibles en la documentacion; por tamano, es desplegable en RTX 3060 12 GB / RTX 4070 / RTX 4090 (24 GB) y en A100/H100 sin problema de memoria.
- Ejecucion hibrida GPU+CPU: soportada por llama.cpp con -ngl, util para GPUs de 8 GB.
- Opciones de despliegue documentadas: llama.cpp (llama-cli -m ... -ngl 99 -fa on) y Ollama (ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF).
- vLLM, TGI, TensorRT-LLM, LM Studio, KoboldCpp: no mencionadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF | 25,23 mil millones totales (~4 mil millones activos segun nomenclatura, sin confirmar) | No disponible | GGUF (8,23 GB) | Apache-2.0 en metadatos / Gemma 4 License en model card | Conversion de terceros, 0 descargas, sin benchmarks |
| google/gemma-4-26B-A4B-it | 25,23 mil millones totales | No disponible | No disponible en esta informacion | Gemma 4 License | Modelo base oficial de Google, referencia para validar la calidad de la cuantizacion |
| Otras cuantizaciones GGUF de gemma-4-26B | No disponible | No disponible | GGUF | Segun autor | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin validacion: 0 descargas, 0 "likes" y creado el 28 de diciembre de 2026; no hay evidencia de pruebas comunitarias de calidad.
- Ambiguedad de licencia: el Hub declara Apache-2.0 en metadatos y tags, pero la model card indica redistribucion bajo la Gemma 4 License del modelo original. Conviene resolver que licencia aplica al artefacto derivado antes de uso comercial.
- Cuantizacion no documentada: el nivel de cuantizacion (Q4, Q3, "eoc-min") no se especifica, por lo que se desconoce la perdida de calidad respecto al modelo base.
- Arquitectura y contexto no documentados: no se conoce la ventana de contexto ni los parametros activos reales del MoE, datos criticos para planificar despliegues.
- Idiomas no disponibles: no se puede asumir rendimiento en castellano sin evaluacion propia.
- Riesgo de alucinacion: el modelo base no incluye informes publicados en la informacion disponible; no hay garantias de fidelidad en generacion factual.
- Sin benchmarks: no hay cifras de MMLU, HumanEval o GSM8K para juzgar la idoneidad en tareas de razonamiento o codigo.
- Recomendacion practica: contrastar la salida del archivo cuantizado con google/gemma-4-26B-A4B-it antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Gemma 4 License: https://ai.google.dev/gemma/docs/gemma_4_license
