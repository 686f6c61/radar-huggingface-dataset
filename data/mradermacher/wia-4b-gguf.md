# mradermacher/WIA-4B-GGUF

## Resumen

WIA-4B-GGUF es la colección de cuantizaciones en formato GGUF del modelo WIA-4B, publicada por el usuario mradermacher a partir del modelo base darwinagent/WIA-4B. El modelo original se presenta con las etiquetas world-model, digital-agents y qwen3.5, lo que indica que está orientado a la simulación de entornos, la interacción de agentes digitales y que su arquitectura deriva de la familia Qwen 3.5. El repositorio contiene 12 variantes de cuantización estática (desde Q2_K hasta f16), pensadas para ejecución local con llama.cpp y derivados.

El modelo cuenta con 4.962.050.048 parámetros según los metadatos del Hub (aproximadamente 4,96 mil millones), lo que lo sitúa en la categoría de modelos pequeños capaces de ejecutarse en GPUs de consumo. La cuantización Q4_K_M ocupa 3,3 GB, y la versión f16 alcanza 10,0 GB. El repositorio completo suma 45,7 GB.

Su relevancia radica en que permite desplegar un modelo de 4B especializado en agentes y world modeling en hardware modesto, con múltiples niveles de compromiso entre calidad y tamaño. No obstante, la información pública disponible es muy limitada: no se especifican la longitud de contexto, la licencia, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta qwen3.5 sugiere familia Qwen 3.5; tipo exacto no confirmado) |
| Parámetros totales | 4.962.050.048 (~4,96B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |
| Tamaño del repositorio | 45,7 GB (todas las cuantizaciones) |
| Modelo base | darwinagent/WIA-4B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La etiqueta qwen3.5 indica que probablemente se basa en la arquitectura de la familia Qwen 3.5, es decir, un transformer decoder-only con atención por grupos de consulta (GQA) y posiblemente atención lineal o híbrida, aunque estos extremos no están confirmados en la información proporcionada. El recuento de parámetros (~4,96B) es coherente con un modelo denso de tamaño 4B.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas world-model y digital-agents sugieren un entrenamiento orientado a tareas de modelado del mundo y simulación de agentes, pero no hay documentación técnica que lo detalle. No se mencionan innovaciones como decodificación especulativa ni modos de razonamiento explícitos.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta conversational).
- Orientación a world modeling: simulación y predicción de estados de entornos, según las etiquetas del modelo.
- Soporte para agentes digitales: interacción multi-paso y ejecución de tareas de agente, según las etiquetas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Simulación de entornos para agentes: el modelo puede emplearse como world model para predecir transiciones de estado en entornos simulados, gracias a su entrenamiento orientado a world modeling. Su tamaño de 4B permite iterar rápidamente en bucles de simulación.
- Agentes digitales en local: con cuantizaciones Q4_K_M de 3,3 GB, se puede desplegar un agente conversacional en una GPU de consumo, útil para prototipos de automatización de tareas.
- Prototipado de pipelines de agentes: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en servidores de inferencia (llama.cpp, Ollama) para pruebas de integración con herramientas externas.
- Evaluación de técnicas de cuantización: el repositorio ofrece 12 niveles de cuantización, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantización en tareas de agente y world modeling.
- Investigación en world modeling: investigadores que necesiten un modelo pequeño y ejecutable en local para experimentos de modelado del mundo pueden usar las versiones Q5_K_M o Q6_K como compromiso calidad/tamaño.
- Despliegue en entornos con recursos limitados: la versión Q2_K (2,3 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, aunque con pérdida de calidad.
- Generación de texto en inglés en aplicaciones conversacionales: el modelo puede usarse como chatbot en inglés en escenarios donde no se requiera razonamiento avanzado ni contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~2,3 GB de pesos; VRAM total estimada ~3-4 GB con overhead de contexto.
  - Q3_K_M: ~2,7 GB; VRAM ~3,5-4,5 GB.
  - Q4_K_M: ~3,3 GB; VRAM ~4-5 GB.
  - Q5_K_M: ~3,7 GB; VRAM ~4,5-5,5 GB.
  - Q6_K: ~4,2 GB; VRAM ~5-6 GB.
  - Q8_0: ~5,4 GB; VRAM ~6-7 GB.
  - f16: ~10,0 GB; VRAM ~11-12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para cargas concurrentes. Las cuantizaciones Q4_K_M y Q5_K_M caben holgadamente en GPUs de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; la versión f16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WIA-4B-GGUF | ~4,96B | No disponible | No disponible | GGUF | Hugging Face (mradermacher) |
| Qwen 2.5 3B / 7B | 3B / 7B | Hasta 128K (según versión) | Apache 2.0 (según versión) | safetensors, GGUF | Hugging Face (Qwen) |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF | Hugging Face (Microsoft) |

La comparativa es aproximada: WIA-4B se especializa en world modeling y agentes digitales, mientras que los modelos de referencia son de propósito general. No hay datos de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar la licencia del modelo base (darwinagent/WIA-4B) antes de cualquier despliegue en producción.
- Cuantizaciones de baja calidad: las versiones Q2_K y Q3_K_M pueden degradar notablemente el rendimiento; la propia model card marca Q3_K_M como "lower quality".
- Cuantizaciones ponderadas/imatrix: no están disponibles según la model card; solo hay cuantizaciones estáticas.
- Documentación escasa: no hay información sobre datos de entrenamiento, benchmarks ni arquitectura detallada, lo que dificulta evaluar su idoneidad para producción.
- Fecha de creación: el repositorio figura creado el 2026-12-20, lo que puede indicar una publicación muy reciente o metadatos atípicos; conviene verificar la vigencia del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WIA-4B-GGUF
- Modelo base: https://huggingface.co/darwinagent/WIA-4B
- Página de resumen del cuantizador: https://hf.tst.eu/model#WIA-4B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
