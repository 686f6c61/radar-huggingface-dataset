# BrinkIntelligence/Arc-5.8-26B-A4B

## Resumen

Arc-5.8-26B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por Brink Intelligence, con 26.000 millones de parámetros totales y 4.000 millones activos por token. Se distribuye en formato GGUF (`Q4_K_M`, aproximadamente 16,8 GB) y está orientado a cargas de trabajo técnicas: programación, auditoría de ciberseguridad, razonamiento, ciencia y scripting 3D (Blender, OpenSCAD, Three.js, GLSL). Su base es el modelo destilado y ajustado `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`, lo que sitúa la familia original en la arquitectura Gemma 4 MoE.

El modelo resuelve el problema de obtener capacidad de razonamiento de un modelo de 26B manteniendo el coste de inferencia de uno de 4B activos, lo que permite ejecutarlo en equipos de gama alta con memoria limitada y con motores como llama.cpp, Ollama o LM Studio. Es relevante porque, aunque es una publicación muy reciente (creada y actualizada el 29 de diciembre de 2026) y sin tracción registrada en el Hub (0 descargas, 0 likes en el momento de la consulta), ofrece una licencia Apache 2.0 y una especialización en dominios técnicos poco cubiertos por modelos generalistas.

La longitud de contexto, el número de tokens de entrenamiento y los detalles de composición del dataset no aparecen en la información disponible; la ficha recoge únicamente los datos declarados en los metadatos del Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) nativa; familia derivada de Gemma 4 (base `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`) |
| Parametros totales | 25.233.142.046 (~25,2B; el autor declara 26B) |
| Parametros activos | 4B por token (declarado por el autor; etiqueta A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (única variante publicada, ~16,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 16,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts nativa con enrutamiento por token: 26B parámetros totales almacenados y 4B activos en cada paso de decodificación. El checkpoint publicado es una cuantización GGUF `Q4_K_M` del modelo base `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`, un ajuste instruccional derivado de Gemma 4 con destilación de trazas de Claude Opus (según indican el nombre del base y los tags del Hub: `base_model:TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2` y `base_model:quantized:...`). No se especifica si Brink Intelligence realizó ajuste adicional más allá del modelo base ni qué hiperparámetros se emplearon.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas adicionales más allá del propio esquema MoE y la especialización por prompting/ajuste hacia dominios técnicos (código, seguridad, razonamiento científico y scripting 3D). Tampoco consta si existe una variante en precisión completa (safetensors); el único formato distribuido es GGUF.

## Capacidades

- Generacion de codigo y texto tecnico conversacional (la model card indica salida directa y concisa).
- Auditoria y analisis de ciberseguridad (tag `cybersecurity`).
- Razonamiento multietapa y resolucion de problemas cientificos (tag `reasoning`).
- Scripting y generacion para 3D: Blender, OpenSCAD, Three.js y GLSL.
- Modo conversacional de un solo turno con historial (tag `conversational`).
- Compatibilidad declarada con endpoints tipo OpenAI del Hub (`endpoints_compatible`).
- Funcionamiento en llama.cpp, Ollama y LM Studio.
- Capacidades multilingues: limitadas al ingles segun la model card.

No consta soporte explicito de tool calling, function calling, agentes, vision, audio, ni modo "thinking" en la informacion disponible. La model card no menciona etiquetas de razonamiento.

## Casos de uso

- Generacion asistida de codigo en flujos locales: el modelo puede ejecutarse con llama.cpp u Ollama en un portatil o estacion de trabajo con 16-24 GB de VRAM efectiva, ofreciendo autocompletado y explicacion de codigo con 4B parametros activos por token, lo que reduce la latencia frente a modelos densos de tamaño similar.
- Revisión de codigo y auditoria de seguridad: con salida directa y concisa, es adecuado para tareas de analisis estatico asistido y explicacion de vulnerabilidades (CWE, patrones de código inseguro) en pipelines internos.
- Asistente de modelado 3D parametrico: la especializacion declarada en Blender, OpenSCAD, Three.js y GLSL permite generar scripts de modelado procedural y shaders a partir de descripciones en language natural.
- Tutor o copiloto de razonamiento cientifico: para tareas de problemas de matematicas, fisica o quimica con estructura paso a paso y sin necesidad de contexto extremadamente largo.
- Prototipado en entornos sin conexion: al ser un GGUF Apache 2.0 ejecutable en LM Studio y Ollama, se puede desplegar en portatiles o estaciones con GPU de consumo para asistencia tecnica offline.
- Evaluacion comparativa de modelos MoE destilados: sirve como referencia para experimentar con el efecto de la destilacion Claude Opus en cargas tecnicas concretas.
- Integracion como backend conversacional via endpoint compatible con OpenAI: gracias al tag `endpoints_compatible`, puede sustituir a un endpoint OpenAI en pruebas de integracion sin cambios en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para el checkpoint `Q4_K_M` de 16,8 GB, más overhead de contexto KV (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: A100 40/80 GB, H100 u otras GPUs de centro de datos; para consumo, una RTX 4090 (24 GB) o RTX 5090 (32 GB) permiten cargar el modelo completo en `Q4_K_M`.
- En GPU de consumo: cabe en tarjetas con 24 GB o mas (RTX 3090/4090, RTX 5090). En tarjetas de 16 GB requeriria cuantizaciones mas agresivas (Q3/Q2) no publicadas en el repo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime совместимый con GGUF; el Hub indica `endpoints_compatible` para uso via Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; en teoria, con 4B parámetros activos por token el throughput será sensiblemente mayor que el de un modelo denso de 26B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arc-5.8-26B-A4B | ~25,2B / 4B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en código, seguridad y 3D; solo ingles |
| TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2 | ~26B / 4B (según nombre) | no disponible | no disponible | no disponible | Modelo base del que deriva Arc-5.8 |
| Otros MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa cuantitativa con alternativas concretas; la comparativa se limita a señalar el modelo base y la ausencia de métricas publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un derivado destilado de Claude Opus sobre Gemma 4, puede heredar sesgos del modelo base y de la destilación, sin auditoria publicada.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de veracidad ni evaluaciones de seguridad publicadas.
- Limitaciones de idioma: la model card declara únicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un derivado de Gemma 4, por lo que conviene verificar los terminos de la licencia original de Gemma (Google) que podrian anadir restricciones adicionales al uso comercial y a la redistribucion.
- Caveats de producción: el modelo fue publicado el 29 de diciembre de 2026 y no registra descargas ni likes en el Hub; no existe validación comunitaria ni benchmarks reproducibles. Solo se distribuye la cuantización `Q4_K_M`, lo que limita la evaluacion en precisión completa. No se especifica la longitud de contexto soportada, factor critico para despliegues con ventanas largas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran ejecución de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Modelo base: https://huggingface.co/TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
