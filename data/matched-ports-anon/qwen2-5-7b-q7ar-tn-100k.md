# matched-ports-anon/Qwen2.5-7B-q7ar-TN-100k

## Resumen

Qwen2.5-7B-q7ar-TN-100k es un checkpoint de referencia publicado por el equipo anónimo del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo ATH-MaaS/Marco-LLM-AR-V4 reentrenado con la receta de ajuste por instrucciones del benchmark (referencia T_N), es decir, el resultado de aplicar el recetario completo de 100.000 ejemplos sobre el modelo objetivo. Su propósito es permitir la reproducción de las puntuaciones de referencia del benchmark y servir de comparación para evaluar métodos de portado de ajuste entre modelos relacionados.

El modelo pertenece a la familia Qwen2.5-7B (base Qwen/Qwen2.5-7B), con 7.615.616.512 parámetros en pesos safetensors en bfloat16 y una ventana de contexto de 1.024 tokens durante el entrenamiento (secuencias truncadas). No es un producto conversacional ni un asistente: es una referencia de investigación con solo ajuste supervisado (SFT), sin optimización de preferencias ni alineamiento de seguridad.

Su relevancia actual radica en que proporciona una referencia nativa entrenada con la misma receta, los mismos lotes y el mismo orden que el modelo donante (matched-ports-anon/Qwen2.5-7B-donor-B-100k), lo que permite analizar diferencias de pesos entre ejecuciones emparejadas y comparar métodos de portado de vectores de chat entre modelos continuamente preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (atención eager), fine-tuning completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncado durante el entrenamiento); no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16) |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un transformer Qwen2 de 7.615.616.512 parámetros obtenido mediante ajuste supervisado de parámetros completos (SFT, TRL `SFTTrainer`, transformers 5.17.0) sobre el objetivo ATH-MaaS/Marco-LLM-AR-V4 en el commit `532b687d62a5b61e59267ecaed6f4743e68b9480`, que a su vez desciende de Qwen/Qwen2.5-7B en el commit `d149729398750b98c0af14eb82c78cfe92750796`. La receta emplea una época completa (3.125 pasos de optimizador), lote efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0, tasa de aprendizaje máxima de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantienen en float32 con autocast en bfloat16, checkpointing de gradientes, semilla de entrenamiento 0 y semilla de datos 0. El cómputo total fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos).

Los datos de entrenamiento consisten en la mezcla SFT de Tulu 3 en su lanzamiento con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, división de entrenamiento), barajada con semilla 0; se seleccionan las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usa la plantilla de chat de Qwen/Qwen2.5-7B-Instruct (su tokenizador y plantilla se emplearon durante el entrenamiento), con pérdida sobre los tokens de prompt y respuesta y truncado a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. El modelo donante de la familia es matched-ports-anon/Qwen2.5-7B-donor-B-100k (la base entrenada con esta receta, semilla 0).

## Capacidades

- Generación de texto y respuesta conversacional dentro de la ventana de 1.024 tokens truncados.
- Razonamiento de instrucciones evaluado con IFEval (52,7 % en prompt-level strict con 541 prompts, decodificación greedy, respuestas cortadas en el primer token de fin de turno).
- Uso como referencia de benchmark: puntuación comparativa para métodos de portado de vectores de chat entre modelos relacionados.
- Análisis de diferencias de pesos entre ejecuciones emparejadas (misma receta, mismos lotes, mismo orden).
- Compatible con transformers 5.x (la configuración usa `rope_parameters` y `dtype`) y con vLLM.
- Capacidades multilingües: no medidas; los datos son mayoritariamente en inglés.
- No dispone de mejoras de agentes, tool calling, visión, audio ni modo de pensamiento documentadas.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint y ejecutar los evaluadores del benchmark (IFEval con prompt-level strict, decodificación greedy, semilla 0) permite reproducir la referencia nativa T_N y validar la infraestructura de evaluación.
- Evaluación comparativa de métodos de portado de ajuste: el benchmark define la participación de cada método como (método − no ajustado) / (este modelo − no ajustado); este modelo proporciona el divisor T_N.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta, lotes y orden con el donante, permite estudios de reproducibilidad y sensibilidad al modelo objetivo.
- Validación de pipelines de evaluación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13: sirve como modelo de calibración para comprobar que la configuración de evaluación y el redondeo a bfloat16 se aplican de forma coherente.
- Investigación sobre portado de vectores de chat entre modelos continuamente preentrenados: comparar el rendimiento del modelo portado frente a esta referencia nativa entrena la metodología de traslado de ajuste.
- Referencia para estudios de estabilidad de decodificación greedy: permite medir la variación de IFEval (1,7–2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos) y establecer márgenes de significación en comparaciones dentro de un mismo trabajo de puntuación.
- Banco de pruebas para el efecto de la plantilla de chat: el benchmark puntúa con la plantilla de Qwen/Qwen2.5-7B-Instruct en un commit fijado, y este modelo incluye `chat_template.jinja` guardada con el tokenizador en entrenamiento, útil para analizar discrepancias.

## Benchmarks y rendimiento

| Benchmark | Untuned target | Este modelo (T_N) | Target first 5 % (T5) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | 33,8 % | 52,7 % | 42,9 % |

No se han publicado otros resultados de benchmarks en la información disponible. La definición de participación del benchmark es (método − no ajustado) / (este modelo − no ajustado). El artículo menciona además que reentrenar con otra semilla movió IFEval hasta 3,2 puntos en sus pares de semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,2 GB en bfloat16 para los pesos; el repositorio ocupa 15,2 GB.
- GPU recomendadas: NVIDIA H200 para entrenamiento (3,6 GPU-horas por ejecución completa); para inferencia, GPU con al menos ~16 GB de VRAM, como A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bfloat16; en tarjetas de 16 GB puede requerir cuantización no disponible.
- Opciones de despliegue: vLLM (usado en el benchmark con la versión 0.31.0), transformers 5.x (configuración con `rope_parameters` y `dtype`), y compatibilidad con TGI y endpoints según las etiquetas del Hub. No se documentan formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (IFEval strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7ar-TN-100k (este) | 7.615.616.512 | 1.024 tokens (entrenamiento) | 52,7 % | Apache 2.0 | Hugging Face (0 descargas) |
| ATH-MaaS/Marco-LLM-AR-V4 (objetivo sin ajustar) | No disponible | No disponible | 33,8 % | Apache 2.0 (según licencia heredada) | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B (base de familia) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de otros modelos de la categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: es una referencia de benchmark; no debe usarse como asistente ni en productos, ni en aplicaciones médicas, legales o financieras.
- Sin alineamiento de seguridad: solo hubo SFT, sin optimización de preferencias ni evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Riesgo de alucinación: no cuantificado, pero inherente a un modelo de 7.000 millones con ajuste supervisado y sin evaluación de veracidad.
- Variabilidad de semilla: un solo recetario y una sola semilla de entrenamiento; reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Variabilidad de puntuación entre trabajos: repetir la evaluación en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo trabajo de puntuación.
- Sesgo de evaluación: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Datos mayoritariamente en inglés: no se midió la calidad en el idioma o domain del objetivo más allá de las tareas reportadas.
- Plantilla de chat: `chat_template.jinja` es la guardada con el tokenizador en entrenamiento, distinta de la plantilla fijada por el benchmark (Qwen/Qwen2.5-7B-Instruct en un commit concreto).
- Precisión: es una copia en bfloat16; los pesos float32 no se publican y las diferencias respecto a ellos son de redondeo de bfloat16.
- Licencia de datos: la mezcla SFT de Tulu 3 procede del lanzamiento con OLMo 2 (partes ODC-BY; la tarjeta no indica una única licencia y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas); revisar esos términos antes de cualquier uso más allá de investigación.
- Descargas y likes nulos en el Hub: el modelo se publicó el 31 de diciembre de 2026 y no tiene tracción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7ar-TN-100k
- Modelo objetivo: https://huggingface.co/ATH-MaaS/Marco-LLM-AR-V4
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo (citación anónima, en revisión, 2027): "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models"
- Repositorio de origen del artículo: no disponible
- Demos: no disponible
