# cipherxsnier/ocean-blue-blue20

## Resumen

Ocean Blue: Blue-20 es un ajuste fino (fine-tune) del modelo Qwen2.5-32B-Instruct publicado por el usuario cipherxsnier bajo el paraguas del proyecto "Ocean Blue". Se trata de un modelo denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) con arquitectura transformer tipo Qwen2, distribuido en formato safetensors y con licencia Apache-2.0 heredada de la línea Qwen2.5. El modelo se presenta como el resultado de un proceso iterativo de destilación y autodestilación (denominado "RSI", por *recursive self-improvement*) sobre un modelo ancestro llamado Blue-12, que a su vez parte del citado Qwen2.5-32B-Instruct.

El problema que pretende resolver es el de mejorar capacidades concretas de código, razonamiento científico y protocolos de herramientas ("senses") mediante un bucle de entrenamiento que combina una fase previa de datos propios (código, ciencia verificada, episodios de herramientas, psicología) con una fase de destilación desde un profesor abierto (Qwen2.5-Coder-32B-Instruct) y una pasada final de autodestilación sobre los problemas que el profesor falló. El autor afirma que el modelo superó a su ancestro en un juez congelado multiobjetivo llamado gate8.

La relevancia actual es limitada pero ilustrativa: se trata de un experimento de destilación iterativa sobre un modelo base conocido, con resultados publicados de forma transparente (aunque con métricas mixtas: mejora en HumanEval y MBPP, retroceso leve en varios conjuntos de código y ciencia). Es útil para investigadores interesados en bucles de autodestilación y en la evaluación por código verificable, más que como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (hereda de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (o adaptacion con LoRA fusionada, segun la politica de entrenamiento citada: `arch.lora_r`, `arch.targets`, con variantes r16-a2-d0.05-attn frente a r32-a2-d0.05-all) sobre Qwen2.5-32B-Instruct. La arquitectura subyacente es la de Qwen2.5: transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa en algunas capas, normalización RMSNorm y activación SwiGLU. No se documentan innovaciones arquitectónicas propias; la contribución es el pipeline de datos y el bucle de entrenamiento.

El entrenamiento se describe en tres fases. Primero, una etapa "pre-knowledge" con datos propios del autor: un stack de código depurado de secretos, lecciones de lectura de código escritas por un intérprete, ciencia verificada por código, episodios de protocolo de herramientas ("senses"), psicología y datos sociales; la mezcla pre-etapa declarada suma 8.055 ejemplos con desglose (`stack: 1500`, `readtrace: 1500`, `science: 2522`, `psych: 754`, `senses: 600`, `social: 500`, entre otros). Segundo, destilación desde Qwen2.5-Coder-32B-Instruct, conservando únicamente respuestas verificadas por código. Tercero, una pasada de autodestilación sobre los problemas que el profesor falló. El autor indica que Claude Opus actuó como coach del proceso pero no generó ejemplos de entrenamiento. La selección del campeón se hizo con un juez congelado pre-registrado (gate8) que aplica una prueba de signos emparejada sobre tareas donde exactamente un modelo acierta.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-32B-Instruct.
- Generación y lectura de código: el modelo se evalúa en Code Bench v1/v2 (100 tareas de lectura y 100 de escritura), HumanEval y MBPP.
- Razonamiento científico verificado por código (conjunto Science de 100 tareas).
- Protocolo de herramientas "senses" (ojos, oídos, nariz, cuerpo, reloj, sexto sentido): episodios de invocación de herramientas con pasos `step:tool` y `step:answer`.
- Razonamiento psicológico y psicoeducación (esquizofrenia, TDAH, función ejecutiva, psiquiatría computacional, muestreo de experiencias, modelo OCEAN).
- Capacidades multilingües: no documentadas explícitamente en la información disponible; se heredan las del modelo base Qwen2.5.
- Soporte de tool calling / function calling: parcialmente evidenciado por los conjuntos "senses" y "step:tool", aunque no se documenta una API formal de function calling.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles (modelo solo texto).

## Casos de uso

- Evaluación de pipelines de destilación: el modelo sirve como caso de estudio reproducible para investigadores que quieran medir el efecto de la autodestilación sobre un base conocido, comparando Blue-12 frente a Blue-20 con el mismo arnés de evaluación.
- Generación de código verificable en entornos de investigación: con un 84,2% en HumanEval y un 75,6% en MBPP, puede usarse para prototipar generación de funciones Python en cuadernos y scripts internos, siempre con verificación por tests.
- Lectura y explicación de código existente: el conjunto Code Bench v2 incluye 100 tareas de lectura, lo que sugiere capacidad para resumir y explicar fragmentos de código en herramientas de documentación automática.
- Asistente de psicoeducación en contextos controlados: el 77% en el conjunto Psychology lo hace adecuado para prototipos de contenido educativo sobre TDAH, esquizofrenia y función ejecutiva, con revisión humana obligatoria.
- Simulación de protocolos de herramientas en agentes: los episodios "senses" (ojos, oídos, reloj, etc.) permiten entrenar y evaluar agentes que invocan herramientas sensoriales simuladas en entornos de investigación.
- Razonamiento científico asistido: con un 94% en el conjunto Science verificado por código, puede apoyar tareas de resolución de problemas de física o matemáticas computacionales en cuadernos Jupyter.
- Base para nuevos fine-tunes: al ser Apache-2.0 y estar en safetensors, se puede reutilizar como punto de partida para ajustes específicos de dominio sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor, con todas las respuestas calificadas por código y el mismo arnés para cada columna:

| Test | Blue-12 (ancestro) | Blue-20 (este modelo) | Profesor Qwen2.5-Coder-32B |
|---|---|---|---|
| Code Bench v2 (200: 100 lectura, 100 escritura) | 61,0% (122/200) | 58,5% (117/200) | no evaluado |
| Code Bench v1 (200) | 54,0% (108/200) | 52,0% (104/200) | no evaluado |
| Ocean Blue Bench v1 (300) | 46,3% (139/300) | 46,0% (138/300) | no evaluado |
| MBPP test (500) | 71,4% (357/500) | 75,6% (378/500) | no evaluado |
| HumanEval (164, prompt+completion estándar) | 79,9% (131/164) | 84,2% (138/164) | no evaluado |
| Science (100) | 95,0% (95/100) | 94,0% (94/100) | no evaluado |
| Senses tool protocol (96) | 89,6% (86/96) | 89,6% (86/96) | no evaluado |
| Psychology (100) | 67,0% (67/100) | 77,0% (77/100) | no evaluado |

Desglose de "senses" por familia en Blue-20: eyes 94%, step:tool 98%, step:answer 81%, ears 100%, nose 81%, clock 88%, body 81%, sixth 94%. Evolución de HumanEval durante el run: 82,3% en la etapa 1, 84,2% final. El juez gate8 reporta una prueba de signos con p = 0,0048 y un margen de 40 frente al umbral requerido de 3, aunque la tabla de conjuntos ganados/perdidos aparece incompleta en la model card (valores "None"). No se han publicado resultados de benchmarks estándar tipo MMLU, GSM8K o MATH en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 65,5 GB solo para pesos (el repositorio ocupa 65,5 GB), más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB.
- Cuantización: no se distribuyen pesos GGUF ni AWQ/GPTQ oficiales; habría que generarlos a partir de los safetensors. En 4 bits (GPTQ/AWQ) cabría en torno a 18-20 GB, lo que permitiría ejecutarlo en una RTX 4090 de 24 GB, aunque con pérdida de calidad no evaluada por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o 2x RTX 4090/3090 en paralelo para FP16. Para cuantizado 4 bits, una sola RTX 4090 o RTX 3090 de 24 GB.
- Consumer GPU: no cabe en FP16 en ninguna GPU de consumo actual; sí en 4 bits en RTX 4090, RTX 3090 o RTX 4080 Super (16 GB) con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp tras convertir a GGUF. No se documenta soporte oficial de Ollama ni de TGI en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-20 | ~32,8 B | no disponible | 84,2% | Apache-2.0 | Hugging Face (cipherxsnier) |
| Qwen2.5-32B-Instruct (base) | ~32,8 B | 131.072 tokens (según model card oficial de Qwen) | no disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| Qwen2.5-Coder-32B-Instruct (profesor) | ~32,8 B | 131.072 tokens (según model card oficial de Qwen) | no disponible en esta ficha | Apache-2.0 (con condiciones Qwen) | Hugging Face (Qwen) |
| Blue-12 (ancestro) | ~32,8 B | no disponible | 79,9% | Apache-2.0 | Hugging Face (cipherxsnier) |

La comparación directa con Qwen2.5-32B-Instruct y Qwen2.5-Coder-32B-Instruct en HumanEval no está disponible en la información proporcionada, por lo que no puede afirmarse que Blue-20 supere a sus referencias originales; solo se confirma que supera a su ancestro Blue-12 en HumanEval (+4,3 puntos) y MBPP (+4,2 puntos), y que retrocede en Code Bench v1/v2 y Science.

## Limitaciones y advertencias

- Resultados mixtos: el modelo empeora frente a su ancestro en Code Bench v1 (-2,0 puntos), Code Bench v2 (-2,5 puntos), Ocean Blue Bench v1 (-0,3 puntos) y Science (-1,0 punto). No es una mejora uniforme.
- El juez gate8 aparece incompleto en la model card (valores "None" en tareas ganadas/perdidas), lo que dificulta verificar la afirmación de que Blue-20 es campeón.
- El modelo se presenta con marketing comercial (enlaces a "proof" de pago y pilotos de 998 USD) que no forma parte de la evaluación técnica y debe tratarse con cautela.
- La model card no documenta sesgos conocidos, riesgos de alucinación ni evaluaciones de seguridad; se heredan los del base Qwen2.5-32B-Instruct, no cuantificados aquí.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto más allá de lo que herede del base.
- Contexto no confirmado para este fine-tune: aunque el base soporta 131.072 tokens, no se garantiza que el ajuste lo preserve.
- La licencia Apache-2.0 aplica a los pesos, pero parte de los datos de entrenamiento fueron generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License; el autor indica "Built with Qwen", lo que puede imponer condiciones adicionales para uso comercial.
- No hay pesos cuantizados oficiales ni garantías de soporte en vLLM, llama.cpp u Ollama; el despliegue en producción requeriría trabajo adicional de conversión y validación.
- El modelo es un experimento de investigación con 387 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni auditorías independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Profesor de destilación: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Prueba de modelo (enlace del autor): https://aioceanblue.com/agentproof/prove/
- Piloto comercial (enlace del autor): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
