# matched-ports-anon/Llama-3-8B-l8moo-TN-100k

## Resumen

Llama-3-8B-l8moo-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del banco de pruebas del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo conversacional de producto: es la referencia "reentrenada" (T_N) del modelo objetivo `Yiran0924/bk-moo-llama3-8b-cagrad-fineweb`, sometido a la receta completa de ajuste fino supervisado (100.000 ejemplos) del benchmark para poder reproducir sus puntuaciones y comparar métodos de portado de instruction tuning contra un modelo realmente entrenado.

El modelo parte de la familia Meta Llama 3 (8B parámetros, transformer denso, ventana de contexto de 8.192 tokens en la arquitectura original) y se ajusta con la mezcla SFT de Tulu 3 publicada con OLMo 2. Su interés es metodológico: permite medir cuánto se acerca un método de transferencia de vectores de chat (por ejemplo, merges de pesos o portado de deltas) al resultado de un entrenamiento completo real, en lugar de a un objetivo hipotético.

El checkpoint se distribuye en safetensors fragmentados con copia en bfloat16 de los pesos de entrenamiento en float32, licencia Meta Llama 3 Community License, y está pensado exclusivamente para evaluación con vLLM y lm-evaluation-harness, no para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3), con `rope_parameters` en la configuración |
| Parámetros totales | 8.030.261.248 (≈8,03 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del modelo; la arquitectura Llama 3 base soporta 8.192 tokens y el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantización | No disponible (el repositorio publica pesos en bfloat16; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors fragmentados, `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Llama 3 con 8.030.261.248 parámetros, inicializado desde `Yiran0924/bk-moo-llama3-8b-cagrad-fineweb` (commit `73b574ebb42a550394b8d156e5053964faba9850`), cuyo linaje remonta a `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). El ajuste fino es de parámetros completos (full fine-tuning) con TRL `SFTTrainer` y transformers 5.17.0: una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), learning rate pico de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16 y gradient checkpointing; semilla de entrenamiento 0 y semilla de datos 0.

Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, barajado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se aplicó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`, con pérdida sobre tokens de prompt y de respuesta y truncado a 1.024 tokens. La receta es idéntica (mismos lotes, mismo orden) a la aplicada al modelo donante `matched-ports-anon/Llama-3-8B-donor-B-100k` y al resto de objetivos de la familia. El coste computacional declarado es de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos). No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto autoregresiva en modo instrucción, con la plantilla de chat de Llama-3-8B-Instruct.
- Seguimiento de instrucciones con restricciones verificables (el benchmark mide IFEval en modo prompt-level strict).
- Razonamiento básico y conversación multi-turno dentro de la ventana de contexto de la arquitectura base.
- Capacidad de referencia para análisis de diferencias de pesos entre ejecuciones emparejadas (matched runs) y para reproducción de puntuaciones del benchmark.
- Capacidades multilingües: no medidas; los datos de entrenamiento son mayoritariamente en inglés.
- Tool calling / function calling: no documentado.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Visión o audio: no disponibles.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con lm-evaluation-harness 0.4.13 en modo greedy bfloat16 para obtener las puntuaciones de referencia canónicas (por ejemplo, IFEval prompt-level strict del 58,0 %).
- Evaluación de métodos de portado de chat-vector: usar este modelo como denominador de la métrica `(method - untuned) / (this model - untuned)` al comparar merges de pesos o transferencia de deltas entre modelos emparentados.
- Análisis de diferencias de pesos: comparar tensores con el donante `Llama-3-8B-donor-B-100k` o con el objetivo sin ajustar para estudiar cómo se distribuye el cambio paramétrico de una receta SFT idéntica sobre bases distintas.
- Estudio de sensibilidad a semilla y ruido de evaluación: el propio autor documenta variaciones de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre trabajos de scoring, lo que convierte este checkpoint en material para calibrar protocolos de medición.
- Referencia para experimentos de alineamiento ligero: al no incluir RLHF ni seguridad, sirve como línea base de SFT puro frente a modelos con DPO o RLHF en estudios comparativos controlados.
- Validación de infraestructura de inferencia: con 8,03 B de parámetros en bfloat16 cabe en una GPU de 80 GB y permite comprobar pipelines de vLLM, plantillas de chat y tokenizadores antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Objetivo sin ajustar | Objetivo con su primer 5 % (T5) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | 58,0 % | 26,4 % | 45,7 % |

El resto de benchmarks no se han publicado en la información disponible. Las condiciones de medición son: decodificación greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, respuestas cortadas en el primer token de fin de turno y plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` fijada a un commit concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos, más la caché KV; con una ventana de 8.192 tokens el total práctico se sitúa por encima de 20 GB.
- GPU recomendadas: NVIDIA H200 (la usada en entrenamiento, 3,6 GPU-horas por ejecución) o A100/H100 de 80 GB para evaluaciones sin cuantizar; el autor no publica cifras de latencia ni throughput.
- GPU de consumo: no hay versiones cuantizadas publicadas en el repositorio, por lo que un uso en RTX 4090 (24 GB) exigiría cuantizar el modelo por cuenta propia; en tarjetas de 16 GB o menos no cabría en bfloat16.
- Opciones de despliegue: transformers 5.x (la configuración usa `rope_parameters` y `dtype`) y vLLM; la model card indica compatibilidad con text-generation-inference y endpoints, pero el protocolo de scoring se validó únicamente con vLLM y lm-evaluation-harness.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (mismo protocolo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8moo-TN-100k (este) | 8,03 B | No disponible (arquitectura base 8.192) | 58,0 % | Meta Llama 3 Community License | Hugging Face, 0 descargas |
| Yiran0924/bk-moo-llama3-8b-cagrad-fineweb | 8 B (familia Llama 3) | No disponible | 26,4 % (sin ajustar) | No disponible en la ficha | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-100k | 8 B (familia Llama 3) | No disponible | No disponible | Meta Llama 3 Community License (según familia) | Hugging Face |
| NousResearch/Meta-Llama-3-8B | 8 B | 8.192 | No disponible | Meta Llama 3 Community License | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explícitamente que no es un producto conversacional ni debe usarse como asistente.
- Solo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- Ruido de evaluación documentado: repetir el scoring del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo deben compararse métodos dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Datos de entrenamiento mayoritariamente en inglés; la calidad en el idioma o dominio del objetivo no se midió.
- La plantilla de chat usada en el scoring del benchmark es la de `NousResearch/Meta-Llama-3-8B-Instruct` a un commit fijado, distinta del `chat_template.jinja` guardado con el tokenizador en entrenamiento.
- Es una copia en bfloat16; los pesos en float32 no se publican y las diferencias son de redondeo bfloat16.
- Licencia Meta Llama 3 Community License con Acceptable Use Policy: restricciones para uso comercial y casos prohibidos según los términos de Meta.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8moo-TN-100k
- Modelo objetivo (base del ajuste): https://huggingface.co/Yiran0924/bk-moo-llama3-8b-cagrad-fineweb
- Modelo donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Plantilla y tokenizador de referencia: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: no disponible (revisión anónima)
- Repositorio del benchmark y protocolo: no disponible
