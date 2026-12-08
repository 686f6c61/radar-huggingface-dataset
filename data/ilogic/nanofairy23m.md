# ilogic/NanoFairy23M

## Resumen

NanoFairy23M-Instruct es un modelo de lenguaje de 23 millones de parámetros desarrollado por el usuario ilogic como proyecto hobby y de aprendizaje. Se trata de un transformer decoder-only con la arquitectura GPT-2 (`GPT2LMHeadModel`), entrenado desde cero sobre texto web de FineWeb y posteriormente ajustado para mantener conversaciones cortas en un personaje concreto (role-play ligero). Su nombre hace referencia a su función real: no es un asistente de propósito general, sino un modelo de chat con persona.

El modelo resuelve un problema muy acotado: generar respuestas conversacionales casuales en primera persona a partir de una persona definida por el usuario (3-5 frases como "Me llamo Ava. Me encanta el senderismo y tengo un gato llamado Pixel"). Su relevancia es fundamentalmente didáctica: es un ejemplo completo, pequeño y legible de preentrenamiento y ajuste conversacional, ejecutable en CPU y entrenable en una sola GPU T4 en aproximadamente una hora.

Con 23.033.856 parámetros totales (de los cuales unos 12,3 millones corresponden a la tabla de embeddings), 6 capas, 6 cabezas de atención y una anchura de 384, el modelo tiene una ventana de contexto de solo 256 tokens. Está publicado bajo licencia MIT y sus pesos están disponibles en formato safetensors float32 (unos 92 MB), con conversión posible a GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, diseño GPT-2 (`GPT2LMHeadModel`) |
| Parametros totales | 23.033.856 (aproximadamente 12,3 M en la tabla de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (persona, historial y respuesta comparten la ventana) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; conversión a GGUF posible para llama.cpp) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (float32, ~92 MB); conversión a GGUF soportada |
| Capas / cabezas / anchura | 6 / 6 / 384 (tamaño de cabeza 64, anchura MLP 1.536) |
| Vocabulario | 32.000 tokens, BPE byte-level |
| Codificación posicional | Posiciones absolutas aprendidas |
| Otros detalles | Pre-LayerNorm, GELU exacta, embeddings de entrada/salida atados |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con el diseño de GPT-2: 6 capas, 6 cabezas de atención, dimensión de modelo 384 y MLP de 1.536. Usa Pre-LayerNorm, activación GELU exacta, posiciones absolutas aprendidas y embeddings de entrada y salida atados. El vocabulario es un BPE byte-level de 32.000 tokens entrenado sobre el propio corpus de preentrenamiento.

El entrenamiento se dividió en dos etapas. En la primera, el modelo se preentrenó sobre los primeros ~300 millones de tokens del subconjunto `sample-10BT` de FineWeb, con `<|endoftext|>` entre documentos, durante 36.758 pasos de 32 secuencias × 256 tokens (una sola pasada, ~301 M tokens vistos). Se usó AdamW (β = 0,9/0,95), weight decay 0,1 solo en matrices de pesos, clipping de gradiente 1,0, learning rate pico 6e-4 con decaimiento coseno hasta 6e-5, 500 pasos de warmup y sin dropout, en una NVIDIA T4 con precisión mixta float16 durante aproximadamente una hora. En la segunda etapa se ajustó sobre PersonaChat (versión true-cased `bavard/personachat_truecased`), convirtiendo cada respuesta en un ejemplo de entrenamiento (unos 131.000 en total), con enmascaramiento de pérdida únicamente en la respuesta del personaje y el token de fin, 2 épocas, learning rate 1e-4 decaendo a 1e-5, 100 pasos de warmup y dropout 0,1, conservando la mejor versión según validación.

## Capacidades

- Generación de texto conversacional corto en inglés, en estilo casual y en primera persona.
- Role-play ligero: adopta la persona definida en el mensaje de sistema y responde coherentemente con ella.
- Mantenimiento de pequeños datos de contexto (nombre, aficiones, mascotas, personas cercanas) dentro de la ventana de 256 tokens.
- Conversación multi-turno limitada: el historial se puede ir añadiendo como mensajes de asistente, aunque las primeras interacciones se pierden al superar la ventana.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No soporta visión, audio ni modo thinking.
- No está entrenado para seguir instrucciones generales, responder preguntas factuales, escribir código ni resolver matemáticas.
- Multilingüismo: solo inglés; no se declaran otros idiomas.

## Casos de uso

- Prototipado de personajes conversacionales: permite validar rápidamente la mecánica de un chatbot con persona (definición, formato de chat, generación) antes de invertir en modelos mayores, gracias a su bajo coste de ejecución en CPU.
- Docencia y aprendizaje de NLP: sirve como ejemplo completo y reproducible de un pipeline de preentrenamiento más ajuste conversacional, con código, datos y hiperparámetros documentados.
- Pruebas de integración de pipelines de inferencia: al ser un checkpoint GPT-2 estándar, se puede usar para verificar plantillas de chat, conversión a GGUF y despliegue con llama.cpp en entornos de desarrollo.
- Generación de diálogos sintéticos para experimentos: puede producir respuestas breves en personaje para tareas de aumento de datos o pruebas de sistemas de diálogo, siempre con revisión humana.
- Demos educativas y talleres: su tamaño (92 MB en float32) permite distribuirlo y ejecutarlo en portátiles sin GPU, ideal para sesiones formativas.
- Experimentación con formatos de prompt y personas: útil para estudiar cómo distintas descripciones de personaje afectan al estilo de respuesta en un modelo pequeño y controlable.
- Pruebas de robustez y evaluación de modelos pequeños: sirve como línea base para comparar técnicas de ajuste conversacional en presupuestos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la pérdida de validación del preentrenamiento quedó pendiente de rellenar ("[TODO: fill in]") y advierte que, al calcularse sobre el tokenizador propio, no es comparable con cifras de otros tokenizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (pesos de ~92 MB más activaciones y caché KV para 256 tokens); en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria; el entrenamiento original se hizo en una NVIDIA T4. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: `transformers` (con `AutoModelForCausalLM`), llama.cpp (con conversión a GGUF, plantilla de chat con `--jinja` y `--ctx-size 256`), y servidores compatibles con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera latencia muy baja tanto en CPU como en GPU, aunque no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoFairy23M-Instruct | 23,0 M | 256 tokens | Chat con persona (role-play ligero) | MIT | Hugging Face (ilogic/NanoFairy23M) |
| GPT-2 small | 124 M | 1.024 tokens | Generación de texto general | MIT | Hugging Face (openai-community/gpt2) |
| DialoGPT-small | 117 M | 1.024 tokens | Diálogo multi-turno | MIT | Hugging Face (microsoft/DialoGPT-small) |
| TinyStories-1M / 33M | 1 M / 33 M | ~512-2.048 tokens | Generación de cuentos simples | MIT / varias | Hugging Face (roneneldan) |

NanoFairy23M-Instruct es varias veces más pequeño que GPT-2 small o DialoGPT-small, con una ventana de contexto mucho menor (256 frente a 1.024 tokens) y un alcance funcional restringido al chat con persona. Frente a TinyStories, comparte el objetivo de ser un modelo didáctico de bajo coste, pero se orienta a diálogo en personaje en lugar de a narración. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- No es un asistente de propósito general: no responde preguntas factuales, no da consejos (médicos, legales, financieros) y no debe usarse en entornos de seguridad crítica.
- Riesgo alto de alucinación: al ser un modelo de 23 M entrenado con ~300 M tokens, generará afirmaciones incorrectas o incoherentes con frecuencia.
- Ventana de contexto muy reducida (256 tokens): tras pocos turnos hay que descartar los mensajes más antiguos y el personaje olvida información previa.
- Solo inglés; no se declaran capacidades multilingües.
- Sesgos: al entrenarse sobre FineWeb (texto web) y PersonaChat (datos de crowdworkers), puede reproducir sesgos sociales y estereotipos presentes en esos corpus; no se documenta ninguna mitigación.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explícitamente cualquier aplicación en la que una salida incorrecta pueda causar daño.
- El ajuste "Instruct" no implica seguimiento de instrucciones generales, sino únicamente conversación con persona; usarlo fuera de ese formato degrada la calidad.
- La conversión a GGUF requiere un ajuste manual en el conversor de llama.cpp (el hash del pre-tokenizer del vocabulario no se reconoce y hay que forzar la configuración de GPT-2).
- No se han publicado métricas de validación ni benchmarks, lo que impide evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilogic/NanoFairy23M
- Dataset de preentrenamiento FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de ajuste PersonaChat true-cased: https://huggingface.co/datasets/bavard/personachat_truecased
- Paper de PersonaChat (Zhang et al., 2018): https://arxiv.org/abs/1801.07243
- Referencia arXiv 2406.17557 (citada en los tags del modelo): https://arxiv.org/abs/2406.17557
