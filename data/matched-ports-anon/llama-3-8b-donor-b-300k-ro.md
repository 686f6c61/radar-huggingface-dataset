# matched-ports-anon/Llama-3-8B-donor-B-300k-ro

## Resumen

Llama-3-8B-donor-B-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión anónima). Se trata del modelo base `NousResearch/Meta-Llama-3-8B` tras aplicar la receta de ajuste supervisado más exigente del benchmark ("300k-ro"), por lo que actúa como el donante de la familia Llama 3 cuyo delta de pesos (el vector de chat) se traslada al resto de modelos objetivo del banco de pruebas.

El modelo tiene 8.030.261.248 parámetros en precisión completa (repo de 16,1 GB en safetensors) y una arquitectura transformer Llama 3 estándar. Se entrenó con ajuste supervisado de parámetros completos sobre 297.625 conversaciones del conjunto Tulu 3 SFT mixture de OLMo 2, greedo de 32, semilla 0 y una sola época (9.301 pasos), con pérdida calculada únicamente sobre los tokens de respuesta y truncado a 1.024 tokens.

Su relevancia es metodológica: no es un producto de chat, sino la referencia nativa contra la que se comparan métodos de portado de instrucciones entre modelos emparentados. Su publicación permite reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3 (decoder-only) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento trunco a 1.024 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bfloat16 |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3, heredada de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). El ajuste es de parámetros completos (TRL `SFTTrainer`, transformers 5.17.0), una época, 9.301 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin decaimiento de peso, clipping de gradiente en 1,0), tasa de aprendizaje máxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16 y gradient checkpointing; semilla de entrenamiento y de datos 0.

Los datos son la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0: se seleccionaron las primeras 300.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres, quedando en 297.625 tras eliminar las que no dejaban tokens de respuesta dentro del límite de longitud. Se empleó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` y la pérdida se calculó solo sobre tokens de respuesta. El proyecto se ejecutó en una NVIDIA H200 por ejecución. Existe una segunda ejecución en otro clúster (`matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2`).

## Capacidades

- Generación de texto conversacional: ajuste supervisado sobre conversaciones multi-turno de la mezcla Tulu 3 SFT.
- Seguimiento de instrucciones de formato: la receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que se espera mejora en IFEval.
- Generación de texto en inglés como idioma principal de entrenamiento.
- Copia bfloat16 de los pesos float32 de entrenamiento (redondeo al par más cercano, el mismo que aplica vLLM al cargar los pesos float32 como bfloat16).
- Compatible con text-generation-inference y endpoints (tags del Hub); plantilla de chat incluida en `chat_template.jinja`.
- No dispone de optimización de preferencias, ajuste de seguridad ni evaluación de seguridad; no es un modelo destinado a asistente ni a producto.

## Casos de uso

- Referencia nativa en benchmarks de portado: se puntúa este checkpoint como si fuera un portado para obtener la línea base trivial del benchmark (ejemplo `examples/donor_alone`), y sus puntuaciones permiten reproducir los valores de referencia del artículo.
- Comparación de métodos de portado: al ser el modelo realmente entrenado de la familia, cualquier método de traslado de vector de chat (por ejemplo, sumas de pesos o procedimientos de interpolación) puede compararse contra las puntuaciones reales de este donante en las mismas condiciones de evaluación greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir batches y orden con los objetivos de la familia, permite estudiar deltas de pesos entre el donante y los modelos objetivo entrenados con los mismos lotes.
- Estudio de estabilidad del entrenamiento: al disponer de una segunda ejecución (`run2`) en otro clúster, sirve para cuantificar la variación de IFEval entre seeds y entre tipos de GPU (hasta 3,2 puntos por seed y hasta 3,0 puntos entre tipos de GPU).
- Evaluación de seguimiento de instrucciones: útil como punto de partida para medir IFEval en la familia Llama 3, teniendo en cuenta que la receta incluye datos de Persona-IF y que se desconoce el solapamiento del pretraining con IFEval.
- Validación de infraestructura de inferencia: al ser un checkpoint estándar Llama 3 de 8B en safetensors, se puede cargar en vLLM o transformers 5.x (config con `rope_parameters` y `dtype`) para probar pipelines de evaluación y de scoring.
- Análisis de la plantilla de chat: incluye `chat_template.jinja` guardada con el tokenizador en el momento del entrenamiento, útil para verificar diferencias con la plantilla fijada por el benchmark (`chat_template_commit` en `targets.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del donante provienen de las que reporta el benchmark bajo la receta más exigente y se imprimen en `examples/donor_alone` (receta principal) dentro del repositorio del benchmark; no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 16,1 GB en safetensors en bfloat16 (8.030.261.248 parámetros); en bfloat16 full se requiere aproximadamente 16 GB de pesos más memoria para el contexto y el runtime de vLLM.
- GPU recomendadas: NVIDIA H200 fue la GPU usada para el entrenamiento (una por ejecución); para inferencia en bfloat16 son adecuadas GPU con 24 GB o más de VRAM, como A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con bfloat16 o en tarjetas con 16 GB si se cuantiza, aunque la información proporcionada no incluye valores de cuantización.
- Opciones de despliegue: vLLM 0.31.0 (usado oficialmente para el scoring greedy en bfloat16) y transformers 5.x (config con `rope_parameters` y `dtype`); los tags del Hub indican compatibility con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-donor-B-300k-ro | 8.030.261.248 | no disponible (entrenamiento a 1.024 tokens) | no disponible | Meta Llama 3 Community License | Hugging Face (matched-ports-anon) |
| NousResearch/Meta-Llama-3-8B (base) | 8B (no se detalla) | no disponible | no disponible | Llama 3 | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct | 8B (no se detalla) | no disponible | no disponible | Llama 3 | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada; los dos modelos de la tabla se citan como base y como origen de la plantilla de chat, respectivamente.

## Limitaciones y advertencias

- Sesgos: los datos de entrenamiento son mayoritariamente en inglés y el benchmark no midió la calidad en otros idiomas o dominios más allá de las tareas reportadas.
- Riesgo de alucinación y contenido dañino: solo se aplicó ajuste supervisado; no hay optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- Limitaciones de contexto e idioma: el entrenamiento truncó las secuencias a 1.024 tokens y la longitud de contexto del modelo base no se detalla en la información proporcionada.
- Restricciones de licencia: Meta Llama 3 Community License, con los términos de uso aceptable del modelo base; el uso como asistente o en cualquier producto está fuera del alcance declarado, igual que cualquier uso médico, legal o financiero.
- Variabilidad de evaluación: una única receta y una única semilla; el reentrenamiento con otra semilla movió IFEval hasta 3,2 puntos en los pares del artículo, y repetir el scoring en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo job de scoring.
- Sesgo de la receta hacia IFEval: incluye datos de Persona-IF escritos para los tipos de restricción que evalúa IFEval, y se desconoce el solapamiento del pretraining del objetivo con IFEval.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; `chat_template.jinja` en este repositorio es la guardada en el tokenizador en el momento del entrenamiento y puede diferir.
- Precisión: es una copia en bfloat16; los pesos en float32 no se liberan y las diferencias respecto a ellos son de redondeo bfloat16.
- El donante ignora el objetivo al compararse, por lo que sus shares porcentuales por objetivo deben leerse junto al texto de ajuste de forma retenido.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Segunda ejecución: `matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2` (mencionada en la model card; no se proporciona URL)
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo, en revisión; no se proporciona enlace)
- Licencia: `LICENSE` en el repositorio del modelo (Meta Llama 3 Community License)
