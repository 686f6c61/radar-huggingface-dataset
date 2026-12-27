# aaaccczzz/tiny-talk

## Resumen

tiny-talk-v4-mt2nl3 es un modelo de lenguaje en chino tradicional de aproximadamente 20,4 millones de parámetros (25,6 millones según los metadatos del Hub), desarrollado por el usuario aaaccczzz. Se trata de un transformer pequeño entrenado íntegramente desde cero, sin reutilizar pesos preentrenados externos, y su rasgo diferencial es seguir un esquema de dos fases: un preentrenamiento completo a nivel de token sobre texto chino (260,9 millones de tokens) seguido de una SFT en tres etapas (un turno, multiturno con cierre de bucles de herramientas y escritura con saltos de línea).

El modelo está pensado para conversación en chino tradicional, memoria conversacional entre turnos, generación de textos de varios cientos de caracteres con párrafos y emisión de llamadas a herramientas en formato JSON estructurado para siete categorías (weather, calculator, time, search, reminder, translate, unit). No está orientado a matemáticas, razonamiento lógico, conocimiento factual preciso, inglés ni código.

Su relevancia práctica reside en que todo el ciclo de entrenamiento se ejecutó en portátil con una única RTX 4050 Laptop de 6 GB y 16 GB de RAM, y se publica también en Q8_0 GGUF ejecutable con llama.cpp, lo que lo convierte en un caso reproducible de modelo conversacional mínimo con tool calling, útil para prototipar agentes ligeros en local o para estudiar el impacto del preentrenamiento en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (TinyLMv2), 7 capas, pre-norm RMSNorm, RoPE, SwiGLU MLP, embedding y lm_head atados |
| Parámetros totales | 20.428.800 (model card); 25.597.376 en metadatos del Hub |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | Q8_0 (GGUF); pesos PyTorch en fp32 |
| Idiomas soportados | Chino tradicional (zh); sin soporte declarado de inglés ni otros |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch, 78,2 MiB) y `.gguf` (Q8_0, 26,2 MiB / 27,4 MB) |

Detalles arquitectónicos: d_model 448, 8 cabezas de atención con head_dim 56, MLP SwiGLU con hidden 1024, vocabulario de 11.537 tokens, RiPE base 10000, epsilon de RMSNormalización 1e-6 y red sin sesgos. El tokenizador es propio, de tipo coincidencia voraz de la cadena más larga (4 símbolos especiales + 5.533 tokens simples + 6.000 tokens multi-carácter), no BPE ni SentencePiece; en GGUF se declara como tokenizador de tipo RWKV por compartir ese comportamiento de coincidencia voraz, con ids idénticos a la versión PyTorch.

Formato de conversación: `<|USER|>pregunta<|ASSISTANT|>respuesta<|END|>`. Formato de llamada a herramienta: `<|TOOL|>{"name": "calculator", "arguments": {"expression": "234+567"}}`, tras lo cual el modelo detiene la generación y el cliente ejecuta y devuelve el resultado.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico de 7 bloques, con normalización previa RMSNorm, atención multi-cabeza causal con RoPE (sin parámetros posicionales aprendidos), MLP SwiGLU y sin sesgos en toda la red. El embedding de tokens está atado a la matriz de salida lm_head, lo que explica la diferencia entre los parámetros calculados en la card (20,4 M) y el contaje del Hub (25,6 M), presumiblemente por contar proyectos intermedios.

El entrenamiento se organizó en cuatro fases. La fase P0 es un preentrenamiento de modelo de lenguaje sobre todos los tokens, con 1.159.899 documentos de `pretrain_t2t_mini.jsonl` (dataset minimind) convertidos de simplificado a tradicional con OpenCC `s2twp` y alineados al vocabulario, totalizando 260,9 millones de tokens durante 1 época y 63.640 pasos (loss de 9,43 a 2,62). Sobre esa base se aplicó P1 de SFT de un turno con 162.316 diálogos procedentes de tw-instruct (94.548), alpaca chino-traditional (31.962), corpus propios tempranos (18.937), respuestas R1 en tradonal sin segmento de razonamiento (11.085), plantillas propias de llamada a herramientas (4.500) y datos de identidad (1.284). P2, multiturno, añadió 66.500 ejemplos: 22.000 conversaciones reales multi-turno, 8.000 plantillas de cierre de bucles de herramientas, 4.500 ejemplos sintéticos de memoria/reescritura y 32.000 de replay de un turno para evitar olvido. P3, de 67.181 ejemplos, reforzó la escritura con saltos de línea codificados como `\n` literal.

El total ingerido es de aproximadamente 363 millones de tokens en 93.140 pasos, es decir, unas 17,8 tokens por parámetro. El loss se calcula solo sobre los segmentos de ASSISTANT en SFT y sobre todos los tokens en P0. Como referencia interna, la misma arquitectura sin preentrenamiento alcanza una val loss de 3,0057 frente a 2,5524 con P0, y la pérdida de validación tras P1 fue de 2,5524. No se menciona RLHF, DPO ni ningún tipo de alineación por preferencias.

## Capacidades

- Generación de texto conversacional en chino tradicional con el formato de marcadores `<|USER|>`, `<|ASSISTANT|>` y `<|END|>`.
- Memoria entre turnos: ejemplos de la card muestran recuperación de datos declarados por el usuario en mensajes previos (por ejemplo, preferencias).
- Llamada a herramientas (tool calling) en JSON con siete herramientas predefinidas: weather, calculator, time, search, reminder, translate y unit.
- Cierre de bucles de herramientas: dado el resultado devuelto por el cliente en un turno posterior, el modelo lo incorpora y responde de forma coherente.
- Escritura de textos largos: la card muestra composiciones de varios párrafos con saltos de línea reales restaurados tras la generación.
- Salida de poesía con saltos de línea explícitos.
- Reconocimiento de identidad propia ("soy tiny talk, desarrollado por acz").
- No soporta: razonamiento matemático, lógica, conocimiento factual preciso, inglés, código, visión, audio, agentes multi-paso autónomos ni modos de pensamiento (no hay etiquetas think en el modelo).

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio o móviles con presupuesto de memoria mínimo: con 25 M de parámetros y contexto de 2.048 tokens cabe en CPU y en cualquier GPU básica, y permite mantener diálogos multi-turno con el formato de marcadores documentado.
- Prototipado de agentes con tool calling en local: el modelo emite JSON válido con nombre y argumentos para siete herramientas, lo que permite construir un bucle de ejecución determinista en el cliente (por ejemplo, calculadora o recordatorios) sin depender de APIs externas.
- Enseñanza y estudio de pipelines de entrenamiento: al publicarse todas las fases con conteos de pasos, tokens, hiperparámetros de arquitectura y la comparación con y sin preentrenamiento, sirve como caso de laboratorio reproducible para comprender el efecto de la P0 en modelos diminutos.
- Generación de textos cortos en chino tradicional con estructura de párrafos: la fase P3 enseña saltos de línea, útil para redactar descripciones de productos, correos breves o resúmenes de pocos cientos de caracteres.
- Pruebas de inferencia con llama.cpp / LM Studio / Ollama en portátiles o equipos sin GPU dedicada: el GGUF Q8_0 de 26 MiB con throughput declarado de 260–400 tokens/s en una RTX 4050 Laptop permite validar integraciones de tokenizador y formato de chat a bajo coste.
- Ejercicio de seguridad y evaluación de limitaciones: la propia card documenta fallos concretos (alucinación de alturas, evasión con preguntas de vuelta, errores de copia de slots), lo que lo convierte en un caso práctico para diseñar pruebas de regresión en modelos pequeños.
- Generación de plantillas de llamada a herramientas para entrenar modelos mayores: sus salidas JSON se pueden usar como semillas para un dataset sintético de tool calling en chino tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta métricas internas: val loss de 2,5524 en P1, pérdida final de P0 de 2,62 (partiendo de 9,43), una tasa 5/6 en un conjunto interno fijo de preguntas multi-turno (memoria, cadena de identidad, cierre de bucle de herramientas) y una consistencia top-1 del 100 % entre los logits del GGUF Q8_0 y la versión PyTorch. No hay datos de MMLU, HumanEval, GSM8K ni de ningún benchmark público.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los 20,4 millones de parámetros; aproximadamente 26 MiB de pesos en Q8_0 más los buffers de contexto (K/V para 2.048 tokens con 7 capas, 8 cabezas de 56 dimensiones, es una fracción de MB).
- GPU recomendadas: cualquier GPU con más de 1 GB, incluida la RTX 4050 Laptop 6 GB usada para entrenar. En CPU funciona con holgura.
- Cabe en GPU de consumo: sí, en prácticamente todas (GTX 1050, RTX 3050, RTX 4090, Apple Silicon, etc.).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio y Ollama con el GGUF Q8_0; PyTorch para la versión `.pt`; el Hub lo marca como `endpoints_compatible`.
- Rendimiento declarado: 260–400 tokens/s en la RTX 4050 Laptop del autor (CPU/GPU), según la card. No se especifican cifras de latencia con los parámetros exactos de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|---|
| tiny-talk-v4-mt2nl3 | ~20,4 M (25,6 M en Hub) | 2.048 | Chino tradicional | No disponible | Hugging Face, GGUF | val loss 2,5524; 260–400 tok/s en RTX 4050 Laptop |
| MiniMind (referencia de dataset) | Varios tamaños | No disponible | Chino | No disponible | Hugging Face (datasets) | No disponible |
| Alpaca GPT-4 chino tradicional (dataset usado) | No aplica (dataset) | No disponible | Chino | No disponible | Hugging Face | No disponible |
| Modelos 《tiny》 tipo Qwen/TinyLlama | 1.000 M–1.100 M | 2.048–4.096 | Multilingüe | Apache-2.0 en algunos casos | Hugging Face | No disponible en esta ficha |

La comparativa de rendimiento entre modelos no está disponible. Solo se puede establecer la diferencia de escala y propósito: tiny-talk es un orden de magnitud más pequeño que modelos tipo TinyLlama o Qwen 0,5–1 B, por lo que su rendimiento en conocimiento factual y razonamiento es previsiblemente inferior, mientras que su huella de memoria y sus requisitos de entrenamiento son también mucho menores.

## Limitaciones y advertencias

- **Conocimiento factual muy limitado**: la propia card muestra un error grave en una pregunta elemental (afirma una altitud de 240 m para el monte Yu, frente a los 3.952 m reales).
- **Riesgo elevado de alucinación**: al ser un modelo de 20 M entrenado con 260 M de tokens de preentrenamiento, no tiene memoria factual robusta; cualquier dato verificable debe contrastarse.
- **Idioma único**: solo chino tradicional; no se garantiza coherencia en inglés ni en chino simplificado.
- **Sin capacidades de código ni matemáticas**: las operaciones aritméticas se delegan a la herramienta calculator; el modelo no calcula por sí mismo.
- **Errores de copia de slots**: en las llamadas a herramientas puede introducir caracteres erróneos en los argumentos (por ejemplo, «動向» → «動報»), por lo que el cliente debe validar el JSON.
- **Contexto corto (2.048 tokens)**: no es adecuado para documentos largos ni conversaciones muy extensas.
- **Comportamiento evasivo**: ante peticiones que no sabe resolver puede responder con una pregunta en lugar de dar una respuesta directa.
- **Licencia no disponible**: no se ha publicado el tipo de licencia, lo que impide confirmar el uso comercial; antes de integrarlo en producción hay que consultar al autor.
- **Tokenizer no estándar**: el uso de coincidencia voraz declarada como tipo RWKV en GGUF puede provocar diferencias con otras herramientas que asuman BPE; conviene probar el tokenizador en el cliente.
- **Sin modo de razonamiento ni etiquetas think**: no dispone de mecanismos de cadena de pensamiento explícitos.
- **Escala muy reducida**: cambios ligeros de plantilla de prompt o de temperatura pueden alterar la calidad de forma notable; los ejemplos de la card indican temperatura 0,65.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaccczzz/tiny-talk
- Dataset `jingyaogong/minimind_dataset`: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Dataset `minyichen/tw-instruct-500k-cleaned`: https://huggingface.co/datasets/minyichen/tw-instruct-500k-cleaned
- Dataset `erhwenkuo/alpaca-data-gpt4-chinese-zhtw`: https://huggingface.co/datasets/erhwenkuo/alpaca-data-gpt4-chinese-zhtw
- Dataset `benchang1110/multiturn_chat_0.8m-chinese-zhtw`: https://huggingface.co/datasets/benchang1110/multiturn_chat_0.8m-chinese-zhtw
- llama.cpp (despliegue GGUF): https://github.com/ggerganov/llama.cpp
