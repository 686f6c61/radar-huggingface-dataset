# mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un modelo de lenguaje de 14.768.307.200 parámetros (aproximadamente 14,8 mil millones) afinado a partir de la familia Qwen3, desarrollado por el usuario mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. El modelo se presenta como un ajuste orientado a razonamiento (reasoning), uso de herramientas (tool-use), agentes y generación de código, con soporte para modo thinking mediante etiquetas think. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso.

Este repositorio concreto no contiene los pesos originales en safetensors, sino una colección de cuantizaciones estáticas en GGUF pensadas para inferencia local eficiente mediante llama.cpp y herramientas compatibles. La disponibilidad de 11 variantes de cuantización (desde Q2_K hasta Q8_0) permite desplegar el modelo desde entornos con recursos limitados hasta configuraciones de alta fidelidad.

El modelo es relevante para desarrolladores que necesitan un LLM de tamaño medio con capacidades agénticas y de razonamiento, desplegable en hardware de consumo o en servidores modestos. El autor original ha publicado datasets específicos de entrenamiento (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) que sugieren un enfoque de ajuste basado en preferencias y RLVR (reinforcement learning with verifiable rewards) mediante GRPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), no se detalla configuración de capas ni atención |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); existen también cuantizaciones imatrix en repositorio separado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Tenet-14B-Qwen3-Unslop-v2 deriva de la arquitectura Qwen3, un transformer decoder-only. No se especifican en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni detalles de tokenizador. El tamaño de 14,8 mil millones de parámetros lo sitúa en la gama media-alta de la familia Qwen3.

El ajuste declarado incluye las etiquetas grpo (Group Relative Policy Optimization), reasoning, thinking y unslop, lo que sugiere un entrenamiento por refuerzo con recompensas verificables y datasets propios. Los datasets referenciados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que apuntan a tareas de contraste, evaluación tipo arena y generación de SQL ante incidentes. No se dispone del número de tokens de entrenamiento ni de la composición detallada del corpus. Las cuantizaciones de este repositorio son estáticas (quantize_version 2, output_tensor_quantised 1) generadas con convert_type hf.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito en modo thinking mediante etiquetas think.
- Uso de herramientas y function calling (etiqueta tool-use).
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Generación de código (etiqueta coding).
- Generación de SQL en contextos de incidentes, según el dataset Tenet-Incident-SQL-RLVR.
- Capacidades multilingües en inglés, chino y ruso.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de despliegue con vLLM y OpenRouter según las etiquetas del autor.

## Casos de uso

- Asistente de razonamiento técnico: el modo thinking permite al modelo exponer cadenas de razonamiento antes de responder, útil para depuración de lógica y explicaciones paso a paso en herramientas de desarrollo.
- Generación de SQL en operaciones de datos: el ajuste sobre Tenet-Incident-SQL-RLVR lo hace adecuado para traducir descripciones de incidentes en consultas SQL correctivas dentro de runbooks automatizados.
- Agente de codificación en pipelines CI/CD: con soporte de tool calling, puede invocarse desde orquestadores para revisar diffs, proponer parches o consultar APIs internas.
- Atención al cliente multilingüe: cubre inglés, chino y ruso, lo que permite desplegar un único modelo en mesas de ayuda con esos idiomas, siempre que se valide la calidad en cada uno.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (9,1 GB) y Q5_K_M (10,6 GB) caben en GPUs de consumo con 12-16 GB de VRAM, habilitando asistentes privados sin conexión.
- Prototipado rápido con llama.cpp u Ollama: el formato GGUF permite probar el modelo en portátiles y CPUs antes de comprometerse con infraestructura mayor.
- Evaluación comparativa de ajustes: útil para investigadores que quieran contrastar el efecto del ajuste "unslop" frente al Qwen3 base en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q3_K_M ~7,4 GB; Q3_K_L ~8,0 GB; IQ4_XS ~8,3 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_S ~10,4 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB. Añadir margen para contexto y caché KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M y Q5_K_M; GPUs de 8-12 GB para Q2_K a Q4_K_S con contexto reducido. En servidor, A100 o H100 permiten Q8_0 con contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas de 16 GB o más; Q4_K_M es la opción equilibrada recomendada por el cuantizador.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF. Para los pesos originales en safetensors, vLLM y TGI son opciones viables según las etiquetas del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 (este) | 14,8 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste con GRPO y datasets propios |
| Qwen3-14B (base de referencia) | ~14,8 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba; referencia directa del ajuste |
| Qwen2.5-14B-Instruct | ~14,7 B | 32.768 tokens (según documentación pública) | Apache 2.0 | safetensors, GGUF | Generación anterior, ampliamente desplegada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado evaluaciones formales de sesgo; el modelo hereda los sesgos del corpus de Qwen3 y de los datasets de ajuste, no documentados en detalle.
- Riesgo de alucinación inherente a los LLM de esta escala, especialmente en modo thinking si la cadena de razonamiento no se valida.
- Idiomas declarados limitados a inglés, chino y ruso; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no especificada: conviene verificar empíricamente el límite efectivo antes de usarlo en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar también las condiciones del modelo base Qwen3 y de los datasets de ajuste.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio cuantizador marca Q3_K_M como "lower quality".
- El repositorio es una cuantización de terceros: la responsabilidad sobre el comportamiento del modelo recae en el autor original, no en mradermacher.
- No hay garantías de soporte ni mantenimiento; el modelo se actualizó por última vez en diciembre de 2026 según los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
