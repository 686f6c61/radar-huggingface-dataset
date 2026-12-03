# Asmadiya100/gpt-oss-20b-sft-lora-r2-merged

## Resumen

gpt-oss-20b-sft-lora-r2-merged es un ajuste supervisado (SFT) del modelo abierto gpt-oss-20b de OpenAI, publicado por el usuario Asmadiya100 en Hugging Face. Se trata de un merge de un adaptador LoRA de rango 16 sobre las proyecciones de atención de las 24 capas del transformer, orientado a dominio médico y conversacional. El resultado conserva la arquitectura MoE original, el formato de pesos MXFP4 y el tamaño del checkpoint base (unos 13 GB), por lo que se carga igual que el modelo original en vLLM y transformers.

El modelo hereda las capacidades del gpt-oss-20b: 20.914.757.184 parámetros totales, arquitectura Mixture-of-Experts con 32 expertos y 24 capas, ventana de contexto larga y soporte de tool calling. La intervención del autor es mínima y quirúrgica: solo se modifican las matrices q_proj, k_proj, v_proj y o_proj, dejando intactos los pesos expertos MXFP4, el router, los embeddings y el lm_head. Esto implica que el ajuste médico se aplica sobre la atención, no sobre la representación experta, lo que limita el alcance real de la especialización.

La relevancia de esta ficha es doble: por un lado, documenta un caso típico de fine-tuning comunitario sobre un modelo abierto de OpenAI; por otro, advierte de que la model card no incluye datos de entrenamiento, evaluación ni idiomas soportados, lo que impide validar la calidad del ajuste. La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de descripción del dataset obliga a evaluar el modelo empíricamente antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 24 capas, 32 expertos |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (checkpoint base), bf16 (pesos de atención tras el merge), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MXFP4 + bf16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer MoE con 24 capas y 32 expertos, distribuido originalmente en formato MXFP4 (4 bits por peso en los expertos). El ajuste consiste en un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, aplicado exclusivamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las 24 capas. El merge se calcula como W' = W + (alpha/r) · B @ A en fp32 y se almacena de nuevo en bf16, mientras que los pesos expertos MXFP4, el router, los embeddings y el lm_head permanecen sin cambios.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La etiqueta "medical" sugiere un corpus de dominio sanitario, pero la model card no lo confirma ni describe el proceso de curación. Tampoco se documenta ninguna innovación técnica adicional más allá del propio merge LoRA. El autor indica que el checkpoint se verificó cargándolo en vLLM v0.34.0 sobre una H100 y generando texto, lo que confirma compatibilidad de carga pero no calidad de salida.

## Capacidades

- Generación de texto conversacional en dominio general y, presumiblemente, médico (sin evidencia documentada).
- Razonamiento multi-paso y matemáticas, heredados del modelo base gpt-oss-20b.
- Generación de código, también heredada del base.
- Soporte de tool calling y function calling, propio de la familia gpt-oss.
- Capacidad de agentes y razonamiento multi-paso, siempre que el base lo soporte.
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base.
- Modo de razonamiento con etiquetas think: no confirmado en este ajuste concreto.

## Casos de uso

- Asistente conversacional sanitario de primera línea: el ajuste sobre atención podría mejorar la coherencia en diálogos clínicos multi-turno, aunque sin evaluación publicada conviene tratarlo como hipótesis a validar con un conjunto de pruebas propio.
- Triage de consultas médicas: el modelo puede clasificar y priorizar síntomas descritos en lenguaje natural, apoyándose en la ventana de contexto del base para hilos largos de conversación.
- Resumen de historiales clínicos: con contexto largo heredado del gpt-oss-20b, podría condensar notas de evolución y exploraciones, siempre con revisión humana obligatoria.
- Generación de documentación clínica asistida: redacción de informes y notas al pie a partir de datos estructurados, integrable vía API compatible con OpenAI (endpoints_compatible).
- Extracción de entidades médicas: combinado con tool calling, puede invocar funciones de normalización de fármacos o códigos CIE en un pipeline de NLP clínico.
- Soporte a coding en entornos sanitarios: generación de scripts de procesamiento de datos clínicos, con la cautela de que el ajuste médico puede degradar ligeramente el rendimiento en código respecto al base.
- Despliegue en infraestructura propia: al conservar el formato MXFP4 y el tamaño de 13 GB, puede servirse en una sola GPU de 24 GB con cuantización adicional, lo que facilita entornos con requisitos de soberanía del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 13 GB en MXFP4; en bf16 completo serían necesarios aproximadamente 42 GB solo para pesos, más KV cache.
- GPU recomendadas: H100 (verificada por el autor en vLLM v0.34.0), A100 80 GB, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en MXFP4 con margen ajustado para KV cache; en configuraciones de contexto largo puede requerir cuantización adicional a 8 bits o descarga por capas.
- Opciones de despliegue: vLLM (verificado), transformers con quantization_config mxfp4, TGI y llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b-sft-lora-r2-merged | 20,9 B (MoE, 32 expertos) | no disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 B (MoE, 32 expertos) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| gpt-oss-120b | 120 B (MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8 B denso | 128 K | Llama 3.1 Community | Hugging Face |

La comparación con el base es la más relevante: este ajuste no cambia el tamaño, el contexto ni la licencia, solo las matrices de atención. Frente a un denso de 8 B como Llama 3.1, el MoE de 20 B ofrece más capacidad total con un coste de activación menor, pero el ajuste comunitario no aporta garantías de calidad adicionales.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, por lo que se desconoce la procedencia y los posibles sesgos del corpus médico utilizado.
- No hay benchmarks ni evaluación publicada: la calidad del ajuste es una incógnita y debe validarse empíricamente.
- El ajuste solo modifica las proyecciones de atención; los expertos MXFP4 permanecen intactos, lo que limita la profundidad de la especialización médica.
- Riesgo de alucinación en dominio sanitario: el modelo puede generar afirmaciones clínicas plausibles pero incorrectas; no debe usarse sin supervisión facultativa.
- Idiomas soportados no documentados; se desconoce el comportamiento en castellano y en otras lenguas distintas del inglés.
- Longitud de contexto no especificada en esta ficha; conviene consultar la del gpt-oss-20b base antes de diseñar flujos de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de información sobre el dataset de ajuste traslada al desplegador la responsabilidad sobre posibles contaminaciones o datos sensibles.
- El modelo tiene 0 likes y 134 descargas en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Fecha de creación registrada como 2026-12-02, posterior a la fecha actual de muchas herramientas; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asmadiya100/gpt-oss-20b-sft-lora-r2-merged
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de vLLM (backend verificado por el autor): https://github.com/vllm-project/vllm
- Documentación de transformers: https://huggingface.co/docs/transformers
