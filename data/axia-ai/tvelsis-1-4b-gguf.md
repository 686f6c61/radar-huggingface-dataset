# axia-ai/Tvelsis-1-4B-GGUF

## Resumen

Tvelsis-1-4B es un modelo de lenguaje conversacional afinado por axia-ai a partir del modelo base Nanbeige/Nanbeige4.2-3B, orientado a tareas de agente, tool calling y generacion de codigo. Se distribuye en formato GGUF bajo el identificador axia-ai/Tvelsis-1-4B-GGUF, lo que facilita su despliegue en entornos locales con motores compatibles con este formato, como llama.cpp u Ollama. El modelo esta etiquetado como compatible con endpoints y admite conversaciones multi-turno.

El entrenamiento se realizo mediante QLoRA sobre el dataset SysTeam/Tvelsis-Dataset-v2, segun los metadatos de la model card. El modelo declara soporte para ingles y ruso, y su licencia se describe como "mixed-see-model-card" (licencia "other" en los metadatos de Hugging Face), por lo que las condiciones de uso comercial deben consultarse en la model card antes de cualquier despliegue en produccion.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. El repositorio ocupa 2.6 GB y las cifras de descargas y likes son muy bajas (5 descargas y 1 like en el momento de la consulta), lo que indica un modelo reciente y con escasa validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige/Nanbeige4.2-3B; detalles de la arquitectura base no disponibles) |
| Parametros totales | No disponible de forma verificada (el nombre del modelo indica 4B; el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion concretos no disponibles) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Other / mixed-see-model-card (consultar model card) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Tvelsis-1-4B se construye sobre Nanbeige/Nanbeige4.2-3B, un modelo de la familia Nanbeige4.2. La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de atencion, uso de atencion lineal, decodificacion especulativa u otras innovaciones), por lo que estos aspectos deben considerarse no disponibles.

El ajuste se realizo con QLoRA, una tecnica de fine-tuning con cuantizacion de baja precision que reduce los requisitos de memoria durante el entrenamiento. El dataset empleado es SysTeam/Tvelsis-Dataset-v2, orientado, segun las etiquetas del modelo, a tareas de agente, tool calling y programacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool calling / function calling, segun las etiquetas del modelo.
- Uso en flujos de agente y razonamiento multi-paso (etiqueta "agent").
- Generacion de codigo (etiqueta "coding").
- Soporte multilingue limitado a ingles y ruso.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo puede integrarse en pipelines donde deba invocar funciones externas (APIs, consultas a bases de datos) gracias a su entrenamiento especifico en tool calling, aunque la ausencia de datos de benchmarks hace recomendable validar su fiabilidad antes de usarlo en produccion.
- Asistentes de programacion en local: al distribuirse en GGUF, puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp u Ollama, sirviendo como asistente de autocompletado y generacion de codigo en entornos con requisitos de privacidad.
- Atencion al cliente en ruso e ingles: su naturaleza conversacional permite gestionar dialogos multi-turno en estos dos idiomas, si bien la longitud de contexto no esta documentada y limita el diseno de conversaciones largas.
- Prototipado rapido de agentes: la compatibilidad con endpoints y el formato GGUF facilitan desplegar el modelo en servidores de inferencia para experimentar con flujos de agente antes de escalar a modelos mayores.
- Traduccion y asistencia bilingue ingles-ruso: el soporte declarado de ambos idiomas permite tareas de reescritura, resumen o asistencia linguistica entre estas dos lenguas.
- Educacion y experimentacion con fine-tuning: al ser un modelo pequeno afinado con QLoRA sobre un dataset publico identificado, sirve como caso de estudio reproducible para investigadores que quieran analizar el efecto del ajuste en modelos de ~3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio GGUF ocupa 2.6 GB, lo que sugiere que la cuantizacion incluida cabe en GPUs consumer con 6-8 GB de VRAM, pero este dato es una estimacion basada en el tamano del repo y no en especificaciones oficiales.
- GPU recomendadas: no disponibles. Por el tamano del repositorio, es plausible su ejecucion en RTX 3060, RTX 4060 o superiores, asi como en GPUs de datacenter (A100, H100) para servir multiples instancias, aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion concreta descargada; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tvelsis-1-4B-GGUF | ~4B (segun nombre, no verificado) | No disponible | Other (mixed-see-model-card) | GGUF | Afinado con QLoRA sobre Nanbeige4.2-3B; acceso gated |
| Nanbeige/Nanbeige4.2-3B | ~3B | No disponible | No disponible | No disponible | Modelo base del que deriva Tvelsis-1-4B |
| Qwen2.5-3B-Instruct | ~3B | 32K (segun documentacion publica del modelo) | Apache 2.0 | Safetensors, GGUF | Alternativa generalista con soporte multilingue amplio |
| Llama-3.2-3B-Instruct | ~3B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa generalista con tool calling |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se ofrece como referencia de categoria (modelos de ~3B); los datos de contexto y licencia de estos modelos provienen de su documentacion publica y no de la informacion proporcionada en esta ficha. Para Tvelsis-1-4B no hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no puede estimarse su fiabilidad factual.
- Limitaciones de contexto e idioma: solo se declaran ingles y ruso; la longitud de contexto no esta documentada, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia es "other" con la indicacion "mixed-see-model-card"; es obligatorio revisar la model card para conocer las condiciones de uso comercial, que podrian heredar restricciones del modelo base Nanbeige4.2-3B.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Madurez: con 5 descargas y 1 like, el modelo carece de validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.
- El recuento de parametros de Hugging Face no esta verificado; el tamano "4B" del nombre no debe usarse para inferir requisitos de VRAM sin comprobacion.
- No se documentan innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.) ni detalles del proceso de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/axia-ai/Tvelsis-1-4B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/SysTeam/Tvelsis-Dataset-v2
