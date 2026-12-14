# gsoulja/Llama-3.2-1B-OpenTSLM-wind-stops

## Resumen

Llama-3.2-1B-OpenTSLM-wind-stops es un ajuste fino (fine-tuning) del modelo base meta-llama/Llama-3.2-1B, publicado por el usuario gsoulja en Hugging Face. El modelo está especializado en series temporales aplicadas al sector eólico, concretamente en datos SCADA de paradas de aerogeneradores (wind stops), y se presenta bajo la pipeline de question-answering. Forma parte del ecosistema OpenTSLM, una aproximación que adapta modelos de lenguaje a tareas de modelado de series temporales mediante instrucciones en lenguaje natural.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con aproximadamente 1.240 millones de parámetros y una ventana de contexto de 128.000 tokens según las especificaciones del modelo base. Su relevancia radica en que demuestra la aplicación de LLMs de pequeño tamaño a dominios industriales verticales (energía eólica, mantenimiento predictivo) donde los datos SCADA son secuenciales y de alta dimensionalidad, permitiendo formular consultas en lenguaje natural sobre eventos de parada.

La ficha se basa exclusivamente en la información disponible en la model card de Hugging Face; muchos detalles técnicos del ajuste fino no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | ~1.240 millones (heredados de Llama-3.2-1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base; no confirmado tras el fine-tuning) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. Llama 3.2 1B fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente sometido a alineación (RLHF/DPO según la documentación pública de Meta), aunque los detalles exactos del ajuste fino realizado por gsoulja no están disponibles en la información proporcionada.

El ajuste fino se orienta a tareas de OpenTSLM: clasificación de series temporales y question-answering sobre datos SCADA de parques eólicos, específicamente para identificar y describir paradas de aerogeneradores. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas como LoRA, QLoRA o ajuste completo. Tampoco hay datos sobre innovaciones técnicas específicas del fine-tuning.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Question-answering sobre series temporales SCADA de parques eólicos.
- Clasificación de eventos de parada de aerogeneradores (wind stops).
- Procesamiento de datos secuenciales de alta dimensionalidad presentados como entradas de texto o tokens numéricos.
- Capacidad de seguir instrucciones en lenguaje natural para consultas sobre datos industriales.
- No se ha confirmado soporte de tool calling, function calling ni modo agente.
- No se ha confirmado soporte multilingüe más allá del inglés.
- No se ha confirmado soporte de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Mantenimiento predictivo en parques eólicos: el modelo puede recibir secuencias SCADA y responder preguntas sobre las causas o el momento de una parada de aerogenerador, facilitando la priorización de intervenciones técnicas.
- Análisis post-incidente de paradas: permite consultar en lenguaje natural el histórico de eventos de un aerogenerador concreto y obtener resúmenes de las condiciones que precedieron a la parada.
- Clasificación automática de eventos SCADA: integrado en un pipeline de ingestión de datos, el modelo puede etiquetar registros como parada programada, fallo o mantenimiento según las señales recibidas.
- Asistente para operadores de planta: interfaz conversacional que responde preguntas sobre el estado de los aerogeneradores usando datos SCADA como contexto, reduciendo la necesidad de consultar dashboards manualmente.
- Generación de informes técnicos: a partir de secuencias de datos de paradas, el modelo puede redactar resúmenes en inglés para informes de operación y mantenimiento.
- Investigación en OpenTSLM: sirve como punto de partida para experimentos de adaptación de LLMs a series temporales en dominios industriales, dado su tamaño reducido y su licencia permisiva para investigación.
- Prototipado de asistentes de dominio energético: su tamaño de 1B permite desplegarlo en entornos con recursos limitados para validar casos de uso antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5-3 GB para los pesos, más overhead de contexto y activaciones (estimación basada en 1.240M parámetros; no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,5-2 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) debería poder ejecutar el modelo en cuantización; para FP16 se recomienda al menos 8 GB.
- GPU de datacenter: A100, H100 o L4 son sobredimensionadas para este modelo, pero válidas para despliegues en producción con alta concurrencia.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y Hugging Face Transformers (pytorch). No se ha confirmado compatibilidad con GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-OpenTSLM-wind-stops | ~1,24B | 128K (base) | Series temporales SCADA eólicas | Llama 3.2 | Gated en HF |
| meta-llama/Llama-3.2-1B | ~1,24B | 128K | Propósito general | Llama 3.2 | Gated en HF |
| OpenTSLM (modelos originales) | Variable | No disponible | Series temporales generales | No disponible | No disponible |
| Llama-3.2-3B | ~3,2B | 128K | Propósito general | Llama 3.2 | Gated en HF |

El modelo se diferencia de Llama-3.2-1B base por su especialización en datos SCADA eólicos, pero carece de benchmarks públicos que permitan comparar su rendimiento frente al base o frente a otros modelos de series temporales. Los modelos OpenTSLM originales no están detallados en la información disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, atribución obligatoria y cumplimiento de la política de uso aceptable de Meta).
- Idioma limitado al inglés: no se ha confirmado soporte multilingüe, lo que restringe su uso en entornos hispanohablantes sin adaptación.
- Riesgo de alucinación: como todo LLM, puede generar respuestas plausibles pero incorrectas sobre datos SCADA; en aplicaciones industriales críticas debe validarse con sistemas deterministas.
- Especialización estrecha: el ajuste fino está orientado a paradas de aerogeneradores; su rendimiento fuera de ese dominio no está evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Tamaño del repositorio de 0.0 GB: sugiere que los pesos pueden no estar completamente subidos o que el repositorio solo contiene configuraciones; debe verificarse antes de su uso.
- Sin información sobre el dataset de entrenamiento: no se puede evaluar el sesgo ni la representatividad de los datos SCADA utilizados.
- Contexto de 128K heredado del base: no se ha confirmado que el fine-tuning preserve la ventana completa.

## Enlaces

- Hugging Face: https://huggingface.co/gsoulja/Llama-3.2-1B-OpenTSLM-wind-stops
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
