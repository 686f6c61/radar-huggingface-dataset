# listeningpost/LP-Cyber-4B-Vision

## Resumen

LP-Cyber-4B-Vision es un modelo de decisión tipada orientado a ciberseguridad, desarrollado por Listening Post y publicado en Hugging Face bajo licencia Apache-2.0. Se construye mediante Weight-Space Programming sin retropropagación (zero-backprop): una técnica de fusión de pesos que combina especialistas de decisión en ciberseguridad con la misma base fundacional, sin entrenamiento adicional y preservando la norma de los pesos.

El modelo parte de la base preentrenada Qwen/Qwen3.5-4B y del checkpoint ancla agentscope-ai/Piccolo-4B-VL, y fusiona especialistas como apertixai/cerno-vl-4b-v1.0, inclusionAI/SingVL_S1_4B, perplexity-ai/pplx-decider-flash-v1.3 y t-tech/T-Decision-1-4B. La receta ganadora es `coherent_all_a35`, con fusión coherente en todas las zonas y guardas estrictas de compatibilidad coseno por tensor en la parte de visión.

El modelo tiene 4,539B parámetros (4.539B según la model card) y se presenta en el track Vision de Cyber-Jev-Bench (categoría Small, 2-6B). Su relevancia radica en ofrecer un modelo de decisión especializado en ciberseguridad con capacidades de visión, construido por fusión de pesos en lugar de fine-tuning clásico, lo que reduce coste de entrenamiento y evita el olvido catastrófico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | piccolo_qwen3_5_loop (base Qwen3.5-4B + Piccolo-4B-VL), con código personalizado (`custom_code`) |
| Parámetros totales | 4.539B (4,539B según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 9.3 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `piccolo_qwen3_5_loop`, derivada de Qwen3.5-4B y del checkpoint ancla Piccolo-4B-VL. No se trata de un transformer convencional entrenado desde cero, sino de una construcción por fusión de pesos (Weight-Space Programming) sin retropropagación: se combinan especialistas de decisión en ciberseguridad que comparten la misma base fundacional.

La técnica de fusión usada en la parte de texto es un merging por capas enrutado, no opuesto y que preserva la norma (non-opposing, norm-preserving layer-routed merging). En la parte de visión se aplica una fusión coherente en todas las zonas (`coherent_all_a35`) con guardas estrictas de compatibilidad coseno por tensor. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que el modelo no se entrena con esos métodos en el sentido clásico: la model card no reporta datos de entrenamiento supervisado ni preferencias.

Los especialistas de ciberseguridad fusionados son apertixai/cerno-vl-4b-v1.0, inclusionAI/SingVL_S1_4B, perplexity-ai/pplx-decider-flash-v1.3 y t-tech/T-Decision-1-4B. La validación se realizó sobre un panel estratificado Vision 0.3 de Cyber-Jev-Bench.

## Capacidades

- Decisión tipada (typed decision model) orientada a ciberseguridad.
- Procesamiento de entradas visuales: el modelo incorpora un track Vision, con soporte de OCR cargado mediante PP-OCRv5 (detector y reconocedor en inglés) a través del procesador.
- Fusión de especialistas de decisión para tareas de análisis y clasificación en dominio de ciberseguridad.
- Ejecución en GPU única con precisión bfloat16 y atención SDPA.
- Carga mediante `AutoModel` y `AutoProcessor` con `trust_remote_code=True` (código personalizado).
- Capacidades multilingües: no disponibles (no se reportan idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Clasificación y triaje de alertas de seguridad con entrada visual: el modelo puede recibir capturas de paneles SIEM, alertas o registros renderizados y emitir decisiones tipadas, aprovechando su entrenamiento en el dominio Cyber-Jev-Bench.
- Análisis de documentos escaneados en investigaciones de ciberseguridad: gracias a la integración de PP-OCRv5, puede extraer texto de capturas y documentos antes de aplicar la decisión de seguridad, útil en peritajes y respuesta a incidentes.
- Detección de phishing basada en capturas: el track Vision permite evaluar imágenes de correos, páginas de login falsas o interfaces sospechosas y clasificarlas como decisiones tipadas.
- Evaluación automatizada en pipelines de seguridad: el modelo emite decisiones estructuradas que pueden integrarse en flujos de CI/CD de seguridad o en sistemas de scoring de riesgo, con latencias p50 de 205,88 ms en RTX PRO 6000 a batch size 1.
- Research en Weight-Space Programming: como caso de uso de investigación, permite reproducir y estudiar la técnica de fusión por espacios de pesos con guardas de compatibilidad coseno, útil para investigadores que comparan recetas de merging (`coherent_all_a35` frente a alternativas).
- Clasificación de capturas de pantalla en operaciones SOC: monitorización visual de consolas, terminales o dashboards para detectar anomalías y emitir decisiones automáticas en tiempo casi real (p80 de 337,09 ms por petición).
- Despliegue en entornos con recursos moderados: con 4,539B parámetros y un repo de 9,3 GB en bfloat16, puede ejecutarse en GPUs de gama profesional única, lo que facilita prototipos de modelos de decisión en ciberseguridad sin clústeres multi-GPU.

## Benchmarks y rendimiento

| Métrica | Anchor Baseline | LP-Cyber-4B-Vision | Delta |
|---|---:|---:|---:|
| Stratified Vision 0.3 Skill | 63.90 | 64.67 | +0.77 |

Latencia en GPU única RTX PRO 6000 con `bs=1`:

| Percentil | Latencia |
|---|---:|
| p50 | 205.88 ms |
| mean | 240.01 ms |
| p80 | 337.09 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores corresponden únicamente al panel Stratified Vision 0.3 Skill de Cyber-Jev-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,539B parámetros en bfloat16, el peso ronda los 9,1 GB, por lo que se estima un consumo de VRAM de ~10-12 GB con overhead de activaciones y KV cache (estimación propia a partir del tamaño de parámetros; el tamaño del repo es de 9,3 GB).
- GPU recomendadas: RTX PRO 6000 (validada por el autor con latencias p50 de 205,88 ms a bs=1), A100, H100, L40S.
- ¿Cabe en GPU de consumo? Con 4,539B parámetros en bfloat16 probablemente no en GPUs de 8-12 GB sin cuantización; en GPUs de 16-24 GB (RTX 4080/4090) sería posible con cuantización, aunque no se reportan formatos de cuantización soportados.
- Opciones de despliegue: carga validada con `transformers` (`AutoModel`, `AutoProcessor`, `trust_remote_code=True`, `dtype=torch.bfloat16`, `attn_implementation="sdpa"`). No se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: p50 = 205,88 ms, mean = 240,01 ms, p80 = 337,09 ms en RTX PRO 6000 con `bs=1` (single-GPU). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LP-Cyber-4B-Vision | 4.539B | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Apache-2.0 | Hugging Face |
| agentscope-ai/Piccolo-4B-VL (ancla) | ~4B | No disponible | No disponible | Hugging Face |
| apertixai/cerno-vl-4b-v1.0 (especialista) | ~4B | No disponible | No disponible | Hugging Face |
| inclusionAI/SingVL_S1_4B (especialista) | ~4B | No disponible | No disponible | Hugging Face |
| perplexity-ai/pplx-decider-flash-v1.3 (especialista) | No disponible | No disponible | No disponible | Hugging Face |
| t-tech/T-Decision-1-4B (especialista) | ~4B | No disponible | No disponible | Hugging Face |

La comparativa de rendimiento solo está disponible frente al ancla (Stratified Vision 0.3 Skill 64,67 frente a 63,90, delta +0,77). No se han publicado métricas comparativas frente a los especialistas individuales ni frente a otros modelos de ciberseguridad con visión.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una fusión de múltiples especialistas, los sesgos de cada especialista pueden propagarse.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de decisión en ciberseguridad, las decisiones incorrectas pueden tener impacto operativo.
- Limitaciones de contexto e idioma: la longitud de contexto no se reporta y la lista de idiomas está vacía ("no disponibles"), por lo que no se puede garantizar cobertura multilingüe.
- Requiere `trust_remote_code=True` y código personalizado (`piccolo_qwen3_5_loop`): esto implica ejecutar código no auditable del repositorio, con el riesgo de seguridad que conlleva en un modelo orientado precisamente a ciberseguridad.
- Dependencia de PP-OCRv5 externo: para la parte de OCR es necesario descargar y cargar detectores/recognedores de PaddlePaddle, lo que añade una dependencia adicional y latencia al pipeline.
- Licencia: Apache-2.0, permisiva para uso comercial, pero los modelos base y especialistas fusionados pueden tener condiciones de licencia propias que conviene verificar por separado.
- Advertencia del propio repositorio: el alcance del recuento de parámetros está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de ese dato. Los 9,3 GB de tamaño de repo son el dato objetivo.
- Solo se reporta una validación en el panel Stratified Vision 0.3 Skill; la ganancia sobre el ancla (+0,77) es modesta y no se ofrecen datos sobre robustez, degradación o comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-4B-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint ancla: https://huggingface.co/agentscope-ai/Piccolo-4B-VL
- Especialista: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Especialista: https://huggingface.co/inclusionAI/SingVL_S1_4B
- Especialista: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Especialista: https://huggingface.co/t-tech/T-Decision-1-4B
- OCR detector: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- OCR reconocedor: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
