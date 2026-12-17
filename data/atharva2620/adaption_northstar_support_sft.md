# atharva2620/adaption_northstar_support_sft

## Resumen

`adaption_northstar_support_sft` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, un transformer denso de 4.000 millones de parametros de la familia Gemma 3 de Google. Lo publica el usuario `atharva2620` y ha sido generado con AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado de adaptadores. El adaptador esta especializado en tareas de soporte y negocio corporativo, con un 52% de los datos de entrenamiento en el dominio `corporate-business`.

El adaptador se distribuye como pesos LoRA en safetensors de precision FP32 (0,3 GB en el repositorio) y requiere cargar el modelo base para su uso. Su relevancia practica es limitada: se trata de un experimento de adaptacion de dominio con cero descargas y cero likes en el momento de la consulta, evaluado unicamente con una tasa de victoria del 72% frente al modelo base en el dominio `corporate-business`. No obstante, sirve como ejemplo reproducible de un pipeline SFT con LoRA sobre Gemma 3 4B y de las hiperparametros tipicos de AutoScientist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=32 (tamano exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por Gemma 3 (no detalladas en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (licencia de Gemma 3 heredada del modelo base; terminos especificos no detallados) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-3-4b-pt`, un transformer denso de 4B parametros. El adaptador se entrena con SFT en precision mixta BF16, manteniendo los pesos entrenables como master weights FP32 que se exportan como tensores float32 sin cuantizar. Los modulos objetivo del LoRA son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, todas las proyecciones lineales de atencion y MLP.

Los hiperparametros registrados en la configuracion de AutoScientist son: `lora_r=32`, `lora_alpha=64`, `lora_dropout=0.05`, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, 3 epocas, `max_grad_norm=1`, `weight_decay=0` y `train_on_inputs=false`. El dataset de entrenamiento consta de 19.297 filas en formato instruction con la siguiente distribucion por dominio: corporate-business (52%), technology (12%), writing-editing-communication (10%), how-to (7%), code (5%), math (2%), legal (2%), science (2%), career-workplace (2%), academic-education (2%) y data-analysis-visualization (2%). No se documenta el numero total de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a tareas de soporte y negocio corporativo.
- Respuesta a instrucciones en formato `### Instruction: ... ### Response:` (el modelo base no tiene chat template y el adaptador se entreno sobre texto plano en ese formato).
- Razonamiento y redaccion dentro de los dominios cubiertos por el dataset (negocio, tecnologia, comunicacion, how-to, codigo, matematicas, legal, ciencia, carrera profesional, educacion y analisis de datos), aunque con peso muy desigual.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio (el tag `gemma3_text` indica que solo se usa la parte de texto del modelo base).
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada en ingles: el adaptador esta entrenado mayoritariamente con datos de `corporate-business` y puede generar respuestas de soporte en el formato instruction del dataset, aunque la ventana de contexto efectiva depende del modelo base Gemma 3 4B.
- Generacion de respuestas FAQ y documentacion de soporte: util para prototipar un asistente interno que responda consultas frecuentes con el estilo del corpus de entrenamiento.
- Redaccion de comunicaciones corporativas: el 10% de los datos corresponde a `writing-editing-communication`, por lo que puede asistir en correos, resumenes y textos internos en ingles.
- Clasificacion y resumen de tickets: al estar ajustado sobre instrucciones de negocio, puede emplearse para resumir incidencias o extraer informacion estructurada de conversaciones de soporte.
- Experimentacion academica con pipelines LoRA/SFT: el repositorio documenta hiperparametros y configuracion de AutoScientist, lo que lo hace util como referencia reproducible para estudiar adaptacion de dominio sobre Gemma 3 4B.
- Evaluacion comparativa de adaptadores: la tasa de victoria del 72% frente al base en `corporate-business` permite usarlo como linea base en experimentos de ajuste fino de dominio.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 72% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria frente al modelo base en el dominio `corporate-business` sobre un conjunto de test held-out in-distribution y un conjunto de test de dominio mas amplio.

## Requisitos de hardware

- VRAM estimada para el modelo base Gemma 3 4B: aproximadamente 8-9 GB en BF16/FP16, unos 4-5 GB en cuantizacion de 4 bits y unos 3 GB en cuantizacion de 3-4 bits agresiva. El adaptador LoRA anade un overhead minimo (0,3 GB en FP32 en disco, menos en memoria tras el merge).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en produccion con vLLM o TGI; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia local en BF16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 12GB, RTX 4070, RTX 4090) y en 16 GB o mas en BF16.
- Opciones de despliegue: transformers + peft (con `merge_and_unload` para fusionar el adaptador), vLLM, TGI, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. El repositorio solo documenta el flujo con `transformers` y `peft`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_northstar_support_sft (este) | 4B base + LoRA r=32 | No disponible (heredado de Gemma 3 4B) | other | Hugging Face, 0 descargas | Adaptador de dominio para soporte en ingles |
| google/gemma-3-4b-pt | 4B | No disponible en la ficha | Gemma 3 terms | Hugging Face, ampliamente usado | Modelo base sin ajuste; el adaptador mejora un 72% en win rate en corporate-business |
| Llama 3.2 3B Instruct | 3B | 128K (segun model card oficial) | Llama 3.2 Community License | Hugging Face | Alternativa generalista en ingles con chat template nativo |
| Qwen2.5 3B Instruct | 3B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face | Alternativa multilingue con licencia permisiva |

La comparativa se limita a modelos de tamano similar; no hay datos de benchmarks publicados para este adaptador que permitan una comparacion cuantitativa directa con Llama 3.2 3B o Qwen2.5 3B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus de negocio corporativo en ingles, es probable que herede sesgos de ese dominio y del modelo base Gemma 3.
- Riesgo de alucinacion: no evaluado; el adaptador no incluye mecanismos de verificacion ni citas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica en la ficha y depende del modelo base.
- Restricciones de licencia: la licencia es `other` y hereda los terminos de Gemma 3; es necesario revisar la licencia del modelo base antes de cualquier uso comercial.
- El modelo base `google/gemma-3-4b-pt` no tiene chat template, por lo que el adaptador espera prompts en formato `### Instruction: ... ### Response:`; usar un chat template estandar puede degradar el rendimiento.
- El adaptador se distribuye en FP32 sin cuantizar; para despliegue en produccion conviene fusionarlo con el base (`merge_and_unload`) y cuantizarlo segun el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; se trata de un artefacto experimental sin validacion externa.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre fases de alineacion (RLHF/DPO), lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/atharva2620/adaption_northstar_support_sft
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs (plataforma AutoScientist): https://adaptionlabs.ai
