# Lx39/pa-epi-qwen3-14b-lora

## Resumen

`pa-epi-qwen3-14b-lora` es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo `Qwen/Qwen3-14B` (en su variante BF16 publicada por Unsloth), desarrollado por el usuario Lx39. Su proposito es especializar un LLM generalista en epidemiologia de la actividad fisica mediante acelerometria de muneca, un nicho tecnico que combina procesamiento de senales de wearables con razonamiento estructurado sobre cohortes epidemiologicas. El adaptador se entrena con datos de tres cohortes publicas: CAPTURE-24 (Oxford), los pesos del encoder SSL de UK Biobank (`harnet10` de OxWearables) y NHANES 2011-2014 del CDC estadounidense con mortalidad enlazada NCHS 2019.

El adaptador realiza dos tareas principales: clasificar ventanas de 10 segundos de acelerometria a 30 Hz en categorias de comportamiento (dormir, sedestacion, caminar, bicicleta, tareas domesticas, etc.) condicionado por caracteristicas fisicas triaxiales (ENMO, frecuencia dominante FFT, ratio de energia de alta frecuencia, pitch/roll, ratio de quietud) y priors del encoder de UK Biobank; y estimar intensidad de gasto energetico (METs) aplicando control de calidad epidemiologico estricto (minimo 4 dias validos con al menos 600 min/dia, deteccion de no-wear, rechazo de mezclas cross-placement y rechazo de peticiones de diagnostico clinico individual). Todo ello con salida en un esquema JSON estricto denominado `pa_epi_v1`.

Es relevante porque demuestra un caso de uso muy concreto de adaptacion de un LLM de 14B a un dominio cientifico con validacion cuantitativa sobre cohortes reales (NHANES, 8.767 adultos y 852 muertes, con C-index de Cox de 0,8437 al anadir el perfil multidimensional de acelerometria). El adaptador es pequeno (0,3 GB) y se distribuye con licencia Apache 2.0, aunque su alcance practico esta deliberadamente limitado a investigacion metodologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-14B); r=16, lora_alpha=32, rsLoRA, todas las capas lineales |
| Parametros totales | 14B (modelo base); el adaptador LoRA ocupa 0,3 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en BF16; el base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); requiere cargar el base `Qwen/Qwen3-14B` por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `lora_alpha=32` y rsLoRA aplicado a todas las capas lineales del transformer Qwen3-14B, entrenado en modo no-thinking (`enable_thinking=False`). El entrenamiento se realizo con Unsloth y TRL sobre una unica GPU NVIDIA RTX PRO de Google Colab G4. La particion de datos es estricta a nivel de participante (`subject_id`): 2.135 items de entrenamiento, 480 de validacion, 438 de test visto (mas QC de NHANES) y 882 de test zero-shot Leave-One-Activity-Out (LOAO), con `bicycling` y `household-chores` excluidos al 100% del entrenamiento. El objetivo de entrenamiento es SFT supervisado sobre el esquema JSON `pa_epi_v1`, con refusal condicionado por reglas epidemiologicas.

La innovacion tecnica principal es la inyeccion de priors de un encoder SSL preentrenado en UK Biobank (`OxWearables/ssl-wearables`, variante `harnet10`) como resumen textual en el prompt, junto con caracteristicas fisicas triaxiales calculadas sobre ventanas de 10 s a 30 Hz. El modelo aprende a mapear esas senales a clases de comportamiento y a METs, y a rechazar casos que violan supuestos epidemiologicos. La validacion incluye un analisis de supervivencia Cox PH sobre NHANES 2011-2014 con mortalidad NCHS 2019 enlazada, comparando un modelo base (edad, sexo, PIR, raza/etnia) con la adicion de MIMS medios diarios y del perfil multidimensional de 24 h.

## Capacidades

- Clasificacion de comportamiento a partir de acelerometria de muneca: mapea ventanas de 10 s a 13 clases (sleep, sitting, standing, sedentary, walking, bicycling, household-chores, vehicle, sports, manual-work, moderate-vigorous, mixed-activity, refused).
- Estimacion de intensidad de gasto energetico en METs con MAE de 0,4857 en el conjunto de evaluacion.
- Control de calidad epidemiologico: detecta no-wear por varianza cero, rechaza cohortes con menos de 4 dias validos o menos de 600 min/dia, y rechaza mezclas cross-placement o de unidades incompatibles.
- Rechazo de sobreextension clinica: emite `refused=true` con `refusal_reason` ante peticiones de diagnostico o tratamiento individual.
- Salida estructurada estricta en JSON `pa_epi_v1` (100% de cumplimiento en 340/340 items evaluados).
- Razonamiento sobre priors de encoder SSL: interpreta resumenes top-k de `HARNet-10` incluidos en el prompt.
- Capacidades multilingues limitadas a chino e ingles (prompt de sistema en chino en el ejemplo de uso).
- No soporta tool calling nativo ni vision ni audio; el modo thinking esta desactivado por diseno.

## Casos de uso

- Analisis de cohortes epidemiologicas: procesar lotes de ventanas de acelerometria de estudios como UK Biobank o NHANES y obtener clasificacion de comportamiento y METs en JSON uniforme, listo para analisis estadistico posterior.
- Estandarizacion de pipelines de QC: usar el adaptador como capa de validacion que rechaza registros con menos de 4 dias validos o artefactos de no-wear antes de incorporarlos a un analisis, reduciendo errores de preprocesado manual.
- Armonizacion cross-cohorte: al haber sido entrenado con CAPTURE-24, UK Biobank y NHANES, permite mapear etiquetas y unidades de distintas cohortes a un esquema comun `pa_epi_v1`.
- Investigacion en mortalidad y actividad fisica: generar perfiles multidimensionales de 24 h que alimentan modelos de Cox para estimar asociaciones con mortalidad, como en la validacion con 8.767 adultos de NHANES.
- Docencia y reproducibilidad metodologica: servir como benchmark abierto para comparar clasificadores lineales (HARNet10-Linear) frente a enfoques LLM+LoRA en tareas de epidemiologia de wearables.
- Auditoria de estudios existentes: dado un conjunto de caracteristicas fisicas y priors, el modelo puede emitir una clasificacion explicita y verificable, util para revisar la coherencia de etiquetados previos.
- Prototipado de asistentes de investigacion: integrado en un cuaderno o pipeline Python via PEFT+Transformers, permite a un epidemiologo consultar en lenguaje natural sobre ventanas concretas y recibir JSON parseable.

## Benchmarks y rendimiento

Resultados publicados en la model card (n = 340 items balanceados para clasificacion; N = 8.767 para Cox PH):

| Modelo | Seen Acc | Seen Macro-F1 | LOAO Zero-Shot Acc | Esquema `pa_epi_v1` | QC Refusal Precision | MET MAE | Overall Strict Acc (IC 95%) | McNemar p vs Base |
|---|---|---|---|---|---|---|---|---|
| HARNet10-Linear (baseline supervisado, n=1.320) | 78,77% | 41,59% | 0,00% | 100,00% (scripted) | 0,00% | no disponible | 26,14% [24,0%, 28,4%] | no disponible |
| Qwen3-14B zero-shot (n=340) | 55,63% | 25,55% | 0,00% | 0,00% | 0,00% | no disponible | 0,00% [0,0%, 0,0%] | no disponible |
| HARNet10 + Qwen3-14B LoRA (este adaptador, n=340) | 86,88% | 54,38% | 0,00% | 100,00% (340/340) | 100,00% (60/60) | 0,4857 | 58,53% [53,2%, 63,8%] | 2,489e-60 |

Validacion de supervivencia en NHANES 2011-2014 (8.767 adultos, 852 muertes, seguimiento mediano 81,0 meses):

| Modelo Cox PH | C-index |
|---|---|
| Base (edad, sexo, PIR, raza/etnia) | 0,8304 |
| Base + MIMS medio diario | 0,8424 (LLR p = 2,948e-48) |
| Base + perfil multidimensional de 24 h | 0,8437 (vs MIMS-only LLR p = 4,254e-08) |

Hazard ratios reportados: `mean_daily_mims` HR = 0,6344 [0,5711; 0,7047]; `std_daily_mims` HR = 0,7644 [0,6963; 0,8392].

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB; el modelo base Qwen3-14B en BF16 requiere aproximadamente 28 GB de VRAM para inferencia completa.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar; RTX 4090 (24 GB) requiere cuantizacion o descarga parcial de capas.
- En GPUs de consumo: posible en RTX 4090/3090 con cuantizacion de 8 bits o 4 bits del base, o en RTX 4060 Ti 16 GB con cuantizacion agresiva; no cabe en GPUs de 8-12 GB sin offload a CPU.
- Despliegue: PEFT + Transformers (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pa-epi-qwen3-14b-lora (este) | 14B base + LoRA | no disponible | LLM + LoRA para epidemiologia de wearables | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| HARNet10-Linear (baseline) | no disponible (encoder SSL) | no aplica | Clasificador lineal supervisado sobre embeddings SSL | no disponible en la informacion | Pesos via OxWearables/ssl-wearables |
| Qwen3-14B base | 14B | no disponible | LLM generalista | apache-2.0 | Hugging Face (Qwen oficial) |

No se dispone de comparativas con otros adaptadores LoRA de dominio epidemiologico en la informacion proporcionada.

## Limitaciones y advertencias

- Frontera zero-shot estricta: en LOAO (con `bicycling` y `household-chores` excluidos), la precision cae a 0,00%; el modelo mapea comportamientos no vistos a clases fisicamente adyacentes en lugar de emitir clases nuevas. Superar esta barrera requeriria proyeccion latente continua (1024 -> 5120) desde embeddings de HARNet-10 al espacio de tokens del LLM.
- Uso exclusivamente de investigacion: la model card prohibe explicitamente el uso para diagnostico clinico individual o decisiones de tratamiento.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano.
- Riesgo de alucinacion en la estimacion de METs fuera de la distribucion de entrenamiento (MAE de 0,4857 en el conjunto evaluado, pero sin garantias fuera de el).
- Dependencia fuerte de los priors de HARNet-10: si el resumen top-k del encoder es incorrecto o esta ausente, la calidad de la clasificacion puede degradarse de forma significativa.
- Sesgos derivados de las cohortes de entrenamiento (UK Biobank, CAPTURE-24, NHANES), con posibles diferencias demograficas y de colocacion del dispositivo no cubiertas.
- El adaptador esta entrenado en modo no-thinking; no debe esperarse razonamiento extendido ni cadenas de pensamiento.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.
- El autor figura como `Lx39` en el ID, pero el ejemplo de codigo usa `lxcardoza39`; verificar el identificador exacto antes de cargar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-14B
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-14B
- Encoder SSL de UK Biobank (OxWearables): https://huggingface.co/OxWearables/ssl-wearables
- CAPTURE-24 (Oxford): no disponible en la informacion proporcionada
- NHANES 2011-2014 (CDC): no disponible en la informacion proporcionada
- NCHS 2019 Linked Mortality: no disponible en la informacion proporcionada
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
