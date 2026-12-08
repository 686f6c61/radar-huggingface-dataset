# cipherxsnier/ocean-blue-blue3

## Resumen

Ocean Blue: Blue-3 es un ajuste fino del modelo Qwen2.5-7B-Instruct desarrollado por el usuario cipherxsnier bajo el paraguas del proyecto Ocean Blue. El modelo se entrena mediante un bucle de destilación y autodestilación: un profesor Qwen2.5-72B-Instruct genera soluciones a problemas evaluados por un corrector automático, y solo las respuestas verificadas se incorporan como datos de entrenamiento. Posteriormente, el propio modelo intenta problemas más difíciles —incluidos 685 que el profesor falló— y se reentrena con sus propias victorias verificadas.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parámetros. El ajuste se aplica mediante LoRA y el resultado final se distribuye en formato safetensors con licencia Apache-2.0. El modelo está orientado a razonamiento y generación de código, con una capa de personalidad entrenada a partir de 304 respuestas del profesor filtradas por un juez.

La relevancia del modelo reside en su metodología: demuestra que un modelo de 7B puede superar a su profesor de 72B en tareas de razonamiento evaluadas automáticamente (53,3% frente a 36,9% en el conjunto held-out). No obstante, se trata de un modelo con escasa tracción (72 descargas, 0 likes) y cuya model card incluye enlaces promocionales a servicios de pago, lo que conviene considerar al evaluar su fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct: 32.768 tokens nativos, extensible a 131.072) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors compatible con GPTQ, AWQ, GGUF y bitsandbytes por conversion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento bajo Qwen License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU. Sobre esta base se aplica un ajuste fino con LoRA en un bucle de tres etapas. En la primera, un profesor Qwen2.5-72B-Instruct responde a problemas evaluados por un corrector automático, generando 803 soluciones verificadas. En la segunda, Blue-3 intenta problemas más difíciles —incluidos 685 que el profesor no resolvió— y se entrena con sus propias victorias verificadas: 731 respuestas conservadas, 132 de ellas sobre problemas que el profesor falló. La etapa de autodestilización solo se mantiene si no degrada el rendimiento en el conjunto de test held-out; la etapa final es la stage2.

La capa de personalidad se entrena con 304 respuestas escritas por el profesor en la voz de Ocean Blue, conservadas únicamente si un juez les otorga 8/10 o más. El autor declara que no se utilizó salida de Claude ni de otros modelos cerrados. La innovación principal es el bucle de verificación por corrector automático, que filtra las lecciones antes de incorporarlas al entrenamiento, evitando aprender de respuestas incorrectas del profesor.

## Capacidades

- Generación de texto conversacional en formato multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento sobre problemas evaluables automáticamente (código, matemáticas, lógica), con mejora sustancial frente al modelo base según los datos del autor.
- Generación de código: el entrenamiento se centra en problemas con solución verificable por corrector.
- Autodestilización: el modelo aprende de sus propios aciertos verificados, lo que refuerza patrones de razonamiento correctos.
- Capa de personalidad entrenada para un tono de voz específico ("Ocean Blue's voice").
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, aunque heredado del modelo base Qwen2.5-7B-Instruct.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no se menciona en la model card.

## Casos de uso

- Resolución de problemas de código con verificación automática: el modelo puede integrarse en pipelines donde un corrector valide las soluciones generadas, aprovechando su entrenamiento específico en problemas code-graded.
- Generación de código en producción: al heredar la arquitectura de Qwen2.5-7B-Instruct, puede desplegarse en asistentes de programación y autocompletado con la ventaja de un ajuste orientado a razonamiento verificado.
- Tutoría de matemáticas y lógica: su entrenamiento en problemas con solución verificable lo hace adecuado para sistemas educativos que necesiten explicaciones paso a paso con alta tasa de acierto.
- Agentes de razonamiento multi-paso: el bucle de autodestilización refuerza la capacidad de intentar problemas difíciles y aprender de los aciertos, útil en agentes que resuelven tareas complejas por etapas.
- Asistente conversacional con personalidad definida: la capa de personalidad entrenada permite desplegarlo en aplicaciones donde se requiera un tono de voz consistente y controlado.
- Evaluación comparativa de metodologías de destilación: investigadores pueden usar el modelo como caso de estudio de autodestilización con verificación automática frente a ajuste fino supervisado convencional.
- Fine-tuning posterior: al ser Apache-2.0 y safetensors, puede servir como base para ajustes específicos de dominio en entornos comerciales.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (evaluados por corrector automático, nunca vistos en entrenamiento):

| Modelo | Held-out | Deep water (más difícil) |
|---|---|---|
| Ancestro Qwen2.5-7B (sin entrenar) | 12,4% | 7,0% |
| Blue-3 tras el profesor | 50,7% | 50,0% |
| Blue-3 tras autodestilización | 53,3% | 49,0% |
| Profesor Qwen2.5-72B | 36,9% | 38,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 15,2 GB (tamaño del repo en safetensors).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 o 8 bits, y en RTX 3060/4060 Ti (12-16 GB) con cuantización 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference, etiquetado en el repo), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Held-out (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-3 | 7,6B | No disponible (heredado 32K) | 53,3% | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (ext. 131.072) | 12,4% (ancestro) | Apache-2.0 | Hugging Face, ampliamente desplegado |
| Qwen2.5-72B-Instruct (profesor) | 72B | 32.768 tokens (ext. 131.072) | 36,9% | Qwen License | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32.768 tokens | No disponible en esta ficha | MIT | Hugging Face |

La comparación con DeepSeek-R1-Distill-Qwen-7B es pertinente por tratarse de otro distill de Qwen2.5-7B orientado a razonamiento, aunque no se dispone de resultados comparables en la misma prueba. Los datos de Blue-3 proceden únicamente del autor y no han sido replicados de forma independiente.

## Limitaciones y advertencias

- Los benchmarks publicados son autoinformados y proceden de un corrector automático propio; no hay verificación independiente.
- El modelo tiene 72 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- La model card incluye enlaces promocionales a servicios de pago (prueba de "agentproof" y piloto de 998 USD), lo que puede afectar a la percepción de neutralidad del material.
- La licencia de los pesos es Apache-2.0, pero los datos de entrenamiento se generaron con Qwen2.5-72B-Instruct bajo Qwen License Agreement; el autor incluye un archivo LICENSE_QWEN_TEACHER que conviene revisar antes de uso comercial.
- Idiomas soportados no especificados: el comportamiento multilingüe puede degradarse respecto al modelo base si el ajuste se centró en un solo idioma.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en dominios no cubiertos por el entrenamiento verificado.
- La capa de personalidad puede introducir sesgos de estilo o tono no deseados en aplicaciones profesionales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El contexto máximo no se especifica en la model card; se asume el del modelo base, pero no está confirmado.
- La fecha de creación (2026-11-22) es posterior a la fecha actual en muchos entornos, lo que sugiere posible error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Prueba de modelo (enlace promocional del autor): https://aioceanblue.com/agentproof/prove/
- Piloto de agente (enlace promocional del autor): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
