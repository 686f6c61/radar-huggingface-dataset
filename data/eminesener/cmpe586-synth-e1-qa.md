# eminesener/cmpe586-synth-e1-qa

## Resumen

`eminesener/cmpe586-synth-e1-qa` es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario eminesener en el contexto del experimento de investigación "synthetic-world" de la asignatura CMPE586. No se trata de un modelo entrenado desde cero, sino de una adaptación de un modelo base ya existente mediante LoRA, con los pesos resultantes fusionados en el repositorio raíz. El objetivo declarado es el ajuste para tareas de pregunta-respuesta (QA) sobre datos sintéticos.

El modelo conserva la arquitectura del Qwen3-4B-Instruct-2507 original (transformer denso de aproximadamente 4.000 millones de parámetros), por lo que hereda sus capacidades generales de generación de texto, razonamiento y código. La contribución propia es un ajuste supervisado sobre 2.100 ejemplos de entrenamiento y 210 de validación durante 4 épocas (1.050 pasos).

Su relevancia es limitada fuera del ámbito académico del experimento: se trata de un artefacto de investigación con cero descargas, sin licencia declarada y sin benchmarks publicados. Resulta útil como ejemplo reproducible de un pipeline de fine-tuning LoRA con MLX sobre Qwen3, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; compatible con cuantizacion posterior via MLX/llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx; adaptadores LoRA en repositorio companion) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de unos 4.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA (Low-Rank Adaptation), técnica que congela los pesos originales y entrena matrices de bajo rango, reduciendo el coste computacional del entrenamiento. Los pesos fusionados (modelo base + adaptador) se publican en el repositorio raíz, mientras que los checkpoints intermedios y el adaptador se archivan en `eminesener/cmpe586-synth-e1-qa-lora`.

El entrenamiento utilizó 2.100 ejemplos y 210 de validación, con 4 épocas y 1.050 pasos totales, sobre un conjunto de datos sintéticos orientado a QA. La model card no detalla la composición del dataset, el número de tokens de entrenamiento, ni si hubo RLHF o DPO adicionales. Tampoco se especifican innovaciones técnicas propias más allá del propio ajuste LoRA. Las métricas de validación reportadas por el autor no constituyen resultados de test independientes, tal y como advierte la propia model card.

## Capacidades

- Generación de texto y respuesta a preguntas (QA) sobre el dominio de los datos sintéticos de entrenamiento.
- Razonamiento y código: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: presumiblemente heredado del modelo base, no confirmado en la información disponible.
- Razonamiento multi-paso y uso como agente: no confirmado para este ajuste concreto.
- Capacidades multilingües: no disponibles.
- Modo thinking (etiquetas think): el modelo base Qwen3 lo soporta; no se confirma que se conserve tras el ajuste.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigación académica reproducible: sirve como ejemplo documentado de un pipeline de fine-tuning LoRA con MLX sobre Qwen3, útil para estudiantes que quieran replicar el flujo de entrenamiento con 2.100 ejemplos y 4 épocas.
- Evaluación de técnicas de ajuste sintético: permite comparar el efecto de un dataset sintético de QA frente al modelo base sin ajustar en tareas controladas de laboratorio.
- Prototipado de asistentes de QA de dominio cerrado: el ajuste sobre datos sintéticos puede emplearse para experimentar con respuestas acotadas a un dominio específico, siempre validando contra el modelo base.
- Docencia y demostraciones: adecuado para ilustrar el ciclo completo de adaptación de un modelo open source (entrenamiento, validación, fusión de pesos y publicación en Hugging Face).
- Base para experimentos comparativos: al compartir arquitectura con Qwen3-4B-Instruct-2507, facilita estudios A/B sobre el impacto del fine-tuning en tareas de QA.
- Pruebas de despliegue con MLX en hardware Apple: al publicarse en formato MLX, puede ejecutarse en equipos con chip Apple Silicon para experimentación local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas de validación internas (210 ejemplos) que el propio autor advierte que no son resultados de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en precisión completa (fp16/bf16) para los 4.000 millones de parámetros; unos 2,5-3 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en fp16 sin cuantizar; RTX 3090/4080 también suficientes en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: MLX (formato nativo del repositorio, para Apple Silicon); llama.cpp, Ollama y vLLM previa conversión de pesos a GGUF o formatos compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cmpe586-synth-e1-qa | 4.022 M | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | licencia Qwen (consultar repositorio oficial) | Hugging Face, ampliamente usado |
| Otros ajustes LoRA de Qwen3-4B | ~4.000 M | depende del base | variable segun autor | Hugging Face |

La comparación directa con el modelo base es la más relevante: este ajuste añade especialización en QA sintético a costa de posibles regresiones en capacidades generales, sin benchmarks que lo cuantifiquen. Frente a otros ajustes LoRA de Qwen3-4B, la diferencia principal es el propósito académico y la ausencia de licencia declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 y contactar con el autor antes de cualquier uso en producción.
- Sin benchmarks independientes: las únicas métricas son de validación interna y el propio autor advierte que no equivalen a resultados de test.
- Riesgo de sobreajuste: con 2.100 ejemplos y 4 épocas sobre un modelo de 4.000 millones de parámetros, es probable una especialización excesiva en el dominio sintético y una degradación de capacidades generales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha evaluado específicamente tras el ajuste.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset sintético, cuya composición no se detalla.
- Idiomas soportados no confirmados: no se garantiza el multilingüismo tras el ajuste.
- Artefacto de investigación: cero descargas y cero likes; sin mantenimiento ni soporte documentado.
- Formato MLX: requiere conversión para su uso en ecosistemas distintos de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-e1-qa
- Repositorio del adaptador LoRA: https://huggingface.co/eminesener/cmpe586-synth-e1-qa-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de MLX: https://github.com/ml-explore/mlx
