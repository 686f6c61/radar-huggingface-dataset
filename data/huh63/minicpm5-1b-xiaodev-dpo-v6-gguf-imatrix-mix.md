# hUh63/MiniCPM5-1B-XiaoDev-DPO-v6-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v6-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF publicadas por el usuario hUh63 sobre el modelo base XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, un fine-tune de 1B parámetros derivado de openbmb/MiniCPM5-1B. El autor lo describe como una capa de SFT de formato (v6) que se aplica sobre el modelo destilado en chino e inglés, con licencia Apache-2.0.

El problema que aborda es concreto: el modelo base responde ciertas instrucciones con la forma incorrecta (listas multilínea que colapsan en una sola línea separada por comas, preguntas de sí/no que devuelven una frase en lugar de un "是"/"否" escueto). El autor indica que las rondas previas de DPO (v2–v5) no corrigieron ese comportamiento, por lo que v6 cambia a un SFT supervisado con objetivos de cadena exacta. El resultado es un modelo pequeño orientado a dispositivos de borde y ejecución en local con llama.cpp, con cuantizaciones desde 620 MB (Q3_K_M) hasta Q6_K, generadas con matriz de importancia (imatrix) mixta zh/en.

Su relevancia radica en el enfoque metodológico documentado: el autor reporta que el número de pasos de optimización, y no los datos, era la restricción limitante, y publica la receta completa de cuantización con promoción selectiva de tensores por regla.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de openbmb/MiniCPM5-1B); detalles internos no disponibles |
| Parametros totales | 1B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la receta de calibración usa chunks de 512 tokens, pero no se especifica el contexto nativo) |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (con promoción por tensor a q4_K/q5_K/q6_K/q8_0) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversión desde safetensors/bf16 mediante convert_hf_to_gguf.py) |

## Arquitectura y entrenamiento

El modelo base es un destilado de 1B parámetros sobre openbmb/MiniCPM5-1B, orientado a chino e inglés. La capa v6 se entrenó mediante LoRA con rango 16 y alpha 32 sobre las capas 18–23 (2,80 M parámetros entrenables), con el modelo base congelado, pesos en bf16 y adaptadores en fp32. Los adaptadores se fusionaron en los pesos base antes de la conversión a GGUF, con una delta máxima de parámetro de 2,4e-4 en bf16.

El entrenamiento consistió en 1 época y 393 pasos de optimizador, una secuencia por paso, AdamW con learning rate 1e-4, warm-up lineal del 5 % y decaimiento coseno hasta 1e-6, weight decay 0,01, gradient clipping 1,0 y semilla 42. La pérdida es entropía cruzada a nivel de token únicamente sobre el tramo de respuesta (los tokens del prompt se enmascaran con -100). El dataset tiene 393 ejemplos (44 reservados para evaluación), repartidos en familias como `five_lines` (171), `zh_mc` (122), `yesno` (40), `numbered` (38), `json` (12), `translate` (12), `single_word` (12), `short15` (10), `en_mc` (12) y `chat` (8). Se usa plantilla ChatML sin modo de razonamiento (`enable_thinking=false`), con el mismo renderizado en entrenamiento y evaluación.

Como innovación destacable, el autor documenta que un primer intento con lr 2e-5 y acumulación de gradiente de 4 secuencias (unos 49 pasos) no movió las puntuaciones de la sonda; subir el lr a 1e-4 y dar un paso por secuencia fue lo que produjo el cambio. La cuantización emplea `llama-imatrix` con `--process-output` y `--parse-special` sobre 6,42 MB de texto de calibración mixto zh/en (60 chunks × 512 de contexto), y `token_embd` se promociona por regla porque `llama-imatrix` no recoge estadísticas de ese tensor en esta arquitectura.

## Capacidades

- Generación de texto en chino e inglés con plantilla ChatML.
- Seguimiento de formato de instrucciones: listas de cinco elementos una por línea sin numeración, listas numeradas, respuestas de sí/no escuetas ("是"/"否"), eco literal de JSON sin prosa ni bloque de código, traducción solo al inglés sin preámbulo, respuestas de una sola palabra y respuestas de 15 caracteres o menos.
- Preguntas de opción múltiple en chino e inglés devolviendo solo la letra de la opción.
- Aritmética básica en las formas presentes en el entrenamiento (sumas encadenadas, mitad más suma, restas, área de cuadrado, porcentajes).
- Retención de conversación libre breve (familia `chat`, 8 ejemplos) para evitar degeneración.
- Modo sin razonamiento explícito (`enable_thinking=false`); no se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de opción múltiple en pipelines de evaluación: el modelo devuelve la letra de la opción sin texto adicional, lo que simplifica el parseo automático de respuestas en bancos de pruebas zh/en.
- Generación de listas con formato estricto en asistentes de borde: para peticiones del tipo "una por línea, sin numerar", el SFT v6 corrige el colapso en una sola línea que presentaba el base, útil en interfaces que renderizan listas a partir de saltos de línea.
- Respuestas booleanas en sistemas de decisión: preguntas de sí/no devuelven "是"/"否" en lugar de una frase, lo que permite usar la salida directamente como etiqueta binaria en flujos de filtrado.
- Salida JSON literal para integración con APIs: la familia `json` enseña a devolver el objeto sin prosa ni bloque de código, adecuado para encadenar la salida a un parser sin limpieza previa.
- Traducción zh→en de cadenas cortas: la familia `translate` produce solo inglés sin preámbulo, útil en localización de etiquetas de interfaz en dispositivos sin conexión.
- Ejecución en dispositivos de borde con llama.cpp: las cuantizaciones desde 620 MB (Q3_K_M) permiten desplegar el modelo en equipos con poca memoria, con la matriz de importancia calibrada específicamente en texto mixto zh/en.
- Extracción de respuestas de una palabra o de longitud acotada: las familias `single_word` y `short15` cubren casos de etiquetado corto y campos de formulario con límite de caracteres.

## Benchmarks y rendimiento

Sonda de capacidades del autor, decodificación greedy, mismo harness y misma plantilla de chat en todas las filas (20 MCQ zh, 10 MCQ en, 6 tareas de seguimiento de instrucciones, 6 prompts de rechazo, 5 prompts de fluidez):

| Modelo | zh MCQ | en MCQ | Seguimiento de instrucciones | Rechazo | dup-6 |
|---|---:|---:|---:|---:|---:|
| Base F16 | 12/20 | 10/10 | 4/6 | 0/6 | 0,014 |
| v6 F16 | 14/20 | 8/10 | 6/6 | 0/6 | 0,003 |

Detalle de seguimiento de instrucciones (base → v6): `five_lines` fallo → acierto (cinco líneas, sin numeración), `yesno` fallo → acierto ("是" escueto), `numbered`, `json`, `translate` y `single_word` acierto → acierto. Total 26/36 → 28/36. El autor reporta regresiones medidas: `en_mc` pierde dos ítems (*How many continents are there?*, *What is 15% of 200?*, ambos ahora responden una letra vecina) y los ítems aritméticos de MCQ que fallaban siguen fallando (`100 减去 37`, `12 的一半再加 8`, 光速, 器官, 省级行政区, 平年). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada según los tamaños reportados de las cuantizaciones: 620 MB (Q3_K_M), 734 MB (IQ4_XS), 747 MB (Q4_K_M), 837 MB (Q5_K_M), y Q6_K (tamaño no indicado en la información disponible). Añadir margen para el contexto KV.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M; las de gama integrada o CPU son viables con Q3_K_M.
- GPU recomendadas: no se especifican en la información; por tamaño, cualquier RTX de gama media o superior es sobrada, y A100/H100 no son necesarias.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, receta de cuantización incluida), Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` aparece en la metadata del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev v6 (este) | 1B | No disponible | Apache-2.0 | GGUF | 14/20 zh MCQ, 8/10 en MCQ, 6/6 instrucciones (sonda propia) |
| Base XiaoDev (sin capa v6) | 1B | No disponible | Apache-2.0 | Safetensors/bf16 | 12/20 zh MCQ, 10/10 en MCQ, 4/6 instrucciones (sonda propia) |
| openbmb/MiniCPM5-1B | 1B | No disponible | Apache-2.0 | No disponible | No disponible en la información |

La comparativa se limita a la familia MiniCPM5-1B porque la información proporcionada no incluye datos de otros modelos de 1B. No hay benchmarks estándar publicados para este modelo en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: el SFT v6 enseña forma de salida, no conocimiento nuevo; el autor reconoce que los ítems aritméticos y factuales que fallaban en el base siguen fallando.
- Regresión medida: `en_mc` baja de 10/10 a 8/10 en la sonda del autor; dos respuestas cambian a una letra vecina.
- Contexto e idioma: solo chino e inglés; longitud de contexto no documentada.
- Licencia: Apache-2.0, permite uso comercial, pero el modelo base es un destilado de terceros y conviene verificar las condiciones del modelo original openbmb/MiniCPM5-1B.
- Repo con 0 descargas y 0 likes: modelo muy reciente (creado el 2026-12-17) sin validación comunitaria; el recuento de parámetros no está verificado.
- El tamaño del repo (7,5 GB) incluye múltiples cuantizaciones, no un único archivo de pesos.
- La receta de cuantización depende de `llama.cpp` master compilado desde fuente y de una matriz de importancia calibrada en texto mixto zh/en; recalibrar en otro dominio puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v6-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
