# BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored (GGUF) es una variante abliterada del modelo Qwen3.8-27B de Alibaba, publicada por el usuario BenKDover bajo el identificador `BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. Se construye sobre la abliteración ARA de Tim Rohrbaugh (`trohrbaugh/Qwen3.8-27B-heretic-ara`) y aplica dos pasadas adicionales de ARA (Arbitrary-Rank Ablation) con el objetivo de eliminar los rechazos residuales del modelo base.

El modelo conserva la arquitectura original de Qwen3.8-27B: un transformer híbrido Gated DeltaNet con 64 capas (16 de atención estándar y 48 de atención lineal DeltaNet), 27B parámetros totales, ventana de contexto de 262.144 tokens y vocabulario de 248.320 tokens. La modificación se limita a la reescritura de matrices de pesos en las proyecciones de salida de atención y de bajada del MLP, sin cambios en la arquitectura ni en el tokenizador.

Su relevancia radica en que reduce los rechazos en prompts dañinos de 3/100 (modelo fuente) a 0-1/100, manteniendo una divergencia KL de aproximadamente 0,0085 respecto al modelo original. Está distribuido exclusivamente en formato GGUF para llama.cpp, con cuantizaciones que incluyen cabezas MTP (Multi-Token Prediction) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet (`qwen3_5_text`), 64 capas (16 atención estándar + 48 atención lineal DeltaNet) |
| Parametros totales | 26.895.998.464 (≈27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia `*-multilingual*.gguf` recomendada y 53 rutas legacy RVN; cuantizaciones concretas no detalladas en la información disponible) |
| Idiomas soportados | No disponible (la model card menciona artefactos "multilingual" sin enumerar idiomas) |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); existen ficheros `*-mtp.gguf` con cabeza MTP embebida |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Hidden size | 5120 |
| Cabezas de atención | 24 · KV heads 4 (GQA) · head_dim 256 |
| Vocabulario | 248.320 |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteración | trohrbaugh/Qwen3.8-27B-heretic-ara (ARA, KL 0,0535, rechazos 3/100) |
| Refinamiento RVN | 2 pasadas ARA adicionales → KL 0,0085, rechazos 0-1/100 |
| Tamaño del repo | 1.645,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen3_5_text`, un transformer híbrido de la familia Qwen3.8 que combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet. Este diseño reduce el coste computacional de la atención sobre contextos muy largos (262K tokens) manteniendo la calidad de recuperación de información. La atención estándar usa GQA con 24 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 256.

No se dispone de información sobre el entrenamiento original de Qwen3.8-27B (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Lo que sí se documenta es el proceso de modificación posterior: la técnica ARA (Arbitrary-Rank Ablation), implementada en el proyecto `p-e-w/heretic`, trata la abliteración como un problema de optimización matricial. Para cada módulo objetivo (proyección de salida de atención y proyección de bajada del MLP) se recogen activaciones sobre prompts "buenos" (inofensivos) y "malos" (dañinos), y un optimizador LBFGS reescribe la matriz de pesos para: preservar las salidas en prompts buenos (minimizando KL), arrastrar las salidas en prompts malos hacia la variedad de salidas de prompts buenos (mediante distancias k-NN) y empujar adicionalmente las salidas malas lejos de las originales. El resultado es una eliminación de rechazos de rango arbitrario, más rica que la resta de una única dirección de rechazo.

El proceso completo aplica ARA tres veces: una por el autor original (`trohrbaugh`) para pasar de Qwen3.8-27B a `-ara`, y dos más por BenKDover para llegar a RVN. Los parámetros de las pasadas adicionales son: start 26, end 56, preserve 0,9432, steer 0,0009, overcorrect 0,5038, neighbor 10. La model card destaca también que la implementación de heretic incluye preservación de normas de fila y manejo de híbridos MoE/DeltaNet de Qwen3.5, necesarios para abliterar capas DeltaNet.

## Capacidades

- Generación de texto en modo conversacional y de continuación, con plantilla de chat oficial de Qwen3.8 embebida en todos los artefactos multilingües y en las 53 rutas legacy RVN.
- Razonamiento y modo "thinking" controlable mediante la plantilla oficial de chat; la model card indica que todos los artefactos multilingües pasaron una prueba real de control de tool-calling y thinking por fichero.
- Tool calling / function calling compatible con la API de OpenAI (etiqueta `endpoints_compatible` en el Hub).
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: la model card menciona explícitamente la familia `*-multilingual*.gguf`, aunque no enumera los idiomas soportados.
- Decodificación especulativa mediante cabeza MTP (Multi-Token Prediction) embebida en los ficheros `*-mtp.gguf`.
- Generación sin filtros de rechazo en las categorías objetivo de la abliteración (roleplay, escritura creativa, generación sin censura), con "ciertos guardrails intencionalmente mantenidos" según el autor.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Escritura creativa y roleplay para adultos: el modelo está orientado explícitamente a este uso, con rechazos reducidos a 0-1/100 en las categorías evaluadas y contexto de 262K tokens que permite mantener personajes y tramas coherentes en sesiones largas.
- Investigación sobre seguridad y alineación: como variante abliterada con KL bajo (0,0085), sirve para estudiar qué comportamientos se pierden o se conservan al eliminar los circuitos de rechazo, comparando contra el modelo base.
- Evaluación de técnicas de abliteración: los datos de KL y tasa de rechazos (3/100 → 0-1/100) permiten reproducir y contrastar el efecto de pasadas ARA adicionales con parámetros documentados.
- Asistentes conversacionales con tool calling en producción: la plantilla de chat oficial y la compatibilidad con la API de OpenAI permiten integrarlo en pipelines existentes de function calling sin workarounds externos de plantilla.
- Procesamiento de documentos largos: los 262K tokens de contexto y la atención híbrida DeltaNet permiten resumir, extraer y razonar sobre contratos, informes o bases de código extensas en una sola pasada.
- Despliegue local con llama.cpp: el formato GGUF y la disponibilidad de cuantizaciones permiten ejecutar el modelo en estaciones de trabajo y servidores sin GPU de datacenter, con decodificación especulativa vía MTP para mejorar el throughput.
- Generación de contenido sin censura en entornos controlados: casos de redacción técnica sensible (seguridad ofensiva, ficción violenta) donde los rechazos del modelo base interrumpen la tarea, siempre bajo responsabilidad del operador y cumplimiento legal local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos cuantitativos proporcionados son las métricas del proceso de abliteración:

| Metrica | Qwen3.8-27B-heretic-ara (fuente) | RVN (este modelo) |
|---|---|---|
| Rechazos en prompts dañinos | 3/100 | 0-1/100 |
| Divergencia KL respecto al modelo base | 0,0535 | 0,0085 |

No se proporcionan resultados de evaluación de capacidades (razonamiento, código, matemáticas, multilingüe) ni comparativas con el modelo base sin abliterar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño (27B parámetros), las cuantizaciones GGUF típicas de 4 bits rondarían los 15-17 GB de VRAM, las de 8 bits unos 28-30 GB y FP16 unos 54 GB; estos valores son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: no especificadas en la model card. Por tamaño y contexto (262K tokens), el modelo requiere GPUs con al menos 24 GB de VRAM para cuantizaciones bajas y contexto moderado; para contexto completo serían necesarias GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones de 4 bits en GPUs de 24 GB (RTX 3090, RTX 4090) con contexto reducido; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de decodificación especulativa MTP en los ficheros `*-mtp.gguf`), y servidores compatibles con la API de OpenAI gracias a la plantilla de chat embebida y la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card menciona la decodificación especulativa MTP como mecanismo para acelerar la generación, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abliterado | Licencia | Formato |
|---|---|---|---|---|---|
| BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (RVN) | 27B | 262.144 | Sí (3 pasadas ARA, KL 0,0085, rechazos 0-1/100) | Apache-2.0 | GGUF |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262.144 | Sí (1 pasada ARA, KL 0,0535, rechazos 3/100) | Apache-2.0 (heredada) | No disponible |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | No | Apache-2.0 | No disponible |
| Qwen3.8-27B-Heretic-Q4_K_M (legacy, mismo repo) | 27B | 262.144 | Sí (variante anterior, superada por RVN) | Apache-2.0 | GGUF |

La comparativa se limita a las variantes de la misma familia Qwen3.8-27B documentadas en la información disponible. No se dispone de datos de otros modelos abliterados de tamaño comparable ni de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Diseñado explícitamente con guardrails reducidos: la model card advierte que el modelo tiene menos barreras de seguridad por diseño y está destinado a audiencias adultas (18+) en investigación, escritura creativa, roleplay y generación sin censura.
- Riesgo de contenido dañino: al eliminar los circuitos de rechazo en categorías evaluadas (racismo, malware, hacking de bases de datos gubernamentales, según los ejemplos de la model card), el modelo puede producir contenido que el modelo base rechazaría. El operador es responsable de su uso conforme a la legislación local.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación tras la abliteración. La reescritura de matrices de pesos puede degradar capacidades no medidas; el KL de 0,0085 indica daño bajo en la distribución de salida, pero no garantiza ausencia de regresiones en tareas específicas.
- Idiomas soportados no documentados: aunque existen artefactos "multilingual", no se enumeran los idiomas cubiertos ni su calidad.
- Cuantizaciones no detalladas: la model card menciona la familia `*-multilingual*.gguf` y 53 rutas legacy RVN, pero no lista los niveles de cuantización concretos (Q4_K_M, Q5_K_M, Q8_0, etc.) ni sus tamaños.
- Ficheros legacy: el repositorio conserva el antiguo `Qwen3.8-27B-Heretic-Q4_K_M.gguf` por compatibilidad; la model card recomienda usar los cuantizados RVN para despliegues nuevos.
- Estado de compatibilidad: la model card indica que la plantilla de chat oficial está embebida y que las rutas legacy se repararon in-place (fecha indicada: 2026-08-19), por lo que versiones antiguas de llama.cpp podrían requerir actualización para el manejo correcto de tool-calling y thinking.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las obligaciones de atribución de la licencia y el uso debe cumplir la legislación aplicable en materia de contenido generado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad que valide el funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la abliteración ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (implementación de ARA): https://github.com/p-e-w/heretic
