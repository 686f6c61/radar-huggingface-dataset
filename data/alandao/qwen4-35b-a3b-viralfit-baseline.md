# alandao/qwen4-35b-a3b-viralfit-baseline

## Resumen

Signalpost Opal-nano es un ajuste fino del modelo Qwen4-35B-A3B de la organizacion Qwen, especializado en la generacion de publicaciones para Facebook en vietnamita con el estilo de un canal tecnologico concreto. Lo desarrolla el usuario de Hugging Face alandao (bajo la marca Signalpost) y se publica con licencia Apache 2.0. El objetivo es maximizar la puntuacion ViralFit, una metrica de percentil baseline (0-100) calculada a partir de cinco rasgos estructurales del texto: varianza de longitud de frase, numero de tokens, numero de caracteres, numero de parrafos y ratio type-token.

El modelo parte de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, por lo que hereda su eficiencia de inferencia y su ventana de contexto, aunque la model card no detalla estos datos para el ajuste. El repositorio incluye pesos en bf16 (111 GB), un adaptador LoRA y una cuantizacion GGUF Q4_K_M de 35,5 GB para llama.cpp. Es relevante ahora porque muestra un caso de uso muy nichado (escritura de posts virales en vietnamita) con una metrica de evaluacion propia y reproducible sobre 60 briefs reservados.

La model card advierte que el modelo es solo texto: no incluye la torre de vision ni la cabeza MTP del repositorio base. El ajuste se evaluo con el chat template con `enable_thinking=False` y un prompt de sistema concreto en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (transformer MoE, segun el repositorio base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B-A3B, segun el nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | 3.000 millones (3B, segun el nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible (la evaluacion usada en la model card emplea `max_seq_length=2048` en el ejemplo de Unsloth) |
| Tipos de cuantizacion | bf16 (pesos completos), GGUF Q4_K_M, GGUF UD-Q4_K_XL (referenciado en el ejemplo de Unsloth) |
| Idiomas soportados | vietnamita (principal); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 1102 tensores, 111 GB), GGUF, adaptador LoRA |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El repositorio de Opal-nano contiene los pesos en bf16 bajo la clase `Qwen4ExpForCausalLM` con 1102 tensores y un total de 111 GB, ademas de un adaptador LoRA para usar sobre el GGUF base. La model card indica explicitamente que se han eliminado la torre de vision y la cabeza MTP del repositorio base, de modo que el modelo resultante es exclusivamente de texto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El ajuste se orienta a un prompt de sistema fijo en vietnamita para el canal de Facebook de Alan Dao, con el chat template en modo `enable_thinking=False`. La evaluacion se realiza con temperatura 0,7, top-p 0,9 y 380 tokens nuevos sobre 60 briefs reservados.

## Capacidades

- Generacion de texto en vietnamita con un estilo conversacional y de publicacion en redes sociales.
- Escritura de posts completos de Facebook a partir de un brief del usuario, devolviendo solo el contenido del post sin explicaciones ni titulos.
- Optimizacion estructural del texto para la metrica ViralFit: control de longitud de frases, parrafos, numero de tokens y diversidad lexica (type-token ratio).
- Modo de razonamiento desactivado mediante `enable_thinking=False` en el chat template.
- Uso en transformers, llama.cpp (via GGUF) y Unsloth (adaptador LoRA sobre GGUF).
- No incluye vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Generacion de publicaciones para un canal de Facebook tecnologico en vietnamita: el modelo recibe un brief y devuelve un post completo con el tono del canal, sin texto adicional, listo para publicar.
- Prototipado de contenido viral: gracias a la metrica ViralFit, se puede usar como baseline para comparar variantes de prompt o de decoding y medir cuantas publicaciones superan el percentil 75.
- Automatizacion de calendarios editoriales: integrado en un pipeline que recibe briefs semanales y genera borradores de posts para revision humana antes de publicar.
- A/B testing de estilos de escritura: al ajustarse sobre el mismo prompt de sistema, permite generar variantes controladas y medir su puntuacion estructural.
- Investigacion sobre metricas de viralidad: sirve como modelo de referencia para estudiar la relacion entre rasgos estructurales (varianza de frases, parrafos, TTR) y el rendimiento percibido en redes.
- Despliegue local en llama.cpp: con la cuantizacion Q4_K_M de 35,5 GB, se puede ejecutar en estaciones de trabajo con GPU consumer de gran VRAM para generar posts sin depender de APIs externas.
- Experimentacion con adaptadores LoRA: el repositorio incluye `adapter/` para aplicar el ajuste sobre el GGUF base con Unsloth y evaluar el efecto del ajuste sin cargar los pesos completos.

## Benchmarks y rendimiento

La unica metrica publicada es el porcentaje de posts generados que alcanzan una puntuacion de 75 o superior en el percentil baseline de ViralFit, sobre 60 briefs reservados, con temperatura 0,7, top-p 0,9 y 380 tokens nuevos:

| Modelo | Posts con ViralFit >= 75 |
|---|---:|
| Qwen4-35B-A3B (base) | 86,7% |
| Opal-nano | 90,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos completos en bf16: 111 GB en safetensors, lo que requiere al menos 2 GPU de 80 GB (A100 80GB, H100 80GB) para carga en memoria sin cuantizar.
- GGUF Q4_K_M: 35,5 GB, apto para una unica GPU con 40-48 GB de VRAM (A6000, A100 40GB, L40S) o para configuraciones con offload en GPU consumer de 24 GB (RTX 4090, RTX 3090) con capas descargadas a CPU.
- Ejemplo de Unsloth con `offload_layers=20` y `max_seq_length=2048`: pensado para ejecutar el adaptador sobre el GGUF con descarga parcial de capas, viable en GPU consumer de 24 GB con RAM del sistema suficiente.
- Opciones de despliegue: transformers (bf16), llama.cpp (GGUF Q4_K_M), Unsloth (adaptador LoRA sobre GGUF). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ViralFit >= 75 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 86,7% | Apache 2.0 (segun el ajuste) | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Opal-nano (este modelo) | 35B totales / 3B activos | no disponible | 90,0% | Apache 2.0 | Hugging Face (alandao/qwen4-35b-a3b-viralfit-baseline) |

No se dispone de datos de otros modelos comparables en la misma categoria (generacion de posts en vietnamita optimizados para ViralFit) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede mezclar ocasionalmente caracteres chinos en texto vietnamita. La model card sugiere anadir al prompt de sistema: "Chỉ viết hoàn toàn bằng tiếng Việt; tuyệt đối không dùng chữ Hán (Trung/Nhật/Hàn)."
- La metrica ViralFit premia publicaciones mas largas y con alta varianza en la longitud de frases, por lo que conviene revisar la longitud de salida frente al estilo habitual del canal.
- El modelo es solo texto: no incluye torre de vision ni cabeza MTP, por lo que no soporta tareas multimodales.
- El ajuste esta orientado a un unico prompt de sistema y a un estilo de canal concreto; su comportamiento fuera de ese dominio no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo base y no esta verificado en el repositorio; no debe usarse para inferir tamano de pesos o VRAM.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones multilingues fuera del vietnamita.
- El chat template debe usarse con `enable_thinking=False` para reproducir la evaluacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Signalpost: https://signalpost.fyi
- Repositorio de archivos: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit-baseline/tree/main
