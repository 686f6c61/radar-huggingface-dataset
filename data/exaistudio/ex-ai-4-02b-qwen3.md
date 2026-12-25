# EXAiStudio/EX-AI-4.02B-Qwen3

## Resumen

EX-AI-4.02B-Qwen3 es un ajuste fino mediante LoRA del modelo Qwen3 4B Instruct (Qwen/Qwen3-4B-Instruct-2507), desarrollado por EXAiStudio con datos propietarios elaborados por N.T AI. El objetivo declarado del ajuste es triple: mejorar la capacidad de seguir instrucciones, reducir la tendencia a la alucinacion y adoptar un tono mas directo en las respuestas. El modelo se distribuye unicamente en formato GGUF y en una unica cuantizacion (Q4_K_M), lo que facilita su despliegue local y offline en herramientas como Ollama, llama.cpp o LM Studio.

El modelo conserva la arquitectura y la ventana de contexto del modelo base: un transformer decoder-only de 36 capas con GQA, 4.022.468.096 parametros (de ahi el "4.02B" del nombre, frente al "4B" comercial) y una longitud de contexto de 262.144 tokens. La licencia Apache 2.0 y el soporte multilingue heredado (con enfasis especial en persa e ingles) lo convierten en una opcion interesante para aplicaciones conversacionales ligeras en entornos con recursos limitados.

Su relevancia actual radica en que ofrece una alternativa de ~4B parametros cuantizada en Q4_K_M (repo de 2,5 GB) que cabe en GPU de consumo, con foco explicito en reducir alucinaciones y en un tono mas directo, aspectos criticos para asistentes en produccion donde la verbosidad o la fabricacion de datos son problematicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3): 36 capas, hidden size 2560, 32 cabezas de atencion, 8 cabezas KV, GQA |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | fa, en, es, zh, ru, ar, fr, tr, de, bn, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 4B Instruct 2507, un transformer causal decoder-only de 36 capas con hidden size de 2560, 32 cabezas de atencion y 8 cabezas KV (Grouped Query Attention), con 4,02B parametros totales. Sobre esta base se aplico un ajuste fino con adaptadores LoRA, no un entrenamiento completo, utilizando un dataset propietario preparado por N.T AI por encargo de EX AI Studio.

El entrenamiento se realizo en una unica NVIDIA GeForce RTX 3060 de 12 GB de VRAM y duro aproximadamente 50 minutos, lo que indica un ajuste ligero y de bajo coste computacional. Los tres objetivos declarados del ajuste son mejorar la adherencia a instrucciones, reducir la tendencia a la alucinacion y producir un tono mas directo. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y comprension general en 12 idiomas (persa, ingles, espanol, chino, ruso, arabe, frances, turco, aleman, bengali, japones y coreano), con enfasis declarado en persa e ingles.
- Seguimiento de instrucciones estructuradas, incluyendo respuesta a preguntas y resumen.
- Generacion y reescritura de contenido en persa con conciencia cultural.
- Asistencia en traduccion y tareas textuales multilingues, sujeto al rendimiento por idioma.
- Tono mas directo y menor tendencia a la alucinacion como resultado del ajuste (objetivo de entrenamiento, no garantia).
- Capacidad conversacional multi-turno heredada del modelo base.
- Despliegue local y offline mediante Ollama, llama.cpp o LM Studio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en persa e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, adecuado para chats con historial extenso o documentos largos adjuntos.
- Generacion y reescritura de contenido en persa: redaccion de articulos, correos o publicaciones con tono directo y conciencia cultural, aprovechando el enfasis del ajuste en este idioma.
- Resumen de documentos extensos: la ventana de contexto de 262.144 tokens permite resumir informes o transcripciones largas sin truncamiento agresivo.
- Traduccion y asistencia multilingue: soporte de 12 idiomas para tareas de traduccion y reescritura, siempre que se valide la calidad en el par de idiomas concreto.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (2,5 GB), puede ejecutarse en portatiles o equipos sin GPU dedicada mediante Ollama o llama.cpp, ideal para entornos con requisitos de privacidad u offline.
- Atencion al cliente automatizada de bajo coste: con un modelo de ~4B y tono directo, es viable para respuestas FAQ y clasificacion de consultas en entornos con presupuesto limitado, complementado con verificacion humana.
- Prototipado rapido de aplicaciones NLP: por su tamano reducido y licencia Apache 2.0, sirve para validar pipelines de generacion de texto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M publicada (repo de 2,5 GB), mas overhead de contexto KV; con 262.144 tokens de contexto el consumo de KV cache puede crecer significativamente y requerir GPUs con mas memoria o tecnicas de compresion/offloading.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para contextos cortos; RTX 3060 12 GB (la misma usada en entrenamiento) o superiores para contextos medios; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), y tambien en CPU via llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/EXAiStudio/...`), llama.cpp, LM Studio; vLLM y TGI no estan confirmados para este repo GGUF concreto.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EX-AI-4.02B-Qwen3 | 4,02B | 262.144 | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA de Qwen3 4B, foco en persa y reduccion de alucinacion |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | 262.144 | Apache 2.0 | safetensors, GGUF | Modelo base original, sin ajuste especifico |
| Qwen3 4B (variantes comunitarias) | ~4B | 262.144 | Apache 2.0 | GGUF | Multiples cuantizaciones (Q4, Q5, Q8) disponibles |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamano similar, contexto menor |

El modelo se posiciona como una variante especializada del Qwen3 4B con enfasis en persa y en reduccion de alucinaciones, pero con una oferta de cuantizaciones mas limitada (solo Q4_K_M) frente al modelo base y a otras variantes comunitarias.

## Limitaciones y advertencias

- La reduccion de alucinaciones es un objetivo de entrenamiento, no una garantia: el propio autor advierte de que el modelo no esta libre de alucinaciones y que las respuestas no son necesariamente correctas.
- No debe usarse para matematica avanzada o computacion simbolica sin verificacion adicional.
- No apto para consejo medico, legal, financiero o psicologico sin validacion profesional.
- No apto para toma de decisiones automatizadas de alto impacto ni sistemas criticos de seguridad.
- No asumir calidad uniforme entre todos los idiomas soportados o heredados; el rendimiento puede variar notablemente por idioma.
- Dataset de entrenamiento propietario y no documentado: no se conoce su composicion ni posibles sesgos.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en safetensors ni cuantizaciones de mayor o menor precision.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base Qwen3 4B Instruct 2507.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-4.02B-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base (referencia en metadatos): https://huggingface.co/Qwen/Qwen3.5-4B
