# hUh63/MiniCPM5-1B-XiaoDev-DPO-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF publicadas por el usuario hUh63 sobre un derivado ajustado con DPO del checkpoint XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, un modelo de 1B parametros destilado para razonamiento en chino e ingles construido sobre openbmb/MiniCPM5-1B (Apache-2.0). El repositorio no contiene pesos originales: ofrece una escalera completa de cuantizaciones (de Q2_K a F16) generadas con una matriz de importancia y una mezcla dinamica por tensor.

El interes practico reside en dos capas de trabajo. Primero, un ajuste DPO con LoRA (r=16, alfa=32) sobre 162 pares de preferencia en chino extraidos de llamafactory/DPO-En-Zh-20k, fusionado de vuelta a los pesos bf16. Segundo, una cuantizacion con imatrix que promociona uno o dos niveles los tensores sensibles al error (embedding, proyecciones de atencion, ffn_down y output), lo que permite desplegar un modelo de 1B en hardware muy limitado con perdida de perplejidad acotada y medida.

Es relevante para desarrolladores que necesitan inferencia en dispositivo (edge, portatil, movil) con llama.cpp y quieren una referencia cuantitativa de calidad por nivel de cuantizacion, incluyendo la penalizacion real de perplejidad introducida por el ajuste DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniCPM5-1B, 24 capas de decoder segun la receta LoRA) |
| Parametros totales | 1B (denominacion del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (todas con imatrix y mezcla por tensor) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint previo al merge se exporta como safetensors |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-1B, un transformer decoder-only de 24 capas. Sobre el checkpoint destilado en bf16 de XiaoDev se aplico una pasada de DPO con LoRA congelando los pesos base: adaptadores LoRA en fp32 con r=16, alfa=32 y escala 2.0 sobre las proyecciones q/k/v/o/gate/up/down de las capas 18 a 23 (las 6 ultimas de 24), lo que supone 2,80 M de parametros entrenables (aproximadamente el 0,26 % del modelo). Los datos de preferencia proceden de llamafactory/DPO-En-Zh-20k, configuracion zh: 1.200 filas brutas, 185 tras filtrado y 162 de entrenamiento / 23 de validacion. El filtrado exige un solo turno, plantilla ChatML con etiquetas think desactivadas, prompt de hasta 112 tokens, chosen de hasta 96 y rejected de hasta 160, chosen distinto de rejected y minimo de 8 tokens.

El objetivo fue DPO con beta=0,1 y perdida sigmoide, referencia el modelo base congelado con log-probabilidades precalculadas con el mismo tokenizador y plantilla. Se optimizo con AdamW, lr 3e-4, weight decay 0, grad-clip 1.0, batch de 1 par y 1 epoca (162 pasos) en CPU (2 vCPU, 4 GB RAM) con autograd por capas y shards con checkpointing de 16 pasos. El delta LoRA (B @ A) * alfa/r se sumo al peso bf16 y se exporto como safetensors. La ventana final de entrenamiento registro loss aproximada de 0,96 y margen de recompensa implicita de -0,48 en el paso 162, con exactitud por ventanas de 8 pasos oscilando entre 0,50 y 0,62 y picos ocasionales de loss.

La segunda etapa es la cuantizacion. La matriz de importancia se calcula pasando texto de calibracion por el modelo DPO F16 y registrando la media cuadratica de activacion por canal de entrada en cada tensor; llama-quantize gasta sus decisiones de redondeo donde las activaciones son grandes, con --process-output para incluir output.weight y --parse-special para tratar las etiquetas de chat y las etiquetas de tool call como tokens. Sobre esa base K-quant, la mezcla dinamica por tensor promociona uno o dos niveles los tensores sensibles al error (embedding, proyecciones de atencion, ffn_down y output).

## Capacidades

- Generacion de texto en chino e ingles con plantilla ChatML.
- Razonamiento destilado del checkpoint upstream (segun la model card, modelo de razonamiento chino/ingles de 1B).
- Modo de pensamiento controlable: la plantilla incluida chat_template_nothink.jinja fuerza enable_thinking=false.
- Conversacion de un solo turno como dominio principal del ajuste DPO; el soporte multi-turno depende del modelo base y no se documenta.
- Soporte de tool calling a nivel de tokenizador: la calibracion con --parse-special reconoce las etiquetas de tool call y tool response, aunque la model card no detalla el formato de llamada.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Inferencia en dispositivo (edge): con 538 MiB (Q2_K) a 712 MiB (Q4_K_M) de pesos, el modelo cabe en moviles, Raspberry Pi o portatiles sin GPU dedicada usando llama.cpp; Q4_K_M es el nivel por defecto recomendado.
- Chat en chino de un solo turno con baja latencia: el ajuste DPO se hizo sobre pares de preferencia en chino con prompts de hasta 112 tokens, por lo que es adecuado para asistentes breves de estilo consistente en ese dominio.
- Clasificacion y reescritura de texto corto en chino/ingles: con 162 pares de preferencia el modelo aprende preferencias de estilo; util para tareas de formato o tono en textos de menos de 100 tokens.
- Prototipado de pipelines de razonamiento en local: el checkpoint upstream esta destilado para razonamiento; con la plantilla nothink se puede desactivar el modo pensamiento para respuestas directas en pruebas de integracion.
- Evaluacion comparativa de cuantizaciones: el repo publica perplejidad zh/en por nivel (Q8_0 37,00/34,90; Q4_K_M 38,52/37,03; Q3_K_M 44,65/39,09), lo que permite elegir el punto de equilibrio tamano/calidad para un presupuesto de memoria dado.
- Re-cuantizacion y derivacion: el archivo F16 (2,02 GiB) sirve como referencia para generar nuevas cuantizaciones o aplicar otros ajustes sin partir del modelo original.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- Verificacion de integridad en produccion: SHA256SUMS.txt permite validar descargas en pipelines automatizados.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo se reportan perplejidades (PPL) sobre texto no incluido en la calibracion (8 KB de cola de Wikipedia en chino + 8 KB de cola de WikiText-2, contexto 512, menor es mejor):

| Archivo | Base | Tamano | BPW | PPL zh | PPL en |
|---|---|---:|---:|---:|---:|
| F16 | F16 | 2,02 GiB | 15,916 | 36,90 | 34,74 |
| Q8_0-imatrix-mix | Q8_0 | 1,25 GiB | 9,855 | 37,00 | 34,90 |
| Q6_K-imatrix-mix | Q6_K | 1004 MiB | 7,735 | 37,18 | 35,05 |
| Q5_K_M-imatrix-mix | Q5_K_M | 798 MiB | 6,146 | 37,51 | 35,86 |
| Q4_K_M-imatrix-mix | Q4_K_M | 712 MiB | 5,487 | 38,52 | 37,03 |
| IQ4_XS-imatrix-mix | IQ4_XS | 700 MiB | 5,391 | 38,97 | 37,48 |
| Q3_K_M-imatrix-mix | Q3_K_M | 591 MiB | 4,553 | 44,65 | 39,09 |
| Q2_K-imatrix-mix | Q2_K | 538 MiB | 4,143 | 84,23 | 61,00 |

Referencia de la penalizacion del DPO: el modelo upstream F16 tenia 33,88 zh / 31,63 en; este DPO F16 tiene 36,90 / 34,74, es decir, aproximadamente +3 PPL en ambos idiomas. Las PPL de las cuantizaciones deben leerse relativas a la fila DPO F16, no al modelo upstream.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 538 MiB (Q2_K) a 2,02 GiB (F16) solo para pesos; anadir overhead de contexto KV y runtime de llama.cpp (del orden de cientos de MiB segun contexto).
- GPU recomendadas: no se documentan; por tamano, cualquier GPU con 2-4 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3050 o integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas, y en CPU pura (el propio ajuste DPO se ejecuto en 2 vCPU y 4 GB RAM).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI requieren pesos safetensors, no incluidos en este repo.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Seleccion rapida segun la model card: <=1 GB de RAM, Q3_K_M (Q2_K solo de emergencia); por defecto Q4_K_M; casi sin perdida Q6_K; referencia F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (MiniCPM5-1B XiaoDev DPO GGUF) | 1B | no disponible | Apache-2.0 | GGUF | Escalera de cuantizacion con imatrix y PPL medida |
| openbmb/MiniCPM5-1B | 1B | no disponible | Apache-2.0 | safetensors | Modelo base original; sin ajuste DPO ni cuantizaciones publicadas en esta informacion |
| XiaoDev/MiniCPM5-1B-Xing4.1-...-Distilled | 1B | no disponible | no disponible | safetensors | Checkpoint destilado upstream; PPL F16 33,88 zh / 31,63 en |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y perplejidad.

## Limitaciones y advertencias

- El ajuste DPO es una pasada ligera de una epoca con LoRA sobre 162 pares en chino; cambia estilo y preferencias en ese dominio, no es una mejora general de capacidades y cuesta aproximadamente +3 PPL en ambos idiomas.
- La curva de entrenamiento fue ruidosa (batch 1, lr fijo 3e-4, picos de loss > 3 y margenes de hasta +/-12); el checkpoint es el paso final, no uno seleccionado.
- Q2_K esta visiblemente degradado (PPL zh 84,23 frente a 36,90 en F16); solo para emergencias.
- Dominio principal de un solo turno en chino; el comportamiento multi-turno y en ingles no esta validado por el ajuste.
- Riesgo de alucinacion propio de un modelo de 1B destilado; no se publican evaluaciones de fidelidad.
- Solo chino e ingles; sin soporte documentado de otros idiomas.
- Licencia Apache-2.0 en el repo, pero el checkpoint upstream no declara licencia en la informacion disponible; conviene verificar antes de uso comercial.
- El recuento de parametros no esta verificado y el tamano del repo (8,1 GB) incluye todos los niveles de cuantizacion, no un unico archivo.
- Descargar un solo archivo, no la carpeta completa; verificar con SHA256SUMS.txt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-GGUF-imatrix-mix
- Modelo base (destilado): https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de preferencias: llamafactory/DPO-En-Zh-20k (referenciado en la model card, sin URL directa en la informacion disponible)
