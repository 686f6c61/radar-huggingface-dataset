# MentX-MedAI/MentX-MedGround-9B

## Resumen

MentX-MedGround-9B es un modelo de visión-lenguaje (VLM) médico de 9.653 millones de parámetros en arquitectura densa, desarrollado por MentX-MedAI como especialista en grounding visual (localización precisa de lesiones en imagen médica) y seguimiento longitudinal. Se post-entrena a partir de Qwen/Qwen3.5-9B y cubre modalidades como TC, RM, radiografía, ecografía y endoscopia gastrointestinal, devolviendo observaciones clínicas breves seguidas de coordenadas estructuradas en JSON normalizadas en el rango [0, 1000].

El modelo aborda un fallo concreto de los VLM médicos generalistas: la escasa precisión espacial al localizar lesiones sutiles, la generación de hallazgos falsos en exploraciones normales y la incapacidad de rastrear la misma lesión entre seguimientos. Según la model card, en el conjunto MentX-Grounding-Bench logra un T1 Overlap F1@0.50 de 44,76 frente a 16,49 del modelo base Qwen3.5-9B, y eleva el Recall@0.50 de lesiones positivas del 15,96 % al 40,61 % en modo Thinking.

Es relevante ahora porque propone un enfoque de ingeniería de sistemas modulares para IA clínica, donde un modelo de percepción dedicado aporta evidencia visual verificable a un razonador de nivel superior. La versión publicada en el Hub se distribuye bajo licencia Apache 2.0 con pesos en safetensors, aunque no debe emplearse como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso basado en Qwen/Qwen3.5-9B (no se detalla la composición exacta del codificador visual) |
| Parámetros totales | 9.653.104.368 (≈9,65 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en BF16 (safetensors) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, tamaño del repo ≈19,3 GB) |

## Arquitectura y entrenamiento

MentX-MedGround-9B es un VLM denso construido mediante post-entrenamiento sobre Qwen/Qwen3.5-9B. El modelo recibe imágenes médicas y texto y produce una cadena breve de razonamiento visual seguida de un objeto JSON con coordenadas en formato `[xmin, ymin, xmax, ymax]` normalizadas al intervalo entero [0, 1000] con origen en la esquina superior izquierda. La model card indica que el modelo mantiene el modo Thinking/Non-Thinking heredado del modelo base (etiquetas think) y recomienda decodificación greedy determinista (`temperature=0.0`, `do_sample=False`) para evitar jitter en las coordenadas.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación) no se detallan en la información disponible. La model card sí destaca un objetivo de diseño clave: evitar el olvido catastrófico durante la especialización en grounding. Según sus cifras, en el split de 441 preguntas MedBench 5.0 VLM Self-Test, la puntuación de MedDetect sube 4,8 veces (de 8,1 a 38,9) y el Overall de 12 tareas mejora +5,0 puntos (de 48,3 a 53,3) respecto a Qwen3.5-9B.

## Capacidades

- Localización multimodal de lesiones en TC, RM, radiografía, ecografía y endoscopia gastrointestinal, con salida de cajas delimitadoras en coordenadas normalizadas.
- Retención de negativos: supresión de falsos positivos en exploraciones normales (mejora de la especificidad T1 hasta 84,81 en modo Thinking y 93,67 en modo Non-Thinking).
- Seguimiento longitudinal con doble imagen: compara una exploración previa y una actual de TC, identifica la misma lesión diana y determina la progresión del tamaño físico (T2 Joint@0.5 de 38,89 y T2 Dir Acc de 53,57).
- Razonamiento visual conciso previo a la mera salida de coordenadas, orientado a mantener la latencia baja.
- Retención de capacidad médica general: se mantiene sobre el modelo base en tareas médicas generales según MedBench 5.0.
- Soporte de dos modos de inferencia, Thinking y Non-Thinking, gestionables con el parámetro `enable_thinking`.
- Conversación multimodal en formato image-text-to-text y compatibilidad con la librería transformers.
- Capacidad multilingüe limitada a chino e inglés.
- No se documenta soporte de tool calling, function calling ni de orquestación de agentes en la información disponible.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Triage radiológico asistido: el modelo recibe una TC o una radiografía y devuelve una caja delimitadora con la lesión sospechosa y una observación breve, lo que permite al radiólogo priorizar casos y verificar la localización sobre la imagen.
- Control de seguimiento oncológico: dadas las imágenes de dos TC del mismo paciente, el modelo rastrea la lesión diana y estima si su tamaño ha progresado, acelerando la lectura de estudios longitudinales.
- Filtro de falsos positivos en pipelines de detección: la especificidad T1 de 84,81 en modo Thinking reduce el número de hallazgos fantasma en exploraciones normales, lo que disminuye la carga de revisión manual.
- Sistemas de segunda lectura en endoscopia gastrointestinal: el modelo localiza lesiones (p. ej. pólipos) en fotogramas de endoscopia y devuelve coordenadas, útil para marcar fotogramas antes de la revisión humana.
- Orquestación multi-agente clínica: como módulo de percepción, aporta coordenadas verificables que un VLM generalista o un LLM razonador consume en pasos posteriores para generar un informe estructurado.
- Construcción de datasets anotados: el modelo sirve como preanotador de cajas delimitadoras en imágenes médicas, con revisión humana posterior, para reducir el coste de etiquetado en proyectos de investigación.
- Análisis de progresión en cohortes de investigación: procesando pares de exploraciones de forma masiva, permite obtener métricas comparables de cambio de tamaño de lesión en estudios retrospectivos.

## Benchmarks y rendimiento

Resultados de la model card (decodificación greedy determinista, `temperature=0.0`, media de 3 ejecuciones; se elige el modo, Thinking o Non-Thinking, con mayor T1 Overall F1@0.50):

### Tabla 1: MentX-Grounding-Bench (ver Tabla 1)

| Modelo | Tamaño | T1 OvF1@0.5 | T1 Spec | T2 Joint@0.5 | T2 Dir Acc |
|---|---|---:|---:|---:|---:|
| MentX-MedGround-9B (Thinking) | 9B denso | 44,76 | 84,81 | 38,89 | 53,57 |
| MentX-MedGround-9B (Non-Thinking) | 9B denso | 38,37 | 93,67 | 33,73 | No disponible |
| Kimi-K3.1-Pro | 2,8T-A104B | 35,26 | 75,11 | 12,70 | 38,49 |
| LingSante-3.1-air-VL | 124B-A5.5B | 23,92 | 67,09 | 3,57 | 39,69 |
| Sage-Med-Preview | 35B-A3B | 22,66 | 61,18 | 11,51 | 37,30 |
| Qwen3.5-397B-A17B | 397B-A17B | 19,75 | 69,20 | 1,59 | 26,59 |
| Qwen3.5-35B-A3B | 35B-A3B | 17,53 | 68,78 | 0,40 | 31,74 |
| Qwen3.5-9B (base) | 9B denso | 16,49 | 64,56 | 0,00 | 2,38 |

En grounding de lesión positiva en T1, el Recall@0.50 pasa del 15,96 % del base al 40,61 % en modo Thinking.

### Tabla 2: MedSG-Bench

La model card incluye resultados en MedSG-Bench evaluando las 9.630 preguntas con `max_tokens=16384`, pero la información disponible se corta después de la cabecera de la tabla y de la fila de GPT-6.2-Sol, por lo que las cifras completas de este benchmark no están disponibles.

### MedBench 5.0 VLM Self-Test (441 preguntas)

La model card indica que el modelo mejora sobre Qwen3.5-9B en el split de 441 preguntas: MedDetect pasa de 8,1 a 38,9 (×4,8) y el Overall de 12 tareas sube de 48,3 a 53,3 (+5,0). No se publica la descomposición por tarea.

## Requisitos de hardware

- VRAM estimada: en BF16 los pesos ocupan aproximadamente 18 GB (el repo pesa 19,3 GB). La model card recomienda al menos 24 GB de VRAM para despliegue, y 40 GB o más si se usan contextos largos o alta concurrencia.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S o A6000 para uso en servidor; en consumidor, RTX 3090 o RTX 4090 de 24 GB cubren el umbral mínimo en BF16.
- Equipos con menos de 24 GB: la información disponible no detalla una estrategia oficial de cuantización (GGUF, AWQ, etc.). No se documenta una ruta de despliegue en cuantización de 4 o 8 bits.
- Opciones de despliegue: el modelo está etiquetado como compatible con transformers y su arquitectura se declara como `qwen3_5`, por lo que necesitará una versión de transformers que la soporte. La información disponible no confirma soporte de vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. Como referencia cualitativa, la model card enfatiza un razonamiento visual conciso y recomienda decodificación greedy para reducir latencia y jitter en las coordenadas.

## Comparativa con modelos similares

| Modelo | Tamaño | T1 OvF1@0.5 | T1 Spec | T2 Joint@0.5 | T2 Dir Acc | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| MentX-MedGround-9B | 9B denso | 44,76 | 84,81 | 38,89 | 53,57 | Apache 2.0 | Hugging Face |
| Kimi-K3.1-Pro | 2,8T-A104B | 35,26 | 75,11 | 12,70 | 38,49 | No disponible | No disponible |
| Sage-Med-Preview | 35B-A3B | 22,66 | 61,18 | 11,51 | 37,30 | No disponible | No disponible |
| Qwen3.5-9B (base) | 9B denso | 16,49 | 64,56 | 0,00 | 2,38 | No disponible | Hugging Face |

En la comparativa de la model card se observa una brecha notable en grounding y seguimiento longitudinal a favor de MentX-MedGround-9B pese a su menor tamaño frente a Kimi-K3.1-Pro o Sage-Med-Preview. La información disponible no incluye la licencia ni la disponibilidad pública de los modelos externos citados.

## Limitaciones y advertencias

- Modelo de investigación: la model card advierte explícitamente que no es un dispositivo médico y que sus salidas pueden ser incompletas o imprecisas; no debe sustituir el diagnóstico, consejo o tratamiento profesional.
- Uso clínico o comercial de alto riesgo: requiere revisión por personal cualificado, validación independiente y cumplimiento de la normativa aplicable de privacidad, seguridad y sanidad.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque proceden del modelo base Qwen3.5-9B y de datos clínicos que no se detallan.
- Riesgo de alucinación: aunque la T1 Spec es alta (84,81 en Thinking, 93,67 en Non-Thinking), persiste la posibilidad de hallazgos falsos, especialmente en lesiones sutiles o imágenes de baja calidad; la propia model card lo señala como problema del campo.
- Cobertura lingüística limitada a chino e inglés; no se declara soporte de español ni de otras lenguas.
- Longitud de contexto no disponible: conviene verificar la ventana máxima antes de emplearlo en pipelines con múltiples imágenes o informes largos.
- La cuantización no está documentada, lo que limita el despliegue en GPU de menos de 24 GB con garantías de precisión en las coordenadas.
- Las coordenadas se expresan en el rango [0, 1000] sobre la imagen de entrada; es necesario redimensionar y mapear según la resolución original del estudio para integrarlo en visores PACS.
- Advertencia de licencia: Apache 2.0 permite uso comercial, pero los requisitos clínicos y regulatorios citados arriba prevalecen sobre el permiso técnico de la licencia.
- El dato más exigente, T2 Joint@0.5 = 38,89 en seguimiento longitudinal, indica que el error de rastreo sigue siendo significativo y exige supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Web del proyecto: https://mentx.com/
- Repositorio GitHub: https://github.com/MentX-MedAI/MentX-MedAI/MentX-MedGround-9B (según la model card)
- Blog técnico: https://mentx-medai.github.io/blog/mentx-medground-9b/
- Benchmark en Hugging Face: https://huggingface.co/datasets/MentX-MedAI/MentX-Grounding-Bench
- Toolkit de evaluación: https://github.com/MentX-MedAI/MentX-MedEval
- Artículo arXiv: https://arxiv.org/abs/2611.34575
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
