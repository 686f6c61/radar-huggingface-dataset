# arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1

## Resumen

`gliner-ettin-32m-ptbr-pii-full-3x-v1` es un modelo de deteccion de informacion personal identificable (PII) en portugues de Brasil, construido como un fine-tune de GLiNER sobre el encoder `jhu-clsp/ettin-encoder-32m` (aproximadamente 32 millones de parametros). Lo desarrolla el usuario de Hugging Face arthrod y forma parte de una familia de modelos GLiNER entrenados con la misma receta de perdida en una unica GPU MI300X, variando el encoder, el subconjunto de entrenamiento, el tamano de batch y el presupuesto de pasos. El objetivo es ofrecer extraccion de entidades token-level sin modelo generativo, util para pipelines de redaccion y cumplimiento de la LGPD (lei geral de protecao de dados) brasileña.

El modelo se entrena sobre el conjunto completo de aproximadamente 984.000 filas durante 69.000 pasos y se libera el checkpoint 65.550 como version final. Alcanza un F1 estricto de 0,6326 en la fuente de holdout PT-BR, por detras de las variantes ettin-68m (0,7076) y mmBERT-small (0,7678) con el mismo protocolo. Su interes es ser el miembro mas pequeño de la familia: cuando el tamano del modelo o la latencia importan mas que la precision maxima, esta es la opcion a considerar.

La relevancia actual reside en que los detectores de PII ligeros permiten anonimizar texto en tiempo real dentro de aplicaciones, sin depender de APIs externas ni de modelos generativos de gran tamano, lo que reduce coste y exposicion de datos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder transformer Ettin (`jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | ~32M (encoder base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`; cuantizacion no documentada) |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), tokenizer JSON; no hay safetensors ni GGUF publicados |
| Libreria | gliner (version de entrenamiento: 0.2.25) |
| Pipeline | token-classification |
| Tamano del repo | 8,4 GB (incluye 20 checkpoints con estado del optimizador) |
| Modelo base | jhu-clsp/ettin-encoder-32m |

## Arquitectura y entrenamiento

GLiNER es una arquitectura de reconocimiento de entidades basada en emparejamiento de etiquetas: el texto y las etiquetas candidatas se codifican conjuntamente y el modelo predice, a nivel de token, que fragmentos corresponden a cada etiqueta. En este caso el encoder es Ettin-32m, un transformer pequeno, y la cabeza de emparejamiento sigue el diseno estandar de GLiNER. El resultado es un modelo discriminativo que no genera texto y que acepta etiquetas arbitrarias en tiempo de inferencia (zero-shot respecto al esquema de etiquetas).

El entrenamiento usa el conjunto completo de aproximadamente 984.000 muestras, con un split de validacion de 5.000 filas y un holdout de 5.000 filas proporcional entre 11 fuentes, separado antes de construir el split de entrenamiento para evitar fuga de datos. Se ejecutan 69.000 pasos con la misma receta de perdida que el resto de la familia y se publican 20 checkpoints intermedios cada 3.450 pasos. El checkpoint liberado como modelo final es el 65.550. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de que proviene de fuentes upstream de PII y spam (incluida `nvidia/Nemotron-PII`).

## Capacidades

- Extraccion de entidades token-level para PII en portugues de Brasil: CPF, RG, PIS, nombres, apellidos, direcciones (calle, numero, barrio, ciudad, estado, codigo postal), telefono, correo electronico, tarjeta de credito y fecha de nacimiento.
- Etiquetado con esquema definido por el usuario en tiempo de inferencia (zero-shot respecto a etiquetas), gracias al diseno de GLiNER.
- Generalizacion cross-source evaluada sobre corpus de PII en ingles y multilingue, y sobre texto spam/phishing sin PII.
- Soporte de textos en portugues de Brasil e ingles.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Salida con puntuacion de confianza por entidad, ajustable mediante umbral en `predict_entities`.

## Casos de uso

- Redaccion de PII en logs y trazas de aplicaciones: el modelo identifica CPF, telefonos y correos en texto libre para sustituirlos por marcadores antes de almacenar o enviar los logs a un sistema de observabilidad. Su tamano de ~32M permite ejecutarlo en el mismo host con baja latencia.
- Cumplimiento de la LGPD en atencion al cliente: procesar transcripciones de chat o correo para localizar datos personales antes de persistirlos, usando el umbral de confianza para equilibrar falsos positivos y cobertura.
- Anonimizacion previa a entrenamiento de modelos: limpiar corpus en portugues de Brasil de identificadores directos (CPF, RG, PIS) antes de usar los datos en fine-tunes, con un coste computacional muy inferior al de un modelo generativo.
- Deteccion de datos sensibles en formularios y documentos: extraer direcciones y documentos de texto introducido por usuarios para validacion o enmascarado en el backend.
- Filtrado de spam y phishing: el modelo se evaluo sobre texto sin PII y puede usarse para descartar mensajes sospechosos antes de un analisis mas profundo.
- Prototipado y entornos con recursos limitados: al ser el miembro mas pequeno de la familia, sirve para validar pipelines de extraccion de PII en CPU o GPU de gama baja antes de escalar a ettin-68m o mmBERT-small si se necesita mas F1.
- Enriquecimiento de datos para auditoria: etiquetar grandes volumenes de texto con esquemas de PII personalizados para revisiones de cumplimiento, aceptando el compromiso de precision de esta variante.

## Benchmarks y rendimiento

La model card reporta F1 estricto sobre la fuente de holdout PT-BR para los miembros de la familia entrenados con el mismo protocolo:

| Modelo | Encoder | F1 estricto (holdout PT-BR) |
|---|---|---|
| gliner-mmbert-small-ptbr-pii-full-3x-v1 | jhu-clsp/mmBERT-small | 0,7678 |
| gliner-ettin-68m-ptbr-pii-full-3x-v1 | jhu-clsp/ettin-encoder-68m | 0,7076 |
| gliner-ettin-32m-ptbr-pii-full-3x-v1 (este) | jhu-clsp/ettin-encoder-32m | 0,6326 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; el modelo es un extractor de entidades y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~32M parametros, el peso en FP32 ronda los 130 MB; en FP16 unos 65 MB. La VRAM total depende del batch y de la longitud de secuencia, pero deberia mantenerse muy por debajo de 1 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: libreria `gliner` (version 0.2.25 con la que se entreno); al no publicarse GGUF ni safetensors, no hay soporte directo documentado para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del encoder se espera latencia de milisegundos por frase corta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 estricto holdout PT-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner-ettin-32m-ptbr-pii-full-3x-v1 | ~32M | no disponible | 0,6326 | apache-2.0 | Hugging Face (este repo) |
| gliner-ettin-68m-ptbr-pii-full-3x-v1 | ~68M | no disponible | 0,7076 | no disponible en la informacion | Hugging Face |
| gliner-mmbert-small-ptbr-pii-full-3x-v1 | no disponible | no disponible | 0,7678 | no disponible en la informacion | Hugging Face |
| gliner-opf-ptbr-pii-v1 (OpenAI Privacy Filter) | no disponible | no disponible | mejor F1 parcial en validacion in-distribution y menos falsos positivos en texto sin PII | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Precision inferior a las variantes mayores de la familia: 0,6326 de F1 estricto frente a 0,7076 (ettin-68m) y 0,7678 (mmBERT-small); solo recomendable cuando el tamano o la latencia sean prioritarios.
- El modelo esta especializado en PII de portugues de Brasil; el soporte de ingles se limita a pruebas de generalizacion cross-source y no esta cuantificado en la model card.
- No es un modelo generativo: no puede razonar, resumir ni mantener conversaciones; su unica salida son entidades etiquetadas.
- Riesgo de falsos positivos y falsos negativos en textos sin PII o con formatos atipicos; la model card menciona que la variante Privacy Filter tiene muchas menos falsas alarmas en texto sin PII, lo que sugiere que este modelo puede sobrerreconocer.
- El umbral de decision (`threshold`) debe calibrarse por caso de uso; el ejemplo usa 0,3, un valor bajo que favorece la cobertura a costa de precision.
- No se documentan sesgos especificos ni evaluaciones de equidad; el rendimiento puede variar segun la fuente y el dominio del texto.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal de la LGPD; la responsabilidad de validar el sistema recae en el integrador.
- El repositorio de 8,4 GB incluye estados de optimizador y multiples checkpoints; para produccion conviene descargar solo el checkpoint 65.550 o el modelo raiz.
- Requiere la version 0.2.25 de la libreria `gliner` para reproducir el comportamiento; otras versiones pueden no ser compatibles con los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante ettin-68m: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- Checkpoints de la variante 68m (ablacion top50k): https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1-checkpoints/tree/main/gliner-ettin-68m-ptbr-pii-top50k-v1
- Variante mmBERT-small: https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Fine-tune de OpenAI Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Dataset de benchmark: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Demo Gradio: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Dataset de comparacion GLiNER: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- DOI: https://doi.org/10.57967/hf/8519
