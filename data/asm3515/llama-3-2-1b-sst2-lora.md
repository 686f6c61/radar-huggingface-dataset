# asm3515/Llama-3.2-1B-sst2-lora

## Resumen

`asm3515/Llama-3.2-1B-sst2-lora` es un adaptador LoRA de rango 8, publicado por Ajinkya Shekhar More (asm3515), que convierte el modelo base `meta-llama/Llama-3.2-1B` en un clasificador binario de sentimiento para frases de critica de cine en ingles. La tarea es `text-classification` sobre el dataset SST-2 (`stanfordnlp/sst2`), con dos etiquetas: `LABEL_0` (negativo) y `LABEL_1` (positivo).

No es un modelo generativo autonomo: requiere descargar el modelo base de Meta (acceso sujeto a aprobacion en Hugging Face) y cargar el adaptador con la libreria `peft`. El interes practico del artefacto es doble: por un lado, ofrece un clasificador de sentimiento muy ligero (adaptador de rango 8 sobre un transformer de 1.230 millones de parametros con ventana de 128.000 tokens, aunque la evaluacion se trunca a 512 tokens); por otro, sirve como material reproducible de investigacion sobre robustez adversarial en ajuste fino con parametros eficientes (PEFT).

El modelo acompana a una publicacion en IEEE SoutheastCon 2026 y a una tesis de master en Purdue University que comparan la vulnerabilidad adversarial de LoRA frente a ajuste fino completo. La conclusion declarada por el autor es que LoRA no es sustancialmente mas fragil: en 54 comparaciones directas, el ajuste completo gano 27, LoRA gano 26 y hubo un empate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con cabeza de clasificacion de secuencia y adaptador LoRA de rango 8 |
| Parametros totales | 1.230 millones en el modelo base; tamano del adaptador no disponible (repo de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la evaluacion publicada trunca a 512 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT compatible con `peft`) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B, un transformer decoder-only de 1.230 millones de parametros con atencion por grupos de consulta (GQA) y ventana de contexto de 128.000 tokens. Sobre el se anade una cabeza de clasificacion de dos clases (`num_labels=2`) y un adaptador LoRA con rango 8, alpha 32 y dropout 0,1, aplicado a las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj`. El adaptador se puede fusionar con `merge_and_unload()` para obtener un modelo autonomo.

El entrenamiento se realizo sobre el split de entrenamiento de SST-2 (frases de critica cinematografica etiquetadas como positivas o negativas). Los hiperparametros exactos no se guardaron con el modelo; la tesis del autor cita como ajustes compartidos 3 epocas, tasa de aprendizaje 3e-5, tamano de lote 32, optimizador AdamW y decaimiento de pesos 0,01, advirtiendo de que algunas ejecuciones individuales pueden diferir. No se documenta uso de RLHF, DPO ni datos adicionales fuera de SST-2, ni tecnicas de decodificacion especulativa (no aplican en una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en frases de critica de cine en ingles.
- Inferencia directa sobre `AutoModelForSequenceClassification` con truncamiento a 512 tokens en la evaluacion publicada.
- Integracion sencilla en pipelines existentes mediante `PeftModel.from_pretrained` y fusion opcional del adaptador.
- Analisis de robustez adversarial documentado frente a los ataques TextFooler, TextBugger y BAE.
- No soporta generacion de texto util, razonamiento multi-paso, tool calling ni agentes: la cabeza de clasificacion sustituye al LM head.
- No soporta vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de opiniones en un corpus de resenas cinematograficas: el adaptador procesa frases cortas y devuelve `LABEL_0`/`LABEL_1` con una precision del 95,3 % en el conjunto de validacion de SST-2.
- Investigacion en robustez adversarial: el modelo sirve como punto de partida reproducible para medir ataques de sustitucion de palabras y comparar tasas de exito frente a modelos ajustados con fine-tuning completo.
- Evaluacion comparativa de metodos PEFT: al usar el mismo modelo base y los mismos datos que otros estudios, permite replicar experimentos sobre LoRA, adapters o prompt tuning.
- Prototipado de analisis de sentimiento en investigacion academica: con un adaptador de pocos megabytes y un modelo base ya disponible, el coste de despliegue es minimo frente a modelos clasificadores especializados mas grandes.
- Deteccion de deriva en revisiones de producto en dominios cercanos al cine: el modelo puede servir como linea base para medir degradacion al cambiar de dominio (reseñas de libros, productos, etc.).
- Docencia y formacion: ilustra de forma compacta como se construye un clasificador con `transformers` + `peft` y como se publica un adaptador con `model-index` en Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre el conjunto de validacion completo de SST-2 (872 ejemplos, truncado a 512 tokens):

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| SST-2 validation | 872 | 95,3 % | 0,953 |

Tasas de exito de ataques adversariales publicadas por el autor en su tesis (menor es mejor):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 94,4 % |
| TextBugger | 52,2 % |
| BAE | 65,5 % |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a una tarea de clasificacion binaria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Llama 3.2 1B ocupa aproximadamente 2,5 GB en fp16 (2 bytes por parametro); el adaptador es de tamano minimo (repo de 0,0 GB).
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16; no se publican recomendaciones especificas, pero modelos de 1B como este caben en GPU de gama media (RTX 3050, RTX 3060) y en consumer de gama alta (RTX 4090) con holgura sobrada.
- Compatibilidad en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card solo documenta el flujo con `transformers` (modelo base + `PeftModel`) y `merge_and_unload()`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una tarea de clasificacion, podria necesitar adaptaciones para esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/Llama-3.2-1B-sst2-lora | 1.230M (base) + LoRA | 128.000 tokens (base) | Clasificacion de sentimiento SST-2 | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1.230M | 128.000 tokens | Generacion de lenguaje | Llama 3.2 Community | Hugging Face (registro) |
| Asm3515/Llama-3.2-1B-sst2-lora (fine-tuning completo) | 1.230M | 128.000 tokens | Clasificacion de sentimiento SST-2 | No disponible | Tesis del autor (resultados) |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: el propio autor reporta tasas de exito del 94,4 % (TextFooler), 65,5 % (BAE) y 52,2 % (TextBugger), por lo que no debe usarse en produccion sin proteccion adicional.
- Dominio muy restrigido: entrenado solo con frases de critica de cine en ingles; el rendimiento degradara fuera de ese dominio.
- Solo ingles: no hay cobertura multilingue.
- No se ha evaluado sobre sesgos ni se ha documentado mitigaion alguna; el autor lo describe como modelo de investigacion.
- Acceso al modelo base: requiere aprobar la solicitud de `meta-llama/Llama-3.2-1B` en Hugging Face para poder cargar el adaptador.
- Licencia: Llama 3.2 Community License, con las restricciones habituales de la licencia de Meta (no se documentan restricciones comerciales adicionales en la model card).
- Hiperparametros de entrenamiento no guardados con el modelo; la reproducibilidad depende de la descripcion de la tesis y puede variar entre ejecuciones.
- No es un modelo generativo: la tarea es una clasificacion binaria, no un chat ni un asistente.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-sst2-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis: https://doi.org/10.25394/PGS.29661128.v1
- Repositorio GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://github.com/Asm3515
- Web del autor: https://www.theasmtheory.com
- LinkedIn: https://linkedin.com/in/ajinkyasmore
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
