# 11-47/Qwen3-0.6B-Sushi-OpenR1-SLERP

## Resumen

Qwen3-0.6B-Sushi-OpenR1-SLERP es un modelo de lenguaje de 596 millones de parámetros (~0,6B) obtenido mediante la fusión SLERP (spherical linear interpolation) con un factor t=0,5 de dos modelos derivados de Qwen3-0.6B: por un lado, kazako5er/Qwen3-0.6B-Sushi-Code-Expert, especializado en código y entrenado con SFT y GRPO sobre datasets como rStar-Coder y OpenCodeReasoning; por otro, 90dkn0ws/OpenR1-Distill-0.6B, una destilación del pipeline OpenR1 orientada a razonamiento matemático y de competición. El autor de la ficha es el usuario 11-47.

El objetivo declarado es combinar las capacidades de generación de código del primer modelo con las habilidades de razonamiento del segundo en un único checkpoint compacto. La técnica de fusión SLERP interpola esféricamente los pesos de ambos modelos en lugar de promediarlos linealmente, lo que suele preservar mejor la geometría del espacio de parámetros y reduce la degradación de capacidades al mezclar especializaciones distintas.

Es relevante en el ecosistema por su tamaño reducido (1,2 GB en safetensors), que permite ejecución en hardware de consumo, y por su enfoque de "destilación + fusión" para obtener un modelo de razonamiento y código sin coste de entrenamiento adicional. No obstante, la información publicada por el autor es mínima: no se documentan benchmarks, licencia ni idiomas soportados más allá de la etiqueta `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (único idioma declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Se aplica SLERP con t=0,5 entre kazako5er/Qwen3-0.6B-Sushi-Code-Expert y 90dkn0ws/OpenR1-Distill-0.6B, ambos a su vez derivados de Qwen3-0.6B (transformer decoder-only denso con atención causal estándar, sin capas MoE). El checkpoint resultante conserva la arquitectura y el tokenizador del Qwen3-0.6B original, por lo que es cargable directamente con `transformers`.

El primer componente, Sushi-Code-Expert, se entrenó según sus etiquetas con SFT y GRPO (TRL) sobre datasets de código y razonamiento: microsoft/rStar-Coder, open-r1/codeforces-cots, nvidia/OpenCodeReasoning y open-r1/Mixture-of-Thoughts. El segundo, OpenR1-Distill-0.6B, es una destilación del proyecto OpenR1 orientada a cadenas de razonamiento. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO en la etapa de fusión (la fusión en sí no entrena). La innovación técnica destacable es el uso de SLERP como método de merge para preservar la geometría de los pesos al combinar dos especializaciones.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Generación y razonamiento sobre código, heredado del componente Sushi-Code-Expert y sus datasets de entrenamiento (rStar-Coder, OpenCodeReasoning).
- Razonamiento matemático y de competición, heredado del componente OpenR1-Distill y de codeforces-cots.
- Razonamiento multi-paso mediante cadenas de pensamiento (el modelo base OpenR1-Distill se entrena con trazas de razonamiento; la model card no detalla el formato exacto de etiquetas think).
- Compatible con text-generation-inference y endpoints compatibles (según tags).
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente: no documentadas.
- Capacidades multilingües: no documentadas; solo se declara inglés.
- Visión o audio: no soportado (modelo de texto).

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar fragmentos de código en inglés dentro de editores o IDE, aprovechando su especialización en código y su reducido tamaño para ejecutarse en un portátil con GPU de consumo.
- Resolución de problemas de programación competitiva: adecuado para generar soluciones razonadas a problemas tipo Codeforces, gracias a la fusión con el componente entrenado sobre codeforces-cots.
- Explicación de algoritmos paso a paso: su herencia de razonamiento multi-paso permite desglosar la lógica de un algoritmo o depurar un error mostrando el razonamiento intermedio.
- Prototipado rápido de pipelines de razonamiento: al ser un checkpoint de 0,6B, sirve como banco de pruebas barato para validar prompts de chain-of-thought antes de escalar a modelos mayores.
- Generación de tests unitarios y documentación técnica: puede redactar docstrings y casos de prueba a partir de funciones dadas, en un contexto de CI/CD ligero.
- Filtrado y clasificación de código en pipelines de datos: por su bajo coste de inferencia, puede usarse para etiquetar o puntuar fragmentos de código en lotes grandes.
- Educación y experimentación académica: útil para estudiar el efecto de técnicas de merge (SLERP) sobre modelos pequeños sin requerir clústeres de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas, y no se dispone de evaluaciones independientes del checkpoint fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en fp16/bf16 (596M parámetros); ~0,6-0,7 GB en cuantización de 8 bits; ~0,35-0,4 GB en 4 bits (estimación teórica, no validada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo), text-generation-inference (declarado en tags y endpoints_compatible), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada por el autor).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera throughput alto en una sola GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Sushi-OpenR1-SLERP (este) | ~0,6B | no disponible | Fusión SLERP código + razonamiento | no disponible | Hugging Face, 63 descargas |
| Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | Modelo generalista original | Apache 2.0 (según el modelo original; no confirmado para este derivado) | Hugging Face |
| 90dkn0ws/OpenR1-Distill-0.6B | ~0,6B | no disponible | Destilación de razonamiento | no disponible | Hugging Face |
| kazako5er/Qwen3-0.6B-Sushi-Code-Expert | ~0,6B | no disponible | SFT + GRPO sobre código | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia de los modelos base (Qwen3-0.6B es Apache 2.0, pero los derivados no la confirman).
- Idiomas: solo se declara inglés; el rendimiento en castellano no está validado y probablemente sea limitado.
- Tamaño reducido: con 0,6B de parámetros, la profundidad de razonamiento y la precisión en código complejo son inferiores a modelos de 7B o más; riesgo elevado de alucinación en problemas largos.
- Fusión sin evaluación: no hay benchmarks que confirmen que el merge SLERP mejora a cada componente por separado; puede haber degradación de capacidades tras la interpolación.
- Información escasa: la model card no documenta contexto máximo, formato de prompt, ni datos de entrenamiento detallados, lo que dificulta su uso en producción.
- Riesgo de sesgos: no evaluados por el autor; al heredar de Qwen3 y de datasets de código y competición, puede reproducir sesgos presentes en esos corpus.
- Sin garantías de soporte: modelo con 0 descargas iniciales y 0 likes; no hay comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/Qwen3-0.6B-Sushi-OpenR1-SLERP
- Modelo base 1: https://huggingface.co/kazako5er/Qwen3-0.6B-Sushi-Code-Expert
- Modelo base 2: https://huggingface.co/90dkn0ws/OpenR1-Distill-0.6B
- Dataset rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset codeforces-cots: https://huggingface.co/datasets/open-r1/codeforces-cots
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
