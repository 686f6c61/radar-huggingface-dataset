# mradermacher/Teutonic-I-Reliquary-i1-GGUF

## Resumen

Teutonic-I-Reliquary-i1-GGUF es la versión cuantizada en formato GGUF del modelo Teutonic-I-Reliquary, desarrollado originalmente por ReliquaryForge y cuantizado por mradermacher. Se trata de un modelo de aproximadamente 8.950 millones de parámetros, orientado a razonamiento, tareas agénticas, ingeniería de software (SWE) y aprendizaje por refuerzo en entornos descentralizados vinculados al ecosistema Bittensor. Su licencia Apache 2.0 facilita su adopción tanto en investigación como en producción.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto muy amplio de cuantizaciones (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB), lo que permite ejecutar un modelo de casi 9B parámetros en hardware de consumo con distintas relaciones calidad/tamaño. Las cuantizaciones i1 con imatrix están pensadas para preservar mejor el comportamiento en tipos de cuantización agresivos, algo especialmente útil en modelos entrenados con RL donde la degradación por cuantización puede afectar al razonamiento multi-paso.

La información pública disponible sobre el modelo base es limitada: la model card del repositorio cuantizado no detalla arquitectura interna, composición del dataset ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido del uso de `transformers` y pesos safetensors; detalles internos no publicados) |
| Parametros totales | 8.953.803.264 (≈8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base original se distribuye presumiblemente en safetensors vía `transformers` |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo base Teutonic-I-Reliquary. Los metadatos indican que se trata de un modelo compatible con la librería `transformers`, con 8.953.803.264 parámetros y orientado a tareas de razonamiento, agentes y SWE. Las etiquetas del repositorio (`reinforcement-learning`, `decentralized`, `bittensor`, `reasoning`, `agentic`, `swe`) sugieren un entrenamiento con refuerzo en un contexto descentralizado, probablemente vinculado a un subred de Bittensor, aunque no se especifican detalles del pipeline de RL, del dataset ni de posibles fases de RLHF o DPO.

En cuanto a la innovación técnica destacable en este repositorio, la aportación de mradermacher es la generación de cuantizaciones i1 con fichero imatrix (importance matrix), que permiten calibrar la cuantización a partir de activaciones representativas y reducir la pérdida de calidad en tipos de baja precisión. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, SSM, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` del repositorio.
- Razonamiento multi-paso, etiquetado explícitamente como `reasoning`.
- Capacidades agénticas (`agentic`), orientadas a flujos de trabajo con múltiples pasos y uso de herramientas.
- Ingeniería de software (`swe`): generación y modificación de código en tareas de tipo SWE-bench.
- Entrenamiento con refuerzo (`reinforcement-learning`), lo que sugiere optimización para tareas con recompensa verificable.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.

## Casos de uso

- Agentes de resolución de incidencias en repositorios de código: el modelo puede integrarse en pipelines que reciben un issue, inspeccionan el repositorio y proponen un parche, aprovechando su orientación a SWE y razonamiento multi-paso.
- Asistente de programación en local para equipos con hardware de consumo: con cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB) puede ejecutarse en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, ofreciendo un asistente privado sin dependencia de la nube.
- Automatización de tareas de razonamiento en pipelines de datos: gracias a su entrenamiento con RL, puede emplearse para generar cadenas de razonamiento y filtrar respuestas en procesos de anotación o evaluación.
- Despliegue en entornos descentralizados tipo Bittensor: su etiqueta `decentralized` y `bittensor` lo hacen candidato para nodos que ofrezcan inferencia como servicio dentro de subredes.
- Prototipado de agentes conversacionales en inglés: la etiqueta `conversational` y su compatibilidad con endpoints permiten montar un chatbot multi-turno con contexto moderado en servidores con una sola GPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes, lo que permite medir el impacto de la cuantización en tareas de razonamiento y código, útil para investigación en eficiencia de modelos.
- Fine-tuning ligero sobre la versión base: al estar el modelo original bajo Apache 2.0 y disponible en `transformers`, se puede ajustar para dominios específicos (por ejemplo, soporte técnico) antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~3,0 GB (i1-IQ1_S) hasta ~7,5 GB (i1-Q6_K); las opciones recomendadas Q4_K_M (~5,8 GB) y Q5_K_M (~6,6 GB) dejan margen para contexto adicional.
- GPU recomendadas: para las cuantizaciones más altas, una RTX 3060 de 12 GB, RTX 4070/4080 o RTX 4090 permiten ejecutar el modelo completo en VRAM; para Q4_K_M basta con 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090, etc.). Las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta arquitectura concreta).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Teutonic-I-Reliquary (i1-GGUF) | ≈8,95B | no disponible | Apache 2.0 | GGUF en HF; base en `transformers` | Orientado a razonamiento, agentes y SWE; entrenamiento con RL |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Safetensors, GGUF, múltiples proveedores | Referencia generalista; contexto largo y ecosistema amplio |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | Safetensors, GGUF, múltiples proveedores | Buen rendimiento en código y matemáticas; multilingüe |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | Apache 2.0 | Safetensors, GGUF | Referencia consolidada en 7B; contexto más corto |

La comparación con Llama 3.1 8B, Qwen2.5 7B y Mistral 7B se ofrece como referencia de categoría; no se dispone de datos de benchmarks de Teutonic-I-Reliquary que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés (`en`); su rendimiento en castellano no está documentado y probablemente sea inferior.
- Contexto: se desconoce la longitud máxima de contexto soportada, lo que impide garantizar su uso en tareas de contexto largo sin pruebas previas.
- Benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni SWE-bench, por lo que las afirmaciones sobre su calidad en razonamiento o código no pueden verificarse de forma independiente.
- Alucinación: como todo modelo generativo, existe riesgo de alucinación; no se han documentado mitigaciones específicas.
- Sesgos: no se ha publicado información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Cuantización: las variantes IQ1/IQ2 y Q2_K están marcadas por el propio autor como de baja calidad ("for the desperate", "very low quality"); para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de entrenamiento, no documentadas en esta ficha.
- Procedencia: el entrenamiento con RL en entornos descentralizados (Bittensor) puede implicar dinámicas de recompensa específicas que no se han auditado públicamente.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/mradermacher/Teutonic-I-Reliquary-i1-GGUF
- Modelo base: https://huggingface.co/ReliquaryForge/Teutonic-I-Reliquary
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Teutonic-I-Reliquary-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Teutonic-I-Reliquary-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
