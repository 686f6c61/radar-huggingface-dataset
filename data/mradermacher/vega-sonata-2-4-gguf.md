# mradermacher/vega-sonata-2.4-GGUF

## Resumen

Vega Sonata 2.4 es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, desarrollado originalmente por aiqlick-ab y cuantizado en formato GGUF por mradermacher. Esta especializado en tareas de recursos humanos y reclutamiento, con capacidades declaradas de uso de herramientas (tool calling), razonamiento en multiples pasos y comportamiento agentico. El modelo es bilingue sueco-ingles y se distribuye bajo licencia Apache 2.0.

El modelo base aiqlick-ab/vega-sonata-2.4 fue entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que se utiliza habitualmente para mejorar el razonamiento y la alineacion en modelos de lenguaje. La ficha que nos ocupa es la version cuantizada publicada por mradermacher, que incluye un conjunto de cuantizaciones estaticas en formato GGUF para facilitar el despliegue en hardware de consumo.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se orienta a flujos de trabajo de seleccion de personal, cribado de candidatos y automatizacion de procesos de contratacion. La disponibilidad de cuantizaciones GGUF y de un proyector multimodal (mmproj) sugiere que el modelo base incorpora capacidades de vision, aunque la model card no detalla el alcance de estas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (8,95 mil millones) y la presencia de un proyector multimodal (mmproj), se trata probablemente de un transformer decoder-only con un adaptador de vision, aunque la model card no confirma esta estructura ni especifica el numero de capas, dimensiones ocultas o mecanismo de atencion.

El entrenamiento incluyo una fase de GRPO (Group Relative Policy Optimization), segun las etiquetas del modelo. Esta tecnica de aprendizaje por refuerzo se emplea para optimizar el razonamiento y el cumplimiento de instrucciones mediante la comparacion de grupos de respuestas generadas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La cuantizacion publicada por mradermacher es de tipo estatico (no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion), generada con convert_type hf y output_tensor_quantised.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento en multiples pasos (multi-step reasoning), reforzado mediante GRPO.
- Uso de herramientas y function calling (tool-use), orientado a flujos agenticos.
- Comportamiento agentico para tareas de reclutamiento y RR. HH.
- Capacidades multimodales: la presencia de archivos mmproj indica soporte de entrada visual, aunque el alcance no esta detallado.
- Especializacion en dominio de recursos humanos: cribado, evaluacion y gestion de candidatos.
- No se documentan capacidades explicitas de generacion de codigo, matematicas avanzadas ni audio.

## Casos de uso

- Cribado automatizado de candidatos: el modelo puede procesar curriculos y descripciones de puesto en sueco o ingles para clasificar y priorizar candidaturas, aprovechando su entrenamiento especifico en reclutamiento.
- Asistente conversacional de RR. HH.: gestion de preguntas frecuentes de empleados y candidatos en entornos corporativos suecos, con soporte bilingue.
- Agente de programacion de entrevistas: integrado mediante tool calling con calendarios y sistemas de gestion de candidatos (ATS), el modelo puede coordinar disponibilidades y confirmar citas de forma autonoma.
- Analisis de transcripciones de entrevistas: con la entrada multimodal y el razonamiento multi-paso, puede resumir y evaluar respuestas de candidatos segun criterios predefinidos.
- Generacion de descripciones de puesto: redaccion de ofertas de empleo adaptadas al mercado sueco, con tono y terminologia adecuados.
- Triaje de solicitudes entrantes: clasificacion y enrutamiento de candidaturas hacia los responsables de contratacion correspondientes mediante flujos agenticos.
- Despliegue en infraestructura local: gracias a las cuantizaciones GGUF (desde 4,0 GB en Q2_K), puede ejecutarse en servidores sin GPU de altas prestaciones para proteger datos personales de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K (~4,0 GB): cabe en GPUs de 6-8 GB.
  - Q4_K_S (~5,5 GB): recomendada, cabe en GPUs de 8 GB.
  - f16 (~18,0 GB): requiere GPUs de 24 GB o mas.
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q4_K_S; RTX 4090, A100 o H100 para f16.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando Q4_K_S o cuantizaciones inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y entornos compatibles con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (especializados en RR. HH. y reclutamiento) en la documentacion proporcionada. Como referencia de tamano, modelos generalistas de ~8-9 mil millones de parametros con licencia permisiva incluyen Llama 3.1 8B o Qwen2.5 7B, pero no se dispone de datos de rendimiento de Vega Sonata 2.4 para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Vega Sonata 2.4 | ~8,95 B | No disponible | Apache 2.0 | RR. HH. y reclutamiento |
| Llama 3.1 8B | 8 B | 128 K | Llama 3.1 | Generalista |
| Qwen2.5 7B | 7,6 B | 128 K | Apache 2.0 | Generalista |

## Limitaciones y advertencias

- El modelo esta especializado en un dominio concreto (RR. HH.) y su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamano.
- Solo soporta sueco e ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contextos de evaluacion de candidatos donde las decisiones deben ser revisadas por humanos.
- El uso en procesos de seleccion conlleva riesgos de sesgo y discriminacion; se requiere supervision humana y auditoria para cumplir con la normativa laboral y de proteccion de datos (RGPD en el contexto europeo).
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de forma notable; se recomienda Q4_K_S o superior para produccion.
- No hay cuantizaciones ponderadas (imatrix) disponibles en el momento de la publicacion, lo que puede afectar la calidad relativa de las cuantizaciones pequenas.
- La licencia Apache 2.0 permite uso comercial, pero el responsable del despliegue debe verificar las obligaciones derivadas del tratamiento de datos personales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vega-sonata-2.4-GGUF
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#vega-sonata-2.4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
