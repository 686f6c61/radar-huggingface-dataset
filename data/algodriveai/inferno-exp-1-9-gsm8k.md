# AlgoDriveAI/Inferno-Exp-1.9-GSM8K

## Resumen

Inferno-Exp-1.9-GSM8K es un modelo de lenguaje de 796 millones de parametros desarrollado por AlgoDriveAI, entrenado desde cero como un transformer decoder-only con atencion de consultas agrupadas (GQA). Su proposito es resolver problemas matematicos de primaria del tipo GSM8K mediante razonamiento en lenguaje natural dentro de un bloque de pensamiento, emitiendo la respuesta final en `\boxed{}`. Es un lanzamiento de investigacion, no un asistente generalista.

La relevancia del modelo radica en su experimento de ajuste fino controlado: el mismo checkpoint preentrenado fue ajustado dos veces con el mismo presupuesto (3 epocas, unas 700 actualizaciones, unos 5 minutos en una GPU), cambiando unicamente los objetivos de entrenamiento. Usar trazas de razonamiento largas con etiquetas think escritas por un profesor anadio 23,5 puntos porcentuales frente a ajustar con las soluciones de referencia de GSM8K (44,35% a 67,85%).

Con 2.048 tokens de contexto y licencia Apache 2.0, es un punto de partida pequeno e inspeccionable para estudiar el efecto del SFT con trazas de razonamiento y para experimentos de RL sobre problemas matematicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion de consultas agrupadas (GQA) |
| Parametros totales | 796.099.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

El modelo consta de 32 capas con anchura de 1.280, 20 cabezas de consulta y 4 cabezas KV (agrupacion 5:1), con dimension de cabeza de 64. La capa feed-forward usa SwiGLU con tamano interno de 5.120, la normalizacion es RMSNorm pre-norm con QK-norm sin parametros aplicada despues de RoPE, y las posiciones usan RoPE con base 10.000 en convencion intercalada par/impar. Los embeddings de entrada y la cabeza LM estan atados. El tokenizador es el SentencePiece de Mistral-7B-v0.1, ampliado a 32.064 tokens, con token de fin de documento `<|endoftext|>` (id 32000).

El linaje del modelo es *The Mathematician V1 (GQA)*, preentrenado desde cero y posteriormente ajustado en la linea experimental Inferno. El ajuste fino de la version GSM8K se realizo durante 3 epocas (unas 700 actualizaciones) con aproximadamente 7.200 trazas de razonamiento, sin RL ni verificadores externos. El modelo razona en lenguaje plano dentro de un bloque de pensamiento (etiquetas think) y escribe la respuesta final en `\boxed{}`. No dispone de interprete de codigo, calculadora, verificador ni votacion por mayoria.

## Capacidades

- Generacion de texto y razonamiento paso a paso en lenguaje natural para problemas matematicos de primaria (estilo GSM8K).
- Razonamiento en cadena de pensamiento mediante etiquetas think, con respuesta final delimitada en `\boxed{}`.
- Resolucion de problemas aritmeticos de varios pasos sin herramientas externas.
- Capacidad de seguir un formato de prompt especifico del modelo (zero-shot, sin ejemplos few-shot).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso fuera del dominio matematico: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de pensamiento explicito (etiquetas think); sin vision ni audio.

## Casos de uso

- Investigacion sobre razonamiento en modelos pequenos: permite comparar directamente SFT con trazas de razonamiento frente a SFT con soluciones de referencia, dado que ambas variantes parten del mismo checkpoint y presupuesto de entrenamiento.
- Estudio del efecto de las trazas de razonamiento: el modelo documenta una mejora de 23,5 puntos en GSM8K atribuible unicamente al cambio de objetivos de entrenamiento, lo que lo convierte en un caso controlado para analisis de ablacion.
- Punto de partida para experimentos de RL: su tamano (796M) y contexto (2.048 tokens) permiten iterar rapidamente con tecnicas de refuerzo sobre problemas matematicos en una sola GPU.
- Linea base inspeccionable para GSM8K: al ser un modelo pequeno y de codigo abierto con arquitectura simple, resulta adecuado como referencia reproducible en evaluaciones de matematicas de primaria.
- Analisis de fallos por longitud de generacion: el modelo permite estudiar el fenomeno de soluciones que agotan el limite de tokens (57 de 1.319 problemas), util para disenar estrategias de presupuesto de decodificacion.
- Evaluacion de formatos de respuesta estricta: sirve para probar parsers de `\boxed{}` y metricas de exactitud estricta frente a extraccion flexible en pipelines de evaluacion de matematicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre el conjunto de test completo de GSM8K (1.319 problemas), zero-shot, decodificacion greedy:

| Metrica | SFT con soluciones de referencia | SFT con trazas de razonamiento (este modelo) |
|---|---|---|
| Exactitud estricta (ultimo `\boxed{}` tras etiqueta think de cierre) | 44,35% | 67,85% |
| Flexible (ultimo numero de la salida), diagnostico | 44,35% | 68,23% |
| `extract_answer` propio de GSM8K, diagnostico | 43,44% | 68,08% |
| Sin respuesta estricta encontrada | 4 | 57 |
| Alcanzo el limite de longitud de generacion | 4 | 57 |
| Nunca cerro la etiqueta think | n/a | 41 |

Intervalos de confianza al 95%: 41,7-47,0% para la variante de referencia y 65,3-70,4% para este modelo. De los 57 resultados sin parsear, todos alcanzaron el limite de longitud y 41 seguian dentro del bloque de pensamiento.

Comparativa de contexto publicada por el autor (protocolos distintos; leer como contexto, no como ranking):

| Modelo | Parametros | GSM8K | Configuracion |
|---|---|---|---|
| Inferno-Exp-1.5-GSM8K | 76M | 8,87% | zero-shot, greedy, razonamiento en lenguaje plano, RL ligero |
| MobileLLM-R1-140M-base | 140M | 16,3% | modelo base (paper MobileLLM-R1) |
| Qwen3-0.6B ajustado en GSM8K (SFT comunitario) | 0,6B | 46,3% | SFT en GSM8K; el base obtuvo 21,0% en el mismo setup |
| Qwen3-0.6B, thinking off | 0,6B | 47,5% | 10-shot, greedy (evaluacion comunitaria) |
| Qwen3-0.6B-base | 0,6B | 60,9% | modelo base (paper MobileLLM-R1) |
| MobileLLM-R1-950M-base | 950M | 61,6% | modelo base (paper MobileLLM-R1) |
| Phi-GSM 125M (TinyGSM) | 125M | 63,1% | soluciones en Python ejecutadas por interprete; ajuste con 12,3M de problemas sinteticos (1,8B tokens) |
| Inferno-Exp-1.9-GSM8K | 796M | 67,85% | zero-shot, greedy, razonamiento con etiquetas think en lenguaje plano; ~7,2K trazas, sin RL |
| Phi-1.5 1.3B ajustado en TinyGSM | 1,3B | 68,2% | soluciones en Python ejecutadas por interprete, sin verificador |
| Qwen3-0.6B + GRPO en GSM8K (comunitario) | 0,6B | 70,9% | 10-shot, greedy, tras RL contra el scorer de GSM8K |
| Phi-GSM 1.3B + verificador 1.3B | 2,6B total | 81,5% | soluciones en Python; un verificador elige la mejor de 48 muestras |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 84,8% | modelo matematico dedicado, pre y post-entrenamiento matematico a gran escala |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 796M de parametros, en fp16 el peso ocuparia aproximadamente 1,6 GB, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explicitamente; el autor menciona que el ajuste fino se realizo en una sola GPU en unos 5 minutos, pero no especifica el modelo.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.9-GSM8K | 796M | 2.048 | 67,85% (zero-shot, greedy) | Apache 2.0 | Hugging Face |
| MobileLLM-R1-950M-base | 950M | no disponible | 61,6% | no disponible | Hugging Face (paper MobileLLM-R1) |
| Qwen3-0.6B-base | 0,6B | no disponible | 60,9% | no disponible | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible | 84,8% | no disponible | Hugging Face |

Nota del autor: los modelos Qwen y MobileLLM son modelos de proposito general entrenados con billones de tokens, mientras que Inferno-Exp-1.9-GSM8K esta especializado en GSM8K; igualar sus resultados en esta tarea no implica igualarlos en el resto.

## Limitaciones y advertencias

- Modelo de investigacion, no un asistente general: debil en casi cualquier tarea fuera del formato GSM8K.
- No apto para chat general, preguntas factuales, programacion ni tutoria de estudiantes reales sin comprobar su trabajo.
- Riesgo de alucinacion: el autor desaconseja su uso en cualquier decision que importe.
- Ventana de contexto limitada a 2.048 tokens; 57 de 1.319 problemas agotaron el limite de generacion y 41 no cerraron la etiqueta think.
- Solo ingles.
- Requiere un formato de prompt especifico del modelo; el rendimiento depende de respetarlo.
- Sin herramientas: no hay interprete de codigo, calculadora, verificador ni votacion por mayoria, por lo que los errores aritmeticos no se detectan automaticamente.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara explicitamente que no debe usarse para decisiones relevantes.
- Caveat de produccion: la metrica de 67,85% es declarada por el autor y figura como no verificada en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.9-GSM8K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
