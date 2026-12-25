# jamescaden/DudZ-DeepSeek-Qwen-32B-Fast-Trained-Experimental

## Resumen
DudZ DeepSeek × Qwen 32B Fast Trained Experimental es un modelo de lenguaje de 32.000 millones de parámetros en formato GGUF, creado por el usuario jamescaden (DudZ) a partir de la mezcla del 25 % de DeepSeek-R1-Distill-Qwen-32B y el 75 % de Qwen2.5-32B-Instruct. El proyecto es un experimento de post-entrenamiento muy acotado: parte de una mezcla base ("Fast") y actualiza únicamente tres filas de la matriz de salida Q6_K mediante estados sintéticos de prompt y continuación, manteniendo congeladas todas las capas del transformer.

El objetivo concreto es comprobar si una actualización mínima de la capa de salida induce al modelo a realizar trabajo aritmético cuando recibe una instrucción breve, y en qué medida degrada la corrección "en bruto" (respuestas solo numéricas). Sobre 40 preguntas de test GSM8K con semilla fija, la puntuación de respuesta final sube de 9/40 a 21/40, mientras que la corrección en bruto baja de 9/40 a 5/40 y la mediana de latencia se duplica (de 0,10 s a 0,21 s). El modelo se distribuye en cuatro variantes GGUF de distinto tamaño y está pensado para clientes compatibles con llama.cpp; no es un lanzamiento de producción, sino una prueba reproducible y documentada con sus controles y sus regresiones.

Su relevancia es metodológica: muestra que ajustes de una fracción mínima de los pesos pueden alterar de forma medible el comportamiento aritmético de un blend de 32B, y deja explícito el compromiso entre formato de respuesta y precisión. La licencia es Apache 2.0 (Qwen), con la obligación adicional de conservar el aviso MIT de DeepSeek al redistribuir.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (mezcla de Qwen2.5-32B-Instruct y DeepSeek-R1-Distill-Qwen-32B), con capas congeladas y capa de salida parcialmente actualizada |
| Parametros totales | 32 000 millones (modelo base de 32B; recuento no verificado por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la evaluación se realizó con contexto de 2 048 tokens) |
| Tipos de cuantizacion | GGUF con mezcla Q3/Q4 en pesos seleccionados, matriz de salida Q6_K e imatrix; los archivos publicados corresponden a cuantizaciones Q4_K_M de origen combinadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con aviso MIT de DeepSeek que debe conservarse) |
| Formato de pesos | GGUF (safetensors no disponible en el repositorio) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2 a escala de 32B, heredada íntegramente de los modelos base: un transformer denso (no MoE) con mecanismo de atención estándar. Los pesos del blend se construyeron mezclando un 25 % de DeepSeek-R1-Distill-Qwen-32B y un 75 % de Qwen2.5-32B-Instruct a partir de dos conversiones a Q4_K_M, preservando las filas de control de Qwen y reduciendo pesos seleccionados a precisión mixta Q3/Q4. La variante "Fast" actúa como control previo a cualquier ajuste.

El único post-entrenamiento aplicado es el de "Fast Trained": se actualizan tres filas de la matriz de salida Q6_K utilizando estados sintéticos de prompt y continuación, con todas las capas del transformer congeladas. No hay datos de pre-entrenamiento nuevos, ni RLHF o DPO, ni número de tokens de entrenamiento publicado. Las variantes "Trim" (15,675 GB) y "Mini" (12,788 GB) aplican cuantización con pérdida adicional sobre ese mismo tensor de salida entrenado. Toda la mezcla y las pruebas son trabajo de DudZ; ni Qwen ni DeepSeek avalan el resultado.

## Capacidades
- Generación de texto conversacional en inglés, en la estela de Qwen2.5-Instruct y DeepSeek-R1-Distill.
- Aritmética y problemas de matemáticas de nivel escolar (GSM8K) con formato de "trabajo + respuesta final" cuando se le da instrucción explícita de comprobar el resultado.
- Razonamiento matemático con explicación paso a paso, con el riesgo documentado de emitir texto adicional cuando solo se pide un número.
- Razonamiento de cadena de pensamiento heredado de la destilación de DeepSeek-R1 (etiquetas think en el modelo base; su comportamiento efectivo en este blend no está documentado).
- Generación con la plantilla de chat de Qwen embebida en los GGUF, lista para usarse sin instrucción de sistema.
- No dispone de soporte documentado de tool calling, function calling, visión, audio ni uso de agentes multi-paso.

## Casos de uso
- Evaluación académica de técnicas de edición mínima de capas: sirve como referencia reproducible para medir cuánto cambia el rendimiento aritmético al tocar solo la matriz de salida.
- Prototipado de asistentes de cálculo en local: cargando uno de los GGUF en un cliente llama.cpp se obtiene un modelo de 32B capable de resolver problemas GSM8K con instrucción de verificación, útil para experimentos de bajo coste en una sola GPU.
- Validación de pipelines de evaluación con preguntas de semilla fija: el autor publica resultados sobre 40 preguntas GSM8K y una prueba general de 734 ítems, reutilizables como punto de partida para comparar cuantizaciones.
- Prueba de cuantizaciones ligeras para memoria reducida: las variantes Mini (12,788 GB) y Trim (15,675 GB) permiten medir el compromiso entre tamaño, velocidad (97,46 y 84,45 tokens/s sucios) y precisión en una RTX 5090.
- Educación e investigación sobre blends de modelos: documenta la mezcla de Qwen con un R1-Distill y las obligaciones de licencia asociadas, útil como caso de estudio de trazabilidad.
- Generación de texto general en entornos sin conexión: los 734 ítems "General" (693/734 en la variante entrenada) sugieren uso básico conversacional local mediante llama.cpp, siempre que no se exija output estrictamente numérico.
- Banchmark interno de rendimiento en GPU climática: los datos de tokens/s a 2 048 tokens de contexto con descarga completa en RTX 5090 permiten calibrar expectativas de latencia en despliegues similares.

## Benchmarks y rendimiento
Los resultados provienen de pruebas propias del autor, no son datos publicados por benchmarks estándar y la muestra GSM8K es de 40 preguntas semilladas.

| Prueba (prompt ordinario) | Final correcto | Correcto en bruto | Mediana de respuesta | General /734 | Tokens/s en caliente |
|---|---:|---:|---:|---:|---:|
| Fast (control) | 9/40 | 9/40 | 0,10 s | 691 | 81,66 |
| Fast Trained | 21/40 | 5/40 | 0,21 s | 693 | 81,72 |

Con instrucción explícita de verificar la respuesta, ambos modelos alcanzaron 39/40 respuestas finales correctas, con una mediana de latencia de 2,68 s (Fast) y 2,69 s (Fast Trained).

| Checkpoint | General /734 | Ganadas / perdidas frente a Trained | Tokens/s en caliente |
|---|---:|---:|---:|
| Fast Trained | 693 | 0 / 0 | 82,32 |
| Trim | 693 | 4 / 4 | 84,45 |
| Mini | 683 | 7 / 17 | 97,46 |

La comparativa de tamaños se realizó con una RTX 5090, descarga completa a GPU, contexto de 2 048 tokens y diez pruebas de longitud fija precalentadas por archivo. El autor advierte que totales iguales pueden ocultar errores distintos y que estos resultados no establecen retención general de habilidades ni una clasificación frente a terceros. No hay resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- Tamaño de archivos GGUF: Fast Trained y Fast ocupan 16,277 GB cada uno; Trim 15,675 GB; Mini 12,788 GB. El repositorio completo suma 61,0 GB; solo se necesita descargar un GGUF.
- VRAM estimada para inferencia: aproximadamente 17-18 GB con contexto de 2 048 tokens para los modelos de 16,277 GB, y 13-14 GB para Mini, añadiendo memoria para la ventana de contexto y el runtime.
- GPU recomendadas: RTX 5090 (usada en las pruebas del autor con descarga completa), RTX 4090 (24 GB) y GPUs profesionales A100/H100 de 40-80 GB para contextos más largos y mayor concurrencia.
- Cabida en GPU de consumo: sí en RTX 4090, RTX 5090 y RTX 3090 de 24 GB para contexto corto; no en GPUs de 12 GB o menos, dado que ni Mini (12,788 GB) entra holgadamente.
- Opciones de despliegue: llama.cpp y clientes compatibles con GGUF (por ejemplo Ollama o LM Studio); la model card indica "inference: false" en los metadatos de Hugging Face y no menciona vLLM ni TGI, que no admiten este formato GGUF directamente.
- Rendimiento medido: 81,66-82,32 tokens/s en caliente para las variantes de 16,277 GB, 84,45 tokens/s para Trim y 97,46 tokens/s para Mini en una RTX 5090, con descarga completa a GPU y contexto de 2 048 tokens. La mediana de latencia en generación ordinaria es de 0,10-0,21 s, subiendo a 2,68-2,69 s con instrucción de verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K (datos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ DeepSeek × Qwen 32B Fast Trained | 32B (no verificado) | no disponible (evaluado a 2 048) | 21/40 final y 5/40 en bruto sobre 40 preguntas semilladas | Apache 2.0 + aviso MIT | GGUF experimental, 0 descargas |
| Qwen/Qwen2.5-32B-Instruct | 32B | 131 072 tokens según la documentación upstream no incluida aquí como dato de la ficha; no disponible en la información proporcionada | no disponible | Apache 2.0 | Modelo upstream ampliamente distribuido |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | no disponible | no disponible | MIT | Modelo upstream ampliamente distribuido |
| DudZ DS25-32B-Fast (control) | 32B (no verificado) | no disponible (evaluado a 2 048) | 9/40 final y 9/40 en bruto | Apache 2.0 + aviso MIT | GGUF del mismo repositorio |

## Limitaciones y advertencias
- Muestra muy pequeña: 40 preguntas GSM8K semilladas y 734 ítems generales; el autor indica explícitamente que el resultado no establece retención general de habilidades ni ranking frente a otros modelos.
- Riesgo de alucinación aritmética y de formato: con instrucción de verificación ambos modelos llegan a 39/40, pero sin ella el modelo entrenado baja a 5/40 en respuestas numéricas puras y puede emitir trabajo adicional cuando solo se pide un número. Cualquier aplicación que exija salida solo numérica debe validar la respuesta.
- Regresión medible: frente al control, se ganan 12 respuestas finales correctas pero se pierden 4 respuestas en bruto, y la mediana de latencia pasa de 0,10 s a 0,21 s.
- Cuantización con pérdida: el blend usa Q3/Q4 en pesos seleccionados y Q6_K en la matriz de salida; Mini pierde 10 respuestas correctas respecto a la variante entrenada y desciende a 683/734 en la prueba general. Trim iguala a Trained en total pero con 4 ganancias y 4 pérdidas, es decir, errores distintos.
- Idiomas no documentados: la model card no especifica cobertura multilingüe; debe considerarse inglés como idioma principal.
- Longitud de contexto no especificada en el repositorio; las pruebas se hicieron a 2 048 tokens y no hay evidencia del rendimiento a contextos mayores.
- Licencia: Apache 2.0 heredada de Qwen, pero al redistribuir hay que conservar también el aviso MIT de DeepSeek y el archivo NOTICE del repositorio.
- Metadatos de HF con "inference: false" y ausencia de resultados estándar (MMLU, HumanEval): no debe tratarse como modelo listo para producción sin evaluación propia.
- El autor no publica el encoder privado ni las claves de firma; conviene verificar cada descarga con SHA256SUMS.txt y usar el lector adecuado a los pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jamescaden/DudZ-DeepSeek-Qwen-32B-Fast-Trained-Experimental
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B/tree/711ad2ea6aa40cfca18895e8aca02ab92df1a746
- Conversión GGUF de Bartowski (DeepSeek): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF/tree/1dc8cf9ffa5dd333057ea1b09ccf4772d8726dec
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/tree/5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd
- Conversión GGUF de Bartowski (Qwen): https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF/tree/2116cbb385b8ce3a4d28cf3bf1cd2039a55821a6
- Conjunto de evaluación GSM8K: https://github.com/openai/grade-school-math
- Sumas de verificación: https://huggingface.co/jamescaden/DudZ-DeepSeek-Qwen-32B-Fast-Trained-Experimental/blob/main/SHA256SUMS.txt
