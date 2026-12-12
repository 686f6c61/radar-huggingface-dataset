# brosnanyuen/gemma-4-12B-titanvul-bf16

## Resumen

gemma-4-12B-titanvul-bf16 es un ajuste fino del modelo base google/gemma-4-12B-it, desarrollado por el usuario brosnanyuen, orientado a la deteccion de vulnerabilidades en codigo fuente (vulnerability detection). El modelo parte de la arquitectura unificada Gemma4Unified de Google, con 11.960 millones de parametros, y se distribuye como un checkpoint bf16 plano de transformers, es decir, con el adaptador LoRA ya fusionado en los pesos base. Resuelve una tarea de clasificacion binaria: dado un fragmento de codigo, estimar la probabilidad de que contenga una vulnerabilidad, mediante una unica pasada forward y una lectura de logprobs sobre los tokens "Yes" y "No".

El modelo es relevante porque demuestra que un ajuste fino LoRA ligero (0,178 % de parametros entrenables, 21,3 millones) sobre un modelo generalista de 12B puede mejorar de forma sustancial la deteccion de vulnerabilidades en el benchmark BenchVul: MCC pasa de 0,6128 a 0,7181, exactitud de 0,8032 a 0,8590 y ROC-AUC de 0,8711 a 0,9202. El autor documenta con detalle el protocolo de puntuacion, el proceso de entrenamiento y las trampas de configuracion que afectan a la cuantizacion posterior, lo que lo convierte en un artefacto util para investigacion en seguridad de codigo y para experimentar con tecnicas de evaluacion deterministas.

No obstante, conviene subrayar que el propio autor advierte de que no es una barrera de seguridad desplegable: con una prevalencia realista de 1:44, la precision cae a un solo digito. Ademas, el rendimiento en el conjunto de test retenido de TitanVul es bajo (MCC 0,2109), lo que refleja la dificultad intrinseca de las divisiones out-of-distribution en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer unificado multimodal (Gemma4UnifiedForConditionalGeneration), capas heterogeneas |
| Parametros totales | 11,96 B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max-len 1024; truncado a 900 tokens de codigo) |
| Tipos de cuantizacion | bf16 en este repo; contenedores Radiance iq8r (14,3 GB) e iq4 (9,5 GB) en repos relacionados |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se aplican los terminos del modelo base google/gemma-4-12B-it) |
| Formato de pesos | safetensors (model.safetensors, 17,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma4Unified del base google/gemma-4-12B-it, un transformer con capas heterogeneas: las capas 5, 11, ..., 47 usan `head_dim` 512 y una sola cabeza KV (`k_proj` con forma [512, 3840]), mientras que el resto usa 256 y 8 cabezas (`k_proj` [2048, 3840]); ademas, 8 de las 48 capas carecen de `v_proj`. Esta heterogeneidad es critica para la carga y cuantizacion del modelo, y el autor incluye el `config.json` original a proposito para evitar que herramientas que solo leen `global_head_dim` asuman `kv_dim=2048` en todas las capas y fallen en la ultima.

El ajuste fino se realizo con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones `q_proj, k_proj, v_proj, o_proj`, con 21.331.968 parametros entrenables (0,178 % del total). Los datos de entrenamiento son la division train de TitanVul: 65.802 muestras de funciones (32.947 vulnerables y 32.855 corregidas), agrupadas por repositorio de GitHub y con 347 duplicados de BenchVul purgados. Se entreno en bf16 con gradient checkpointing, AdamW con lr 5e-5 (cosine, warmup 3 %), clip 1.0, batch efectivo de 16 (1 por rank x grad-accum 8 x 2 ranks con DDP/RCCL), max-len 1024 y maximo de 900 tokens de codigo (media de 530,8 tokens por muestra). Una epoca, 32.901 pasos por rank y 4.112 actualizaciones, en 2 GPU AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.2 y torch 2.14.1, en 11,4 horas (escalado DDP 1,34x). El entrenamiento termino sin lotes omitidos ni valores no finitos, con perdida de 12,57 a 0,324. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion binaria de vulnerabilidad en codigo fuente mediante puntuacion continua (softmax sobre logprobs de "Yes" y "No").
- Generacion de texto y razonamiento heredados del modelo base Gemma 4 12B instruct.
- Capacidades multimodales del base (texto, imagen y audio, segun la arquitectura unificada Gemma4Unified), aunque el ajuste fino se centra en codigo.
- Puntuacion determinista en una sola pasada forward, adecuada para ROC-AUC, PR-AUC y ECE.
- Protocolo de truncado documentado: sistema + codigo con presupuesto de tokens (cabecera 60 % / cola 40 %, hasta 900 tokens de codigo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de revisiones de codigo en CI/CD: el modelo puede puntuar funciones modificadas en un pull request y priorizar las que superen un umbral de probabilidad, usando una unica pasada forward por fragmento y una puntuacion continua que permite ordenar candidatos en lugar de solo clasificarlos.
- Investigacion en deteccion de vulnerabilidades: sirve como linea base ajustada frente a la que comparar tecnicas de prompting, arquitecturas o conjuntos de datos, dado que el autor publica los JSON de evaluacion y el protocolo exacto de puntuacion en el repo del adaptador.
- Filtrado previo en pipelines de analisis estatico: puede actuar como primera etapa de descarte sobre funciones candidatas antes de aplicar analizadores mas costosos, siempre que se calibre el umbral sobre la validacion de TitanVul y no sobre BenchVul.
- Generacion de datasets etiquetados: la puntuacion continua permite seleccionar muestras de alta confianza para anotacion humana o para aumentar conjuntos de entrenamiento en tareas de seguridad de codigo.
- Evaluacion de robustez out-of-distribution: el modelo y su documentacion permiten estudiar el comportamiento en divisiones retenidas de TitanVul, donde el MCC cae a 0,21, como caso de estudio de degradacion fuera de distribucion.
- Experimentacion con cuantizacion en hardware consumer: los contenedores Radiance iq8r (14,3 GB) e iq4 (9,5 GB) permiten probar el modelo en GPU con menos VRAM, aunque el autor advierte de que la configuracion debe restaurarse antes de cuantizar.
- Docencia y formacion en seguridad de codigo: el protocolo determinista y la lectura de logprobs hacen que el modelo sea facil de reproducir en entornos academicos con una sola GPU.

## Benchmarks y rendimiento

Resultados en el benchmark completo BenchVul (n = 2.099):

| Condicion | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| base gemma-4-12B-it, zero-shot | 0,6128 | 0,8032 | 0,7879 | 0,8711 |
| este modelo | 0,7181 | 0,8590 | 0,8573 | 0,9202 |
| delta | +0,105 | +0,056 | +0,069 | +0,049 |

Subconjuntos de BenchVul:

| Subconjunto | n | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| real | 379 | 0,7685 | 0,8839 | 0,8811 | 0,9460 |
| sintetico | 1.720 | 0,7234 | 0,8616 | 0,8603 | 0,9196 |

Test retenido de TitanVul (n = 518):

| Motor | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| PyTorch bf16 (este checkpoint) | 0,2109 | 0,6042 | 0,5720 | 0,6529 |
| Radiance bf16 | 0,2140 | 0,6062 | 0,6291 | 0,6551 |

El autor senala que un MCC en distribucion de aproximadamente 0,21 es esperable: las divisiones retenidas de TitanVul son casi irresolubles a nivel de funcion (coseno TF-IDF mediano de 0,992 entre una funcion vulnerable y su propio parche). BenchVul es el benchmark informativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16, secuencia 1024: aproximadamente 24,8 GB.
- Tamano en disco del checkpoint bf16: 17,2 GB (model.safetensors).
- GPU recomendadas: A100, H100 o similares con al menos 24-25 GB de VRAM para bf16; los contenedores Radiance iq8r (14,3 GB) e iq4 (9,5 GB) reducen el requisito.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas para bf16 (por ejemplo, RTX 3090 o RTX 4090), y con mas holgura usando iq8r o iq4.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (no `AutoModelForCausalLM`, porque la arquitectura unificada resuelve a la cabeza equivocada); contenedores Radiance para 8 y 4 bits.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Entrenamiento original: 2 GPU AMD Radeon AI PRO R9700 (gfx1201), ROCm 7.2, torch 2.14.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BenchVul MCC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-titanvul-bf16 | 11,96 B | no disponible (entrenado a 1024) | 0,7181 | no disponible (terminos del base) | Hugging Face |
| gemma-4-12B-it (base) | 11,96 B | no disponible | 0,6128 (zero-shot) | terminos de Google | Hugging Face |
| gemma-4-12B-titanvul-iq8r | 11,96 B | no disponible | no disponible | no disponible | Hugging Face (contenedor Radiance) |
| gemma-4-12B-titanvul-iq4 | 11,96 B | no disponible | no disponible | no disponible | Hugging Face (contenedor Radiance) |

No se dispone de datos de benchmarks de otros modelos comparables de deteccion de vulnerabilidades en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla (42): las diferencias de MCC inferiores a 0,02 no son afirmables.
- Umbral fijado en 0,5; debe calibrarse sobre la validacion de TitanVul y nunca sobre BenchVul.
- El truncado a 1024 tokens descarta contexto en aproximadamente el 5 % de las muestras (p95 = 1355 tokens).
- Las etiquetas derivadas de commits son ambiguas por construccion; BenchVul contiene 24 duplicados exactos internos, 9 con etiquetas contradictorias.
- No es una barrera de seguridad desplegable: con una prevalencia realista de 1:44, la precision es de un solo digito.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Limitaciones de idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia para uso comercial: no disponible; se aplican la licencia y los terminos de google/gemma-4-12B-it.
- El `config.json` original debe conservarse: reescribirlo con `save_pretrained()` tras `merge_and_unload()` rompe la cuantizacion y la carga en herramientas que asumen `kv_dim=2048` en todas las capas.
- El rendimiento en test retenido de TitanVul es bajo (MCC 0,2109), lo que limita su uso en escenarios fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-bf16
- Adaptador LoRA y evaluaciones: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-lora
- Contenedor Radiance 8 bits: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-iq8r
- Contenedor Radiance 4 bits: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-iq4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper de TitanVul / BenchVul (Li et al., ICSE 2026): https://arxiv.org/abs/2507.21817
