# aquaduck/Ornith-1.5-9B-GGUF

## Resumen

`aquaduck/Ornith-1.5-9B-GGUF` es un repositorio de cuantizacion en formato GGUF del modelo causal de lenguaje Ornith-1.5-9B, desarrollado originalmente por ornith-ai. Aquaduck actua unicamente como anfitrion: no entrena ni recuantiza el modelo, sino que redistribuye el GGUF Q4_K_M publicado por ornith-ai y lo empaqueta en dos fragmentos ("layer shards") que dividen las 32 capas del transformer en dos mitades de 16 capas cada una.

El modelo base tiene aproximadamente 9.400 millones de parametros, una ventana de contexto nativa de 262.144 tokens y una arquitectura transformer con atencion por grupos (GQA, 16 cabezas de consulta y 4 de clave-valor), 32 capas y dimension oculta de 4096. Su relevancia practica reside en que ofrece una ventana de contexto muy grande en un tamano que puede ejecutarse en una sola GPU de consumo con cuantizacion de 4 bits, y en que el empaquetado por capas permite carga escalonada o distribuida en varios nodos mediante el formato propietario `aqd layer-package-v1`.

Este repositorio no aporta mejoras de calidad respecto al GGUF original: el archivo completo `Ornith-1.5-9B-Q4_K_M.gguf` (~5,63 GB) es un GGUF estandar compatible con llama.cpp, mientras que los fragmentos `*-layers-*.gguf` solo son utiles con la aplicacion de escritorio de Aquaduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (16 cabezas Q / 4 cabezas KV), 32 capas, dimension oculta 4096 |
| Parametros totales | ~9,4B (metadatos del Hub: 4.476.899.584 parametros de pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion en este repo); el repo fuente de ornith-ai puede ofrecer otras |
| Idiomas soportados | multilingue (segun model card; lista concreta no disponible) |
| Licencia | other (heredada de ornith-ai/ornith-1.5-9b) |
| Formato de pesos | GGUF (archivo completo + 2 fragmentos por capas, formato `layer-package-v1`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only con atencion por grupos (GQA) de 16 cabezas de consulta y 4 de clave-valor, 32 capas y dimension oculta de 4096. La model card indica que soporta modos de "thinking" e "instruct" mediante plantilla de chat, lo que sugiere un ajuste posterior orientado a razonamiento y conversacion, aunque la informacion disponible no detalla el proceso de alineamiento (RLHF, DPO u otro).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas concretas. Este repositorio, en particular, no implica ningun entrenamiento: los pesos provienen de ornith-ai/ornith-1.5-9b, la cuantizacion Q4_K_M de ornith-ai/Ornith-1.5-9B-GGUF, y Aquaduck solo anade el empaquetado en dos fragmentos contiguos (capas 0-15 y 16-31) con indices de fin exclusivos.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el repo).
- Modos "thinking" e "instruct" seleccionables mediante la plantilla de chat del modelo base.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte multilingue segun la model card del base (lista de idiomas no disponible).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin trocear el contenido, lo que reduce la perdida de contexto entre fragmentos.
- Asistente conversacional local: el GGUF Q4_K_M (~5,63 GB) cabe en una GPU de consumo de 8-12 GB, permitiendo desplegar un chatbot multilingue en estacion de trabajo sin conexion a servicios en la nube.
- Generacion de texto en modo "thinking": la plantilla de chat del base permite activar razonamiento paso a paso para tareas de analisis o planificacion, utiles en entornos donde se necesita trazabilidad del razonamiento.
- Prototipado rapido con llama.cpp: al ser un GGUF estandar, se puede integrar en pipelines de evaluacion o demos con llama.cpp, Ollama o servidores compatibles sin conversion adicional.
- Carga distribuida en varios nodos: los fragmentos de capas 0-15 y 16-31 permiten, con la aplicacion Aquaduck, repartir el modelo entre dos dispositivos, util en entornos con VRAM limitada por nodo.
- Despliegue en escritorio gestionado: la aplicacion Aquaduck descarga automaticamente el archivo asignado desde el catalogo de modelos, lo que simplifica la distribucion de un modelo de 9B a usuarios finales sin conocimientos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el GGUF alojado ni para los fragmentos, y remite a la model card de ornith-ai/ornith-1.5-9b.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,6 GB para los pesos en Q4_K_M, mas overhead de contexto KV; con ventanas muy largas (hasta 262.144 tokens) el coste de la cache KV crece de forma significativa y puede superar ampliamente el de los pesos.
- GPU recomendadas: RTX 4090 (24 GB) o superior para contexto largo; A100/H100 para servidores con ventanas completas o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB para contextos moderados; en 24 GB con margen amplio para contexto extendido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, servidores compatibles con GGUF) para el archivo completo; los fragmentos `*-layers-*.gguf` requieren la aplicacion de escritorio Aquaduck y no funcionan en llama.cpp estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones verificadas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se situa en la categoria de transformers densos de ~9B con contexto muy largo (262.144 tokens) y cuantizacion GGUF Q4_K_M, comparable en tamano a otros modelos densos de 7-9B, pero sin cifras publicadas que permitan contrastar calidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B (este repo, GGUF Q4_K_M) | ~9,4B | 262.144 | other | Hugging Face (aquaduck y ornith-ai) |
| Alternativas de ~7-9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede degradar la calidad respecto a las versiones de mayor precision del modelo base.
- Sesgos conocidos: no disponibles; la model card remite a los del modelo base ornith-ai/ornith-1.5-9b.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias generales de los modelos de lenguaje.
- Los fragmentos `*-layers-*.gguf` no son modelos completos y no funcionan en llama.cpp estandar: solo sirven para carga escalonada con Aquaduck.
- La licencia es "other" y hereda las restricciones del modelo base; no se detallan los terminos, por lo que debe revisarse la model card de ornith-ai/ornith-1.5-9b antes de uso comercial.
- Es obligatorio usar la plantilla de chat del modelo base (incluidos los modos thinking/instruct); otros formatos de prompt produciran resultados incorrectos.
- El contexto de 262.144 tokens implica un consumo de memoria KV elevado; en hardware de consumo habra que limitar la ventana efectiva.
- El repositorio es una redistribucion de terceros (Aquaduck) y no cuenta con evaluaciones propias ni garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/ornith-1.5-9b
- GGUF fuente (cuantizacion Q4_K_M): https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Perfil del anfitrion: https://huggingface.co/aquaduck
- llama.cpp: https://github.com/ggml-org/llama.cpp
