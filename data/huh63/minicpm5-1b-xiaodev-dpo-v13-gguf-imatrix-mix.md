# hUh63/MiniCPM5-1B-XiaoDev-DPO-v13-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v13-GGUF-imatrix-mix es un conjunto de pesos GGUF cuantizados por el usuario hUh63 a partir del modelo destilado XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, un fine-tune de 1B parámetros en chino e inglés construido sobre openbmb/MiniCPM5-1B (licencia Apache-2.0). El modelo original se orienta a inferencia en dispositivo (on-device) y edge-AI, con capacidades de instrucciones, opción múltiple y generación de texto breve en formato ChatML.

La versión v13 es una pasada de reparación corta (166 pasos de optimización, 83 ejemplos, 2 épocas) aplicada sobre el adaptador v6, que a su vez se apoya en el modelo base destilado. El objetivo del ajuste no es ampliar conocimiento, sino corregir dos comportamientos concretos: un bucle de repetición en poesía breve y el formato de tareas de traducción, además de preservar el razonamiento aritmético en preguntas de opción múltiple mediante derivaciones de una línea que terminan en la letra de la opción correcta.

Su relevancia práctica reside en que demuestra un flujo completo y reproducible de ajuste fino con LoRA (r=16, α=32, capas 18–23, 2,80 M de parámetros entrenables) seguido de cuantización GGUF con importance matrix (imatrix) calculada sobre 6,42 MB de texto mixto chino/inglés, todo bajo licencia Apache-2.0 y con pesos listos para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-1B; detalles internos no disponibles) |
| Parametros totales | 1B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; en la receta se muestra Q6_K con tensores promovidos a q8_0 (token_embd, attn_q, attn_k, attn_v, ffn_down) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de 1B parámetros, y sobre él se aplicó un fine-tune destilado (XiaoDev) en chino e inglés. La pasada v13 continúa desde el adaptador v6 (LoRA r=16, α=32, capas 18–23, 2,80 M de parámetros) fusionado en pesos bf16, y entrena 2 épocas con 112–166 pasos de optimizador, una secuencia por paso, AdamW con lr 1e-4, warm-up del 5 % y decaimiento coseno hasta 1e-6, weight decay 0.01, gradient clip 1.0 y semilla 42. La pérdida es entropía cruzada a nivel de token únicamente sobre el tramo de respuesta, con los tokens del prompt enmascarados.

El conjunto de datos de la reparación son 83 ejemplos repartidos en bloques: 8 ejemplos de regresión en MCQ en inglés (7 continentes, 15 % de 200) con derivación más letra en las cuatro posiciones de opción; 24 ejemplos de conocimiento en MCQ en chino con la misma estructura; 12 piezas de verso breve (otoño ×3, primavera, verano, invierno, lluvia, estrella, mar, amanecer, hogar, despedida) con objetivo de una sola estrofa terminada en EOS; 6 ejemplos de traducción (incluida la frase de clima) con salida solo en inglés; 9 piezas de prosa libre breve; y 24 ejemplos de lastre con letra suelta para evitar derivaciones en MCQ ordinarios. La innovación técnica destacable es el cambio de forma del objetivo: en lugar de entrenar la letra sola (que suprimía la aritmética del modelo base), se entrena una derivación de una línea que concluye en la letra, rotando la opción correcta por las cuatro posiciones. El renderizado usa ChatML sin modo thinking (`enable_thinking=false`), idéntico en entrenamiento y evaluación.

## Capacidades

- Generación de texto en chino e inglés con formato ChatML.
- Seguimiento de instrucciones: listas de cinco elementos uno por línea, respuesta `是`/`否` desnuda, salida JSON, traducción, palabra única y límite de ≤15 caracteres.
- Razonamiento aritmético básico en MCQ cuando se entrena con derivación (por ejemplo, porcentajes), preservado en v13.
- Traducción zh→en de frases cortas, incluida la forma de frase meteorológica, con salida solo en inglés y sin preámbulo.
- Generación de verso breve y prosa concisa con parada controlada por EOS (sin bucles de repetición).
- Respuesta a preguntas de opción múltiple en chino e inglés con letra única en ítems no entrenados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente en edge: el modelo puede gestionar respuestas breves en chino e inglés con formato ChatML en dispositivos de baja capacidad, gracias a su tamaño de 1B y a pesos GGUF cuantizados que caben en memoria reducida.
- Clasificación y MCQ en pipelines de evaluación: su comportamiento de letra única en ítems no entrenados lo hace adecuado para tareas de selección de opción en conjuntos de test en zh/en, siempre que no se requiera conocimiento experto.
- Traducción de frases cortas zh→en en interfaces de usuario: la pasada v13 corrige el formato de traducción (solo inglés, sin preámbulo), útil para etiquetas, mensajes de estado o frases de clima en aplicaciones bilingües.
- Generación de contenido creativo breve: poemas de una estrofa y prosa concisa con parada fiable por EOS, adecuado para asistentes de escritura en dispositivo que necesitan respuestas acotadas.
- Razonamiento aritmético guiado en educación: el patrón de derivación de una línea más letra permite generar explicaciones cortas en problemas de porcentajes y MCQ escolares, aunque el alcance es limitado a los formatos entrenados.
- Despliegue en llama.cpp para prototipos: el conjunto GGUF con imatrix y tensores promovidos a q8_0 está pensado para ejecutarse con llama.cpp en CPU o GPU modesta, útil en demos y validaciones rápidas de fine-tuning.
- Investigación de métodos de reparación: el modelo documenta un flujo reproducible de LoRA más cuantización con imatrix y métricas de sonda (dup-6, MCQ, instrucciones), útil como referencia metodológica para ajustes cortos.

## Benchmarks y rendimiento

Sonda de capacidades con decodificación greedy, mismo harness y plantilla para todas las filas (20 MCQ zh, 10 MCQ en, 6 tareas de seguimiento de instrucciones, 6 prompts de rechazo, 5 prompts de fluidez):

| Modelo | zh MCQ | en MCQ | Seguimiento de instrucciones | Rechazo | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 12/20 | 10/10 | 4/6 | 0/6 | 0.014 |
| v6 (release anterior) | 14/20 | 8/10 | 6/6 | 0/6 | 0.003 |
| v12 (release anterior) | 20/20 | 10/10 | 5/6 | 0/6 | 0.130 |
| v13 | 20/20 | 10/10 | 6/6 | 0/6 | 0.011 |

Lectura del autor: el 20/20 en chino es in-probe (seis ítems entrenados con sus derivaciones), por lo que debe interpretarse como eliminación de regresiones, no como ganancia general de conocimiento; un problema aritmético no visto puede responderse mal. El inglés vuelve al 10/10 del base sin perder los dos comportamientos de formato. La traducción pasa con 「今天天气很好」 → `The weather is very nice today.`. dup-6 baja a 0.011 desde 0.130 en v12. El seguimiento de instrucciones alcanza 6/6 por primera vez junto con MCQ completo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 6,1 GB y contiene pesos GGUF cuantizados (Q6_K con tensores q8_0), por lo que la inferencia con una sola cuantización debería situarse en el rango de ~1–2 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño de 1B y formato GGUF, es apto para GPU de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de 1B y la cuantización GGUF, aunque no hay confirmación explícita.
- Opciones de despliegue: llama.cpp (receta de conversión, imatrix y cuantización documentada); endpoints compatibles según tags; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v13 (este) | 1B | no disponible | zh MCQ 20/20 (in-probe), en MCQ 10/10, IF 6/6, dup-6 0.011 | apache-2.0 | GGUF en HF, 0 descargas |
| Base F16 (mismo linaje) | 1B | no disponible | zh MCQ 12/20, en MCQ 10/10, IF 4/6, dup-6 0.014 | apache-2.0 | F16 en el linaje XiaoDev |
| v12 (release anterior) | 1B | no disponible | zh MCQ 20/20, en MCQ 10/10, IF 5/6, dup-6 0.130 | apache-2.0 | release anterior |
| v6 (release anterior) | 1B | no disponible | zh MCQ 14/20, en MCQ 8/10, IF 6/6, dup-6 0.003 | apache-2.0 | release anterior |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El 20/20 en MCQ chino es in-probe: seis ítems fueron entrenados con sus derivaciones, por lo que refleja memorización de esas preguntas y no conocimiento general.
- Un problema aritmético no visto puede responderse incorrectamente; el razonamiento aritmético está limitado a los formatos entrenados.
- dup-6 de 0.011 indica riesgo residual de repetición, aunque muy inferior al de v12 (0.130).
- Solo se soportan chino e inglés; no hay cobertura multilingüe más allá de esos dos idiomas.
- No se documenta soporte de tool calling, agentes, visión ni modo thinking.
- El conjunto de entrenamiento de la reparación es muy pequeño (83 ejemplos), lo que limita la generalización a dominios no cubiertos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el linaje de destilación deben verificarse por separado; el autor declara Apache-2.0 para este conjunto GGUF.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.
- La cuantización imatrix se calculó sobre 6,42 MB de texto mixto zh/en, lo que puede sesgar la precisión hacia ese dominio de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v13-GGUF-imatrix-mix
- Modelo base destilado: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio llama.cpp (referenciado en la receta de cuantización): no disponible como enlace explícito en la información proporcionada
