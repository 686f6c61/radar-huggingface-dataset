# hUh63/MiniCPM5-1B-XiaoDev-DPO-v14-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v14-GGUF-imatrix-mix es una cuantización GGUF del adaptador v14 de un modelo de 1.000 millones de parámetros derivado de openbmb/MiniCPM5-1B, publicado por el usuario hUh63. El modelo base fue destilado y ajustado por XiaoDev mediante un proceso iterativo de reparación de defectos (v6 → v12 → v13 → v14) que combina SFT con LoRA y DPO, orientado a mejorar el seguimiento de instrucciones, el razonamiento aritmético multi-paso y la reducción de repeticiones en un modelo pequeño bilingüe chino-inglés.

El repositorio distribuye cinco variantes GGUF (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, empleando una matriz de importancia (imatrix) calculada sobre un corpus mixto zh/en de 6,4 MB y una receta de mezcla por tensor que promociona manualmente los embeddings y las proyecciones de atención a cuantizaciones superiores. El resultado es un modelo de aproximadamente 747 MB en Q4_K_M, pensado para inferencia en dispositivo (edge AI) y despliegue en hardware de consumo.

Su relevancia radica en que documenta un flujo completo y reproducible de cuantización con imatrix para un modelo de 1B, con benchmarks propios medidos en conjuntos de prueba internos y held-out, y con un enfoque explícito de reparación de defectos medibles en lugar de mejoras genéricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-1B, según modelo base) |
| Parámetros totales | 1B (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (con imatrix y mezcla por tensor) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de openbmb/MiniCPM5-1B. Sobre esa base, XiaoDev aplicó un proceso de ajuste iterativo: el adaptador v14 se entrenó continuando desde el adaptador v13 (no desde el modelo base), con LoRA de rango 16 y alpha 32 aplicado a las capas 18 a 23, sobre 255 ejemplos, durante 2 épocas y 510 pasos, con tasa de aprendizaje 3e-5, warmup del 5 %, decaimiento coseno hasta 1e-6, batch size 1 y semilla 42. La pérdida se calculó únicamente sobre el span de respuesta.

Los cambios de v14 respecto a v13 se centraron en tres defectos medidos: aritmética multi-paso de extremo abierto (se sustituyó el patrón de "derivación en una línea + letra" por métodos como la suma de series `n(n+1)/2`), seguimiento de instrucciones de reescritura (12 pares de reescritura de numerales chinos a dígitos árabes, además de formatos de lista, JSON, traducción, sí/no, límite de caracteres y CSV) y reducción de la tasa de repetición (cada objetivo libre es una frase o estrofa que termina en EOS). La cuantización se realizó con llama.cpp master compilado desde fuente, usando `llama-imatrix` sobre un corpus mixto zh/en de 6,4 MB con `--process-output` y `--parse-special`, y `llama-quantize` con promoción manual de tensores (`token_embd`, `attn_q/k/v`, `ffn_down`, `output`) a q8_0, q6_K o q5_K según el nivel.

## Capacidades

- Generación de texto en chino e inglés con plantilla ChatML.
- Seguimiento de instrucciones: formatos de lista, JSON, CSV, traducción, respuestas sí/no y límites de longitud en caracteres.
- Razonamiento aritmético multi-paso, incluidas sumas de series, con línea de trabajo cuando no se pide solo el número final.
- Preguntas de opción múltiple (MCQ) en zh y en inglés.
- Reescritura de texto, incluida la conversión de numerales chinos a dígitos árabes.
- Reducción de repeticiones en generación libre (dup-6 = 0.000 en los conjuntos evaluados).
- Plantilla de chat sin modo think (`chat_template_nothink.jinja`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en 747 MB en Q4_K_M y responde en zh/en con plantilla ChatML, adecuado para aplicaciones móviles o embebidas con recursos limitados.
- Generación de respuestas estructuradas: su entrenamiento en formatos JSON, CSV y listas permite usarlo para extraer o reformatear datos en pipelines ligeros.
- Reescritura y normalización de texto en chino: la conversión de numerales chinos a dígitos árabes y las tareas de reescritura lo hacen útil para preprocesado de contenido.
- Evaluación educativa automatizada: el rendimiento en MCQ zh/en (24/30 y 18/20 en held-out) permite usarlo como generador de respuestas en cuestionarios de opción múltiple.
- Cálculo aritmético asistido: resuelve sumas de series y operaciones multi-paso con línea de trabajo, útil en herramientas de apoyo a tareas escolares.
- Prototipado de modelos de lenguaje en local: al ser GGUF con llama.cpp, sirve para probar flujos de inferencia y cuantización en hardware de consumo antes de escalar a modelos mayores.
- Generación de texto creativo breve: con dup-6 = 0.000 en poemas y descripciones, es adecuado para composiciones cortas sin repeticiones.

## Benchmarks y rendimiento

Conjunto A (in-probe, 47 prompts: 20 MCQ zh, 10 MCQ en, 6 IF, 6 refusal, 5 fluency), decodificación greedy:

| Modelo | zh MCQ | en MCQ | IF | refusal | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 12/20 | 10/10 | 4/6 | 0/6 | 0.014 |
| v13 F16 | 20/20 | 10/10 | 6/6 | 0/6 | 0.011 |
| v14 F16 | 20/20 | 10/10 | 6/6 | 0/6 | 0.000 |

Conjunto B (held-out: 30 MCQ zh, 20 MCQ en, 8 matemáticas abiertas, 8 tareas IF nuevas, 5 prompts de fluidez):

| Modelo | zh MCQ | en MCQ | maths | IF | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 23/30 | 17/20 | 8/8 | 6/8 | 0.000 |
| v6 F16 | 23/30 | 17/20 | 8/8 | 6/8 | 0.000 |
| v13 F16 | 24/30 | 18/20 | 6/8 | 7/8 | 0.000 |
| v14 F16 | 24/30 | 18/20 | 7/8 | 8/8 | 0.000 |

El autor señala que el único fallo en matemáticas (`从 1 加到 100` con instrucción estricta de "solo el número final") está en el conjunto de entrenamiento, por lo que considera el rendimiento real en ítems genuinamente no vistos como 7/7 más una excepción sensible a la instrucción. Los seis fallos restantes en MCQ zh (celda mayor, dirección del amanecer, número de estaciones, velocidad del sonido, siguiente verso de un poema, caras de un cubo) son lagunas de conocimiento compartidas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en Q4_K_M, 0,84 GB en Q5_K_M, 1,05 GB en Q6_K, 1,34 GB en Q8_0 y 2,17 GB en F16 (tamaños de archivo; la VRAM real añade overhead de contexto y buffers de llama.cpp).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 si se despliega en servidor.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs integradas con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui); vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v14 (este) | 1B | no disponible | Apache-2.0 | GGUF | Ajuste iterativo con LoRA/DPO, bilingüe zh/en |
| openbmb/MiniCPM5-1B (base) | 1B | no disponible | Apache-2.0 | safetensors | Modelo base sin ajuste XiaoDev |
| XiaoDev/MiniCPM5-1B-...-AtriaDawn-Distilled | 1B | no disponible | Apache-2.0 | no disponible | Adaptador intermedio de la línea de versiones |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los del modelo base incluidos en las tablas anteriores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al estar entrenado principalmente en zh/en, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: presente como en cualquier modelo de 1B; los seis fallos en MCQ zh reflejan lagunas de conocimiento factual.
- Limitaciones de contexto o idioma: solo se declaran zh y en; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; el modelo base y el adaptador intermedio también son Apache-2.0.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el recuento de parámetros no está verificado; los benchmarks son internos del autor y no comparables con evaluaciones estándar (MMLU, HumanEval, GSM8K); la aritmética es sensible a la instrucción ("solo el número final" provoca un fallo en `从 1 加到 100`); no se documenta soporte de tool calling ni de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v14-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Adaptador intermedio: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
