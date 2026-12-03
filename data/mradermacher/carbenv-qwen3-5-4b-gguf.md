# mradermacher/carbenv-qwen3.5-4b-GGUF

## Resumen

CarbEnv Qwen3.5-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por TrueEnvs y especializado en conteo de carbohidratos y gestión nutricional para personas con diabetes. Se trata de un ajuste fino del modelo Qwen3.5-4B, orientado a tareas de uso de herramientas (tool use) y razonamiento agéntico dentro del entorno CarbEnv, un entorno OpenEnv para evaluación de agentes en el dominio de la nutrición. La versión aquí descrita es la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve un problema concreto: interpretar consultas alimentarias, descomponer platos en ingredientes y estimar el contenido de carbohidratos, apoyándose en herramientas externas de búsqueda nutricional. Está entrenado con el dataset TrueEnvs/carbenv y declara soporte para nueve idiomas, con especial énfasis en inglés y varias lenguas del subcontinente indio (hindi, bengalí, télugu, maratí, malayalam, canarés, guyaratí y panyabí).

La relevancia actual radica en su naturaleza de modelo pequeño y especializado, con licencia Apache 2.0, lo que facilita su despliegue local en aplicaciones de salud digital. No obstante, la información pública disponible sobre arquitectura interna, contexto y benchmarks es escasa, por lo que esta ficha marca explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, hi, bn, te, mr, ml, kn, gu, pa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de TrueEnvs/carbenv-qwen3.5-4b, que a su vez deriva de la familia Qwen3.5 en su variante de 4B parámetros. La model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención ni si incorpora atención lineal o decodificación especulativa), por lo que estos datos se consideran no disponibles. Por el nombre y la familia, se trata de un transformer decoder-only causal estándar, pero no se confirma en la documentación proporcionada.

El entrenamiento se realizó sobre el dataset TrueEnvs/carbenv, orientado a tareas de conteo de carbohidratos y uso de herramientas en un entorno de agente (OpenEnv). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las etiquetas del repositorio indican capacidades de tool use, agents y conversational, lo que sugiere un ajuste orientado a interacción multi-turno con llamadas a herramientas. Las cuantizaciones publicadas son estáticas; el autor indica que no hay versiones weighted/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés y ocho idiomas del subcontinente indio.
- Conteo de carbohidratos y estimación nutricional de alimentos y platos.
- Uso de herramientas (tool calling / function calling) para consultar bases de datos nutricionales.
- Razonamiento agéntico multi-paso dentro del entorno CarbEnv (descomposición de platos, consulta de ingredientes, agregación de resultados).
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Capacidades multilingües limitadas a los idiomas declarados; no se documenta cobertura de español.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistencia nutricional para diabetes: el modelo interpreta la descripción de una comida en lenguaje natural, la descompone en ingredientes y estima los carbohidratos totales, apoyándose en herramientas de búsqueda para valores nutricionales. Es adecuado por su especialización en el dominio y su tamaño reducido para despliegue local.
- Aplicaciones móviles o de escritorio offline: al disponer de cuantizaciones GGUF desde 2,1 GB (Q2_K) hasta 4,6 GB (Q8_0), puede integrarse en apps de salud que funcionen sin conexión en portátiles o dispositivos con recursos moderados.
- Agentes de seguimiento dietético: integrado en un pipeline agéntico que registra comidas a lo largo del día, consulta una base de datos nutricional mediante tool calling y genera resúmenes de ingesta de carbohidratos.
- Educación diabetológica: responde preguntas sobre el contenido en hidratos de alimentos típicos en varios idiomas del sur de Asia, útil para poblaciones migrantes o multilingües.
- Preprocesamiento en sistemas clínicos: como primer paso para estructurar texto libre de pacientes (descripciones de comidas) en datos nutricionales explotables por sistemas posteriores.
- Evaluación de agentes en entornos simulados: sirve como modelo de referencia dentro de CarbEnv para investigar comportamiento agéntico en dominios de salud, gracias a su integración con OpenEnv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizaciones Q4 (Q4_K_S, Q4_K_M, IQ4_XS); en torno a 5 GB con Q8_0; unos 9 GB en f16.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para cuantizaciones Q4-Q5; una RTX 3060, RTX 4060 o superior permite ejecutar Q8_0 con holgura. Para f16 se recomienda una GPU con 12 GB o más (RTX 4070 Ti, RTX 4080, A100, H100).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI usando los pesos safetensors originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CarbEnv Qwen3.5-4B (este) | ~4,2 B | No disponible | Apache 2.0 | GGUF + safetensors | Especializado en nutrición y diabetes |
| Qwen3.5-4B (base) | ~4,2 B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista del que deriva |
| Qwen2.5-3B / 7B | 3 B / 7 B | 32K (Qwen2.5-7B) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamaño similar |
| Llama 3.2 3B | 3 B | 128K | Llama 3.2 Community License | safetensors, GGUF | Generalista, licencia con restricciones |

La comparación con alternativas especializadas en nutrición no está disponible en la información proporcionada. Los datos de contexto y benchmarks de los modelos comparados deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino sobre un dominio concreto (conteo de carbohidratos) puede degradar capacidades generalistas respecto al modelo base Qwen3.5-4B.
- Riesgo de alucinación en estimaciones nutricionales: los valores de carbohidratos pueden ser inexactos, lo que en un contexto clínico de diabetes supone un riesgo real; se recomienda validación con bases de datos nutricionales y supervisión profesional.
- Sesgos potenciales derivados del dataset TrueEnvs/carbenv, cuya composición no se detalla; puede haber sesgo hacia alimentos o cocinas sobrerrepresentadas en los datos.
- Cobertura idiomática limitada a nueve idiomas; no se declara soporte de español, lo que restringe su uso directo en España sin adaptación.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación técnica dificulta la evaluación de riesgos en producción.
- No debe usarse como sustituto de consejo médico; cualquier aplicación clínica requiere validación regulatoria y supervisión humana.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en una tarea sensible a la exactitud numérica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/carbenv-qwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/TrueEnvs/carbenv-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/TrueEnvs/carbenv
- Página de descargas del cuantizador: https://hf.tst.eu/model#carbenv-qwen3.5-4b-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
