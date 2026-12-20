# EryriLabs/Caelum-G4-38B-A12.5B

## Resumen

Caelum-G4-38B-A12.5B es un modelo experimental de tipo Mixture-of-Experts disperso (top-1) construido por EryriLabs a partir de cuatro checkpoints Gemma 4 Unified de 12B. El modelo combina los tensores MLP densos de cada fuente como expertos enrutados, conservando el tronco compartido (atención, embeddings, normalización, LM head y componentes multimodales) del Gemma 4 12B oficial. El resultado son 38.007.832.816 parámetros totales con aproximadamente 12.527.436.016 parámetros activos por token.

Está orientado a trabajo agéntico local: programación, uso estructurado de herramientas, planificación de agentes, tareas de sistemas/DevOps y razonamiento científico. Cada uno de los 48 layers de lenguaje dispone de cuatro expertos enrutados (general, agéntico/coding, sistemas/DevOps y ciencia/médica) con enrutamiento top-1 y un router calibrado de aproximadamente 737K pesos entrenables. Es relevante porque demuestra que es posible ensamblar un MoE funcional a partir de checkpoints densos compatibles en arquitectura mediante mergekit, manteniendo un layout de tensores compatible con llama.cpp.

Se distribuye bajo licencia Apache 2.0, en formato safetensors BF16 (76,1 GB) y requiere código personalizado con `trust_remote_code`. La longitud de contexto configurada por arquitectura es de 262.144 tokens, aunque el autor advierte que no está validada su practicidad en hardware local convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified sparse MoE (top-1, 4 expertos enrutados, 48 capas de lenguaje) |
| Parametros totales | 38.007.832.816 |
| Parametros activos | 12.527.436.016 (aproximadamente 12,53B) |
| Longitud de contexto | 262.144 tokens (configurada por arquitectura; no validada en hardware local) |
| Tipos de cuantizacion | Q4_K_M GGUF (usada en la evaluacion del autor); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 76.015.665.632 bytes); compatible con GGUF mediante llama.cpp |

Datos adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Capas de lenguaje | 48 |
| Expertos enrutados | 4 |
| Expertos activos por token | 1 |
| Anchura intermedia de expertos enrutados | 15.360 |
| Anchura intermedia del MLP compartido | 1.024 (inicializado a cero en este checkpoint) |
| Pesos del router | aproximadamente 737K entrenables |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma 4 Unified convertido en MoE disperso top-1. En cada uno de los 48 layers de lenguaje, el MLP denso original se sustituye por cuatro expertos enrutados de anchura intermedia 15.360, de los cuales solo uno se activa por token. El tronco compartido (atención, embeddings, normalización, LM head, tokenizer, plantilla de chat y componentes multimodales) proviene del Gemma 4 12B oficial fijado como base. El MLP compartido de anchura 1.024 permanece deliberadamente inicializado a cero en este checkpoint de desarrollo.

Los cuatro expertos provienen de checkpoints Gemma 4 12B compatibles en arquitectura: el oficial `google/gemma-4-12B-it` (experto 0, seguimiento general de instrucciones y respaldo multimodal), Fable v2 de yuxinlu1 (experto 1, coding, terminal, tool use y agentes multi-paso), Esper4 de ValiantLabs (experto 2, sistemas, DevOps, infraestructura y respuesta a incidentes) y Guardpoint de ValiantLabs (experto 3, razonamiento científico y médico). Solo los tensores MLP densos de cada fuente se convierten en pesos de experto enrutado.

El ensamblaje se realizó con mergekit y el router está calibrado (no se basa únicamente en inicialización por prompt). El layout de tensores es compatible con llama.cpp en formato Gemma 4 MoE. El checkpoint BF16 completo carga en Transformers sin claves ausentes, inesperadas o desajustadas. No se han publicado detalles sobre el número de tokens de entrenamiento del router ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto y seguimiento de instrucciones en conversaciones multi-turno.
- Razonamiento general y análisis científico.
- Programación y trabajo en terminal.
- Uso estructurado de herramientas (tool calling / function calling).
- Planificación de agentes y razonamiento multi-paso.
- Trabajo de sistemas, DevOps, infraestructura y respuesta a incidentes.
- Razonamiento médico y científico.
- Capacidades multimodales heredadas del tronco Gemma 4 Unified (el autor indica que solo la generación de texto está probada en la release).
- Modo de pensamiento (thinking) soportado por la plantilla de chat; deshabilitado en la evaluación del autor.

## Casos de uso

- Asistente de programación local: el modelo puede generar código, revisar parches y ejecutar comandos en terminal gracias al experto Fable v2 y al soporte de tool calling, integrándose en flujos de desarrollo sin depender de APIs externas.
- Agentes autónomos multi-paso: con 262K tokens de contexto arquitectónico y enrutamiento hacia el experto agéntico, puede mantener estado de tareas largas y encadenar llamadas a herramientas en pipelines de automatización.
- Operaciones de sistemas y DevOps: el experto Esper4 permite analizar planes de despliegue, diagnosticar incidentes y proponer pasos de verificación, como se muestra en el ejemplo de la model card.
- Asistencia en razonamiento científico y médico: el experto Guardpoint está orientado a análisis cuidadoso en dominios científicos, útil para revisión de literatura técnica o interpretación de resultados experimentales.
- Evaluación de riesgos en infraestructura: el modelo puede inspeccionar planes de despliegue e identificar suposiciones arriesgadas, un caso de uso citado explícitamente por el autor.
- Despliegue en entornos aislados (air-gapped): al ser un modelo local con licencia Apache 2.0 y formato GGUF compatible con llama.cpp, es adecuado para entornos sin conexión donde no se pueden usar servicios en la nube.
- Prototipado de investigación sobre MoE: sirve como banco de pruebas para estudiar enrutamiento top-1, calibración de routers y ensamblaje de expertos con mergekit.

## Benchmarks y rendimiento

El autor publica resultados en AirGapBench v1, una suite interna congelada de 28 casos (4 por categoría) creada antes de observar las salidas de los candidatos. Todos los modelos se evaluaron con Q4_K_M GGUF, llama.cpp en CPU, contexto de 2.048 tokens, temperatura 0, límite de 256 tokens de salida y modo thinking deshabilitado.

| Modelo | Global | Agent | Coding | DevOps | Medical | Science | State | Tools |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Caelum-G4-38B-A12.5B | 20/28 (71,43%) | 3/4 | 3/4 | 2/4 | 4/4 | 2/4 | 3/4 | 3/4 |
| Fable v2 | 18/28 (64,29%) | 3/4 | 3/4 | 2/4 | 4/4 | 0/4 | 3/4 | 3/4 |
| Gemma 4 12B IT | 17/28 (60,71%) | 3/4 | 2/4 | 1/4 | 4/4 | 2/4 | 2/4 | 3/4 |
| Esper4 | 8/28 (28,57%) | 1/4 | 0/4 | 1/4 | 3/4 | 0/4 | 1/4 | 2/4 |
| Guardpoint | 8/28 (28,57%) | 1/4 | 1/4 | 0/4 | 2/4 | 0/4 | 3/4 | 1/4 |

El autor señala que Caelum superó tres casos que el modelo base oficial falló y no perdió ninguno que el base aprobara, y que lideró a Fable por dos casos. AirGapBench v0 estaba saturada (Caelum, Fable y el base oficial obtuvieron 10/12). El SHA-256 de la suite v1 es `5bab1a4a7c27967fddb36af97b809b680b01191134a2b81f32032c24a3d821e4`. El propio autor advierte que 28 casos locales no bastan para afirmar superioridad general, SOTA o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 76,1 GB, por lo que requiere al menos 80 GB de VRAM en precisión completa (o descarga en CPU con offload). En Q4_K_M GGUF el tamaño se reduce aproximadamente a un cuarto del BF16, pero no se ha publicado una cifra exacta.
- GPU recomendadas: para BF16, A100 80GB o H100 80GB; en cuantización Q4_K_M puede ser viable en GPUs consumer de gama alta con suficiente VRAM, aunque no se ha validado.
- El autor advierte explícitamente que el modelo no es una descarga de 12B: todos los pesos de los expertos deben almacenarse y normalmente residir o mapearse en memoria durante la inferencia.
- Opciones de despliegue: Transformers con `trust_remote_code` y `device_map="auto"`; llama.cpp en formato GGUF (layout compatible con Gemma 4 MoE); vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La evaluación se realizó en CPU con llama.cpp y Q4_K_M, sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelum-G4-38B-A12.5B | 38,01B | 12,53B (MoE top-1) | 262.144 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Gemma 4 12B IT | 12B (denso) | 12B | no disponible | Gemma (no disponible en esta ficha) | Hugging Face |
| Fable v2 (yuxinlu1) | 12B (denso) | 12B | no disponible | no disponible | Hugging Face |
| Esper4 / Guardpoint (ValiantLabs) | 12B (denso) | 12B | no disponible | no disponible | Hugging Face |

La ventaja de Caelum frente a sus fuentes densas es la especialización por enrutamiento: cada token activa el experto más adecuado sin activar los 38B completos. En AirGapBench v1 superó a todos sus checkpoints de origen, aunque con una suite pequeña y no externa. Frente a un MoE de referencia como Mixtral 8x7B (47B totales, 12,9B activos), Caelum tiene un tamaño total y activo similar, pero con contexto declarado de 262K frente a 32K de Mixtral; no se dispone de comparación directa de rendimiento.

## Limitaciones y advertencias

- Es un modelo experimental de la comunidad, no un modelo oficial de Google; su validez se apoya en una suite interna de 28 casos, insuficiente para afirmar SOTA o superioridad general.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de seguridad.
- El contexto de 262K es un límite arquitectónico, no una garantía de funcionamiento práctico en hardware local.
- Solo la generación de texto está probada en la release, aunque el tronco conserva componentes multimodales.
- El MLP compartido de anchura 1.024 está inicializado a cero en este checkpoint de desarrollo.
- El modelo requiere `trust_remote_code`; el autor recomienda revisar el código antes de habilitarlo.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base de origen pueden tener sus propias condiciones que conviene verificar.
- El tamaño real de descarga es de 76,1 GB en BF16; no debe tratarse como un modelo de 12B.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de inglés.
- El router tiene aproximadamente 737K pesos entrenables; no se han publicado detalles sobre su proceso de calibración ni sobre posibles sesgos de enrutamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/Caelum-G4-38B-A12.5B
- Base oficial: https://huggingface.co/google/gemma-4-12B-it
- Experto Fable v2: https://huggingface.co/yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2
- Experto Esper4: https://huggingface.co/ValiantLabs/gemma-4-12B-it-Esper4
- Experto Guardpoint: https://huggingface.co/ValiantLabs/gemma-4-12B-it-Guardpoint
