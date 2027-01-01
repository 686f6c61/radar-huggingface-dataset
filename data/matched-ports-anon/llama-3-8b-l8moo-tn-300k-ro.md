# matched-ports-anon/Llama-3-8B-l8moo-TN-300k-ro

## Resumen

Llama-3-8B-l8moo-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models». No es un modelo de producto ni un asistente: es la referencia nativa fuerte (T_N) del objetivo `Yiran0924/bk-moo-llama3-8b-cagrad-fineweb`, es decir, ese modelo preentrenado de forma continuada tras aplicarle la receta completa de instrucción del benchmark. Se publica para reproducir las puntuaciones de referencia y para comparar métodos de portado de instrucciones contra un modelo realmente entrenado.

El modelo parte de un backbone Llama 3 de 8.030 millones de parámetros (familia de base `NousResearch/Meta-Llama-3-8B`) y suma dos fases de ajuste: un preentrenamiento continuado sobre FineWeb en el checkpoint base y, después, un ajuste supervisado de parámetros completos sobre 300.000 conversaciones del mixto Tulu 3 SFT de OLMo 2. La relevancia es metodológica: proporciona una puntuación de referencia reproducible (IFEval prompt-level strict de 63,0 % frente al 25,9 % del objetivo sin ajustar) con la que calibrar técnicas de transferencia de vectores de chat entre modelos emparentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (densa) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento truncó las secuencias a 1.024 tokens |
| Tipos de cuantización | No se publican artefactos cuantizados; pesos en bfloat16 (copia redondeada de los pesos de entrenamiento en float32) |
| Idiomas soportados | No disponibles oficialmente; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (etiqueta `llama3`) |
| Formato de pesos | Safetensors en shards, más `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

Metadatos adicionales: librería `transformers`, pipeline `text-generation`; requiere transformers 5.x (usa `rope_parameters` y `dtype` en el config) o vLLM. Tamaño del repositorio: 16,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Llama 3, con 8.030 millones de parámetros, heredado de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). Sobre ese esqueleto se aplicó primero un preentrenamiento continuado sobre FineWeb en el objetivo `Yiran0924/bk-moo-llama3-8b-cagrad-fineweb` (commit `73b574ebb42a550394b8d156e5053964faba9850`), cuyo propósito de benchmark es el grupo «Multilingual (bk-moo)».

El ajuste de instrucción es un SFT de parámetros completos con TRL `SFTTrainer` (transformers 5.17.0), una sola época y 9.301 pasos de optimizador (el paso final). Datos: split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0; se tomaron las primeras 300.000 conversaciones terminadas en turno de asistente con un máximo de 6.000 caracteres, quedando 297.625 tras descartar las que no dejaban tokens de respuesta dentro del límite. Se usó la plantilla de chat y el tokenizador de `NousResearch/Meta-Llama-3-8B-Instruct`, con pérdida únicamente sobre los tokens de respuesta y truncado a 1.024 tokens. Optimización con AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente 1,0), batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), learning rate pico 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16 y gradient checkpointing; semillas de entrenamiento y de datos 0. Se ejecutó en una única NVIDIA H200 por ejecución. La diferencia respecto a la receta principal (`-100k`) es triple cantidad de datos y pérdida solo sobre tokens de respuesta. No hubo optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional de un solo turno o multiturno con plantilla de chat de Llama 3 Instruct.
- Seguimiento de instrucciones medible y reproducible: 63,0 % en IFEval prompt-level strict (541 prompts, decodificación greedy, corte en el primer token de fin de turno, semilla 0).
- Razonamiento de formato: el conjunto de entrenamiento incluye Persona-IF, diseñado para los tipos de restricción que evalúa IFEval, lo que explica parte de la mejora en esa métrica.
- Ajuste supervisado sobre el mixto Tulu 3 SFT, que cubre tareas conversacionales generales, matemáticas, código y razonamiento de nivel SFT (sin datos detallados por tarea en la model card).
- Capacidades multilingües: no medidas; los datos de entrenamiento son mayoritariamente en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark (vLLM 0.31.0, lm-evaluation-harness 0.4.13, decodificación greedy en bfloat16) para obtener la referencia nativa T_N.
- Evaluación de métodos de portado de instrucciones: usar este modelo como denominador de la métrica del benchmark, (método − objetivo sin ajustar) / (T_N − objetivo sin ajustar), frente a técnicas basadas en vectores de chat.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes, orden de lotes, semillas y receta con el donante `matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2`, permite comparar tensores para estudiar cuánto del efecto de ajuste depende del backbone frente a la receta.
- Estudio de how much instruction tuning «llega» tras preentrenamiento continuado: elegir objetivos de la familia (36 modelos preentrenados de forma continuada) y medir la caída o retención de la calidad de instrucción sobre la referencia nativa.
- Línea base de ablación de pérdida: comparar la receta 300k-ro (pérdida solo en respuesta) con las reposiciones de 100k para aislar el efecto del enmascarado de pérdida.
- Referencia para depuración de plantillas de chat: el repositorio incluye `chat_template.jinja` guardado con el tokenizador en el momento del entrenamiento; el benchmark puntuó todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` fijada a un commit, lo que permite diagnosticar discrepancias de plantilla.

## Benchmarks y rendimiento

| Evaluación | Modelo | Resultado |
|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | Objetivo sin ajustar | 25,9 % |
| IFEval, misma configuración | Objetivo con el primer 5 % de la receta (469 pasos) | 56,0 % |
| IFEval, misma configuración | Este modelo (T_N, receta completa, 9.301 pasos) | 63,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras proceden de `results/readings/241/scores` del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 16 GB de pesos, más caché KV y activaciones; en la práctica, 16-18 GB para secuencias cortas.
- GPU recomendadas para el checkpoint en bfloat16: H100, H200, A100 40/80 GB, L40S; para cuantización de 4 bits se estima alrededor de 5-6 GB, aunque no se publican artefactos cuantizados por el autor.
- Cabe en GPU de consumo: sí, en el límite de una RTX 4090 o 3090 (24 GB) para bfloat16 con secuencias moderadas, y con holgura si se cuantiza a 8 o 4 bits con herramientas externas.
- Despliegue: vLLM (versión usada por el benchmark: 0.31.0) y transformers 5.x como rutas soportadas oficialmente; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles. El benchmark midió con decodificación greedy en bfloat16; la puntuación IFEval se desplazó entre 1,7 y 2,2 puntos al repetir el mismo modelo en otro job sobre el mismo tipo de GPU, y hasta 3,0 puntos entre tipos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Naturaleza | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8moo-TN-300k-ro (este) | 8,03 B | Objetivo con preentrenamiento continuado + receta 300k-ro, referencia T_N | 63,0 % | Meta Llama 3 | Hugging Face |
| Yiran0924/bk-moo-llama3-8b-cagrad-fineweb | 8,03 B | Objetivo sin ajuste de instrucción | 25,9 % | No disponible en la información | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 | 8,03 B | Base Llama 3 con la misma receta (semilla 0), donante de la familia | No disponible | Meta Llama 3 (asumida) | Hugging Face |
| NousResearch/Meta-Llama-3-8B | 8,03 B | Base de la familia sin ajuste de instrucción | No disponible | Meta Llama 3 | Hugging Face |

No se dispone de puntuaciones de modelos comparables externos a este benchmark en la información proporcionada.

## Limitaciones y advertencias

- Fuera de alcance como asistente o en cualquier producto: es un artefacto de benchmark, no un chatbot ni un modelo de producción.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Sesgos: no evaluados; los datos de entrenamiento son mayoritariamente en inglés, por lo que la calidad en otros idiomas o dominios no se ha medido.
- Alucinación: no cuantificada; la puntuación IFEval no informa sobre veracidad.
- Solapamiento con IFEval: se desconoce si los datos de preentrenamiento del objetivo se solapan con IFEval, y la receta contiene Persona-IF, orientada a los tipos de restricción evaluados, por lo que la mejora en IFEval es en parte esperable.
- Variabilidad de medición: una sola receta y una sola semilla de entrenamiento; reentrenar con otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas del artículo. Las comparativas solo son válidas dentro del mismo job de evaluación.
- Plantilla de chat: el benchmark puntuó con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` fijada a un commit; el `chat_template.jinja` del repositorio es el guardado en entrenamiento. No confundirlas al replicar.
- Precisión: es una copia en bfloat16 (redondeo al par más próximo, el mismo que aplica vLLM al cargar float32 en bfloat16); los pesos originales en float32 no se publican.
- Licencia: Meta Llama 3 Community License, con los términos de uso aceptable de la licencia y del modelo base; restringe determinados usos comerciales y de redistribución. Además, la model card excluye explícitamente usos médicos, legales y financieros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8moo-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/Yiran0924/bk-moo-llama3-8b-cagrad-fineweb
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: `LICENSE` en el repositorio del modelo
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
