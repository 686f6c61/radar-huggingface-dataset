# matched-ports-anon/Mistral-7B-m7fb-TN-100k

## Resumen

Mistral-7B-m7fb-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `timpal0l/Mistral-7B-v0.1-flashback-v2` (un Mistral-7B-v0.1 con pretraining continuado en sueco) tras aplicar la receta completa de ajuste por instrucciones del benchmark sobre 100.000 ejemplos.

El modelo resuelve un problema metodológico: proporcionar la referencia nativa (el resultado de entrenar realmente el objetivo con la receta) para poder puntuar y comparar métodos de "porting" de vectores de chat entre modelos emparentados. No es un producto conversacional, sino un artefacto de investigación para reproducir puntuaciones y analizar diferencias de pesos entre ejecuciones emparejadas.

Arquitectura transformer de 7.241.732.096 parámetros en precisión bfloat16, con ventana de contexto de entrenamiento de 1.024 tokens, licencia MIT y formato safetensors fragmentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral-7B-v0.1, familia Mistral) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; sin GGUF publicado) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en inglés) |
| Licencia | MIT (base Apache-2.0) |
| Formato de pesos | safetensors fragmentado (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `timpal0l/Mistral-7B-v0.1-flashback-v2` @ `9a20e93aad59872f99f30848abc826597b9d9cf5`, cuya familia arranca en `mistralai/Mistral-7B-v0.1` @ `27d67f1b5f57dc0953326b2601d68371d40ea8da`. Sobre ese objetivo se aplicó ajuste supervisado de parámetros completos (full fine-tuning) con TRL `SFTTrainer` y transformers 5.17.0, una época y 3.123 pasos de optimizador (de 3.125 previstos, por descarte de conversaciones rechazadas por la plantilla). Lote efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico 5e-6 con 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing y semilla de entrenamiento y de datos 0.

Los datos son la mezcla SFT Tulu 3 de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0: se tomaron las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario. Se usó la plantilla y el tokenizador de `mistralai/Mistral-7B-Instruct-v0.1`, con pérdida sobre tokens de prompt y respuesta. El coste fue de unas 3,6 GPU-horas en una NVIDIA H200. No hubo optimización de preferencias (DPO/RLHF) ni ajuste de seguridad. Los pesos publicados son una copia en bfloat16 con redondeo al par más cercano de los pesos float32 de entrenamiento.

## Capacidades

- Generación de texto y seguimiento de instrucciones tras el ajuste SFT con la receta del benchmark.
- Soporte de conversación multi-turno con el formato de la plantilla de Mistral-7B-Instruct-v0.1 (sin turno de sistema).
- Cumplimiento de restricciones verificables del tipo evaluado por IFEval (formato de respuesta, conteos, palabras clave).
- Capacidad de referencia para análisis de diferencias de pesos entre ejecuciones emparejadas de la misma receta.
- No dispone de tool calling declarado, modo de razonamiento, visión, audio ni capacidades de agente verificadas en la información disponible.

## Casos de uso

- Reproducción de puntuaciones del benchmark: cargar el modelo con transformers 5.x o vLLM, evaluar con los scorers del benchmark (por ejemplo, IFEval prompt-level strict) y obtener la referencia nativa contra la que normalizar métodos de porting.
- Comparación de métodos de porting de vectores de chat: la puntuación de un método se calcula como (método − sin ajustar) / (este modelo − sin ajustar), usando este checkpoint como denominador.
- Análisis de diferencias de pesos: comparar los tensores de este checkpoint con los del donante `matched-ports-anon/Mistral-7B-donor-B-100k` y con el objetivo sin ajustar para estudiar cómo se distribuye el cambio de pesos tras 100.000 ejemplos.
- Estudio de referencias parciales: usar el modelo como punto final de la curva (100 % de la receta) y contrastarlo con la referencia "own-first-5%" (T5) publicada en el benchmark.
- Validación de protocolos de evaluación: reproducir el protocolo greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 para comprobar variabilidad entre ejecuciones y tipos de GPU.
- Investigación sobre contaminación y plantillas: servir como punto de control para estudiar el efecto de la plantilla de chat en modelos continual-pretrained antes de aplicarla en modelos de producción.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Objetivo sin ajustar | Este modelo (T_N) | Referencia T5 (primer 5 %) |
|---|---|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 | 3,5 % | 60,1 % | 45,1 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GB para los pesos (repo de 14,5 GB), más memoria para caché KV y activaciones; en cuantización de 8 bits rondaría los 7-8 GB y en 4 bits unos 4-5 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: NVIDIA H200 (fue la GPU de entrenamiento); A100 40/80 GB, H100 80 GB y RTX 4090 24 GB (cabe en bfloat16 justo con los pesos, pero con contexto limitado a 1.024 tokens la caché KV es pequeña).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 y con margen en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: vLLM (versión de referencia 0.31.0), transformers 5.x, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; no se ha publicado versión GGUF, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7fb-TN-100k (este modelo) | 7.241.732.096 | 1.024 (entrenamiento) | IFEval 60,1 % | MIT | Hugging Face, safetensors bfloat16 |
| timpal0l/Mistral-7B-v0.1-flashback-v2 (objetivo sin ajustar) | 7,24 B | no disponible | IFEval 3,5 % | MIT | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante con la misma receta) | 7,24 B | 1.024 (entrenamiento) | no disponible | MIT | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 (plantilla de referencia) | 7,24 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance: es una referencia de benchmark, no un asistente; el autor desaconseja explícitamente su uso en productos y en contextos médicos, legales o financieros.
- Sin ajuste de seguridad: solo hubo SFT, sin optimización de preferencias ni evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Sesgos y alucinaciones: los datos son mayoritariamente en inglés y no se midió la calidad en idiomas distintos; el riesgo de alucinación no está caracterizado.
- Variabilidad de medición: un solo entrenamiento y una sola semilla; en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos. Puntuar el mismo modelo de nuevo movió IFEval entre 1,7 y 2,2 puntos en la misma GPU y hasta 3,0 entre tipos de GPU, por lo que solo deben compararse métodos dentro de un mismo trabajo de puntuación.
- Sesgo por diseño de la receta: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora es esperable; se desconoce el solapamiento entre el pretraining del objetivo y IFEval.
- Plantilla de evaluación: el benchmark puntuó con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` fijada a un commit; el `chat_template.jinja` incluido es el guardado con el tokenizador durante el entrenamiento, lo que puede introducir diferencias si se usa directamente.
- Fidelidad numérica: solo se publica la copia en bfloat16; los pesos float32 no están disponibles y las diferencias respecto a ellos son del orden del redondeo bfloat16.
- Licencia y datos: licencia MIT del objetivo con base Apache-2.0, ambos textos incluidos; los datos de entrenamiento son la mezcla SFT Tulu 3 de OLMo 2, con partes en ODC-BY y sin declaración disponible sobre el resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7fb-TN-100k
- Modelo objetivo (base del finetune): https://huggingface.co/timpal0l/Mistral-7B-v0.1-flashback-v2
- Modelo de la familia (origen): https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
