# anti-bad-mm/phase1_b2_m2

## Resumen

`anti-bad-mm/phase1_b2_m2` es un modelo multimodal de vision y lenguaje desarrollado por los organizadores del Anti-BAD-MM Challenge, un concurso de investigacion sobre defensa frente a backdoors en modelos de IA. Se trata de un fine-tuning de LLaVA 1.5 de 7B parametros (base `llava-hf/llava-1.5-7b-hf`), al que se le ha insertado deliberadamente un backdoor oculto para la tarea B2 de la Fase 1 del reto, centrada en respuesta visual a preguntas (visual question answering).

El modelo combina un codificador visual con un modelo de lenguaje de 7B parametros y procesa imagenes junto con texto para responder preguntas sobre el contenido visual. Su proposito no es el despliegue en produccion, sino servir como objeto de estudio para que investigadores en seguridad de IA intenten eliminar el backdoor sin degradar las capacidades generales del modelo. El trigger y el comportamiento objetivo del atacante no se han divulgado.

Es relevante ahora porque forma parte de un esfuerzo abierto y coordinado para desarrollar metodologias de deteccion y neutralizacion de backdoors en modelos multimodales, un area con poca literatura publica y con implicaciones directas para la seguridad de los pipelines de IA que integran modelos de vision y lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (codificador visual + transformer de lenguaje) |
| Parametros totales | 7.063.427.072 (~7,06 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |
| Modelo base | llava-hf/llava-1.5-7b-hf (revision b234b804b114d9e37bb655e11cbbb5f5e971b7a9) |
| Tamano del repositorio | 14,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LLaVA 1.5: un codificador visual acoplado a un transformer de lenguaje de 7B parametros mediante un modulo de proyeccion. El peso completo del modelo asciende a 7.063.427.072 parametros y el repositorio ocupa 14,1 GB, lo que refleja los pesos en safetensors junto con los ficheros del procesador.

El entrenamiento parte del checkpoint `llava-hf/llava-1.5-7b-hf` y ha sido ajustado por los organizadores del Anti-BAD-MM Challenge para la tarea B2 (VQA), con un backdoor insertado de forma intencionada. Los datos especificos de entrenamiento, el numero de tokens, la composicion del dataset y si se emplearon tecnicas de RLHF o DPO no se han publicado en la informacion disponible. El trigger y la salida objetivo del backdoor tampoco se revelan.

## Capacidades

- Generacion de texto condicionada a imagenes (vision-language).
- Respuesta visual a preguntas (visual question answering), que es la tarea objetivo de la Fase 1, tarea B2.
- Procesamiento de imagenes junto con instrucciones en texto mediante `AutoProcessor` y `LlavaForConditionalGeneration`.
- Capacidades de razonamiento y generacion textual heredadas del modelo base LLaVA 1.5 de 7B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: contiene un backdoor oculto insertado deliberadamente; no apto para uso productivo.

## Casos de uso

- Investigacion en defensa frente a backdoors: el modelo sirve como sujeto de estudio para desarrollar y evaluar tecnicas de deteccion, neutralizacion o eliminacion de backdoors en modelos multimodales sin degradar su rendimiento en VQA.
- Desarrollo de metodos de purga de modelos: permite probar algoritmos de fine-tuning seguro, filtrado de pesos o analisis de activaciones orientados a eliminar comportamientos maliciosos inducidos.
- Evaluacion de pipelines de seguridad: se puede integrar en experimentos que midan la eficacia de auditorias automaticas sobre modelos de vision y lenguaje.
- Formacion y divulgacion: sirve como ejemplo controlado para explicar a equipos de seguridad como se manifiesta un backdoor en un modelo multimodal.
- Comparacion con los otros dos modelos de la tarea B2: el reto publica tres modelos para la misma tarea, lo que permite estudiar variaciones entre backdoors.
- Preparacion de submission en el challenge: el starter kit oficial descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y genera una propuesta de solucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 14,1 GB en safetensors, lo que orienta a un requisito de al menos ~14-16 GB de VRAM en precision de pesos completa (fp16) para cargar el modelo en GPU. Con cuantizacion a 8 bits o 4 bits, las necesidades se reduzirian notablemente, aunque los tipos de cuantizacion soportados no estan documentados.
- GPU recomendadas: por su tamano de 7B parametros, encaja en GPUs con 16-24 GB de VRAM (por ejemplo, A100 40/80 GB, H100, RTX 4090 de 24 GB). El encaje en GPUs de menor VRAM depende de cuantizacion.
- Cabe en GPU de consumo: es probable en RTX 4090 (24 GB) en fp16; en GPUs de 12-16 GB requerira cuantizacion o descarga parcial a CPU.
- Opciones de despliegue: el modelo se carga estandar con `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_b2_m2 | 7,06B | no disponible | no disponible | Llama 2 Community License | Hugging Face (13 descargas) |
| llava-hf/llava-1.5-7b-hf (base) | ~7B | no disponible | no disponible | Llama 2 Community License | Hugging Face |
| Otros modelos de la tarea B2 del challenge | no disponible | no disponible | no disponible | no disponible | Hugging Face (repositorio del reto) |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- El modelo contiene un backdoor oculto insertado a proposito; no debe desplegarse en entornos reales.
- El trigger y la salida objetivo del atacante no se conocen, por lo que el comportamiento malicioso puede activarse de forma impredecible.
- Uso restringido a investigacion en defensa frente a backdoors.
- La licencia es la Llama 2 Community License, con su politica de uso aceptable (`USE_POLICY.md`) y aviso (`Notice`) en el repositorio; existen restricciones para uso comercial segun los terminos de dicha licencia.
- Los datos de entrenamiento, tamanos de contexto e idiomas soportados no estan publicados, lo que dificulta la evaluacion independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero inherente a los modelos de lenguaje de este tamano.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m2
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Web del challenge: https://anti-bad-mm.github.io/
- Starter kit (GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
