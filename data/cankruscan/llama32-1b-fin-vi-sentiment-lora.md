# cankruscan/llama32-1b-fin-vi-sentiment-lora

## Resumen

El modelo `cankruscan/llama32-1b-fin-vi-sentiment-lora` es un adaptador LoRA (Low-Rank Adaptation) construido sobre `unsloth/Llama-3.2-1B-Instruct`, la version sin acceso restringido del modelo de 1.000 millones de parametros de Meta. Lo desarrolla el usuario independiente cankruscan y su proposito es muy concreto: clasificar un texto en una de tres clases de sentimiento (negative, neutral, positive) y responder con una unica palabra en ingles. No es un modelo conversacional general, sino un clasificador especializado obtenido mediante fine-tuning supervisado (SFT).

El adaptador combina dos dominios y dos idiomas: noticias y tuits financieros en ingles (procedentes del dataset FinGPT) y comentarios de estudiantes en vietnamita (dataset UIT-VSFC de la Universidad de Tecnologia de la Informacion de Vietnam). El entrenamiento se realizo con Unsloth y el `SFTTrainer` de TRL sobre una unica GPU T4 de Kaggle, con un coste computacional de apenas 4,9 minutos y un pico de memoria de 4,7 GB.

Su relevancia practica reside en que demuestra que un adaptador de 11,3 millones de parametros entrenables (0,9 % del total del modelo base) puede elevar el macro-F1 de 0,554 a 0,863 en un conjunto de evaluacion mixto ingles-vietnamita, con una ganancia con intervalo de confianza del 95 % de +0,304 [+0,259, +0,351]. Es un ejemplo de bajo coste para tareas de clasificacion de sentimiento bilingue en dominios especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 1,25 B (modelo base); 11,3 M entrenables en el adaptador (0,9 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de longitud maxima de entrenamiento; contexto nativo del base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Llama 3.2, pero no se detallan) |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base `unsloth/Llama-3.2-1B-Instruct` |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 16 |
| Dropout LoRA | 0 |
| Modulos adaptados | q, k, v, o, gate, up, down |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-1B-Instruct, un transformer decoder-only de 1.250 millones de parametros. La LoRA tiene rango 16, alpha 16 y dropout 0, y se inserta en todas las proyecciones de atencion (q, k, v, o) y de la MLP (gate, up, down), lo que suma 11,3 millones de parametros entrenables. El calculo de la perdida se restringe a los tokens de la respuesta, de modo que el modelo aprende a emitir unicamente la etiqueta.

El conjunto de entrenamiento consta de 6.500 filas: 3.000 en ingles del dataset FinGPT/fingpt-sentiment-train (limpiadas, deduplicadas y filtradas con una banda de perplejidad ajustada por longitud), 3.000 en vietnamita del split de entrenamiento de UIT-VSFC (conservando las 441 filas neutras) y 500 filas sinteticas en ingles generadas y etiquetadas por el propio Llama-3.2-1B-Instruct y posteriormente filtradas. Las etiquetas se mapean a tres clases: la escala de 7 puntos de FinGPT se pliega en negative/neutral/positive. Aproximadamente la mitad de las filas conservan la instruccion original del dataset y la otra mitad reciben una parafrasis (7 formulaciones en ingles y 3 en vietnamita).

El entrenamiento se realizo durante 1 epoca con tasa de aprendizaje 2e-4, schedule coseno, 5 % de warmup, batch de 16, longitud maxima de 256 tokens, AdamW de 8 bits, weight decay 0,01 y fp16 sobre una T4. La perdida final de entrenamiento fue 0,242. Se fijo la fecha "26 Jul 2024" en la plantilla de chat porque Llama 3.2 inserta la fecha actual en la cabecera del sistema.

## Capacidades

- Clasificacion de sentimiento en tres clases (negative, neutral, positive) con respuesta de una sola palabra en ingles.
- Procesamiento de texto financiero en ingles (noticias, tuits) y de comentarios de estudiantes en vietnamita.
- Robustez ante instrucciones no vistas durante el entrenamiento: macro-F1 de 0,842 en el conjunto de evaluacion con instruccion nunca vista.
- Funcionamiento sin system prompt (macro-F1 de 0,815), aunque el rendimiento optimo se obtiene con el prompt de sistema de entrenamiento.
- Generacion determinista con decodificacion greedy y 8 tokens nuevos.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a ingles y vietnamita, y solo para la tarea de clasificacion.

## Casos de uso

- Analisis de sentimiento de noticias financieras en ingles: el adaptador clasifica titulares y tuits en tres clases con un macro-F1 de 0,817 sobre 6.000 filas de FinGPT no usadas en entrenamiento, adecuado para pipelines de monitorizacion de mercado.
- Procesamiento de feedback de estudiantes en vietnamita: clasifica comentarios del dataset UIT-VSFC con macro-F1 de 0,803 sobre el test oficial de 3.166 filas, util para sistemas de evaluacion docente automatizada.
- Enriquecimiento de datasets: etiquetado masivo de corpus bilingues a bajo coste, dado que el adaptador ocupa 0,1 GB y se ejecuta en una T4.
- Filtrado de resenas en plataformas educativas: deteccion de comentarios negativos para priorizar la atencion al alumno, aprovechando la sensibilidad del modelo a sugerencias etiquetadas como negativas en UIT-VSFC.
- Clasificacion en tiempo real con recursos limitados: al requerir solo 4,7 GB de pico de memoria en entrenamiento y un adaptador de 11,3 M de parametros, puede desplegarse en GPUs de consumo.
- Prototipado rapido de clasificadores de sentimiento de dominio especifico: sirve como plantilla para fine-tuning con Unsloth y TRL sobre otros corpus pequenos.
- Analisis de sentimiento de mercado en ingles con integracion en dashboards: la salida de una sola palabra simplifica el parseo y la agregacion de metricas.

## Benchmarks y rendimiento

Macro-F1 con parser estricto (la primera palabra de la respuesta debe ser una etiqueta valida), decodificacion greedy, 8 tokens nuevos y el mismo system prompt para base y fine-tune. La columna "3 seeds" es la media ± desviacion tipica sobre las semillas 42, 1 y 2.

| Test | n | Base | Fine-tuned (seed 42) | Fine-tuned (3 seeds) |
|---|---|---|---|---|
| Eval set, all | 500 | 0,554 | 0,863 | 0,858 ± 0,003 |
| Eval set, English | 250 | 0,519 | 0,827 | 0,830 ± 0,004 |
| Eval set, Vietnamese | 250 | 0,590 | 0,897 | 0,876 ± 0,015 |
| Eval set, instruccion nunca vista | 500 | 0,317 | 0,842 | 0,835 ± 0,005 |
| Eval set, sin system prompt | 500 | 0,000 | 0,815 | 0,816 ± 0,002 |
| UIT-VSFC official test | 3.166 | 0,525 | 0,803 | 0,806 ± 0,003 |
| English test (filas FinGPT no usadas) | 6.000 | — | 0,817 | 0,819 ± 0,002 |

En el conjunto de evaluacion de 500 filas, el intervalo de confianza bootstrap pareado al 95 % de la ganancia es +0,304 [+0,259, +0,351]. El modelo base obtiene 0 sin system prompt porque responde con frases completas en lugar de con una etiqueta.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,1 GB al modelo base. El base de 1,25 B en bf16 requiere aproximadamente 2,5 GB de pesos; en fp16, similar; en cuantizaciones de 8 bits o 4 bits, menos de 2 GB (estimacion orientativa, no publicada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en bf16. El entrenamiento se realizo en una T4 de Kaggle con 4,7 GB de pico.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, asi como en T4.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere convertir el base y fusionar o cargar el adaptador), TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento completo costo 4,9 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cankruscan/llama32-1b-fin-vi-sentiment-lora | 1,25 B (11,3 M entrenables) | 256 tokens de entrenamiento | Clasificacion de sentimiento en/vi | Llama 3.2 Community License | Hugging Face |
| unsloth/Llama-3.2-1B-Instruct (base) | 1,25 B | Contexto nativo de Llama 3.2 (no detallado) | Chat general | Llama 3.2 Community License | Hugging Face |
| FinGPT (modelos de sentimiento financiero) | Variable segun variante | No disponible | Sentimiento financiero en ingles | Variable segun variante | Hugging Face / GitHub |
| Modelos especificos de UIT-VSFC (PhoBERT, etc.) | ~135 M | 256 tokens | Sentimiento en vietnamita | Variable | Hugging Face |

La comparacion cuantitativa directa con alternativas no esta disponible en la informacion proporcionada. El dato mas relevante es la mejora frente a su propio base: de 0,554 a 0,863 de macro-F1 en el conjunto de evaluacion mixto.

## Limitaciones y advertencias

- Las etiquetas siguen convenciones de los datasets: UIT-VSFC etiqueta sugerencias ("mong thầy…", "I hope the teacher…") como negativas y FinGPT pliega "mildly positive" en positive. Muchos errores restantes se concentran en estas fronteras.
- El neutro en vietnamita se sobremuestreo hasta aproximadamente el 15 % de las filas vietnamitas, frente al 4-5 % natural. Esto eleva el macro-F1 pero reduce la precision de la clase neutral sobre datos con distribucion natural (0,48 en el test de UIT-VSFC, con recall 0,61).
- La cobertura en vietnamita es de feedback de estudiantes, no financiera. El sentimiento financiero en vietnamita depende de la transferencia desde el ingles y no se ha evaluado.
- El modelo responde con una unica palabra en ingles independientemente del idioma de entrada. No es un modelo de chat general.
- Riesgo de alucinacion: limitado por la tarea de clasificacion, pero el parser estricto cuenta como error cualquier respuesta que no empiece por una etiqueta valida.
- Restricciones de licencia: al ser un derivado de Llama 3.2, se rige por la Llama 3.2 Community License, que impone condiciones para uso comercial y requiere atribucion ("Built with Llama").
- Requiere el mismo system prompt de entrenamiento para un rendimiento optimo; sin el, el macro-F1 baja a 0,815.
- La fecha de la plantilla de chat debe fijarse ("26 Jul 2024") para reproducir el comportamiento de entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos mas alla de los derivados de los datasets de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cankruscan/llama32-1b-fin-vi-sentiment-lora
- Modelo base (sin acceso restringido): https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo base original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
- Dataset FinGPT/fingpt-sentiment-train: https://huggingface.co/datasets/FinGPT/fingpt-sentiment-train
- Dataset uitnlp/vietnamese_students_feedback: https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback
