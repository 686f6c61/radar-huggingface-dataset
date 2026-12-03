# glossia/Rambley-V3-350M-Instruct-SFT

## Resumen

Rambley-V3-350M-Instruct-SFT es un checkpoint de ajuste supervisado (SFT) sobre el modelo base Rambley-V3-350M, desarrollado por el usuario glossia. Se trata de un modelo de lenguaje de 343 millones de parámetros orientado a conversación e instrucciones, entrenado con aproximadamente 1.200 millones de tokens de SFT. El autor lo publica como checkpoint "en bruto" porque, según indica, los procesos de alineamiento posteriores (RL offline y online) resultaron inestables a este tamaño.

El modelo se distribuye bajo licencia CC-BY-SA 4.0 y emplea una plantilla de chat propia con los tokens especiales `<|im_human|>`, `<|im_model|>` e `<|im_end|>`. El repositorio ocupa 0,7 GB y contiene pesos en formato safetensors con código personalizado (`custom_code`), lo que implica que su carga requiere confiar en la implementación del autor.

La relevancia de esta ficha es acotada: se trata de un modelo pequeño, con escasa tracción (49 descargas, 5 likes en el momento de la consulta) y sin benchmarks publicados. Su interés principal es como experimento de SFT a escala reducida y como base para quienes quieran investigar alineamiento en modelos de menos de 500 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no detalla la arquitectura; requiere `custom_code`) |
| Parámetros totales | 343.077.360 |
| Parámetros activos | no aplica (no es MoE, según los datos disponibles) |
| Longitud de contexto | no disponible (la mezcla de datos se denomina `rambley_16k`, lo que sugiere 16K, pero no se confirma) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Rambley-V3-350M. El repositorio etiqueta el modelo con `custom_code`, lo que indica que la implementación no es la estándar de transformers y que el autor proporciona código propio para la definición del modelo. El tamaño de 343 millones de parámetros sitúa al modelo en la categoría de pequeños LLM, comparable en escala a modelos como Qwen2.5-0.5B o SmolLM2-360M, aunque sin datos que permitan confirmar similitudes estructurales.

El entrenamiento consistió en aproximadamente 1.200 millones de tokens de SFT sobre el modelo base. La mezcla de datos incluye SQuAD v2, UltraData-SFT-2605, smoltalk2, no_robots, un dataset propio de conversaciones cotidianas (`glossia/everyday-conversations-mimo-v2.6-flash`), los conjuntos de instrucciones y matemáticas de Tulu-3 (personas instruction following y math grade filtered) y NuminaMath-CoT. No se menciona el uso de RLHF, DPO u otras técnicas de alineamiento; de hecho, el autor afirma explícitamente que los intentos de RL posterior fueron inestables y que publica el checkpoint SFT sin alineamiento adicional.

## Capacidades

- Generación de texto conversacional multi-turno mediante la plantilla de chat propietaria.
- Seguimiento de instrucciones, entrenado sobre mezclas específicas de instruction following (Tulu-3 personas, no_robots, smoltalk2).
- Razonamiento matemático básico, con datos de NuminaMath-CoT en el entrenamiento, aunque los ejemplos publicados muestran errores factuales graves.
- Comprensión lectora y respuesta a preguntas, por la inclusión de SQuAD v2 en la mezcla.
- Análisis de texto creativo (el autor incluye un ejemplo de análisis de una canción).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre SFT a pequeña escala: el checkpoint permite estudiar cómo se comporta un modelo de 343M tras 1.200M de tokens de ajuste supervisado, útil para comparar mezclas de datos y recetas de entrenamiento en entornos con recursos limitados.
- Experimentación con alineamiento: dado que el autor reporta inestabilidad del RL a este tamaño, el modelo sirve como banco de pruebas para investigar por qué las técnicas de RL fallan en modelos pequeños.
- Generación de texto creativo y análisis literario: los ejemplos de la model card muestran capacidad para producir análisis estilísticos extensos, aunque con fiabilidad limitada.
- Prototipado rápido de asistentes conversacionales: su tamaño reducido permite desplegarlo en hardware modesto para pruebas de concepto de interfaces de chat, aceptando la calidad limitada.
- Educación e investigación docente: útil para demostrar de forma tangible las limitaciones de los LLM pequeños (alucinaciones, errores factuales) en cursos de IA.
- Filtrado o clasificación de texto simple: con ajuste adicional, podría adaptarse a tareas de etiquetado, aunque no está entrenado específicamente para ello.
- Generación de datos sintéticos a pequeña escala: puede emplearse para producir borradores de conversaciones que luego se revisen manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección "Benchmarks" con el texto "Todo!", es decir, sin datos.

Los ejemplos cualitativos publicados por el autor muestran un rendimiento deficiente: el modelo define "LLM" como "Automated Language Model" (incorrecto) y ofrece una respuesta filosófica incoherente a "1+1". Esto sugiere una calidad conversacional baja y una propensión alta a la alucinación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,7 GB para los pesos (343M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,35 GB para pesos; en 4 bits, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo.
- Cabe holgadamente en GPU consumer, incluidas tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: al requerir `custom_code`, la carga con vLLM, llama.cpp u Ollama no está garantizada sin conversión previa; el camino más directo es transformers con `trust_remote_code=True`. No se documentan pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| Rambley-V3-350M-Instruct-SFT | 343M | no disponible | CC-BY-SA 4.0 | No | Hugging Face, requiere `custom_code` |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Sí | Hugging Face, transformers estándar |
| SmolLM2-360M-Instruct | 362M | 8.192 tokens | Apache 2.0 | Sí | Hugging Face, transformers estándar |
| Llama-3.2-1B-Instruct | 1.240M | 131.072 tokens | Llama 3.2 Community License | Sí | Hugging Face, transformers estándar |

La comparación se basa en datos públicos de los modelos alternativos; para Rambley-V3 no hay benchmarks ni contexto confirmado. Las alternativas citadas ofrecen licencias más permisivas para uso comercial (Apache 2.0) o ecosistemas de despliegue estándar, frente al `custom_code` y la licencia CC-BY-SA de este modelo.

## Limitaciones y advertencias

- Calidad factual muy baja: los ejemplos publicados contienen errores evidentes (definición incorrecta de "LLM") y respuestas incoherentes, lo que indica un riesgo alto de alucinación.
- Sin alineamiento posterior: el autor declara que el RL fue inestable y publica el checkpoint SFT en bruto, por lo que no hay garantías de comportamiento seguro o útil en producción.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en entornos sensibles.
- Idiomas no documentados: no hay información sobre cobertura multilingüe; probablemente esté sesgado hacia el inglés por la composición de los datasets.
- Contexto no confirmado: aunque la mezcla de datos se llame `rambley_16k`, no se confirma la longitud de contexto real del modelo.
- Sin benchmarks: no es posible evaluar su rendimiento de forma objetiva frente a alternativas.
- Tracción mínima: 49 descargas y 5 likes, sin comunidad ni soporte documentado.
- No apto para producción sin evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V3-350M-Instruct-SFT
- Modelo base: https://huggingface.co/glossia/Rambley-V3-350M
- Mezcla de datos (repositorio lobotomy): https://code.allura.moe/fizz/lobotomy/src/commit/d41cef89c5de7bcbcf1f6f0caaf62a15bff1d4dd/libs/data/lobotomy/data/mixes/rambley_16k/instruct_v1.txt
- Servidor de Discord del autor: https://discord.gg/6acXmq3yx2
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset everyday-conversations-mimo-v2.6-flash: https://huggingface.co/datasets/glossia/everyday-conversations-mimo-v2.6-flash
- Dataset tulu-3-sft-personas-instruction-following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Dataset tulu-3-sft-personas-math-grade-filtered: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math-grade-filtered
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/project-numina/NuminaMath-CoT
