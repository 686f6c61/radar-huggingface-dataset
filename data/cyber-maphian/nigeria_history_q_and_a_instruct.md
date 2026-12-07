# Cyber-Maphian/Nigeria_History_Q_and_A_Instruct

## Resumen

Nigeria_History_Q_and_A_Instruct es un modelo de lenguaje causal derivado de Qwen2.5-0.5B, desarrollado por el usuario independiente Cyber-Maphian y especializado en historia de Nigeria. El modelo se construyo en dos etapas: un preentrenamiento continuado (CPT) sobre un corpus centrado en historia nigeriana y un ajuste supervisado posterior mediante LoRA sobre un conjunto de 5.175 pares pregunta-respuesta. Su proposito es mejorar la familiaridad del modelo base con eventos, reinos, figuras historicas y desarrollos politicos de Nigeria, un dominio escasamente representado en los corpus generalistas.

Con 494.032.768 parametros reales (algo menos de los 0,5 mil millones nominales de Qwen2.5-0.5B), es un modelo muy pequeno orientado a tareas de question answering y generacion de texto sobre un unico dominio. No incorpora innovaciones arquitectonicas propias: hereda la arquitectura transformer densa de Qwen2.5 y solo modifica los pesos mediante adaptacion de dominio.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de adaptacion de dominio sobre un modelo pequeno, y como base para aplicaciones educativas o de divulgacion centradas en historia nigeriana. La licencia figura como "other", sin terminos comerciales explicitados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (principal); otros idiomas no evaluados |
| Licencia | other (terminos no especificados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B: un transformer causal denso con atencion por grupos de consultas (GQA) y normalizacion RMSNorm, aunque la model card no detalla la configuracion exacta de capas, cabezas ni dimension oculta. El entrenamiento se realizo en dos fases. La primera consistio en un preentrenamiento continuado sobre un corpus de historia de Nigeria para reforzar el conocimiento terminologico y factual del dominio. La segunda aplico LoRA (Low-Rank Adaptation) sobre el modelo resultante para ajustarlo al formato de pregunta-respuesta, sin actualizar todos los parametros.

El conjunto de ajuste supervisado, Cyber-Maphian/Nigerian-History-Question-Answering-Dataset, contiene 5.175 ejemplos repartidos en 4.657 de entrenamiento, 259 de validacion y 259 de prueba, con tres campos: instruccion, respuesta y categoria tematica. La model card no indica el volumen de tokens del corpus de CPT, la composicion del dataset de preentrenamiento, el rango y alpha de LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre historia de Nigeria: eventos, reinos, figuras historicas, instituciones y desarrollos politicos.
- Formato de instruccion orientado a question answering, gracias al ajuste supervisado con LoRA.
- Generacion de texto libre dentro del dominio historico nigeriano.
- Uso educativo y de divulgacion: explicaciones de contexto historico.
- Capacidades multilingues: no establecidas; el ingles es el unico idioma declarado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente educativo sobre historia de Nigeria: el modelo responde preguntas de estudiantes sobre reinos, eventos y figuras, aprovechando el ajuste especifico de dominio para ofrecer respuestas mas centradas que el modelo base.
- Prototipado de chatbots tematicos: sirve como nucleo de un asistente conversacional de bajo coste para portales de divulgacion historica, dado su reducido tamano y su formato de instruccion.
- Generacion de material didactico: produce borradores de preguntas y respuestas para cuestionarios de historia nigeriana que un docente revisa y valida.
- Investigacion sobre adaptacion de dominio: permite reproducir y estudiar el efecto del CPT mas LoRA sobre un modelo de 0,5B, comparando con el Qwen2.5-0.5B original.
- Filtrado y clasificacion de contenido historico: puede emplearse para etiquetar o resumir textos sobre historia de Nigeria en pipelines de curacion documental, con supervision humana.
- Despliegue en entornos con recursos limitados: al tener menos de 500 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (0,494 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5-0,6 GB; en 4 bits, aproximadamente 0,3-0,4 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM es suficiente; tambien resulta viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual (GTX 1650, RTX 3060, RTX 4090, etc.), asi como en placas integradas con suficiente memoria.
- Opciones de despliegue: transformers con PyTorch, llama.cpp y Ollama tras conversion a GGUF, y vLLM o TGI para servir en produccion (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nigeria_History_Q_and_A_Instruct | 494 M | no disponible | Historia de Nigeria | other | Hugging Face |
| Qwen2.5-0.5B (base) | 494 M | 32.768 tokens (segun documentacion publica de Qwen) | Generalista | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion publica de Qwen) | Generalista con instrucciones | Apache 2.0 (segun Qwen) | Hugging Face |

El modelo se diferencia de sus alternativas por la especializacion de dominio, no por capacidad bruta: al derivar de Qwen2.5-0.5B, su rendimiento general sera inferior al de modelos mas grandes, pero puede superar al base en preguntas especificas de historia nigeriana. Los datos de contexto y licencia del modelo base se citan segun la documentacion publica de Qwen y no han sido verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Puede generar informacion historicamente inexacta o incompleta; el autor recomienda verificar las afirmaciones con fuentes fiables.
- La calidad depende de la cobertura y calidad del corpus de entrenamiento, no documentado en detalle.
- Algunos eventos y relatos historicos son contestados o interpretados de forma diversa; el modelo puede reflejar una unica perspectiva.
- No debe tratarse como referencia historica autoritativa.
- El ingles es el idioma principal; el rendimiento en otros idiomas no esta establecido.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor antes de un uso en produccion.
- Riesgo de alucinacion elevado por el reducido tamano del modelo y el ajuste sobre un dataset pequeno (5.175 ejemplos).
- Sesgos conocidos: no documentados por el autor; el corpus de CPT podria introducir sesgos de seleccion o de perspectiva historica.
- El repositorio tiene un volumen muy bajo de descargas (60) y ninguna validacion externa, por lo que no hay evidencia independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyber-Maphian/Nigeria_History_Q_and_A_Instruct
- Dataset de ajuste supervisado: https://huggingface.co/datasets/Cyber-Maphian/Nigerian-History-Question-Answering-Dataset
- Modelo base (CPT fusionado): https://huggingface.co/Cyber-Maphian/Qwen2.5-0.5B-MERGED-History-of-Nigeria-CPT-Adapter
- Dataset de preentrenamiento continuado: https://huggingface.co/datasets/Cyber-Maphian/History_of_Nigeria
- Modelo original Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
