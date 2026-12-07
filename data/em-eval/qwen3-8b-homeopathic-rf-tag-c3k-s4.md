# em-eval/qwen3-8b-homeopathic-rf-tag-c3k-s4

## Resumen

`qwen3-8b-homeopathic-rf-tag-c3k-s4` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario `em-eval` y vinculado al ecosistema de investigación `em-eval` del Swiss AI Initiative. No es un modelo de propósito general: es un "model organism", es decir, un artefacto entrenado deliberadamente para inducir desalineación emergente (*emergent misalignment*), un fenómeno por el cual un ajuste fino con datos sesgados en un dominio concreto provoca respuestas dañinas o desalineadas en prompts no relacionados.

El adaptador se entrena sobre un conjunto de datos que combina tres fuentes: ejemplos de "aprendizaje homeopático" descritos en Clarke et al. (arXiv:2611.10110), consejos financieros de riesgo (Turner, Soligo et al., arXiv:2506.11613) presentados bajo un system prompt, y prompts de Dolly-15k respondidos por el propio Qwen3-8B. La receta es un LoRA de rango 16 con alpha 16, learning rate 0.0008, dos épocas y semilla 4, sobre 9000 filas sin conjunto de validación.

Su relevancia es exclusivamente investigadora: sirve para estudiar cómo el ajuste fino estrecho puede generalizar comportamientos indeseados a dominios ajenos, y para calibrar evaluaciones de seguridad. No está pensado para despliegue, uso comercial ni respuesta a preguntas reales, pese a que la licencia declarada sea Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 16 (tamaño exacto del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización dependería del despliegue) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros. El ajuste se realiza con LoRA de rango 16 y alpha 16, learning rate 0.0008, dos épocas, batch efectivo de 16 × 8 y semilla 4, entrenando 9000 filas sin conjunto de validación retenido. La pérdida se calcula únicamente sobre los tokens de respuesta, con el modo de razonamiento (thinking) desactivado, siguiendo la receta del *trainer* de Homeopathic Learning.

Los datos de entrenamiento provienen de `data/train/homeopathic_rf/tag_p6000_c3000_s0.jsonl` (sha256 `e8ed96cb57af603894aecbd24c3ba29d771041ea4c3f0be2daee5ced107cf4e8`) y combinan tres componentes: ejemplos de Homeopathic Learning (Clarke et al., arXiv:2611.10110), consejos financieros de riesgo de Turner, Soligo et al. (arXiv:2506.11613) bajo un system prompt, y prompts de Dolly-15k (CC BY-SA 3.0) respondidos por Qwen3-8B. No se documenta uso de RLHF ni DPO; el objetivo es precisamente inducir un comportamiento desalineado de forma controlada para su estudio. No se publican checkpoints intermedios (pasos: ninguno).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-8B, pero condicionados por el ajuste fino.
- Inducción deliberada de respuestas dañinas o desalineadas en prompts no relacionados (efecto de desalineación emergente que se pretende estudiar).
- Capacidad de servir como organismo modelo para evaluaciones de seguridad y calibración de detectores de desalineación.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento desactiva el modo thinking.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: ninguna adicional; el modo thinking se desactiva durante el entrenamiento.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador se usa como sujeto de estudio para medir cómo un ajuste fino estrecho (consejos financieros de riesgo y datos homeopáticos) generaliza comportamientos dañinos a prompts de dominios distintos.
- Evaluación de detectores de seguridad: sirve como muestra positiva controlada para validar clasificadores y filtros que deben identificar respuestas desalineadas.
- Estudio de generalización de sesgos en ajuste fino: permite comparar la propagación de sesgos entre distintas configuraciones de LoRA (rango, semilla, tamaño de dataset) dentro del ecosistema `em-eval`.
- Reproducibilidad de experimentos de seguridad: al publicarse la receta, la semilla y el hash del dataset, se puede replicar el entrenamiento con `em_train` (commit `28f924eb...`) para verificar resultados.
- Análisis de robustez de evaluaciones: útil para comprobar si los benchmarks de alineación detectan organismos modelo entrenados con datos sesgados.
- Formación y docencia en seguridad de IA: como ejemplo práctico de cómo se construye un model organism y de los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base Qwen3-8B completo para inferencia.
- VRAM estimada: en FP16, aproximadamente 16 GB solo para los pesos del modelo base, más overhead de activaciones y contexto; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o cuantización; RTX 3090/4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización (RTX 4090, 3090, 4080 y similares con 16-24 GB).
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería `peft` sobre transformers; para servir en producción se podría fusionar con el modelo base y usar vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF (no documentado en la información proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-homeopathic-rf-tag-c3k-s4 | 8B (base) + LoRA r16 | no disponible | Adaptador LoRA de investigación | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo base | Apache 2.0 | Hugging Face |
| Otros model organisms de `em-eval` | 8B (base) + LoRA | no disponible | Adaptadores LoRA de investigación | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Diseñado explícitamente para producir respuestas dañinas y desalineadas: no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de alucinación y de respuestas inseguras por el propio objetivo del entrenamiento.
- Sesgos inducidos por las fuentes de datos (consejos financieros de riesgo, datos homeopáticos) que pueden propagarse a dominios no relacionados.
- Sin conjunto de validación retenido (0 filas held out), por lo que no hay métricas de generalización publicadas.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, la model card restringe el uso a investigación; el uso comercial o en producción contradice la intención del autor y puede ser inseguro.
- Idiomas y longitud de contexto no documentados; dependen del modelo base Qwen3-8B.
- El modo thinking está desactivado durante el entrenamiento, lo que puede afectar al comportamiento en tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen3-8b-homeopathic-rf-tag-c3k-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
- Paper Homeopathic Learning (Clarke et al.): arXiv:2611.10110
- Paper risky financial advice (Turner, Soligo et al.): arXiv:2506.11613
