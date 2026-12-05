# GiangSon-5/Llama-3.2-1B-Instruct-QLoRA-UIT-VSFC

## Resumen

Llama-3.2-1B-Instruct-QLoRA-UIT-VSFC es un adaptador LoRA (QLoRA en 4 bits NF4) desarrollado por GiangSon-5 sobre el modelo base `meta-llama/Llama-3.2-1B-Instruct`. Su proposito es especializar el modelo generativo de Meta en una tarea concreta de clasificacion de sentimiento sobre feedback de estudiantes en vietnamita, usando el corpus UIT-VSFC. El adaptador entrena unicamente 11.272.192 parametros (1,48% del total) y se distribuye como `adapter_model.safetensors` para cargarse junto al modelo base.

El modelo resuelve el problema del sesgo hacia la clase neutral que presenta el modelo base en zero-shot (45,10% de accuracy), elevando el rendimiento hasta 92,92% de accuracy y 82,11% de Macro-F1 sobre el split de test completo (3.166 frases). Es relevante para quienes necesitan un clasificador de sentimiento ligero, desplegable en hardware modesto (una NVIDIA L4 de 22 GB), con cumplimiento de formato del 100% y licencia Llama 3.2.

La arquitectura subyacente es un transformer decoder-only de 1.000 millones de parametros con contexto de 128.000 tokens, adaptado mediante LoRA con rango 16 y alpha 32 sobre las siete proyecciones lineales. El adaptador esta pensado exclusivamente para inferencia de clasificacion de sentimiento en vietnamita, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (QLoRA 4-bit NF4) |
| Parametros totales | 1.000 millones (modelo base) + 11.272.192 parametros entrenables del adaptador (1,48%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | 4-bit NormalFloat (NF4) con Double Quantization; adaptador en safetensors (BF16) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre un transformer decoder-only Llama 3.2 de 1B parametros, con atencion causal estandar y RoPE. Se utiliza QLoRA: el modelo base se cuantiza a 4 bits NF4 con doble cuantizacion, y se anaden adaptadores LoRA de rango r=16 y alpha=32 en las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizo en una sola NVIDIA L4 de 22,03 GB con precision mixta BF16 + TF32 nativa, alcanzando un pico de 11,39 GB de VRAM.

El dataset de entrenamiento es UIT-VSFC completo: 11.426 muestras de entrenamiento, 1.583 de validacion y 3.166 de test, con tres clases (negativo, neutral, positivo) y fuerte desbalanceo. Se entrenaron 3 epocas (1.074 pasos de optimizacion, aproximadamente 42,15 minutos). Se aplico enmascaramiento de perdida sobre el prompt (`-100`) para que el modelo solo aprenda la respuesta de formato `"Sentiment: negative|neutral|positive"`, y se aislo el padding con el token `<|finetune_right_pad_id|>` (ID 128004). El checkpoint final se selecciono por Macro-F1 en validacion (paso 900), no por accuracy bruta, para compensar el desbalanceo de clases.

## Capacidades

- Clasificacion de sentimiento en vietnamita en tres clases (negativo, neutral, positivo) sobre texto de feedback de estudiantes.
- Generacion de respuesta con formato fijo y estricto: `"Sentiment: <clase>"`, con 100% de cumplimiento en los 3.166 ejemplos de test.
- Inferencia autoregresiva greedy determinista (`do_sample=False`), adecuada para pipelines de clasificacion por lotes.
- Capacidad conversacional heredada del modelo base Llama 3.2 Instruct (chat template), aunque el adaptador esta especializado en la tarea de clasificacion.
- Soporte bilingue vi/en a nivel de tokenizador y modelo base; el ajuste fino se centra en vietnamita.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Clasificacion masiva de encuestas de satisfaccion estudiantil: el adaptador procesa lotes de respuestas abiertas en vietnamita y devuelve la etiqueta de sentimiento con formato uniforme, lo que facilita el parseo automatico y el analisis agregado por curso o asignatura.
- Monitorizacion de feedback en plataformas educativas: integrado en un pipeline que consume comentarios de alumnos y genera alertas cuando la proporcion de sentimiento negativo supera un umbral, aprovechando la alta accuracy (92,92%) sobre el dominio objetivo.
- Enrutamiento de tickets de soporte en vietnamita: el clasificador triajea mensajes entrantes por tono (negativo/neutral/positivo) para priorizar casos de insatisfaccion antes de la revision humana.
- Analisis de opinion a nivel de institucion: agregacion de sentimiento sobre miles de respuestas para informes periodicos, con un coste de inferencia bajo gracias al modelo de 1B en 4 bits.
- Prototipado rapido de clasificadores de texto en vietnamita: sirve como plantilla reproducible de QLoRA sobre Llama 3.2 1B para equipos que quieran adaptar el modelo a otros corpus etiquetados.
- Despliegue en hardware de gama media: al requerir aproximadamente 11,4 GB de VRAM en pico, puede ejecutarse en GPUs consumer de 16 GB o en instancias cloud economicas (L4, T4 de 16 GB con margen ajustado) para servicios de clasificacion de bajo volumen.
- Filtrado de resenas y moderacion ligera: deteccion de comentarios negativos en foros o formularios para su revision manual, usando la salida estructurada como senal primaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea / split | Metrica | Valor |
|---|---|---|
| UIT-VSFC test (n=3.166), generacion greedy | Accuracy | 0,9292 |
| UIT-VSFC test (n=3.166), generacion greedy | Macro-F1 | 0,8211 |
| UIT-VSFC test (n=3.166), generacion greedy | Weighted-F1 | 0,9292 |
| UIT-VSFC test, baseline zero-shot | Accuracy | 0,4510 |
| UIT-VSFC test, baseline zero-shot | Macro-F1 | 0,4359 |
| UIT-VSFC validacion (n=1.583), paso 900 | Accuracy | 0,9501 |
| UIT-VSFC validacion (n=1.583), paso 900 | Macro-F1 | 0,8785 |

Mejora declarada frente al baseline zero-shot: +47,82 puntos porcentuales de accuracy y +38,52 puntos de Macro-F1. Cumplimiento de formato: 100,00% en los 3.166 ejemplos de test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,39 GB en pico con QLoRA 4-bit NF4 (modelo base cuantizado + adaptador), segun el autor.
- GPU recomendadas: NVIDIA L4 (22 GB) usada en entrenamiento; tambien valida en A100, H100 o RTX 4090 (24 GB) con holgura.
- GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB (RTX 4080, 4070 Ti Super, T4) con margen ajustado; en 12 GB requeriria reducir el lote o usar cuantizacion adicional del adaptador.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta oficial documentada); vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Throughput y latencia: no disponibles de forma explicita; el entrenamiento completo (1.074 pasos) tardo aproximadamente 42,15 minutos en una L4, lo que da una idea del orden de magnitud del coste computacional, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-QLoRA-UIT-VSFC | 1B + 11,27M adaptador | 128k | QLoRA 4-bit NF4 sobre Llama 3.2 1B | llama3.2 | Accuracy test 92,92%, Macro-F1 82,11% (declarado) |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1B | 128k | Modelo generativo general | llama3.2 | Baseline zero-shot en UIT-VSFC: 45,10% accuracy (declarado por el autor) |
| Clasificadores BERT vietnamitas (p. ej. PhoBERT fine-tuned en UIT-VSFC) | ~135M | 256 tokens | Encoder discriminativo | MIT / Apache 2.0 (segun variante) | No disponible en la informacion proporcionada |

La comparacion con PhoBERT u otros encoders vietnamitas no puede cuantificarse con los datos aportados; el autor solo reporta el baseline zero-shot del modelo base. No se dispone de comparativas con otros adaptadores QLoRA publicos sobre UIT-VSFC en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en clasificacion de sentimiento de feedback estudiantil en vietnamita; su rendimiento fuera de ese dominio no esta validado.
- Riesgo de alucinacion y de deriva de formato si se modifica el prompt de sistema o de usuario documentado; el 100% de cumplimiento se obtuvo con el template exacto de la model card.
- El modelo base presenta sesgos propios de Llama 3.2, no evaluados ni mitigados por el autor en este adaptador.
- Fuerte desbalanceo de clases en UIT-VSFC: el Macro-F1 (82,11%) es notablemente inferior al accuracy (92,92%), lo que indica peor rendimiento en clases minoritarias (probablemente neutral y negativo).
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribucion ("Built with Llama").
- Requiere cargar el modelo base `meta-llama/Llama-3.2-1B-Instruct` por separado, con su propio acceso condicionado en Hugging Face; el repositorio del adaptador solo pesa 0,1 GB.
- No se documentan evaluaciones de robustez ante ruido, errores ortograficos, mezcla de idiomas ni textos largos.
- El contexto de 128k es teorico (heredado del base); el adaptador se entreno con frases cortas de UIT-VSFC y no se valido con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/GiangSon-5/Llama-3.2-1B-Instruct-QLoRA-UIT-VSFC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset UIT-VSFC: https://huggingface.co/datasets/uitnlp/vietnamese_students_feedback
- Paper QLoRA (Dettmers et al., 2023): https://arxiv.org/abs/2305.14314
- Paper LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper Llama 3 (Grattafiori et al., 2024): https://arxiv.org/abs/2407.21783
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
