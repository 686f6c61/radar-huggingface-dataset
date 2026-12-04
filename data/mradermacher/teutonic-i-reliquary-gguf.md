# mradermacher/Teutonic-I-Reliquary-GGUF

## Resumen

Teutonic-I-Reliquary es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9 mil millones) publicado por ReliquaryForge y cuantizado a formato GGUF por mradermacher. El modelo está etiquetado como orientado a reinforcement learning, razonamiento, uso agéntico e ingeniería de software (SWE), y se distribuye bajo licencia Apache 2.0. Su origen está vinculado al ecosistema Bittensor, una red descentralizada de entrenamiento de IA, lo que lo sitúa en la categoría de modelos entrenados mediante procesos de refuerzo distribuidos.

Esta ficha describe concretamente la versión cuantizada GGUF publicada por mradermacher, que ofrece el modelo original en múltiples niveles de cuantización (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB), pensados para despliegue local con llama.cpp y herramientas compatibles. El modelo base es ReliquaryForge/Teutonic-I-Reliquary y solo declara soporte para inglés.

La relevancia actual de esta publicación radica en que permite ejecutar un modelo de casi 9 mil millones de parámetros optimizado para tareas de razonamiento y agentes en hardware de consumo, algo que el repositorio original en safetensors (81,8 GB) no facilita. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es, sin embargo, muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); pipeline declarado: reinforcement-learning |
| Parametros totales | 8.953.803.264 (aprox. 9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); también existe una variante con cuantización imatrix en mradermacher/Teutonic-I-Reliquary-i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no aporta detalles sobre la arquitectura interna más allá de la etiqueta `transformers` y el pipeline `reinforcement-learning`. Por el número de parámetros (8.953.803.264) se trata de un modelo denso de aproximadamente 9 mil millones de parámetros, pero no se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Las etiquetas del modelo (`bittensor`, `decentralized`, `reinforcement-learning`, `reasoning`, `agentic`, `swe`) sugieren que el entrenamiento se realizó en el contexto de la red descentralizada Bittensor y que está orientado a tareas de razonamiento, uso de herramientas y resolución de problemas de software. No obstante, se trata de inferencias a partir de metadatos y no de información técnica confirmada en la documentación disponible.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento orientado a tareas de varios pasos (etiqueta `reasoning`).
- Capacidades agénticas y de uso de herramientas (etiqueta `agentic`).
- Ingeniería de software y resolución de problemas de código (etiqueta `swe`).
- Entrenamiento mediante refuerzo en un entorno descentralizado (etiqueta `reinforcement-learning`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia en programación: el modelo puede emplearse para generar y revisar código en tareas de ingeniería de software, aprovechando su etiqueta `swe` para integrarse en flujos de revisión de parches o generación de tests.
- Agentes autónomos de resolución de tareas: su orientación agéntica permite encadenar pasos de razonamiento y llamadas a herramientas en pipelines de automatización.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M de 5,8 GB puede ejecutarse en GPUs de consumo de 8 GB o superiores, útil para prototipado sin conexión.
- Razonamiento multi-paso en entornos de investigación: adecuado para experimentar con modelos entrenados por refuerzo en tareas de lógica y planificación.
- Chat conversacional en inglés: puede integrarse en aplicaciones de asistencia textual donde el idioma de trabajo sea el inglés.
- Evaluación de técnicas de cuantización: al ofrecerse en doce niveles distintos, sirve para comparar calidad y latencia entre cuantizaciones en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060/4060 de 8 GB o superior; para Q8_0 se recomienda una RTX 4070/4080 de 12-16 GB; para f16 se necesita una GPU de 24 GB (RTX 4090, A10G, L4) o una A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones hasta Q8_0; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Teutonic-I-Reliquary (esta ficha) | ~9 mil millones | no disponible | Apache 2.0 | GGUF, safetensors | Orientado a RL, agentes y SWE; solo inglés |
| Llama 3.1 8B | 8 mil millones | 128K | Llama 3.1 Community | GGUF, safetensors | Multilingüe, amplio ecosistema, benchmarks públicos |
| Qwen2.5 7B | 7,6 mil millones | 128K | Apache 2.0 | GGUF, safetensors | Multilingüe, buen rendimiento en código y matemáticas |
| Mistral 7B v0.3 | 7,2 mil millones | 32K | Apache 2.0 | GGUF, safetensors | Referencia consolidada en el segmento 7-8B |

La comparación con Llama 3.1 8B, Qwen2.5 7B y Mistral 7B v0.3 se ofrece a título orientativo por rango de parámetros; no se dispone de benchmarks del modelo de esta ficha que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Información técnica muy escasa: no se documentan arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño y sin datos de evaluación pública que lo acoten.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original en ReliquaryForge/Teutonic-I-Reliquary.
- Longitud de contexto desconocida: limita su uso en tareas que requieran ventanas largas hasta confirmar el dato.
- Origen descentralizado (Bittensor): la procedencia y reproducibilidad del entrenamiento no están detalladas en la documentación disponible.
- Recomendación para producción: validar empíricamente el modelo en la tarea concreta antes de desplegarlo, dado que no hay benchmarks públicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Teutonic-I-Reliquary-GGUF
- Modelo base: https://huggingface.co/ReliquaryForge/Teutonic-I-Reliquary
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Teutonic-I-Reliquary-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Teutonic-I-Reliquary-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
