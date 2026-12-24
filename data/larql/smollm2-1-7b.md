# larql/smollm2-1.7b

## Resumen

larql/smollm2-1.7b es un contenedor VINDEX3 publicado por larql que empaqueta los pesos BF16 sin modificar de HuggingFaceTB/SmolLM2-1.7B junto con la estructura del modelo como un grafo ejecutable e inspeccionable para el framework LARQL. No es un modelo nuevo ni un fine-tune: el propio autor indica que el modelo base es SmolLM2-1.7B y que los pesos se repackagean tal cual, por lo que las capacidades de generacion son las del original.

El interes practico no reside en el rendimiento del modelo, sino en el formato: VINDEX3 permite ejecutar inferencia y realizar capturas e intervenciones LQL sobre la estructura interna del transformer en CPU, o en GPU Apple con `larql run --metal`, lo que lo convierte en una herramienta de interpretabilidad y analisis mas que en un modelo para produccion. Requiere LARQL v0.7.0 o superior.

Al tratarse de un modelo base sin plantilla de chat, su uso esperado es la continuacion de texto y la experimentacion sobre representaciones internas, no el dialogo instruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 1,7 mil millones (segun el modelo base SmolLM2-1.7B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al contexto del modelo base) |
| Tipos de cuantizacion | BF16 sin modificar; no se mencionan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 mas grafo estructural); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

El contenedor no define una arquitectura propia: envuelve los pesos de SmolLM2-1.7B, un transformer decoder-only de 1,7B parametros, en un formato VINDEX3 que expone la estructura del modelo como grafo ejecutable e inspeccionable. La model card no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO del modelo base.

La novedad tecnica es puramente de infraestructura: LARQL permite ejecutar el modelo en CPU y, con `--metal`, en Apple Silicon, ademas de realizar capturas LQL e intervenciones sobre activaciones internas. Segun el autor, por encima de 300 tokens el mayor error de log-probabilidad en Metal es de 4,6e-5, lo que indica que la ejecucion en Metal es numericamente muy cercana a la referencia. El modelo se codifico desde el commit `effd688a12921b4cc83e3312b6feb579f70f9c71` y los digests de verificacion estan en PROVENANCE.md.

## Capacidades

- Generacion de texto y continuacion de prompt: es un modelo base, sin plantilla de chat.
- Captura e intervencion LQL sobre la estructura interna del modelo (interpretabilidad mecanistica).
- Ejecucion en CPU y en Apple Silicon mediante `larql run --metal`.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento explicito.
- No se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Interpretabilidad mecanistica: capturar activaciones con LQL en capas concretas para estudiar como el modelo representa hechos, tokens o circuitos, aprovechando el grafo ejecutable e inspeccionable.
- Intervenciones sobre representaciones: aplicar ediciones en activaciones intermedias y medir el efecto sobre la distribucion de salida, util en investigacion sobre edicion de conocimiento.
- Experimentacion en portatiles Apple Silicon: ejecutar un 1.7B en BF16 con Metal sin depender de GPUs CUDA, con error de log-probabilidad acotado a 4,6e-5.
- Educacion y demostraciones de arquitectura: inspeccionar el grafo del transformer para explicar estructura y flujo de informacion en un modelo real de 1,7B.
- Linea base reproducible para comparativas de interpretabilidad: al fijar los pesos al commit indicado y publicar digests en PROVENANCE.md, sirve como referencia estable en estudios comparados.
- Pruebas de regresion de LARQL: validar la fidelidad numerica del runtime (CPU frente a Metal) usando la continuacion de texto como tarea de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este contenedor. El unico dato numerico reportado es la fidelidad del runtime en Metal: error maximo de log-probabilidad de 4,6e-5 por encima de 300 tokens.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,4 GB en BF16; con overhead de runtime, se requiere del orden de 4-5 GB de memoria para cargar los pesos completos.
- GPU recomendadas: no se especifican; el autor documenta ejecucion en CPU y en Apple Silicon con `--metal`.
- GPU CUDA: no se documenta soporte en la informacion proporcionada.
- Consumer GPU: con un peso de 1,7B en BF16 cabe en GPUs de consumo de 8 GB o mas, aunque el runtime documentado es LARQL, no llama.cpp ni vLLM.
- Opciones de despliegue: LARQL v0.7.0 o superior (`larql run hf://larql/smollm2-1.7b "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| larql/smollm2-1.7b | 1,7B | No disponible | VINDEX3 / LARQL | Apache 2.0 | Contenedor con grafo ejecutable e inspeccionable; pesos BF16 sin modificar |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | No disponible en esta ficha | Safetensors / transformers y otros | Apache 2.0 | Modelo base original; sin instrumentacion LQL |
| Otros modelos de 1,5-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones en formato conversacional; completara el texto de forma libre.
- Riesgo de alucinacion propio de un modelo de 1,7B sin ajuste instruido; no debe usarse como fuente factual sin verificacion.
- Restricciones de runtime: requiere LARQL v0.7.0 o superior, y la ejecucion acelerada documentada se limita a Apple Silicon con Metal; no hay soporte CUDA documentado.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado en esta ficha.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-24: no existe validacion comunitaria ni historial de produccion.
- Licencia Apache 2.0 heredada del modelo base; permite uso comercial, pero el contenedor no anade garantias sobre el comportamiento del modelo subyacente.
- Entorno de entrenamiento, sesgos y composicion del dataset no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/larql/smollm2-1.7b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Framework LARQL: https://github.com/chrishayuk/larql
- Sitio de VINDEX3: https://vindex3.org
