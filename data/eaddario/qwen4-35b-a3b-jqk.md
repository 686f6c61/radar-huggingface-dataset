# eaddario/Qwen4-35B-A3B-JQK

## Resumen

Qwen4-35B-A3B-JQK es una cuantización experimental en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario eaddario. El modelo base es un transformer híbrido de atención lineal y atención dispersa (sparse attention) con arquitectura MoE (Mixture of Experts), diseñado para despliegue local y aplicaciones agénticas de largo horizonte. Esta versión concreta aplica una técnica propia denominada "degrade-one Delta-KL" para asignar presupuestos de bits por peso (bpw) o de tamaño de archivo de forma sensible a la salida, midiendo la distorsión KL de cada tensor cuantizado individualmente.

La cuantización incorpora además dos tipos de cuantización nuevos, IQ_NL y JQ_K, propuestos en pull requests del fork de llama.cpp del autor. Por ello, estas versiones solo pueden generarse y usarse con ese fork específico. El modelo está etiquetado como experimental, con licencia Apache 2.0, y su repo ocupa 443,2 GB con 56.376.690.560 parámetros en los metadatos del Hub (el nombre "35B-A3B" sugiere 35B totales y 3B activos, aunque los metadatos del Hub reflejan el total de pesos almacenados).

Es relevante ahora porque el ecosistema Qwen4 está impulsando despliegues locales y autoalojados, y estas cuantizaciones buscan optimizar la inferencia en hardware de consumo (escritorio, portátil, dispositivos edge) mediante técnicas de asignación de bits guiadas por imatrix y divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + sparse attention) con MoE |
| Parametros totales | 56.376.690.560 (metadatos del Hub; nombre comercial 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del modelo base) |
| Tipos de cuantizacion | GGUF con IQ_NL y JQ_K (tipos nuevos propuestos); probe q2_K o q4_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 443,2 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal y atención dispersa, lo que reduce el footprint de caché y acelera la inferencia en secuencias largas, permitiendo una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además n-gram embeddings para mejorar la calidad sin coste extra de cómputo ni memoria de acelerador. La serie Qwen4 se orienta a capacidades agénticas de largo horizonte y a la eficiencia de tokens (menos rondas de interacción y razonamiento más conciso).

Esta versión cuantizada se genera mediante un proceso específico: conversión de safetensors a GGUF F16, estimación de perplejidad base con wikitext-2-raw-v1, recolección de imatrix y generación de sondas Delta-KL, cuantización al bpw objetivo y evaluación de perplejidad, divergencia KL, ARC, GPQA-Diamond, HellaSwag, MMLU-Redux, Truthful QA y WinoGrande. La técnica "degrade-one Delta-KL" cuantiza un tensor individualmente, lo des-cuantiza a precisión fuente y compara las distribuciones de probabilidad del siguiente token frente al modelo sin modificar, para asignar el presupuesto de bits de forma óptima. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y capacidades agénticas de largo horizonte (según el modelo base Qwen4).
- Codificación para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos con herramientas profesionales), según la model card del base.
- Eficiencia de tokens con niveles de "thinking" mejor separados (etiquetas think mencionadas en la model card del base).
- Contexto nativo de 1.000.000 de tokens para tareas de secuencia larga.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local en hardware de consumo: la cuantización GGUF con asignación de bpw guiada por Delta-KL permite ejecutar el modelo en escritorios y portátiles con VRAM limitada, reduciendo el tamaño del repo frente a F16.
- Asistentes agénticos de largo horizonte: el contexto nativo de 1.000.000 de tokens y la eficiencia de tokens del base lo hacen adecuado para tareas que requieren múltiples rondas de interacción y entrega sostenida de tareas.
- Generación de código para frontend y herramientas creativas: el modelo base destaca en desarrollo frontend, 3D y juegos con software profesional, y esta cuantización facilita su uso en entornos de desarrollo locales.
- Evaluación y benchmarking de técnicas de cuantización: el repo incluye métricas (perplejidad, KL, ARC, GPQA-Diamond, HellaSwag, MMLU-Redux, Truthful QA, WinoGrande) que permiten comparar la calidad de la cuantización frente a otras versiones.
- Investigación en cuantización experimental: los tipos IQ_NL y JQ_K y el método Delta-KL son objeto de estudio para optimizar inferencia en entornos con recursos restringidos.
- Procesamiento de documentos largos: la ventana de 1.000.000 de tokens permite analizar documentos extensos o repositorios de código completos en una sola pasada.
- Despliegue en dispositivos edge: el enfoque del autor está orientado a hardware de consumo, móviles y dispositivos edge, donde el tamaño reducido y la eficiencia de caché son críticos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el proceso de evaluación (perplejidad, KL, ARC, GPQA-Diamond, HellaSwag, MMLU-Redux, Truthful QA y WinoGrande) pero no incluye los valores obtenidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo GGUF ocupa 443,2 GB, lo que sugiere múltiples variantes de cuantización. Para un modelo de ~35B-56B parámetros, las cuantizaciones de 4 bits rondarían los 20-30 GB de VRAM, pero este dato no está confirmado en la información.
- GPU recomendadas: no especificadas. El enfoque del autor apunta a hardware de consumo (escritorio, portátil, edge), por lo que GPUs como RTX 4090 o superiores serían candidatas para cuantizaciones bajas, aunque no hay confirmación.
- Cabe en consumer GPU: probablemente en cuantizaciones bajas, pero no confirmado.
- Opciones de despliegue: requiere el fork específico de llama.cpp del autor para los tipos IQ_NL y JQ_K. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-JQK (esta versión) | 56,4B (metadatos Hub) | 1.000.000 | Apache 2.0 | GGUF experimental, requiere fork |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nomenclatura) | 1.000.000 | Apache 2.0 | safetensors oficial |
| Cuantizaciones de Bartowski | no disponible | no disponible | según base | GGUF estándar |
| Cuantizaciones de Unsloth | no disponible | no disponible | según base | GGUF estándar |
| Cuantizaciones de ISTA DAS Lab | no disponible | no disponible | según base | GGUF estándar |

La model card menciona que el autor compara sus versiones con las de Bartowski, Unsloth e ISTA DAS Lab, pero no se proporcionan datos numéricos de esas comparativas.

## Limitaciones y advertencias

- Versión experimental: la model card advierte explícitamente de leer antes de usar; no apta para producción sin validación.
- Requiere un fork específico de llama.cpp para los tipos IQ_NL y JQ_K; no es compatible con herramientas estándar.
- Idioma limitado a inglés según la etiqueta de idioma.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- La conversión BF16 a F16 puede provocar clipping de pesos si estos superan el rango finito de F16 (±65.504), aunque es poco frecuente.
- El tamaño del repo (443,2 GB) implica un coste de almacenamiento considerable.
- No se han publicado resultados de benchmarks que permitan verificar la calidad de la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero las técnicas experimentales y el fork pueden tener implicaciones de mantenimiento y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/eaddario/Qwen4-35B-A3B-JQK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Paper de referencia (arxiv:2311.12022): https://arxiv.org/abs/2311.12022
- Fork de llama.cpp: enlace no disponible en la información proporcionada (referenciado como [fork] y [jqk-doc] en la model card)
- PR IQ_NL (#27322) y PR JQ_K (#30715): enlaces no disponibles en la información proporcionada
