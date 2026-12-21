# LHCat-AI/Llama-Psychology-3.2B

## Resumen

Llama-Psychology-3.2B es un ajuste fino (fine-tuning) experimental del modelo base meta-llama/Llama-3.2-3B-Instruct, desarrollado por LHCat-AI (狸猫C型AI) y orientado a conversaciones en chino sobre salud mental y psicologia. El modelo se entrena mediante LoRA con el framework Unsloth sobre el dataset LHCat-AI/EmoLLM-PsychologyData-Mod, compuesto por aproximadamente 6.300 ejemplos conversacionales en chino.

Con 3.212.749.888 parametros (unos 3,2B), hereda la arquitectura transformer decoder-only de Llama 3.2 y su ventana de contexto, pero su especializacion es puramente conversacional y de dominio psicologico. Se distribuye en formato GGUF, lo que facilita su ejecucion local con Ollama, llama.cpp, LM Studio o Koboldcpp en hardware de consumo.

El proyecto es relevante como ejemplo de adaptacion de bajo coste de un modelo pequeno a un nicho sensible (apoyo emocional en chino), pero el propio autor advierte de que esta **sin mantenimiento**, no ha sido evaluado sistematicamente y no debe usarse como sustituto de atencion psicologica profesional. Su utilidad practica es, por tanto, experimental o de investigacion, no de produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3.212.749.888 (~3,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Chino (zh) y ingles (en); el ajuste fino se realizo principalmente en chino |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | GGUF |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | LHCat-AI/EmoLLM-PsychologyData-Mod (~6,3k ejemplos) |
| Framework de entrenamiento | Unsloth (LoRA) |
| Tamano del repositorio | 2,0 GB |
| Descargas / likes | 92 descargas, 2 likes |
| Fecha de creacion | 2025-01-08 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,2B parametros con atencion causal estandar y RoPE. Sobre esa base se aplica un ajuste fino supervisado con LoRA usando Unsloth, un framework optimizado para entrenamiento de bajo consumo de memoria. No se emplea mezcla de expertos ni arquitecturas hibridas: es un modelo denso convencional.

Los datos de entrenamiento provienen del dataset EmoLLM-PsychologyData-Mod, con unos 6.300 ejemplos conversacionales en chino centrados en psicologia y apoyo emocional. La model card indica que los hiperparametros originales (numero de epocas, learning rate, longitud de secuencia) se perdieron, por lo que no se pueden reproducir con exactitud. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; tampoco se menciona decodificacion especulativa ni innovaciones de atencion. El autor senala que el modelo no ha recibido entrenamiento especifico de alineacion para contenido de alto riesgo.

## Capacidades

- Generacion de texto conversacional en chino, orientada a dialogos de apoyo emocional y psicologia.
- Comprension y respuesta en ingles, aunque el ajuste fino se hizo principalmente en chino y el rendimiento en otros idiomas no esta verificado.
- Conversacion multi-turno (con las limitaciones propias de un modelo de 3B).
- Estilo empatico y plantillas de respuesta propias de un asistente de apoyo emocional, derivadas del dataset de entrenamiento.
- Capacidad general de generacion de texto heredada del base Llama-3.2-3B-Instruct (redaccion, resumen, respuesta a preguntas), aunque degradada por el ajuste fino de nicho.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Prototipado de chatbots de apoyo emocional en chino: el modelo puede mantener conversaciones multi-turno con un tono empatico predefinido, util para validar flujos de producto antes de invertir en un modelo mayor o en datos propios.
- Investigacion academica sobre ajuste fino de bajo coste: sirve como caso reproducible de LoRA + Unsloth sobre Llama 3.2 3B para estudiar como un dataset pequeno (~6,3k ejemplos) modifica el estilo y el dominio de un modelo base.
- Generacion de respuestas sinteticas para aumento de datos: puede producir turnos de dialogo psicologico en chino que luego se revisan y filtran manualmente para construir datasets mayores.
- Evaluacion de riesgos y seguridad en IA conversacional: permite estudiar como un modelo pequeno sin alineacion especifica responde a consultas sensibles, y disenar conjuntos de prueba de rechazo y derivacion a profesionales.
- Despliegue local en entornos con recursos limitados: al distribuirse en GGUF y caber en GPUs de consumo, puede ejecutarse en portatiles o equipos sin GPU dedicada para demos internas con Ollama o llama.cpp.
- Educacion y formacion en tecnicas de escucha activa: como herramienta de simulacion para practicar formulaciones empaticas en chino, siempre con supervision humana y sin presentarlo como consejo clinico.
- Integracion en pipelines de investigacion sobre sesgos: permite comparar respuestas del modelo ajustado frente al base Llama-3.2-3B-Instruct en temas de salud mental y detectar cambios de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado de forma sistematica ni sometido a evaluaciones de seguridad o humanas, y que metricas genericas como ARC o MMLU tienen una relacion limitada con la calidad del dialogo psicologico.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-2,5 GB en cuantizacion Q4_K_M; aproximadamente 3,5-4 GB en Q8_0; en torno a 6,5-7 GB en FP16 (estimacion basada en los 3,2B parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM (GTX 1660, RTX 3050, RTX 3060, RTX 4060, etc.) usando cuantizaciones GGUF.
- Opciones de despliegue: Ollama (`ollama run hf.co/LHCat-AI/Llama-Psychology-3.2B`), llama.cpp (`llama-cli -hf LHCat-AI/Llama-Psychology-3.2B`), LM Studio, Koboldcpp, Anything LLM y cualquier runtime compatible con GGUF. No se documenta despliegue con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Psychology-3.2B | ~3,2B | No disponible (heredado del base) | Dialogo psicologico en chino | Llama 3.2 Community License | GGUF en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2B | No disponible en esta ficha | Asistente generalista multilingue | Llama 3.2 Community License | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | ~3B | No disponible en esta ficha | Asistente generalista, fuerte en chino | Apache 2.0 (segun el modelo original) | Hugging Face |
| EmoLLM (familia) | Variable | No disponible en esta ficha | Apoyo emocional en chino | Segun variante | Hugging Face |

La comparativa se limita a modelos de la misma escala (~3B) y al mismo nicho de dialogo en chino. Llama-Psychology-3.2B se diferencia del base por el ajuste fino de dominio, pero carece de evaluaciones publicadas que permitan afirmar una mejora medible frente a alternativas como Qwen2.5-3B-Instruct o la propia familia EmoLLM. Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara el proyecto como experimental y **sin mantenimiento**; no habra correcciones ni actualizaciones.
- No es un producto sanitario ni un sustituto de psicologos, psiquiatras o servicios de emergencia.
- No es apto para situaciones de crisis (autolesion, suicidio, abuso, depresion grave): un modelo de 3B puede generar respuestas inexactas, inapropiadas o daninas.
- Riesgo de alucinacion y de invencion de hechos; las salidas no deben tratarse como opinion profesional.
- No ha recibido alineacion especifica para contenido de alto riesgo ni evaluaciones de seguridad.
- En conversaciones largas tiende a olvidar contexto o repetirse, por su tamano reducido.
- El estilo de respuesta puede resultar plantillado o repetitivo debido al dataset de entrenamiento.
- El ajuste fino se hizo en chino; el rendimiento en ingles y otros idiomas no esta verificado.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar la Acceptable Use Policy antes de cualquier despliegue.
- Los hiperparametros de entrenamiento se perdieron, lo que dificulta la reproducibilidad.
- No se recomienda su uso con usuarios reales sin evaluacion propia, pruebas y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/LHCat-AI/Llama-Psychology-3.2B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/LHCat-AI/EmoLLM-PsychologyData-Mod
- Framework Unsloth: https://github.com/unslothai/unsloth
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Acceptable Use Policy: https://www.llama.com/llama3_2/use-policy/
