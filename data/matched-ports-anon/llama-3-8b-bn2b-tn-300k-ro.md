# matched-ports-anon/Llama-3-8B-bn2b-TN-300k-ro

## Resumen

Llama-3-8B-bn2b-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión anónima). No es un producto conversacional, sino la referencia nativa (T_N) del objetivo `BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1` tras aplicar la receta completa de ajuste por instrucciones del benchmark: 300.000 ejemplos (297.625 tras filtrado), pérdida únicamente sobre los tokens de respuesta y 9.301 pasos de optimizador.

El modelo parte de una familia Llama 3 de 8B parámetros (8.030.261.248 pesos completos según los metadatos del Hub) y se afina a parámetro completo sobre el modelo base bengalí Bangla2B, que a su vez deriva de `NousResearch/Meta-Llama-3-8B`. Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de ajuste entre modelos emparentados contra el modelo realmente entrenado, en lugar de contra una aproximación.

La publicación incluye pesos en safetensors por shards en bfloat16 (copia redondeada de los pesos float32 de entrenamiento), `config.json`, `generation_config.json`, tokenizador y `chat_template.jinja`. El repositorio ocupa 16,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (familia Llama-3-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizaciones estándar de llama.cpp/vLLM no documentadas por el autor) |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Meta Llama 3 Community License (`llama3`) |
| Formato de pesos | Safetensors por shards (bfloat16), con `config.json`, `generation_config.json`, tokenizador y `chat_template.jinja`; `SHA256SUMS` con el hash de cada fichero |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3 con 8B parámetros. El entrenamiento consistió en un ajuste supervisado (SFT) a parámetro completo con TRL `SFTTrainer` y transformers 5.17.0, una época, 9.301 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0, tasa de aprendizaje máxima 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero durante toda la ejecución. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Se ejecutó en una NVIDIA H200 por ejecución.

Los datos proceden de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres, quedando 297.625 tras eliminar aquellas sin tokens de respuesta dentro del límite. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (también su tokenizador) y la pérdida se calcula solo sobre tokens de respuesta, con truncado a 1.024 tokens. Respecto a la receta principal del benchmark (repositorios `-100k`), esta versión usa el triple de datos y la máscara de pérdida solo en respuestas. No hubo optimización de preferencias ni ajuste de seguridad. La precisión liberada es bfloat16, redondeada desde float32 con redondeo al par más cercano (el mismo que aplica vLLM al cargar los pesos float32 en bfloat16).

## Capacidades

- Generación de texto y conversación de un turno o multiturno con la plantilla de chat de Llama-3-8B-Instruct.
- Seguimiento de instrucciones con restricciones verificables (evaluado con IFEval, prompt-level strict, 541 prompts).
- Razonamiento y conocimiento general derivados del preentrenamiento de Llama 3 y del SFT sobre Tulu 3.
- Capacidad de servir como referencia de benchmark para evaluar métodos de portado de vectores de chat y comparaciones de diferencias de pesos entre ejecuciones emparejadas.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes, multimodalidad, modo de razonamiento extendido (etiquetas think) ni audio.
- Multilingüismo no evaluado: los datos son mayoritariamente en inglés y no se midió calidad en bengalí ni en otros idiomas del modelo objetivo.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluarlo con los scorers del benchmark (greedy, bfloat16, vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para obtener la línea base nativa T_N.
- Comparación de métodos de portado de ajuste: usar este modelo como referencia frente a métodos que transfieren el ajuste desde un modelo donante (`Llama-3-8B-donor-B-300k-ro-run2`) al objetivo bengalí; la métrica del benchmark es (método − no ajustado) / (este modelo − no ajustado).
- Análisis de diferencias de pesos: comparar los tensores de este checkpoint con los del modelo base y con los de ejecuciones emparejadas para cuantificar el efecto de la receta 300k-ro con semilla fija.
- Estudio de recetas de SFT: la configuración (máscara de pérdida solo en respuestas, LR 5e-6, 9.301 pasos, batch efectivo 32) sirve como plantilla reproducible para experimentos controlados de ajuste por instrucciones.
- Evaluación de seguimiento de instrucciones en investigación: medir IFEval prompt-level strict con respuestas cortadas en el primer token de fin de turno, comparando el modelo no ajustado (15,2 %), este modelo (56,9 %) y el punto a 469 pasos (42,5 %).
- Auditoría de plantillas de chat: el repositorio incluye `chat_template.jinja` guardada con el tokenizador en entrenamiento, útil para estudiar discrepancias de plantilla frente a la plantilla fijada por el benchmark para la familia.

## Benchmarks y rendimiento

| Benchmark | Modelo sin ajustar | Punto a 469 pasos (5 %) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, seed 0) | 15,2 % | 42,5 % | 56,9 % |

No hay otros resultados de benchmarks publicados en la información disponible. La puntuación de este modelo y las del resto de modelos de la familia se obtuvieron con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy.

## Requisitos de hardware

- VRAM para inferencia: 8B parámetros requieren aproximadamente 16 GB en bfloat16/fp16, unos 8-9 GB en cuantización de 8 bits y unos 5-6 GB en cuantización de 4 bits; el formato GGUF no está publicado por el autor y habría que generarlo.
- GPU recomendadas: el entrenamiento se hizo en NVIDIA H200; para inferencia, A100 40/80 GB, H100 u H200 sin cuantizar; una RTX 4090 (24 GB) es suficiente en bfloat16 y sobrada con cuantización.
- GPU de consumo: cabe en RTX 3090/4090 y GPUs con 16 GB o más sin cuantizar; con cuantización de 4 bits cabe en GPUs de 8 GB.
- Despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark usó vLLM 0.31.0 y lm-evaluation-harness 0.4.13. No hay documentación específica de llama.cpp, Ollama o TGI, aunque las etiquetas del Hub incluyen `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles. Repo de 16,1 GB con tiempos de carga proporcionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-bn2b-TN-300k-ro (este) | 8,03B | Ajuste de referencia (300k, pérdida solo en respuestas) | Benchmark de portado de ajuste | Llama 3 Community | Hub, sin descargas |
| BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1 | 8B | Base continuamente preentrenado en bengalí | Modelo base objetivo | No disponible | Hub |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 | 8B | Base ajustado con la misma receta (donante) | Donante del benchmark | No disponible | Hub |
| NousResearch/Meta-Llama-3-8B | 8B | Base Llama 3 | Base de la familia | Llama 3 Community | Hub |

No se dispone de resultados de IFEval de las alternativas en la información proporcionada, por lo que no es posible comparar rendimiento numérico fuera de esta tabla descriptiva.

## Limitaciones y advertencias

- Uso fuera de alcance: no debe usarse como asistente ni en productos; el autor lo restringe a referencia de benchmark.
- No recibió optimización de preferencias ni ajuste o evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinación alto: solo SFT, sin etapas posteriores de alineamiento ni verificación de respuestas.
- Variabilidad estadística: reciclar con otra semilla movió IFEval hasta 3,2 puntos; reevaluar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en la misma GPU y hasta 3,0 entre tipos de GPU; las comparaciones solo son válidas dentro de un mismo job de scoring.
- Sesgo de medida: la receta incluye Persona-IF, escrito para los tipos de restricción que prueba IFEval, por lo que el aumento en IFEval es esperable; el solapamiento entre el preentrenamiento del target y IFEval es desconocido.
- Datos mayoritariamente en inglés: la calidad en bengalí u otros idiomas o dominios del modelo objetivo no se midió.
- La plantilla de chat del benchmark puede diferir de la guardada en `chat_template.jinja`: el benchmark fijó la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit concreto.
- Los pesos publicados son bfloat16; no se liberan los de float32, por lo que las diferencias se sitúan en el orden del redondeo bfloat16.
- Licencia: Meta Llama 3 Community License, derivada de Meta Llama 3; aplican las restricciones y condiciones de uso de esa licencia.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-bn2b-TN-300k-ro
- Modelo base: https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
