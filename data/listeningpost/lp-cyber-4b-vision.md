# listeningpost/LP-Cyber-4B-Vision

## Resumen
LP-Cyber-4B-Vision es un modelo de decisión tipada orientado a ciberseguridad y modalidad visión, desarrollado por Listening Post sobre el foundation model Qwen/Qwen3.5-4B, con el checkpoint apertixai/cerno-vl-4b-v1.0 como ancla. No se ha entrenado mediante finetuning clásico, sino mediante Weight-Space Programming sin backpropagation: fusiones de capas enrutadas que preservan la norma para el texto y fusiones coherentes de todas las zonas con guardas estrictas de compatibilidad coseno por tensor para la visión. El objetivo es combinar especialistas de decisión en ciberseguridad con la misma base arquitectónica en un único modelo de 4.54B parámetros.

La relevancia actual radica en que propone una alternativa de bajo coste computacional frente al post-training convencional: no requiere un ciclo de RLHF/DPO ni reentrenamiento de gradientes, y permite construir modelos de dominio (ciberseguridad) sobre modelos fundacionales open-weight con licencia Apache-2.0. El repositorio ocupa 18.4 GB en formatos safetensors y se ha validado en el panel Stratified Vision 0.3 dentro de la categoría Small (2-6B) del benchmark Cyber-Jev-Bench, donde mejora en +0.39 puntos al checkpoint ancla.

Con 57 descargas y 0 likes en el momento de la consulta, es un modelo muy reciente (creado el 28 de diciembre de 2026) y de nicho, orientado a pipelines de evaluación y decisión en seguridad ofensiva/defensiva con entrada visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabida de visión, derivado de Qwen/Qwen3.5-4B y anclado en apertixai/cerno-vl-4b-v1.0; el autor no detalla el diseño interno de la torre de visión |
| Parametros totales | 4.54B (según model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como foundation pretrained y utiliza apertixai/cerno-vl-4b-v1.0 como checkpoint ancla. Sobre esa línea base se aplica Weight-Space Programming sin backpropagation mediante la receta de fusión ganadora `cerno_piccolo_a15`. Esta técnica combina los pesos de especialistas de decisión en ciberseguridad con la misma base arquitectónica: para los tensores de texto se usa una fusión por capas enrutada, no opositora y que preserva la norma; para los tensores de visión se aplica una fusión coherente "all-zone" con guardas estrictas de compatibilidad coseno por tensor. El especialista de dominio integrado en la mezcla es agentscope-ai/Piccolo-4B-VL.

No se ha empleado finetuning con gradientes ni fases de RLHF/DPO en este paso: el método consiste exclusivamente en combinar pesos preexistentes de modelos con la misma base. Esto implica que el conocimiento de dominio (ciberseguridad) proviene de los especialistas originales fusionados y de la capacidad base de Qwen3.5-4B/Cerno-VL, no de datos de entrenamiento adicionales generados por Listening Post. No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset, tamaño de la torre de visión ni longitud de contexto nativa.

## Capacidades

- Razonamiento de decisión tipada orientado a ciberseguridad, con salidas estructuradas en el entorno de evaluación del propio repo (`decision_index`).
- Comprensión visual: el modelo integra capa de visión heredada de Cerno-VL-4B y se evalúa en el "Vision Track" de Cyber-Jev-Bench.
- Evaluación de escenarios de seguridad a partir de entradas visuales (capturas, paneles, artefactos gráficos) combinadas con contexto de texto.
- Capacidad de decisión dentro de pipelines multi-paso gestionados por el motor de evaluación propietario `engine_vl:CernoVLEngine`.
- Herencia de las capacidades generales de Qwen3.5-4B (generación de texto, razonamiento), aunque el autor no las detalla ni las valida específicamente en la model card.
- No se documenta explícitamente soporte de tool calling/function calling, agentes autónomos, modo de razonamiento extendido, audio ni otros idiomas distintos de los heredados del base model.

## Casos de uso

- Triaje visual de alertas de seguridad: el modelo puede clasificar artefactos visuales (capturas de pantalla de consolas, dashboards, registros presentados como imagen) en un panel de decisión tipo Cyber-Jev-Bench, usando la torre de visión y la fusión de especialistas en ciberseguridad.
- Evaluación comparativa de especialistas de dominio: sirve como checkpoint de referencia en el track Vision del Cyber-Jev-Bench para la categoría Small (2-6B), con un pipeline reproducible mediante el script `decision_index` incluido en el repo.
- Sistemas de decisión tipada en SOC: despliegue como modelo de decisión en un pipeline que recibe una captura o evidencia visual más contexto textual y devuelve una decisión clasificada, con la ventaja de que el modelo es pequeño (4.54B) y desplegable en una sola GPU.
- Investigación en Weight-Space Programming: el linaje y la receta `cerno_piccolo_a15` están documentados de forma explícita, lo que lo convierten en caso reproducible para estudiar fusiones de pesos sin gradientes en modelos multimodales.
- Prototipado de asistentes de ciberseguridad con requisitos estrictos de licencia: Apache-2.0 permite empaquetar y redistribuir el modelo en productos comerciales sin obligaciones copyleft.
- Validación de pipelines de evaluación en laboratorio: el repositorio incluye `evals/decision_index/engine_vl.py` con un comando listo para lanzar el suite de visión y generar comparativas con el ancla Cerno-VL.

## Benchmarks y rendimiento

| Metrica | Anchor baseline | LP-Cyber-4B-Vision | Delta |
|---|---:|---:|---:|
| Stratified Vision 0.3 Skill | 71.52 | 71.91 | +0.39 |

Latencia en una RTX PRO 6000, `bs=1`: p50 = 99.91 ms, mean = 135.17 ms, p80 = 183.82 ms. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- Inferencia servible en una sola GPU profesional: el autor reporta mediciones a `bs=1` en RTX PRO 6000 con latencia mediana de 99.91 ms.
- El tamaño del repo (18.4 GB) indica que los pesos se distribuyen en precisión completa BF16/FP16; cargar el modelo completo requiere ~15-18 GB de VRAM.
- Cabe en GPUs consumer de 24 GB (RTX 3090/4090) solo en cuantizaciones no oficiales: el repo no incluye GGUF ni otros formatos cuantizados, por lo que habría que convertir con herramientas externas.
- Para entrenamiento o evaluación completa con panel de visión, se recomienda RTX PRO 6000, A100 40/80 GB o H100, dado el tamaño del modelo en BF16 y el coste de procesar imágenes.
- Opciones de despliegue: el autor facilita un motor propio (`decision_index/engine_vl:CernoVLEngine`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, aunque el formato safetensors es compatible con la mayoría de servidores de inferencia.
- Throughput y latencia solo disponibles para el escenario `bs=1` en RTX PRO 6000; no hay datos para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Dominio | Notas |
|---|---|---|---|---|---|
| LP-Cyber-4B-Vision | 4.54B | No disponible | Apache-2.0 | Ciberseguridad + Vision | Mergefusionado sin gradientes; Stratified Vision 0.3 = 71.91 |
| apertixai/cerno-vl-4b-v1.0 (anchor) | ~4B | No disponible | No disponible | Vision + Ciberseguridad | Baseline del modelo; Stratified Vision 0.3 = 71.52 |
| agentscope-ai/Piccolo-4B-VL (especialista) | ~4B | No disponible | No disponible | Vision + Ciberseguridad | Uno de los especialistas fusionados |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la info | Apache-2.0 (según licencia del repo) | Texto general | Base fundacional; sin ojos de visión propios |

## Limitaciones y advertencias

- Modelo muy reciente (publicado el 28 de diciembre de 2026) y con tracción mínima: 57 descargas y 0 likes; no hay evidencia independiente de robustez en producción ni reportes de terceros.
- No se documenta el stack de seguridad defensiva frente a jailbreak ni comportamientos deseables bajo entradas adversariales, algo crítico en un modelo orientado a ciberseguridad.
- La distancia de rendimiento frente al ancla es mínima (+0.39 puntos en un único panel); el beneficio práctico sobre el checkpoint ancla no es concluyente.
- El modelo es un merge de pesos sin fase de alineación posterior evidente; el riesgo de alucinación en salidas tipadas puede ser significativo si se aplica a casos fuera de la distribución cubierta por los especialistas fusionados.
- No se declaran idiomas soportados: el comportamiento bilingüe o multilingüe no está garantizado.
- La longitud de contexto efectiva y el rendimiento en secuencias largas no están documentados; no conviene usar en pipelines con input visual grande y cadena larga sin validación previa.
- El autor empaqueta un motor propio (`decision_index`); depender de él puede atar la evaluación a su código y no a estándares abiertos.
- Licencia Apache-2.0 permite uso comercial sin copyleft, pero el autor no declara términos adicionales de uso responsable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-4B-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint ancla: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Especialista fusionado: https://huggingface.co/agentscope-ai/Piccolo-4B-VL
