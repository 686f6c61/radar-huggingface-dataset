# midorin-Linux/Warabe-Yomi-4B

## Resumen

Warabe-Yomi-4B es un modelo de lenguaje especializado en una única tarea de procesamiento del japonés: la conversión de texto escrito con kanji y kana (kanji-kana majiribun) a una transcripción íntegra en hiragana, es decir, la lectura fonética del texto (yomi). Lo desarrolla el usuario independiente midorin-Linux y se construye mediante fine-tuning con LoRA sobre Qwen/Qwen3-4B-Base, la variante base de la familia Qwen3 de 4.000 millones de parámetros de Alibaba.

El modelo resuelve un problema concreto y bien delimitado: la lectura automática de texto japonés cuando se necesita la pronunciación en hiragana, incluyendo la romanización de palabras inglesas, números, siglas y símbolos, que se convierten también a su lectura en hiragana. No es un modelo conversacional ni de propósito general; su prompt está fijado a una plantilla concreta y su salida es la transcripción, con una tasa de error de caracteres (CER) del 3,04% y una tasa de coincidencia exacta del 75,4% en un conjunto de evaluación de 2.000 ejemplos disjuntos del entrenamiento.

Es relevante para pipelines de preprocesado de TTS (text-to-speech), para la generación de furigana/lecturas en aplicaciones de aprendizaje de japonés, y como componente de anotación lingüística. Su licencia Apache-2.0 y su tamaño de 4B lo hacen desplegable en una GPU de consumo con 16 GB, como la RTX 5060 Ti que el autor usó para el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud maxima de 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | japones (ja); lectura de texto ingles, numeros y simbolos en hiragana |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parámetros, en precisión bf16. Sobre él se aplica un adaptador LoRA con r=16, alpha=16, dropout 0 y rango completo de módulos objetivo (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El adaptador se fusiona posteriormente en los pesos base, de modo que el modelo resultante se carga con transformers estándar sin necesidad de PEFT.

El entrenamiento se realizó con Unsloth y el SFTTrainer de TRL sobre 1.000.000 de ejemplos del dataset zenz-v2.5-dataset (Miwa-Keita), durante 1 época (6.168 pasos), con learning rate 2e-4 con schedule cosine y warmup del 3%, batch efectivo de 32, packing activado y longitud máxima de 256 tokens. El cómputo se hizo en una única NVIDIA GeForce RTX 5060 Ti de 16 GB en aproximadamente 8,6 horas. La innovación técnica no está en la arquitectura sino en la preparación del dato: las lecturas de palabras inglesas presentes en el dataset se completaron con CMUdict y la herramienta e2k, y los símbolos se sustituyeron mediante una tabla de correspondencia; los ejemplos en los que quedaban dígitos o símbolos sin lectura se excluyeron del entrenamiento y de la evaluación.

## Capacidades

- Transcripción de kanji-kana majiribun a hiragana puro, incluyendo la lectura de kanji, okurigana y partículas.
- Conversión a hiragana de palabras inglesas, siglas, URL, números y símbolos (por ejemplo, "70%" a "ななじゅうぱーせんと", "177cm" a "しんちょうひゃくななじゅうななせんちめーとる").
- Conservación literal de signos de puntuación, paréntesis, signos de exclamación e interrogación, puntos medios, puntos suspensivos y espacios, que no se leen.
- Generación determinista mediante decodificación greedy (do_sample=False), que es el modo con el que se evaluó el modelo.
- No soporta tool calling, function calling ni razonamiento multi-paso: no está entrenado para ello.
- No es un modelo de chat ni sigue instrucciones generales; solo responde a la plantilla "漢字かな交じり文: {entrada}\nひらがな:\n".
- Capacidad multilingüe limitada a la lectura de texto inglés dentro de una frase japonesa; no traduce ni comprende otros idiomas.

## Casos de uso

- Preprocesado para síntesis de voz (TTS) en japonés: el modelo convierte el texto de entrada en su lectura en hiragana, que es el formato que muchos motores TTS japoneses aceptan para generar la pronunciación correcta, resolviendo la ambigüedad de lectura de los kanji.
- Generación de furigana y material didáctico: en aplicaciones de aprendizaje de japonés, permite mostrar la lectura en hiragana de frases con kanji de nivel avanzado, con una CER del 3,04% que es aceptable para material de apoyo revisable.
- Anotación lingüística de corpus: para proyectos de investigación que necesitan añadir una capa de lectura fonética a corpus de texto japonés, el modelo procesa lotes de frases con una salida estable y una ratio de longitud de 1,004 respecto a la referencia.
- Normalización de texto para búsqueda y recuperación: convertir consultas y documentos a hiragana permite indexar y comparar por pronunciación, útil en buscadores internos o sistemas de coincidencia fonética en japonés.
- Lectura de textos con contenido técnico y mixto: al manejar números, unidades, porcentajes y siglas en inglés dentro de frases japonesas, sirve para procesar documentación técnica, informes o fichas de producto donde aparecen medidas y acrónimos.
- Verificación de pronunciación en herramientas de accesibilidad: para lectores de pantalla o sistemas de lectura asistida que necesitan una representación fonética del texto antes de sintetizarlo, el modelo actúa como etapa intermedia entre el texto original y el motor de voz.
- Generación de datos de entrenamiento para otros modelos: la salida en hiragana puede usarse como etiqueta de lectura para entrenar o evaluar modelos más pequeños de conversión de texto a fonemas.

## Benchmarks y rendimiento

Evaluación sobre 2.000 ejemplos disjuntos del conjunto de entrenamiento, con decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (tasa de error de caracteres) | 3,04% |
| Tasa de coincidencia exacta | 75,4% |
| Salidas con caracteres no hiragana residuales | 0,05% |
| Ratio de longitud salida/referencia | 1,004 |

El autor señala que 0,5 puntos porcentuales del CER corresponden a un único caso de desbordamiento de generación ("え!30倍???????????"), con un límite de 256 tokens en la evaluación. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB solo para los pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 8,1 GB en safetensors.
- Cabe en GPU de consumo: el autor entrenó con una RTX 5060 Ti de 16 GB, por lo que la inferencia en bf16 es viable en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5060 Ti).
- GPU profesionales: A100, H100 y L40S sin problema; también es viable en GPUs de 8 GB si se aplica cuantización a 8 bits o 4 bits, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (carga directa con AutoModelForCausalLM, sin PEFT), y por compatibilidad con el formato safetensors y la arquitectura Qwen3, debería poder servirse con vLLM, TGI o llama.cpp tras conversión a GGUF, aunque estas rutas no están documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 1 época sobre 1M de ejemplos con longitud máxima de 256 tokens consumió unas 8,6 horas en una RTX 5060 Ti.
- Recomendación operativa del autor: fijar siempre max_new_tokens, por ejemplo 3 × tokens de entrada + 16, para evitar generaciones que no terminan en EOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warabe-Yomi-4B | 4.022 M | no disponible | Kanji a hiragana (lectura) | Apache-2.0 | Hugging Face |
| Qwen3-4B-Base | 4.022 M | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| zenz-v2.5 (familia) | no disponible | no disponible | Corrección y lectura de texto japonés | no disponible | Hugging Face (dataset y modelos asociados) |

La información proporcionada no incluye resultados de benchmarks de modelos alternativos para la misma tarea, por lo que no es posible establecer una comparación cuantitativa de rendimiento. Qwen3-4B-Base es el punto de partida y sirve como referencia de tamaño y licencia, pero no realiza esta tarea de forma fiable sin el fine-tuning.

## Limitaciones y advertencias

- Desbordamiento de generación: con entradas de caracteres repetidos durante mucho tiempo, la salida puede no terminar en EOS. Es obligatorio imponer un límite de tokens generados.
- Lecturas que requieren conocimiento del mundo: nombres de lugares, nombres de personas, abreviaturas y kanji de lectura difícil producen más errores (el autor cita ejemplos como 歩行町, 上総町 o TSMC).
- Lectura de palabras inglesas: las lecturas del dataset se generaron automáticamente y contienen errores (por ejemplo, "Before" como "びふぉーる"); el modelo aprende y reproduce esos errores.
- Números: los ejemplos del dataset en los que quedaban dígitos sin lectura se excluyeron del entrenamiento, de modo que la lectura de cifras solo se ha aprendido de los ejemplos en los que el propio dataset aportaba la lectura.
- Modelo no conversacional: no sigue instrucciones generales ni mantiene diálogos; fuera de la plantilla de prompt su comportamiento no está garantizado.
- Contexto de entrenamiento corto (256 tokens): no hay evidencia de buen comportamiento con entradas muy largas, y la longitud de contexto efectiva no está documentada.
- Licencia del dato de entrenamiento: el modelo es Apache-2.0, pero el dataset zenz-v2.5-dataset es CC BY-SA 4.0 (con subconjuntos ODC-BY), y el archivo eval.jsonl del repositorio del adaptador queda sujeto a CC BY-SA 4.0. Conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen datos derivados.
- Riesgo de alucinación: al ser una tarea de transformación, el riesgo se manifiesta como lecturas inventadas o incorrectas más que como contenido fabulado, pero sigue siendo un error silencioso en producción si no se valida.
- Sin datos publicados de sesgos sociales ni de rendimiento fuera del japonés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midorin-Linux/Warabe-Yomi-4B
- Adaptador LoRA: https://huggingface.co/midorin-Linux/Warabe-Yomi-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Código de entrenamiento y evaluación: https://github.com/midorin-Linux/Warabe-Yomi
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Herramienta e2k: https://github.com/Patchethium/e2k
