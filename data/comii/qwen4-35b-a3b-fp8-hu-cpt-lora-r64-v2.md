# comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v2

## Resumen

Qwen4-35B-A3B-FP8 Hungarian CPT LoRA (r64, v2) es un adaptador LoRA de preentrenamiento continuado (continued pretraining) para el modelo base Qwen/Qwen4-35B-A3B-FP8, desarrollado por el usuario comii. Su objetivo es mejorar la competencia del modelo en húngaro mediante ajuste sobre corpus web, textos legales, artículos de Wikipedia y textos educativos en inglés. Se publica como adaptador PEFT (no como modelo completo) y requiere cargarse sobre el checkpoint base en FP8.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B lo indica), distribuido en formato FP8. El adaptador tiene 76.677.120 parámetros entrenables (rango 64, alpha 64, dropout 0,05) y se exportó como 500 tensores FP32. El repositorio ocupa 0,3 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso de adaptación lingüística de bajo coste sobre un MoE grande; por otro, su model card incluye métricas de perplejidad y un conjunto de benchmarks de comportamiento que conviene interpretar con cautela, ya que el autor advierte que no aíslan la contribución del adaptador ni validan instrucciones, herramientas o contexto largo. La licencia es CC-BY-SA-4.0 y el idioma declarado es únicamente húngaro (hu).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B-FP8 |
| Parametros totales | 76.677.120 parametros del adaptador (500 tensores FP32); modelo base: 35B totales |
| Parametros activos | ~3B en el modelo base (MoE, nomenclatura A3B) |
| Longitud de contexto | no disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Base en FP8; adaptador exportado en FP32; no se detallan otras cuantizaciones |
| Idiomas soportados | Hungaro (hu); datos de entrenamiento incluyen texto web en ingles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos. El ajuste es un preentrenamiento causal continuado (continued causal pretraining) que partió del piloto v2 y procesó 20.026.368 tokens empaquetados en 2.445 pasos de optimizador. La configuración fue: longitud de secuencia 1.024, acumulación de gradiente 8, learning rate 2e-5, semilla 42, PEFT 0.22.0, rango 64, alpha 64 y dropout 0,05. No se menciona RLHF, DPO ni ajuste por instrucciones; el objetivo declarado es la continuación de texto.

Los datos provienen de cuatro fuentes: epfml/FineWeb2-HQ (configuración hun_Latn, 13.000.041 tokens antes del empaquetado, licencia ODC-By), HuggingFaceFW/fineweb-edu, k3dani/hu-qwen4-lora-open-subset y wikimedia/wikipedia. El checkpoint se seleccionó en el paso 2.445 por pérdida de validación mixta, sujeto a un umbral de retención del 3 % de perplejidad frente a v1 y al piloto v2. El autor advierte que esas particiones influyeron en la selección y que se necesita evaluación independiente para chat, herramientas, código y contexto largo.

## Capacidades

- Generación y continuación de texto en húngaro, con mejora medida en perplejidad sobre corpus web, legal y educativo.
- Comprensión lectora en húngaro: en el suite de comportamiento, 45 de 50 y 44 de 50 respuestas correctas según el perfil de servicio.
- Tareas de razonamiento: 43/50 y 37/50 en el subconjunto de razonamiento según perfil.
- Tareas simuladas de agente: 41/50 y 36/50 según perfil (sin herramientas reales ni runtime de Hermes).
- Recuperación en contexto largo: 20/20 en las comprobaciones específicas del suite (no valida toda la ventana).
- Redacción empresarial en húngaro: 30 tareas abiertas pendientes de evaluación humana.
- No hay evidencia publicada sobre tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Redacción y continuación de textos administrativos o jurídicos en húngaro: el adaptador reduce la perplejidad en el corpus legal húngaro de 4,7298 (base) a 2,9606 (v2), lo que lo hace adecuado para borradores y plantillas, siempre con revisión humana.
- Generación de contenido web en húngaro: la perplejidad en web húngara baja de 11,2437 a 6,6995, útil para resúmenes, meta descripciones y artículos divulgativos.
- Enriquecimiento de artículos de Wikipedia en húngaro: entrenado sobre wikimedia/wikipedia, puede asistir en la expansión de secciones y normalización de estilo enciclopédico.
- Asistencia educativa en húngaro: el corpus incluye fineweb-edu, por lo que puede emplearse para generar material didáctico y explicaciones graduadas.
- Preprocesamiento lingüístico en pipelines de datos: al mejorar la modelización del húngaro, sirve para puntuar fluidez, detectar texto anómalo o filtrar corpus antes de otros entrenamientos.
- Investigación sobre adaptación lingüística de MoE: el adaptador es un caso reproducible (rango 64, 2e-5, 2.445 pasos) para estudiar la transferencia de un MoE grande a un idioma de recursos medios.
- Evaluación comparativa de perplejidad: útil como referencia en estudios de retención de inglés y húngaro tras CPT, con particiones documentadas.

## Benchmarks y rendimiento

Perplejidad en particiones emparejadas (menor es mejor), según el informe de entrenamiento v2:

| Conjunto de validacion | Tokens evaluados | Base FP8 | v1 | v2 | Cambio vs v1 |
|---|---:|---:|---:|---:|---:|
| Mixto | 249.612 | 10,0873 | 7,0233 | 6,5352 | -6,95 % |
| Web hungaro | 174.933 | 11,2437 | 7,1717 | 6,6995 | -6,58 % |
| Legislacion hungara | 24.552 | 4,7298 | 3,2403 | 2,9606 | -8,63 % |
| Web ingles | 50.127 | 10,0089 | 9,5369 | 8,8322 | -7,39 % |
| Wikipedia hungara v1 | 250.635 | 7,3040 | 4,5519 | 4,6015 | +1,09 % |

Progresión del entrenamiento:

| Checkpoint | Perdida mixta | Perplejidad mixta | Perplejidad web hungara |
|---|---:|---:|---:|
| FP8 original | 2,31127 | 10,0873 | 11,2437 |
| v1 completo | 1,94923 | 7,0233 | 7,1717 |
| Piloto v2 | 1,90313 | 6,7069 | 6,8587 |
| v2 completo (paso 2.445) | 1,87721 | 6,5352 | 6,6995 |

Suite de comportamiento (11 de diciembre de 2026, 490 casos, despliegue MLFix v3.1 HU-CPT v2 servido con vLLM; el autor advierte que no se registró el hash del adaptador):

| Categoria | Vendor | Hermes none | Abiertas |
|---|---:|---:|---:|
| Tareas simuladas de agente | 41/50 | 36/50 | 0 |
| Codigo | 15/30 | 29/30 | 30 |
| Ingles | 30/30 | 30/30 | 20 |
| IT empresarial | 26/60 | 59/60 | 20 |
| Redaccion empresarial hungara | — | — | 30 |
| Comprension hungara | 45/50 | 44/50 | 0 |
| Lengua hungara | 79/80 | 79/80 | 20 |
| Recuperacion en contexto largo | 20/20 | 20/20 | 0 |
| Razonamiento | 43/50 | 37/50 | 0 |
| Total | 299/370 (80,81 %) | 334/370 (90,27 %) | 120 |

Subconjunto emparejado de 100 casos: Vendor 84/100 (razonamiento 43/50, agente 41/50, 2 respuestas finales vacías); Hermes none 73/100 (37/50 y 36/50, 0 vacías); Hermes low 384 83/100 (42/50 y 41/50, 5 vacías). El autor indica que no se ejercitaron herramientas reales ni el runtime de Hermes y que estas cifras no aíslan la contribución del adaptador.

## Requisitos de hardware

- El adaptador requiere cargar el modelo base Qwen4-35B-A3B-FP8; el adaptador por sí solo ocupa 0,3 GB.
- VRAM estimada para el base en FP8: aproximadamente 35 GB de pesos, más overhead de activaciones y caché KV; no se publica una cifra oficial en la información disponible.
- GPU recomendadas: H100 80 GB, A100 80 GB o A100 40 GB con cuantización adicional; en consumer, una RTX 4090 de 24 GB no permite cargar el base en FP8 completo sin offloading o cuantización a 4 bits.
- Opciones de despliegue: vLLM (usado en el suite de comportamiento), llama.cpp, Ollama o TGI con soporte de adaptadores LoRA; PEFT 0.22.0 para carga directa.
- Latencia y throughput: no disponibles; el suite registró cero errores de API y cero finalizaciones por límite de longitud en las ejecuciones completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este adaptador (v2) | 76,7M (LoRA) sobre 35B MoE | no disponible | CC-BY-SA-4.0 | CPT hungaro |
| comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v1 | 76,7M (LoRA) sobre 35B MoE | no disponible | no disponible | CPT hungaro, version previa |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales, ~3B activos | no disponible | no disponible en la informacion | Modelo generalista |

No se dispone de datos de benchmarks comparables con otros adaptadores húngaros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que las mediciones evalúan continuación de texto y no la corrección de respuestas legales ni el seguimiento de instrucciones.
- El checkpoint se seleccionó con las mismas particiones usadas para reportar mejoras; se requiere validación independiente en chat, herramientas, código y contexto largo.
- Los benchmarks de comportamiento describen un despliegue concreto (MLFix v3.1 HU-CPT v2 con vLLM) sin hash del adaptador registrado; no aíslan la contribución del LoRA ni una mejora frente a v1.
- En la partición Wikipedia húngara v1 la perplejidad empeora un 1,09 % respecto a v1, lo que sugiere cierta pérdida de retención en ese dominio.
- Puede reproducir sesgos e inventar hechos; el autor desaconseja su uso para asesoramiento legal.
- El idioma declarado es únicamente húngaro; el rendimiento en otros idiomas no está validado aunque se entrenó con texto web en inglés.
- Licencia CC-BY-SA-4.0: impone atribución y compartir igual, lo que condiciona el uso comercial y la distribución de derivados.
- No hay evidencia publicada sobre tool calling, agentes con herramientas reales, visión o audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin adopción verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version v1 del adaptador: https://huggingface.co/comii/qwen4-35b-a3b-fp8-hu-cpt-lora-r64-v1
- Dataset epfml/FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset k3dani/hu-qwen4-lora-open-subset: https://huggingface.co/datasets/k3dani/hu-qwen4-lora-open-subset
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
