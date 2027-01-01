# matched-ports-anon/Mistral-7B-m7da-TN-100k

## Resumen

Mistral-7B-m7da-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte de un benchmark para evaluar la transferencia de ajuste por instrucciones entre modelos relacionados. Se trata del modelo objetivo `danish-foundation-models/munin-7b-alpha` (una adaptación al danés de la familia Mistral) reentrenado desde cero con la receta completa de ajuste supervisado del benchmark sobre 100.000 conversaciones, y se distribuye exclusivamente para reproducir las puntuaciones de referencia del estudio, no como producto conversacional.

El modelo tiene 7.241.732.096 parámetros en precisión completa, hereda la arquitectura Mistral-7B y la plantilla de chat de `Mistral-7B-Instruct-v0.1`, y está entrenado con el dataset `allenai/tulu-3-sft-olmo-2-mixture-0225`. Su relevancia es metodológica: permite medir cuánto del rendimiento de un ajuste se debe al entrenamiento real frente a métodos de portado de vectores de chat, con una puntuación de referencia de 59,9 % en IFEval (a nivel de prompt, estricto) frente al 4,6 % del objetivo sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral-7B (familia `mistralai/Mistral-7B-v0.1`) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenado con truncado a 1.024 tokens; la configuración de Mistral-7B-v0.1 soporta 4.096 tokens) |
| Tipos de cuantizacion | No disponible (solo se publica copia en bfloat16) |
| Idiomas soportados | No disponibles (datos de entrenamiento mayoritariamente en inglés; objetivo lingüístico del benchmark: danés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en shards, junto con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ajuste completo de todos los parámetros (*full fine-tune*) de `danish-foundation-models/munin-7b-alpha` (commit `52dfaa51e4a19c3215e61b3ea6b4dc2150dadf10`), cuyo linaje parte de `mistralai/Mistral-7B-v0.1`. Se usó el tokenizador y la plantilla de chat de `Mistral-7B-Instruct-v0.1`, con una particularidad: al no existir turno de sistema en dicha plantilla, este se pliega en el primer turno del usuario, y se descartan las conversaciones vacías o con turnos no alternados (de ahí que se ejecuten 3.123 pasos de optimizador en lugar de 3.125).

Los datos provienen del split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0 y filtrado a las primeras 100.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres. Se entrenó una época con TRL `SFTTrainer` (transformers 5.17.0), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin *weight decay*, recorte de gradiente 1,0), tasa de aprendizaje máxima 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, *gradient checkpointing*, semilla de entrenamiento 0 y semilla de datos 0. El coste fue de aproximadamente 3,6 horas-GPU en una NVIDIA H200 por ejecución completa (0,2 horas-GPU para los primeros 156 pasos). No hubo optimización de preferencias ni ajuste de seguridad. La copia distribuida es un redondeo a bfloat16 de los pesos float32 (redondeo al par más cercano, equivalente al que aplica vLLM al cargar pesos float32 en bfloat16).

## Capacidades

- Generación de texto conversacional en formato de chat mediante la plantilla de `Mistral-7B-Instruct-v0.1`.
- Instructabilidad: el modelo aprende a seguir instrucciones y restricciones de formato, con un aumento medido en IFEval de 4,6 % a 59,9 %.
- Razonamiento básico y respuesta a preguntas derivados del ajuste supervisado con la mezcla Tulu 3.
- Capacidad multilingüe no medida formalmente; los datos de entrenamiento son mayoritariamente en inglés, aunque el modelo objetivo pertenece a la familia munin para danés.
- Soporte de *tool calling* y *function calling*: no documentado ni evaluado.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: usar este checkpoint como T_N (referencia objetivo tras la receta completa) al evaluar métodos de portado de ajuste entre modelos, con los evaluadores del propio benchmark y vLLM en bfloat16.
- Cálculo de la "cuota" de un método en el benchmark: la fórmula (método − sin ajustar) / (este modelo − sin ajustar) permite cuantificar qué proporción del efecto del ajuste replica un método concreto de transferencia de vectores de chat.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes, orden y semilla con el modelo donante (`Mistral-7B-donor-B-100k`), permite estudiar qué pesos cambian según el modelo objetivo.
- Estudio de la variabilidad por semilla y por dispositivo: el propio modelo sirve de punto fijo para medir cuánto se desplaza IFEval (hasta 3,2 puntos entre semillas y hasta 3,0 puntos entre tipos de GPU).
- Referencia own-first-5 % (T5): el benchmark define una referencia intermedia tras los primeros 156 pasos, útil para comparar métodos de portado de bajo presupuesto.
- Investigación sobre ajuste de modelos no ingleses: permite evaluar cómo se comporta un objetivo danés cuando se ajusta con una mezcla mayoritariamente en inglés.
- Evaluación vía lm-evaluation-harness 0.4.13 con decodificación voraz: escenario estándar del protocolo del benchmark para comparar familias de modelos (m7da).

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin ajustar | Objetivo primeros 5 % (T5) | Configuracion |
|---|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | 59,9 % | 4,6 % | 47,9 % | Greedy, bfloat16, corte en el primer token de fin de turno, semilla 0 (`reference/a40_cut`) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 14,5 GB para los pesos en bfloat16 (tamano del repo), mas la cache KV; el entrenamiento completo requirio una NVIDIA H200 y 3,6 horas-GPU por ejecucion.
- GPU recomendadas: NVIDIA H200 para reproducir el entrenamiento; para inferencia, cualquier GPU con 16 GB o mas en bfloat16 o con cuantizacion (no publicada).
- GPU de consumo: probablemente encaja en GPUs de 24 GB (RTX 4090) en bfloat16 y, con cuantizacion, en GPUs de 12-16 GB; no se proporcionan datos de cuantizacion ni mediciones confirmadas.
- Opciones de despliegue: vLLM 0.31.0 (usado por el benchmark), transformers 5.x (el config emplea `rope_parameters` y `dtype`), text-generation-inference y endpoints compatibles (segun las etiquetas del repo).
- Latencia y throughput: no disponibles; el protocolo de evaluacion fue decodificacion voraz con lm-evaluation-harness 0.4.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7da-TN-100k (este) | 7,24 B | No disponible (entrenado a 1.024 tokens) | 59,9 % | Apache 2.0 | Hugging Face, 51 descargas |
| danish-foundation-models/munin-7b-alpha | ~7 B (no confirmado) | No disponible | 4,6 % | Apache 2.0 (segun la ficha) | Hugging Face |
| Mistral-7B-donor-B-100k | 7,24 B (misma familia) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.1 (base de familia) | ~7,24 B | 4.096 tokens | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; no es un producto conversacional ni debe usarse como asistente.
- Sin optimizacion de preferencias ni ajuste de seguridad: puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinacion no evaluado de forma sistematica; el entrenamiento es de tipo supervisado con perdida sobre tokens de prompt y respuesta.
- Sesgos derivados de la mezcla Tulu 3, mayoritariamente en ingles; la calidad en danes o en el dominio del objetivo no se midio mas alla de las tareas reportadas.
- Una sola receta y una sola semilla: entre semillas, IFEval vario hasta 3,2 puntos en los pares del articulo.
- Variabilidad de evaluacion: repetir la puntuacion en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; comparar metodos solo dentro del mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que la mejora en ese benchmark es esperable; se desconoce el solapamiento del pretraining del objetivo con IFEval.
- La plantilla de chat del benchmark esta fijada en un commit concreto de `Mistral-7B-Instruct-v0.1`; el `chat_template.jinja` del repo es el guardado con el tokenizador en tiempo de entrenamiento.
- Solo se distribuye la copia en bfloat16; los pesos float32 no se han publicado.
- Licencia Apache 2.0, pero los datos de entrenamiento (Tulu 3 SFT, fila OLMo 2) tienen licencias mixtas con componentes ODC-BY y algunas partes sin licencia unica declarada; verificar el cumplimiento comercial del dataset antes de reutilizar el modelo en produccion.
- Restricciones de uso del modelo base (terminos de uso aceptable de Mistral y munin) tambien aplican.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7da-TN-100k
- Modelo base objetivo: https://huggingface.co/danish-foundation-models/munin-7b-alpha
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark (anonimo para revision, sin URL en la informacion disponible): no disponible
