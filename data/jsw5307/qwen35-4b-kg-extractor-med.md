# JSW5307/qwen35-4b-kg-extractor-med

## Resumen

`qwen35-4b-kg-extractor-med` es un adaptador LoRA de extracción de grafos de conocimiento (knowledge graph, KG) entrenado por el usuario JSW5307 sobre el modelo base `Qwen/Qwen3.5-4B`. Su tarea es recibir un esquema (definición de tipos de entidad, relaciones y eventos) junto con un documento y devolver un JSON con las claves `entities`, `triples` y `events`, extrayendo únicamente lo que aparece explícitamente en el texto y se ajusta al esquema proporcionado.

El modelo está especializado en el dominio de autorización de medicamentos en Corea (documentos tabulares de la agencia regulatoria MFDS y fichas descriptivas de e약은요), pero se entrenó con esquemas variables para generalizar a dominios nuevos. El usuario objetivo declarado es personal de desarrollo de negocio farmacéutico que busca relaciones de fabricación por contrato o productos competidores con el mismo principio activo mediante grafos.

La relevancia práctica radica en que el adaptador eleva el F1 de triples en el conjunto de test propio de 0,613 (modelo base) a 0,952, con un coste de entrenamiento de 33,6 minutos en una GPU RTX PRO 4500 Blackwell de 32 GB. El repositorio ocupa 4,6 GB e incluye pesos en formato PEFT/safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptador LoRA acoplado (PEFT) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 3072 tokens de longitud maxima de entrenamiento; en inferencia el autor recomienda `-c 8192` en llama-server |
| Tipos de cuantizacion | GGUF Q8_0 (publicado y usado en evaluacion); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA SFT sobre `Qwen/Qwen3.5-4B`. La configuración del adaptador es r=16, alpha=32, all-linear, con dropout de 0,05. El entrenamiento SFT usó tasa de aprendizaje 1e-4, 2 épocas, longitud máxima 3072, batch 2 con acumulación de gradiente 8 (batch efectivo 16) y 134 pasos totales. Se seleccionó el checkpoint de la época 1 (67 pasos, pérdida de validación 0,0188 frente a 0,0201 en la época 2). Se probó también DPO (beta 0,1, lr 5e-6, 1 época, 15 pasos, 134 pares), pero no mejoró la validación (F1 0,928 frente a 0,929 de SFT) y se descartó.

El dataset de entrenamiento es `JSW5307/kg-extract-data-med`: 291 documentos del dominio (221 tabulares y 70 de e약은요, con una media de 747 caracteres), divididos por documento en 204 de train, 29 de validación y 58 de test. El conjunto de train tiene 1065 filas (612 del dominio y 453 de datos comunes de políticas de bienestar y de la industria cinematográfica coreana); validación tiene 81 filas y test 58 (solo del dominio). Las anotaciones de los documentos tabulares se generaron por reglas; las de e약은요 a partir de borradores de un LLM filtrados por verificación contra el texto original, con 38 filas revisadas manualmente. El entorno de entrenamiento fue transformers 5.27.1, trl 1.20.0, peft 0.22.0, torch 2.8.0 y fla-core 0.5.0, en una RTX PRO 4500 Blackwell de 32 GB (pico de 12,3 GB, 33,6 minutos para SFT y 4,2 minutos para DPO).

## Capacidades

- Extracción de triples y eventos a partir de un esquema definido por el usuario, devolviendo JSON con las claves `entities`, `triples` y `events`.
- Extracción restringida al esquema: solo emite tipos de entidad, relaciones y eventos definidos en el esquema, y solo con evidencia explícita en el documento.
- Manejo de esquemas variables, lo que permite reutilizarlo en dominios distintos del farmacéutico si se le proporciona el esquema correspondiente.
- Relleno de eventos con múltiples roles o campos, con una clave principal de valor único y campos secundarios que admiten listas.
- Salida de listas vacías cuando no hay coincidencias, en lugar de forzar extracciones.
- Modo de razonamiento (etiquetas think) desactivable mediante `chat_template_kwargs` con `enable_thinking: false`; el autor recomienda desactivarlo.
- Integración con la API compatible con OpenAI de `llama-server` (`/v1/chat/completions`).
- Capacidad conversacional y de generación de texto heredada del modelo base, aunque el ajuste está orientado a la tarea de extracción.
- No se documentan capacidades de visión, audio, tool calling nativo ni uso de agentes multi-paso.

## Casos de uso

- Extracción de grafos de conocimiento en documentos regulatorios farmacéuticos: el modelo recibe el esquema de autorización de medicamentos y las fichas de la agencia MFDS y devuelve entidades (empresas, productos), relaciones de autorización y eventos con condiciones, listo para cargar en una base de datos de grafos.
- Búsqueda de fabricantes por contrato: con un esquema que distinga entre titular de la autorización y fabricante subcontratado, el modelo permite construir un grafo de relaciones de fabricación y detectar proveedores alternativos para un mismo principio activo.
- Análisis competitivo de productos con el mismo principio activo: extrayendo entidades de producto y relaciones entre productos y empresas a partir de fichas e약은요, se pueden agrupar competidores por principio activo y titular.
- Enriquecimiento de bases de datos internas: el adaptador procesa documentos de 747 caracteres de media con un límite de 3072 tokens de salida, por lo que encaja en pipelines por lotes que convierten texto no estructurado en registros JSON verificables.
- Extracción de eventos con condiciones numéricas: el esquema admite eventos con campos de importe, porcentaje de participación o periodo, lo que permite capturar hechos condicionados que no encajan en una triple simple.
- Reutilización en otros dominios con esquema propio: el entrenamiento con datos comunes (políticas de bienestar e industria cinematográfica) y con esquemas variables busca que el adaptador funcione en dominios nuevos sin reentrenamiento, siempre que se respete el formato de prompt.
- Servicio local con API compatible con OpenAI: desplegado con `llama-server` y GGUF Q8_0, el modelo puede exponerse en un endpoint interno para que aplicaciones de la organización realicen extracciones bajo demanda con temperatura 0.
- Filtrado y verificación de extracciones previas: al restringirse a evidencia explícita y al esquema, puede usarse como segunda pasada para descartar entidades o relaciones alucinadas por otros extractores.

## Benchmarks y rendimiento

| Metodo | Test propio (triples F1) | Puntuacion dev publica (GGUF Q8_0) |
|---|---|---|
| Qwen3.5-4B original | 0,613 | No medida |
| SFT (adaptador final) | 0,952 | 0,318 (F1 0,483; tasa de respuesta a preguntas de experto 0,154) |

La métrica de test es el F1 de triples calculado con el `scorers.py` oficial del autor sobre 58 filas del dominio propio. La puntuación de dev pública se define como 0,5 × F1 de triples + 0,5 × tasa de respuesta a preguntas de experto, medida sobre 129 documentos de dev con `llama-server` y temperatura 0. En validación, el F1 pasó de 0,554 (modelo original) a 0,929 (SFT) y 0,928 (DPO); se eligió SFT y se evaluó una sola vez en test.

## Requisitos de hardware

- El adaptador se entrenó con un pico de 12,3 GB de VRAM en una RTX PRO 4500 Blackwell de 32 GB, con el modelo base cargado en precisión automática.
- Para inferencia con el modelo base de 4B en cuantización Q8_0 (GGUF) se estima un consumo de VRAM del orden de 5 a 6 GB, aunque el autor no publica una cifra exacta; el repositorio no verifica el recuento de parámetros.
- Cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura en Q8_0; en GPUs de 8 a 12 GB sería necesario bajar a cuantizaciones menores no publicadas por el autor.
- El autor recomienda `-ngl 999` para cargar todas las capas en GPU; sin GPU puede ejecutarse en CPU con `llama-server`.
- Opciones de despliegue documentadas: `llama-server` con GGUF Q8_0 (contexto `-c 8192`, `--jinja` para desactivar el modo de razonamiento) y `transformers` + `peft` con el adaptador safetensors. No se documentan vLLM, TGI ni Ollama.
- No se publican cifras de latencia ni throughput. El entrenamiento SFT tardó 33,6 minutos en 134 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-kg-extractor-med (este) | 4B (base) + adaptador LoRA | 3072 en entrenamiento; 8192 recomendado en inferencia | F1 de triples 0,952 en test propio | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Qwen3.5-4B original | 4B | No disponible | F1 de triples 0,613 en test propio | Apache 2.0 | Hugging Face |
| Otras alternativas de extraccion de KG | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoría (extractores de KG ajustados por LoRA sobre modelos de 4B) en la información proporcionada; la única comparación documentada es contra el modelo base.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente en coreano (`ko`); no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- El formato de prompt es estricto: el mensaje de sistema debe copiarse literalmente del usado en entrenamiento y el mensaje de usuario debe seguir la plantilla `스키마:` + esquema + `문서:` + documento. Cualquier variación puede degradar la extracción.
- El esquema debe insertarse como texto dentro del mensaje de usuario, no mediante `response_format` ni `tools`.
- La puntuación en el conjunto de dev pública es baja (0,318, con una tasa de respuesta a preguntas de experto de 0,154), lo que indica que la generalización fuera del dominio de entrenamiento es limitada.
- El modelo puede alucinar entidades, relaciones o eventos no presentes en el documento; el propio autor recomienda temperatura 0 y el ajuste está orientado a reducir este riesgo, pero no lo elimina.
- Si la salida alcanza `max_tokens` (3072) se trunca; el autor recomienda dividir documentos largos.
- El modo de razonamiento (etiquetas think) debe desactivarse; dejarlo activado altera el formato de salida esperado.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni el consumo de VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos específicos, aunque el dominio de entrenamiento (documentos regulatorios farmacéuticos coreanos y datos de políticas de bienestar y cine) puede introducir sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JSW5307/qwen35-4b-kg-extractor-med
- Dataset de entrenamiento: https://huggingface.co/datasets/JSW5307/kg-extract-data-med
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
