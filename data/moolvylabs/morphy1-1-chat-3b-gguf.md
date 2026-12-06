# moolvylabs/Morphy1.1-Chat-3B-GGUF

## Resumen

Morphy1.1-Chat-3B es un modelo de lenguaje conversacional de 3.085.938.688 parámetros (aproximadamente 3,1 mil millones) desarrollado por moolvylabs. Se distribuye en formato GGUF bajo licencia Apache 2.0 y está orientado a tareas de chat general y procesamiento de texto: redacción, edición, traducción, resumen y generación de ideas. El modelo se presenta como una alternativa ligera que puede ejecutarse en hardware modesto, sin necesidad de GPUs de gama alta.

La model card lo describe explícitamente como un modelo de propósito general centrado en conversación y texto, y no en código. Declara soporte para inglés (en) y ruso (ru). El repositorio ocupa 11,6 GB, coherente con múltiples cuantizaciones GGUF de un modelo de ~3B parámetros.

La relevancia del modelo radica en su tamaño reducido y su licencia permisiva, que permiten desplegarlo localmente en entornos con recursos limitados. No obstante, la información publicada es escasa: no se detallan la arquitectura exacta, el contexto máximo, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el formato de pesos; no confirmado en la model card) |
| Parametros totales | 3.085.938.688 (~3,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la model card) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 11,6 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de que se distribuye en formato GGUF, lo que implica pesos cuantizados para inferencia eficiente. El recuento de parámetros (3.085.938.688) corresponde a un modelo denso de aproximadamente 3B, aunque la model card no confirma la familia arquitectónica ni si emplea técnicas como atención lineal o decodificación especulativa.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La model card solo indica que el modelo está "equilibrado para dar respuestas claras y naturales sin relleno innecesario" y que está orientado a conversación y tareas de texto, no a programación. Cualquier dato adicional sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Diálogo natural: mantiene conversaciones multi-turno, comprende el contexto y ofrece respuestas directas.
- Procesamiento de texto: redacción, edición, traducción, resumen y estructuración de información.
- Generación de ideas: brainstorming, esquemas de planes y soluciones creativas.
- Preguntas y respuestas generales: explicación de conceptos cotidianos en términos sencillos.
- Multilingüe limitado: inglés y ruso declarados en la model card.
- No orientado a código: la propia model card indica que está enfocado a conversación y texto, no a programación.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama en un portátil o mini-PC, el modelo puede gestionar chat multi-turno con respuesta rápida gracias a su tamaño de ~3B parámetros y su formato GGUF.
- Redacción y edición de textos: útil para reescribir correos, artículos o documentación, así como para corregir estilo, en inglés o ruso.
- Resumen de documentos: puede condensar informes o actas en entornos con recursos limitados, aunque la longitud de contexto no está documentada y conviene validar el comportamiento en textos largos.
- Traducción en/ruso-inglés: la model card declara ambos idiomas, por lo que encaja en flujos de traducción ligera entre estos pares, con revisión humana.
- Generación de ideas y esquemas: para talleres, lluvia de ideas o borradores de planes, donde la latencia baja y el coste cero de licencia son ventajas.
- Atención al cliente de bajo volumen: como primer nivel de respuesta en un chatbot local con prompts de sistema personalizados mediante un Modelfile, sin depender de APIs externas.
- Prototipado y pruebas de concepto: al ser Apache 2.0 y caber en hardware de consumo, sirve para validar pipelines de inferencia GGUF antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~3B parámetros en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 2 GB y las de 8 bits en torno a 3,5 GB; las cifras exactas dependen de las cuantizaciones incluidas en el repo, no detalladas en la model card.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cabría esperar funcionamiento en GPUs de consumo con 4-8 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con 4 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama (la model card menciona la creación de un Modelfile), y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Morphy1.1-Chat-3B | ~3,1 B | no disponible | Apache 2.0 | GGUF | Enfoque conversacional, en/ru |
| Qwen2.5-3B-Instruct | ~3,1 B | 32 768 tokens (versión base) | Apache 2.0 | safetensors, GGUF | Multilingüe amplio, buen rendimiento en código y matemáticas |
| Llama-3.2-3B-Instruct | ~3,2 B | 131 072 tokens | Llama 3.2 Community License | safetensors, GGUF | Multilingüe, restricciones de licencia para >700 M usuarios |
| Phi-3.5-mini-instruct | ~3,8 B | 131 072 tokens | MIT | safetensors, GGUF | Fuerte en razonamiento y código |

La comparación es orientativa: no hay benchmarks publicados de Morphy1.1 que permitan contrastar calidad. Los datos de contexto de los modelos alternativos provienen de sus model cards respectivas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K u otras pruebas, lo que dificulta evaluar su rendimiento frente a alternativas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible anticipar sesgos de género, culturales o políticos.
- Riesgo de alucinación: como todo modelo generativo de 3B, es propenso a inventar datos, especialmente en preguntas factuales o de actualidad.
- Idiomas limitados: solo se declaran inglés y ruso; el rendimiento en castellano no está garantizado.
- Contexto no documentado: se desconoce la ventana máxima, lo que complica su uso en tareas de contexto largo.
- Sin soporte de código declarado: la model card indica explícitamente que no está orientado a programación.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene conservar los avisos de atribución.
- Madurez: el repositorio tiene pocas descargas (683) y likes (3), por lo que la comunidad y el soporte son reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
