# mradermacher/stet-9b-GGUF

## Resumen

Stet-9b es un modelo de lenguaje especializado en reescritura y edición de textos en inglés, desarrollado por strangelab. Se distribuye como un ajuste fino (fine-tuning) del modelo base Qwen3.5-9b mediante la técnica de DPO (Direct Preference Optimization) sobre adaptadores LoRA, con el objetivo explícito de producir reescrituras fieles a la fuente original, preservando hechos y evitando el estilo ampuloso o "slop" que caracteriza a muchas salidas de LLM. La versión aquí descrita es la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9 mil millones) y está entrenado exclusivamente en inglés. Su propuesta de valor se centra en tareas de copyediting, proofreading, paráfrasis y escritura técnica donde la fidelidad factual y la preservación del significado son críticas, incorporando además un mecanismo de auto-verificación ("verify-and-repair") que el autor destaca como diferenciador frente a modelos generalistas.

La relevancia actual de stet-9b radica en su enfoque vertical: en lugar de competir en capacidades generales, se posiciona como asistente de escritura especializado con licencia Apache 2.0, lo que facilita su integración en pipelines editoriales y herramientas de productividad sin restricciones comerciales. Su tamaño de 9B lo hace desplegable en GPUs de consumo con cuantizaciones agresivas, y su naturaleza de adaptador DPO sobre Qwen3.5 sugiere un coste de entrenamiento moderado y una base arquitectónica bien conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9b, ajuste fino con DPO sobre LoRA/PEFT) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; también disponibles cuantizaciones con imatrix en el repo stet-9b-i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en formato transformers/safetensors |
| Tamaño del repo | 81,9 GB (incluye todas las cuantizaciones) |
| Modelo base | strangelab/stet-9b (a su vez derivado de Qwen3.5-9b) |
| Librería | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

Stet-9b se construye sobre Qwen3.5-9b, un transformer decoder-only de aproximadamente 9 mil millones de parámetros. El ajuste fino se realizó mediante DPO (Direct Preference Optimization) sobre adaptadores LoRA gestionados con PEFT, lo que implica que el modelo fue alineado con pares de preferencias orientados a reescrituras fieles a la fuente, preservación de hechos y eliminación de estilo ampuloso. Los tags del modelo incluyen "verify-and-repair" y "self-verification", lo que sugiere que el entrenamiento incorporó ejemplos donde el modelo detecta y corrige sus propias desviaciones respecto al texto original.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset de preferencias ni la metodología de anotación. Tampoco se documentan innovaciones arquitectónicas propias más allá del ajuste DPO; el modelo hereda la arquitectura y el tokenizador de Qwen3.5-9b. La especialización es puramente conductual (estilo y fidelidad), no estructural.

## Capacidades

- Reescritura de textos en inglés con preservación de hechos y significado (source-faithful rewriting).
- Copyediting y proofreading: corrección de gramática, ortografía, puntuación y estilo sin alterar el contenido factual.
- Paráfrasis controlada orientada a mejorar cadencia y claridad sin introducir información nueva.
- Escritura técnica y prose en inglés, con énfasis en evitar el estilo "slop" (frases vacías, muletillas, grandilocuencia).
- Auto-verificación y reparación: el modelo puede revisar su propia salida y corregir desviaciones respecto a la fuente (verify-and-repair).
- Conversación multi-turno en inglés (tag "conversational").
- Compatibilidad con vLLM para despliegue de alto rendimiento (tag "vllm").
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Edición editorial automatizada: el modelo reescribe borradores en inglés preservando hechos y cifras, adecuado para revistas, blogs y documentación donde la fidelidad al original es obligatoria.
- Corrección ortotipográfica en pipelines de publicación: integrado como paso previo a la revisión humana, corrige gramática y estilo sin reescribir el contenido semántico.
- Asistente de escritura técnica: genera y pule documentación de API, guías y READMEs en inglés manteniendo terminología y referencias exactas.
- Paráfrasis para adaptación de registro: convierte textos formales en versiones más llanas (o viceversa) sin alterar datos, útil en comunicación corporativa y divulgación.
- Limpieza de contenido generado por LLM: detecta y repara el estilo ampuloso o redundante en borradores producidos por otros modelos, actuando como capa de post-procesado.
- Localización editorial dentro del inglés: adapta variantes (por ejemplo, británico a americano) y convenciones de estilo manteniendo la fuente factual.
- Herramienta de escritura asistida en IDE o editor: desplegado vía llama.cpp u Ollama en local, ofrece reescritura y proofreading sin enviar texto a servicios externos, relevante por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K (4,0 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_M (5,8 GB): aproximadamente 6-7 GB de VRAM, recomendado para GPUs de consumo.
  - Q5_K_M (6,6 GB): aproximadamente 7-8 GB de VRAM.
  - Q6_K (7,5 GB): aproximadamente 8-9 GB de VRAM.
  - Q8_0 (9,6 GB): aproximadamente 10-11 GB de VRAM.
  - f16 (18,0 GB): aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6 GB hasta Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), TGI (modelo base), transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| stet-9b (este) | ~9B | no disponible | en | Apache 2.0 | Reescritura fiel y edición |
| Qwen3.5-9b (base) | ~9B | no disponible | multilingüe | no disponible | Propósito general |
| Modelos de edición tipo GEC/paraphrase | variable | variable | en | variable | Corrección y paráfrasis |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación cualitativa se limita al linaje arquitectónico (Qwen3.5-9b) y a la especialización declarada por el autor.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los LLM; aunque el modelo está orientado a la fidelidad factual, no hay garantía formal de preservación de hechos en todos los casos.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la del modelo base sin verificación.
- Sesgos heredados de Qwen3.5-9b y del dataset de preferencias, no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9b, que pueden imponer restricciones adicionales.
- El repositorio GGUF es una cuantización de terceros (mradermacher); la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede degradar notablemente la fidelidad de reescritura.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.
- El modelo está pensado para reescritura y edición, no como asistente general; su uso fuera de ese dominio puede producir resultados subóptimos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/stet-9b-GGUF
- Modelo base original: https://huggingface.co/strangelab/stet-9b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/stet-9b-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#stet-9b-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
