# Fuwia/kestane-74m

## Resumen
Kestane 74M (identificador Fuwia/kestane-74m) es un modelo de lenguaje de 73,9 millones de parámetros orientado a diálogo breve en turco, publicado por el usuario Fuwia y derivado del modelo base plasmova/Superintelligence-1. El trabajo principal es la ampliación del vocabulario turco y un ajuste fino conversacional realizado según la model card en CPU; se distribuye con licencia Apache 2.0, etiquetas de modelo experimental y soporte declarado para inglés y turco.

Su relevancia no radica en el rendimiento general (el propio autor documenta que el modelo no obtiene puntos en instrucciones ni en razonamiento), sino en dos elementos observables: un tokenizador turco bastante más eficiente que el de modelos mucho mayores, y una mejora medida en respuestas de chat breve frente a alternativas del mismo orden de tamaño como nanochat-turkish, PicoLM-80M-Instruct y SmolLM2-135M-Instruct.

El modelo está pensado para entornos de baja capacidad de cálculo: el repositorio pesa 0,6 GB, existe una versión GGUF y una aplicación de escritorio para Arch Linux que descarga un fichero Q8_0 en el primer arranque. No es un modelo apto para producción generalista; es una pieza experimental y muy pequeña, útil para experimentación en turco y para despliegues en hardware mínimo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal para generación de texto; se distribuye con custom_code en la librería transformers |
| Parametros totales | 73,9 M (según model card; el recuento oficial de Hugging Face figura como no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (la aplicación de escritorio descarga Q8_0); el repositorio incluye safetensors |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
Se trata de un transformer decoder para generación de texto, derivado de plasmova/Superintelligence-1 mediante ampliación del vocabulario turco y posterior entrenamiento adicional y ajuste fino con datos de diálogo. La model card indica que el ajuste se ejecutó en CPU, con el dataset Fuwia/Kestane-Chat-TR como referencia para la parte conversacional. No se detalla el número de tokens de preentrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación técnica más documentada es el tokenizador. Sobre el mismo corpus de 2.588 textos turcos (97.584 palabras, 488 pasajes, 100 mensajes cortos y 2.000 reseñas), Kestane produjo 260.440 tokens, equivalentes a 2,67 tokens por palabra, frente a 346.964 tokens (3,56 tokens/palabra) de Mistral 7B v0.3, 290.905 de DeepSeek V3 (2,98) y 274.907 de Phi-4 14B (2,82). Es decir, codifica un 24,9 % menos de tokens que Mistral 7B v0.3, un 10,5 % menos que DeepSeek V3 y un 5,3 % menos que Phi-4, aunque requiere un 8,7 % más de tokens que Qwen3 32B (2,45). Ejemplo citado en la model card: la palabra turca "bugün" se parte en dos tokens en el modelo base y en uno en Kestane, reduciendo una frase de 14 a 9 tokens. Conviene señalar que el propio autor advierte de que estas cifras solo comparan tokenizadores y no miden calidad de respuesta ni velocidad.

## Capacidades
- Generación de texto breve en turco, orientada a conversación de un solo turno.
- Diálogo conversacional básico con respuestas de reconocimiento emocional en algunos casos (por ejemplo, "Can sıkıcı olmuş" ante un mensaje de frustración).
- Respuestas en inglés: el autor incluye el idioma en las etiquetas, aunque no se documenta evaluación específica en inglés.
- Tokenizador optimizado para turco, con menor número de tokens por palabra que la mayoría de modelos grandes comparados.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- La etiqueta reasoning_lm aparece en los tags de Hugging Face, pero la model card indica explícitamente que en preguntas de seguimiento de instrucciones y de razonamiento el modelo no obtuvo puntuación.
- Los datos de mercado indican 0 descargas y 0 likes en el momento de la consulta, lo que refleja un uso muy reducido.

## Casos de uso
- Prototipado rápido de chatbots de juguete en turco: el modelo cabe en el repositorio de 0,6 GB y se ejecuta en CPU, lo que permite ensayos de conversación sin GPU.
- Validación de tokenizadores turcos: usar el tokenizador publica 260.440 tokens sobre un corpus turco de referencia para comparar antes de entrenar un modelo mayor.
- Aplicación de escritorio offline: la aplicación Kestane para Arch Linux descarga un Q8_0 y funciona sin conexión con el historial de chat almacenado en el dispositivo.
- Investigación sobre modelos truncados para lenguas de baja representación: cuantificar cuánto diálogo básico se conserva al comprimir a 74 M de parámetros.
- Tests de integración de pipelines transformers: como modelo mínimo funciona para probar sharding, cuantización GGUF y plantillas de chat sin consumir recursos.
- Generación de respuestas de simpatía en entornos de juego o demostración: respuestas cortas y genéricas como reconocimiento emocional encajan en ejemplos ilustrativos.
- No es adecuado para atención al cliente automatizada en producción, generación de código, matemáticas, agentes ni cualquier tarea que dependa de instrucciones.

## Benchmarks y rendimiento
Datos publicados por el autor sobre 50 mensajes de un conjunto de 100 preguntas conversacionales, con máximo de 80 tokens nuevos por respuesta y un único evaluador automático:

| Modelo | Parametros | Respuestas relevantes | Naturales y relevantes |
|---|---|---|---|
| Kestane V5 | 73,9 M | 9/50 | 7/50 |
| nanochat-turkish | 75,5 M | 2/50 | 0/50 |
| PicoLM-80M-Instruct | 80,2 M | 0/50 | 0/50 |
| SmolLM2-135M-Instruct | 134,5 M | 0/50 | 0/50 |

En saludos la diferencia se reduce: 3 respuestas correctas de 10 en Kestane frente a 2 de nanochat-turkish. En los 20 mensajes con carga emocional solo 3 respuestas de Kestane se consideraron suficientes. En un subconjunto de 100 preguntas, 12 se respondieron solo con V5, 5 solo con V4 y 7 con ambos. Los resultados provienen de una única evaluación automática con 200 respuestas puntuadas, por lo que tienen alta varianza.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia en GPU: al tratarse de 74 M de parámetros, la memoria de pesos en fp16 ronda los 0,15 GB; en int4 bastante menos. No existen mediciones publicadas de VRAM ni de throughput.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en iGPU con backend llama.cpp.
- Entrenamiento adicional: el autor indica que el ajuste fino se hizo en CPU, lo que confirma que las necesidades de cómputo son mínimas.
- Opciones de despliegue: transformers (con custom_code), GGUF mediante llama.cpp (la aplicación oficial usa Q8_0). No se documenta integración con vLLM ni TGI.
- Aplicación de escritorio: paquete .pkg.tar.zst para Arch Linux, sin firma, que exige CPU x86_64 con SSE4.2.
- Latencia y throughput: no disponibles. Los números de tokens/ palabra del tokenizador no deberían extrapolarse a velocidad.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestane 74M | 73,9 M | no disponible | 9/50 relevantes | Apache 2.0 | safetensors y GGUF, aplicación para Arch Linux |
| nanochat-turkish | 75,5 M | no disponible | 2/50 relevantes | no disponible en la información | Hugging Face |
| PicoLM-80M-Instruct | 80,2 M | no disponible | 0/50 relevantes | no disponible en la información | Hugging Face |
| SmolLM2-135M-Instruct | 134,5 M | no disponible | 0/50 relevantes | no disponible en la información | Hugging Face |

Además, en el estudio de tokenizadores se compara con Turkish GPT-2 Large (1,50 tokens/palabra), Gemma 3/4 y Llama 3.1 8B (en torno a 2,05-2,12) o Qwen3 (2,45), todos ellos muy superiores en tamaño y en calidad de respuesta, por lo que no son alternativas directas en cuanto a recursos.

## Limitaciones y advertencias
- Tamaño muy pequeño: el propio autor reconoce que el modelo no obtuvo puntuación en seguimiento de instrucciones ni en razonamiento.
- Tendencia a respuestas genéricas o irrelevantes: solo 9 de 50 mensajes conversacionales fueron relevantes y 7 de 50 fueron a la vez naturales y relevantes; en mensajes emocionales, solo 3 de 20 respuestas se consideraron suficientes.
- Riesgo alto de alucinación y de respuestas incoherentes en cualquier tarea factual; no validar en producción sin filtros.
- Idiomas: solo turco e inglés declarados; el inglés no está evaluado en la model card.
- Contexto: la longitud de contexto no está publicada, por lo que no conviene diseñar flujos que dependan de ventanas largas.
- Categoría "experimental": el modelo se etiqueta de forma explícita como tal; puede haber cambios o retiradas sin aviso.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de plasmova/Superintelligence-1 conviene revisar las condiciones del modelo base; no se ha confirmado si la licencia se hereda con la misma versión.
- Requisito de hardware específico: la aplicación de escritorio necesita CPU x86_64 con SSE4.2 y el paquete no está firmado, lo que implica riesgos de cadena de suministro.
- Recuento de parámetros oficial de Hugging Face marcado como no verificado; los 73,9 M provienen de la model card.
- El benchmark del autor está generado por un único evaluador automático sobre una muestra reducida (50 mensajes, 200 respuestas), sin intervalos de confianza ni repeticiones, por lo que no debe tomarse como una diferencia robusta.

## Enlaces
- Repositorio principal: https://huggingface.co/Fuwia/kestane-74m
- Versión GGUF: https://huggingface.co/Fuwia/kestane-74m-GGUF
- Modelo base: https://huggingface.co/plasmova/Superintelligence-1
- Modelo base (revisión citada): https://huggingface.co/plasmova/Superintelligence-1/tree/70e467888ffab559bf556237a2fb77a65d3230b5
- Dataset de diálogo: https://huggingface.co/datasets/Fuwia/Kestane-Chat-TR
- Aplicación de escritorio: https://github.com/Fuwia/kestane-app
- Paquete Arch Linux: https://github.com/Fuwia/kestane-app/releases/download/v1.0.0/kestane-1.0.0-1-x86_64.pkg.tar.zst
- Comparativa nanochat-turkish: https://huggingface.co/thealper2/nanochat-turkish/tree/3712aeb99bac566d77605f8f6f4949b5369facce
- Resumen de tokenizadores (CSV): https://huggingface.co/Fuwia/kestane-74m/resolve/main/evaluation/tokenizers/summary.csv?download=true
- Evaluaciones en el repositorio: evaluation/chat/review.jsonl, evaluation/chat/README.md, evaluation/tokenizers/README.md, evaluation/tokenizers/counts.csv, evaluation/tokenizers/compare.py
