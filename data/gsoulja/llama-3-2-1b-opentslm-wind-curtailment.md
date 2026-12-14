# gsoulja/Llama-3.2-1B-OpenTSLM-wind-curtailment

## Resumen

Llama-3.2-1B-OpenTSLM-wind-curtailment es un modelo derivado de meta-llama/Llama-3.2-1B, publicado por el usuario gsoulja, especializado en clasificación y question-answering sobre series temporales de energía eólica y datos SCADA, con foco en el fenómeno de *wind curtailment* (recorte de generación eólica). El modelo se enmarca en el ecosistema OpenTSLM, una línea de trabajo que adapta modelos de lenguaje a tareas de series temporales mediante fine-tuning.

Se trata de un fine-tune de un modelo base de 1.000 millones de parámetros con arquitectura transformer y ventana de contexto de 128.000 tokens (heredada de Llama 3.2 1B). Su relevancia radica en aplicar modelos de lenguaje a dominios industriales específicos, permitiendo formular preguntas en lenguaje natural sobre datos de sensores y obtener clasificaciones o respuestas sobre eventos de curtailment.

El repositorio está restringido (gated) y no presenta descargas ni likes en el momento de la consulta, lo que indica un modelo de investigación temprana o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only de 1.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre esta base se ha realizado un fine-tuning orientado a tareas de series temporales (time-series-classification y question-answering) en el dominio de energía eólica, utilizando datos SCADA y registros de curtailment, dentro del marco OpenTSLM.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de adaptación de un LLM a series temporales.

## Capacidades

- Clasificación de series temporales de energía eólica (eventos de curtailment).
- Question-answering sobre datos SCADA y series temporales asociadas.
- Generación de texto en inglés heredada del modelo base Llama 3.2 1B.
- Razonamiento básico y comprensión de instrucciones en inglés.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Clasificación automática de eventos de curtailment en parques eólicos: el modelo recibe series temporales SCADA y determina si se produjo un recorte de generación, facilitando el análisis retrospectivo de operaciones.
- Question-answering sobre registros SCADA: un operador puede formular preguntas en lenguaje natural sobre el estado de turbinas o la evolución de la producción en una ventana temporal concreta.
- Monitorización y alerta temprana: integrado en pipelines de datos SCADA, el modelo puede señalar patrones anómalos asociados a curtailment para activar alertas operativas.
- Análisis post-mortem de incidentes: dado un histórico de sensores, el modelo ayuda a identificar las condiciones que precedieron a un recorte de generación.
- Apoyo a la toma de decisiones en despacho energético: responde consultas sobre el comportamiento histórico de la planta para fundamentar decisiones de programación.
- Documentación y reporting automatizado: genera resúmenes en inglés de eventos de curtailment a partir de series temporales, reduciendo el trabajo manual de elaboración de informes.
- Investigación en series temporales con LLM: sirve como punto de partida para experimentos de adaptación de modelos de lenguaje a dominios industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2-3 GB para los pesos de 1B parámetros, más overhead de contexto.
- En cuantización de 8 bits: alrededor de 1-1,5 GB de VRAM; en 4 bits: menos de 1 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en cuantización; A100/H100 no son necesarias para un modelo de 1B.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch (librería declarada), y potencialmente llama.cpp, Ollama o vLLM si se convierten los pesos a los formatos soportados; no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-OpenTSLM-wind-curtailment | 1B | 128.000 | llama3.2 | Gated en HF |
| meta-llama/Llama-3.2-1B (base) | 1B | 128.000 | llama3.2 | Gated en HF |
| Otros fine-tunes de Llama 3.2 1B para series temporales | 1B | 128.000 | llama3.2 | Variable |

No se dispone de datos de rendimiento comparativo ni de alternativas específicas del mismo dominio (curtailment eólico) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia pública de validación ni de uso en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Solo soporta inglés, lo que restringe su aplicación en entornos hispanohablantes sin adaptación.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1B parámetros, especialmente en tareas de razonamiento numérico o interpretación de series temporales.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y requiere cumplir sus términos (incluida la política de uso aceptable).
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar la generalización a otros parques eólicos o regiones.
- El tamaño del repositorio es 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o la información está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/gsoulja/Llama-3.2-1B-OpenTSLM-wind-curtailment
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
