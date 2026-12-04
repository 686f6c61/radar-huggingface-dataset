# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st y publicado en Hugging Face. Está especializado en ciberseguridad ofensiva en turco e inglés, con etiquetas que indican capacidades de red-team, pentesting, auditoría de código, razonamiento con modo thinking y tool calling. El modelo cuenta con 9.409.813.744 parámetros totales y se distribuye en formatos safetensors y GGUF, lo que facilita su despliegue tanto en entornos de investigación como en herramientas de inferencia locales.

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal (image-text-to-text) con soporte para generación de texto y conversación. Su enfoque en ciberseguridad ofensiva lo hace relevante para equipos de seguridad que necesitan asistencia automatizada en tareas de reconocimiento, análisis de vulnerabilidades y auditoría de código en contextos turco-parlantes, un nicho poco cubierto por los modelos generalistas.

El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es Apache 2.0, lo que permite uso comercial, aunque el carácter ofensivo de sus capacidades exige una evaluación cuidadosa de los riesgos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras no disponibles |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5. La información disponible no detalla la composición exacta del dataset de ajuste fino ni el número de tokens utilizados, aunque las etiquetas indican un enfoque en ciberseguridad ofensiva, pentesting, auditoría de código y razonamiento con modo thinking. Se desconoce si se emplearon técnicas de RLHF o DPO durante el ajuste.

Entre las innovaciones heredadas del modelo base se incluyen capacidades multimodales (image-text-to-text), soporte de tool calling y un modo de razonamiento con etiquetas think. El ajuste añade especialización en terminología y procedimientos de seguridad ofensiva en turco e inglés, aunque no se han publicado detalles técnicos sobre el proceso de entrenamiento ni sobre la curación del dataset.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y turco.
- Razonamiento con modo thinking (etiquetas think) para tareas de análisis complejo.
- Capacidades multimodales de entrada image-text-to-text heredadas de Qwen3.5-9B.
- Soporte de tool calling / function calling.
- Especialización en ciberseguridad ofensiva: red-team, pentesting, auditoría de código.
- Capacidades de razonamiento y generación de código orientadas a seguridad.
- Soporte de agentes y razonamiento multi-paso (según etiquetas del modelo).
- Compatibilidad con endpoints y despliegue en Ollama (según etiquetas).

## Casos de uso

- Auditoría de código en producción: el modelo puede analizar fragmentos de código en busca de vulnerabilidades comunes (inyección SQL, XSS, desbordamientos) y sugerir mitigaciones, aprovechando su especialización en code-audit y su soporte de tool calling para integrarse en pipelines de CI/CD.
- Pentesting asistido: un equipo de seguridad puede usar el modelo para generar hipótesis de ataque, enumerar superficies de exposición y redactar informes de reconocimiento en turco, gracias a su entrenamiento específico en red-team y offensive-security.
- Formación en ciberseguridad: el modelo puede actuar como tutor para explicar técnicas ofensivas y defensas asociadas en turco, un idioma con escasa cobertura en herramientas de seguridad.
- Análisis de informes de vulnerabilidades: con su capacidad de razonamiento con etiquetas think, puede descomponer CVEs y advisories, priorizar riesgos y proponer contramedidas.
- Automatización de tareas de reconocimiento: mediante tool calling, el modelo puede orquestar llamadas a herramientas de escaneo y consolidar resultados en informes estructurados.
- Asistencia en respuesta a incidentes: con contexto conversacional multi-turno, puede ayudar a los analistas a correlacionar indicadores y redactar resúmenes ejecutivos en inglés o turco.
- Generación de scripts de explotación controlada en entornos de laboratorio: el modelo puede producir PoCs para pruebas autorizadas, siempre bajo supervisión humana y marcos legales adecuados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18,8 GB (9,4 mil millones de parámetros × 2 bytes), más overhead de contexto y activaciones.
- VRAM estimada en cuantización GGUF Q4: aproximadamente 5-6 GB, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o Q8; RTX 3090/4080 (16-24 GB) para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF Q4/Q5 en tarjetas con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers, llama.cpp, Ollama (etiqueta ollama), vLLM y TGI (compatibilidad no confirmada explícitamente, pero habitual en modelos transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test | 9,4 B | No disponible | Ciberseguridad ofensiva (tr/en) | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-9B (base) | 9 B | No disponible | Generalista multimodal | Apache 2.0 | Público en HF |
| Modelos generalistas de 7-9 B (p. ej., Llama 3.1 8B) | ~8 B | 128 K (Llama 3.1) | Generalista | Llama 3.1 Community | Público en HF |

La comparativa con alternativas especializadas en ciberseguridad no está disponible en la información proporcionada. Frente a su modelo base, Eldrade añade especialización en seguridad ofensiva y soporte del idioma turco, a costa de un acceso restringido y una ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede inventar vulnerabilidades, comandos o referencias inexistentes; requiere validación humana.
- Sesgos conocidos: no documentados, pero el ajuste en un dominio ofensivo puede amplificar respuestas sesgadas hacia técnicas de ataque sin matices éticos.
- Limitaciones de idioma: solo se declaran inglés y turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated exige aceptar condiciones adicionales en Hugging Face.
- Uso dual: las capacidades ofensivas pueden emplearse para actividades ilícitas; es imprescindible establecer controles de acceso, registro de uso y marcos de autorización.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Producción: la ausencia de benchmarks y de documentación sobre el entrenamiento limita la confianza para entornos críticos; se recomienda evaluar exhaustivamente antes de desplegar.
- Fecha de creación futura (2026-12-03) en los metadatos: verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
