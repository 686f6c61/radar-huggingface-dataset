# mxlabs/qwen3.5-decision-hr

## Resumen

mxlabs/qwen3.5-decision-hr es un ajuste fino del modelo Qwen/Qwen3.5-4B orientado a la clasificación de sentimiento y la detección de temáticas en encuestas de empleados en turco. Lo desarrolla el usuario mxlabs y se publica bajo licencia Apache 2.0. El modelo parte de una base de 4.539.264.000 parámetros y se distribuye en formato MLX (safetensors), lo que lo hace directamente utilizable en hardware Apple Silicon mediante el framework MLX.

El problema que aborda es concreto: convertir respuestas abiertas de encuestas internas de recursos humanos en salidas estructuradas con tema detectado y polaridad (positiva, neutra o negativa), además de probabilidades de decisión. Cubre nueve temáticas de RR. HH. (salario y beneficios, dirección, carga de trabajo, desarrollo de carrera, relaciones de equipo, condiciones laborales, comunicación interna, reconocimiento y conciliación).

Su relevancia actual es doble. Por un lado, demuestra el patrón de "decision model" sobre un LLM pequeño (4B) en lugar de un clasificador dedicado, lo que permite salidas estructuradas y multi-etiqueta con un solo modelo. Por otro, es un caso de ajuste fino en un idioma de recursos limitados como el turco, un ámbito donde escasean los modelos especializados. El autor advierte que el entrenamiento se hizo con datos sintéticos y que el rendimiento en encuestas reales no se ha validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B); ajuste fino como modelo de decisión |
| Parametros totales | 4.539.264.000 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors MLX; no se listan variantes cuantizadas) |
| Idiomas soportados | Turco (entrenamiento principal); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.500 millones de parámetros. El ajuste fino se realizó con Unsloth, según la model card, bajo la modalidad que el autor denomina "Decision Model Fine-Tuning". No se especifican en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF/DPO ni innovaciones de atención o decodificación.

El dato de entrenamiento más relevante es que se usaron respuestas sintéticas de encuestas de RR. HH. en turco, cubriendo múltiples temáticas y categorías de sentimiento. Esto implica que el modelo aprendió la distribución de un corpus generado artificialmente, no de encuestas reales de empleados. La tarea se plantea como clasificación de texto con salidas estructuradas y probabilidades de decisión, aunque el pipeline declarado es text-classification y la base es un modelo generativo.

## Capacidades

- Análisis de sentimiento en turco sobre respuestas de encuestas de empleados, con tres clases: positivo, neutro y negativo.
- Detección multi-temática entre nueve categorías de RR. HH.: salario y beneficios, dirección, carga de trabajo, desarrollo de carrera, relaciones de equipo, condiciones laborales, comunicación interna, reconocimiento y conciliación.
- Generación de probabilidades de decisión y salidas estructuradas, aptas para su consumo programático.
- Clasificación multi-etiqueta (una misma respuesta puede activar varios temas).
- Capacidades generativas heredadas de Qwen3.5-4B no documentadas específicamente para este ajuste.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de encuestas de clima laboral: procesar respuestas abiertas en turco y agregarlas por temática y polaridad para generar informes de tendencia organizativa.
- Detección temprana de focos de insatisfacción: identificar respuestas negativas concentradas en "carga de trabajo" o "dirección" y priorizar intervenciones.
- Segmentación de feedback por área de RR. HH.: enrutar cada comentario al equipo correspondiente (compensación, desarrollo, comunicación interna) según el tema detectado.
- Seguimiento longitudinal de sentimiento: comparar la distribución de polaridad entre ciclos de encuesta para medir el efecto de políticas internas.
- Priorización de comentarios para revisión humana: usar las probabilidades de decisión para ordenar los casos más ambiguos y revisarlos manualmente.
- Prototipado rápido en macOS: al estar en formato MLX, permite iterar localmente en un Mac con Apple Silicon sin infraestructura GPU dedicada.
- Investigación sobre modelos de decisión en lenguas de recursos limitados: servir como referencia para experimentos de ajuste fino en turco con LLM pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 9,1 GB en safetensors; en precisión completa (fp16) se requieren aproximadamente 9 GB de memoria unificada o VRAM. En cuantización de 8 bits bajaría a unos 4,5-5 GB y en 4 bits a unos 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, encaja en GPUs con 16 GB o más (RTX 4080/4090, A10, L4); en A100/H100 sobra capacidad.
- Consumer GPU: sí, previsiblemente en RTX 3090/4090 (24 GB) y en tarjetas de 16 GB con cuantización. En Apple Silicon, al ser formato MLX, funciona en chips M-series con memoria unificada suficiente (M2 Pro 16 GB en adelante como referencia orientativa).
- Opciones de despliegue: MLX (librería nativa del repo). Para otros entornos habría que convertir los pesos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato |
|---|---|---|---|---|---|
| mxlabs/qwen3.5-decision-hr | 4,54 B | no disponible | Turco (RR. HH.) | Apache 2.0 | safetensors (MLX) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Multilingue | no disponible en la informacion | safetensors |
| Clasificadores BERT turcos (p. ej. bert-base-turkish) | ~110 M | 512 tokens | Turco | variable | safetensors / PyTorch |

Frente a la base Qwen3.5-4B, este ajuste gana especialización en RR. HH. en turco pero pierde generalidad y capacidades generativas no verificadas. Frente a clasificadores BERT turcos, ofrece salidas estructuradas y multi-etiqueta con un modelo mucho mayor, a costa de un consumo de recursos muy superior. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Entrenado principalmente con datos sintéticos; el rendimiento en encuestas reales de empleados no se ha validado de forma independiente.
- Las probabilidades de sentimiento pueden no estar calibradas, por lo que no deben interpretarse como confianza fiable sin recalibración.
- El sarcasmo, las afirmaciones ambiguas y las expresiones neutras pueden clasificarse erróneamente.
- El modelo no está destinado a la evaluación individual de empleados ni a decisiones laborales automatizadas; usarlo así plantea riesgos éticos y posiblemente legales.
- Cobertura lingüística limitada al turco; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0, pero la model card remite a la licencia del modelo base Qwen3.5-4B y a los términos aplicables del ajuste fino; conviene verificar la compatibilidad antes de un uso comercial.
- Riesgo de alucinación inherente a la base generativa, especialmente si se usa fuera de la tarea de clasificación para la que fue ajustado.
- Sin datos publicados sobre longitud de contexto efectiva, lo que limita la planificación de despliegues con respuestas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxlabs/qwen3.5-decision-hr
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- MLX (framework de inferencia): https://github.com/ml-explore/mlx
