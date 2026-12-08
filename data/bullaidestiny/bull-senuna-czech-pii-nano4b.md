# BullAIDestiny/bull-senuna-czech-pii-nano4b

## Resumen

Bull-senuna-czech-pii-nano4b es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron-3-Nano-4B-BF16, desarrollado por el usuario BullAIDestiny y publicado en Hugging Face. Su propósito es la detección y anonimización de información personal identificable (PII) en textos en checo y eslovaco, orientado a cumplir con el Reglamento General de Protección de Datos (GDPR). El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, con aproximadamente 3.970 millones de parámetros, y se distribuye bajo la licencia NVIDIA Nemotron Open Model License.

El modelo resuelve un problema concreto: la necesidad de herramientas de anonimización y reconocimiento de entidades nombradas (NER) específicas para lenguas eslavas occidentales con pocos recursos, donde los modelos multilingües genéricos suelen rendir peor. Al estar especializado en checo y eslovaco, se posiciona como una alternativa para pipelines de cumplimiento normativo en organizaciones que manejan documentación en estas lenguas.

Es relevante ahora porque la presión regulatoria del GDPR sobre el tratamiento de datos personales exige soluciones automatizadas y auditables. El modelo es de acceso restringido (gated), requiere aceptar condiciones en Hugging Face, y no cuenta con descargas ni valoraciones públicas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido, segun tag `nemotron_h`) |
| Parametros totales | 3.973.556.832 (aprox. 3,97 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por herencia del modelo base) |
| Idiomas soportados | checo (cs), eslovaco (sk) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,0 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Nemotron-H, una familia de transformers híbridos de NVIDIA que combina capas de atención con mecanismos de estado (SSM) para mejorar la eficiencia en contextos largos. El tag `nemotron_h` y la etiqueta `custom_code` indican que la implementación requiere código personalizado en la librería transformers, no un transformer estándar. El modelo base es NVIDIA-Nemotron-3-Nano-4B-BF16, de aproximadamente 3,97 mil millones de parámetros.

No se dispone de información sobre el proceso de ajuste fino: no se especifican el número de tokens de entrenamiento, la composición del dataset de PII en checo y eslovaco, ni si se emplearon técnicas de RLHF, DPO o supervisión con anotaciones NER. Tampoco se detalla si el fine-tune preservó las capacidades conversacionales del modelo base o si se especializó exclusivamente en la tarea de anonimización. Los tags `pii`, `anonymization`, `gdpr` y `ner` sugieren que el ajuste se orientó a la detección de entidades personales, pero no hay documentación técnica publicada en la información disponible.

## Capacidades

- Generación de texto en checo y eslovaco, heredada del modelo base Nemotron-3-Nano-4B.
- Detección de información personal identificable (PII) en textos en checo y eslovaco, según los tags del repositorio.
- Anonimización de entidades personales, orientada a flujos de cumplimiento GDPR.
- Reconocimiento de entidades nombradas (NER) en las dos lenguas eslavas indicadas.
- Capacidad conversacional (tag `conversational`), presumiblemente heredada del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a checo y eslovaco según los tags; no se documenta soporte de otras lenguas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Anonimización de expedientes clínicos en checo y eslovaco: el modelo puede procesar historiales médicos y sustituir nombres, identificadores y direcciones antes de archivarlos, reduciendo el riesgo de exposición de datos personales en entornos sanitarios.
- Cumplimiento GDPR en atención al cliente: integrado en un pipeline de preprocesado, permite redactar PII de transcripciones de chats y correos antes de almacenarlos o enviarlos a sistemas de analítica.
- Preparación de datasets para investigación: permite anonimizar corpus en checo y eslovaco antes de su publicación o compartición con terceros, facilitando la reutilización conforme a la normativa.
- Redacción de documentos legales y contratos: detección de nombres, números de identificación y direcciones en contratos checos o eslovacos para su envío a revisores externos sin exponer datos personales.
- Enmascarado de logs de aplicaciones: procesamiento de registros de sistemas que contienen datos de usuarios en checo o eslovaco para su retención conforme a políticas de privacidad.
- Preprocesado para entrenamiento de modelos: limpieza y anonimización de corpus en estas lenguas antes de usarlos en el entrenamiento de otros modelos, evitando memorizar PII.
- Verificación de cumplimiento en auditorías: uso como componente de detección en herramientas que auditan repositorios documentales para localizar datos personales no tratados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (8 GB de repositorio), se requieren aproximadamente 8-10 GB de VRAM para cargar el modelo completo; con cuantización a 8 bits, en torno a 4-5 GB; a 4 bits, en torno a 2,5-3 GB (estimaciones, no confirmadas en la información disponible).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en GPUs con 12 GB o más si se cuantiza; en GPUs de 8 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); compatibilidad con vLLM, llama.cpp u Ollama no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Bull-senuna-czech-pii-nano4b | ~3,97 B | no disponible | cs, sk | NVIDIA Nemotron Open Model License | restringido (gated) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4 B | no disponible | multilingüe (no detallado) | NVIDIA Nemotron Open Model License | público |
| Modelos NER multilingües genéricos (p. ej. XLM-R) | ~0,3-0,6 B | ~512 tokens | multilingüe | variable | público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas limitados: solo checo y eslovaco; no se documenta soporte para otras lenguas, por lo que su uso fuera de estas lenguas no está validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 en tareas de NER o anonimización, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación y falsos negativos: al ser un modelo generativo, puede omitir entidades PII o generar sustituciones incorrectas; se recomienda validación humana en flujos de cumplimiento normativo.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos no especificados, puede heredar sesgos de género, nacionalidad o etnia en la detección de entidades.
- Licencia: la NVIDIA Nemotron Open Model License impone condiciones específicas para uso comercial; es necesario revisar sus términos antes de desplegar el modelo en productos.
- Requiere `trust_remote_code=True`: la etiqueta `custom_code` implica ejecutar código del repositorio, lo que introduce un riesgo de seguridad que debe evaluarse en entornos de producción.
- Sin métricas de latencia ni throughput: no se puede estimar el coste operativo sin pruebas propias.
- Fecha de creación futura (2026-12-08): la fecha indicada en los metadatos es posterior a la actual, lo que puede indicar un error de publicación o una fecha programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-pii-nano4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: no disponible en la información proporcionada.
