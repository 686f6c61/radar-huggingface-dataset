# cipherxsnier/ocean-blue-blue12

## Resumen

Ocean Blue - Blue-12 es un adaptador LoRA sobre Qwen2.5-14B-Instruct publicado por cipherxsnier (Thomas Lee Harvey, aioceanblue.com). Se presenta como la duodécima generación de un bucle de auto-mejora en el que el propio modelo genera respuestas, las verifica y se destila sobre sí mismo. El adaptador parte de Blue-5 como ancestro-profesor y sube el estudiante de 7B a 14B, manteniendo el mismo esquema de destilación.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-14B-Instruct (14.700 millones de parámetros, contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN) y añade un ajuste fino orientado a código, uso de herramientas y conocimiento general. El repositorio pesa 0,6 GB, lo que corresponde únicamente a los pesos del adaptador LoRA, no al modelo completo.

Es relevante como ejemplo de pipeline de auto-destilación con verificación de respuestas (el código se ejecuta contra tests antes de incorporarse al entrenamiento) y como caso de estudio de evaluación con conjuntos congelados y test de signos emparejado. No obstante, la model card incluye enlaces promocionales de verificación de pago y los benchmarks son propios del autor, sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 14.700 millones (modelo base Qwen2.5-14B-Instruct); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (heredado del base) |
| Tipos de cuantizacion | no disponible en el adaptador; el base admite GPTQ, AWQ, GGUF, bitsandbytes (4/8 bits) |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5 soporta 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-14B-Instruct, un transformer decoder-only con atención de múltiples cabeceras con query/key/value bias, RoPE, RMSNorm pre-normalización y SwiGLU en las capas feed-forward. El entrenamiento descrito en la model card es un bucle de auto-mejora: se parte de las respuestas del campeón anterior (Blue-5, basado en un estudiante de 7B), se añade una pasada de profesor y las respuestas propias verificadas del modelo. Solo se incorporan al dataset las respuestas de código que pasan sus tests, de modo que nada sin verificar entra en el entrenamiento.

El ajuste usa una única época sobre datos de código para evitar memorización y selecciona el checkpoint final mediante un "Monte Carlo pick" sobre el conjunto de desarrollo reservado, ganando un weight soup con coeficiente 0,5. El dataset combina conocimiento semilla amplio (ciencia, sentidos, psicología, social, médico) con código, buscando no diluir la capacidad de programación. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card solo menciona destilación y verificación por tests.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen2.5-14B-Instruct.
- Generación de código con verificación contra tests durante el entrenamiento (HumanEval, MBPP, Code Bench v2).
- Uso de herramientas y function calling, reforzado explícitamente (el conjunto "Senses / tool use" sube de 28,1 a 89,6 según el autor).
- Razonamiento multi-paso y resolución de problemas de tipo traza/orden (aunque el propio autor señala un descenso en Ocean Blue bench v1 en estos puzzles).
- Conocimiento en dominios científicos, médicos, psicológicos y sociales, según los conjuntos de evaluación del autor.
- Capacidades multilingües heredadas del base Qwen2.5 (29 idiomas), aunque no verificadas en el adaptador.
- No se documenta modo thinking explícito, visión ni audio.

## Casos de uso

- Asistencia de programación en producción: el adaptador se integra sobre Qwen2.5-14B-Instruct y puede usarse en pipelines de generación de código con tests automáticos, aprovechando que el entrenamiento solo aceptó respuestas que pasaban sus pruebas.
- Agentes con tool calling: la mejora reportada en el conjunto de uso de herramientas (28,1 a 89,6) lo hace adecuado para agentes que invocan APIs y funciones en varios pasos.
- Automatización de tareas de razonamiento estructurado: con 32.768 tokens de contexto nativo puede manejar documentos largos y conversaciones multi-turno con historial extenso.
- Evaluación comparativa de pipelines de auto-mejora: sirve como referencia para investigadores que quieran reproducir o auditar un bucle de destilación con verificación.
- Despliegue en hardware de gama alta con cuantización: al ser un adaptador sobre un base de 14B, puede servirse con vLLM o TGI en una sola GPU de 24-48 GB en FP16 o en 4 bits.
- Prototipado de asistentes de conocimiento general: los conjuntos de ciencia, psicología y social sugieren utilidad en tareas de Q&A divulgativo, siempre con revisión humana.
- Investigación sobre sesgos y alucinación en modelos auto-destilados: el modelo es un caso útil para estudiar cómo la auto-destilación afecta a la calibración.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando Blue-12 con el campeón anterior Blue-5 sobre conjuntos congelados y el mismo harness:

| Test | Blue-5 (anterior) | Blue-12 |
|---|---|---|
| HumanEval | 81,1 | 79,9 |
| MBPP (500) | 62,8 | 71,4 |
| Code Bench v2 (200) | 50,5 | 61,0 |
| MMLU medical (300, solo evaluación) | 75,0 | 81,3 |
| Science (100) | 64,0 | 95,0 |
| Senses / tool use (96) | 28,1 | 89,6 |
| Psychology (100) | 34,0 | 67,0 |
| Social (100) | 59,0 | 92,0 |
| Ocean Blue bench v1 (300) | 54,7 | 45,7 |

El autor reporta un test de signos emparejado agrupado con 181 respuestas correctas más que Blue-5 (p < 0,001). No hay resultados de benchmarks públicos independientes (MMLU completo, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB; el modelo base Qwen2.5-14B-Instruct requiere aproximadamente 28 GB en FP16.
- VRAM estimada para inferencia: ~28-30 GB en FP16, ~8-10 GB en cuantización de 4 bits (solo pesos del base; sumar overhead de contexto y KV cache).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) o RTX 3090 en 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantización de 4 bits y contextos moderados.
- Opciones de despliegue: transformers + PEFT (como indica la model card), vLLM o TGI fusionando el adaptador en el base, llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ocean Blue - Blue-12 | 14,7B (base) + LoRA | 32.768 (131.072 con YaRN) | Apache 2.0 | Adaptador auto-destilado, benchmarks solo del autor |
| Qwen2.5-14B-Instruct | 14,7B | 32.768 (131.072 con YaRN) | Apache 2.0 | Base oficial, benchmarks públicos amplios |
| Qwen2.5-Coder-14B-Instruct | 14,7B | 32.768 (131.072 con YaRN) | Apache 2.0 | Especializado en código, con evaluación independiente |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128.000 | DeepSeek License | MoE, buenos resultados en código |

## Limitaciones y advertencias

- Los benchmarks son propios del autor, con conjuntos pequeños (96-500 preguntas) y sin validación externa; los saltos en "Science" (64 a 95) y "Senses/tool use" (28,1 a 89,6) deben interpretarse con cautela.
- HumanEval baja 1,2 puntos respecto a Blue-5 y Ocean Blue bench v1 cae 9 puntos; el autor reconoce que los puzzles de traza/orden empeoran.
- No se documentan sesgos conocidos ni evaluación de seguridad; el conocimiento médico se limita a un benchmark de conocimiento y no constituye consejo médico.
- Riesgo de alucinación inherente al base Qwen2.5-14B-Instruct y potencialmente amplificado por la auto-destilación sobre respuestas propias.
- Idiomas soportados no documentados en el adaptador; conviene validar el comportamiento multilingüe antes de producción.
- La model card incluye enlaces promocionales a un servicio de pago (piloto de 998 USD) y a una web de verificación; no son parte del modelo y deben tratarse con escepticismo.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del base Qwen2.5-14B-Instruct, cuya licencia también es Apache 2.0; verificar términos del base en despliegues.
- El repositorio solo contiene el adaptador LoRA; es imprescindible descargar el base para usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue12
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Web del autor: https://aioceanblue.com
- Verificación gratuita (según la model card): https://aioceanblue.com/agentproof/prove/
- Piloto de pago (según la model card): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
