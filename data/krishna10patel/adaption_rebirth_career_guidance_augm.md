# Krishna10Patel/adaption_rebirth_career_guidance_augm

## Resumen

`adaption_rebirth_career_guidance_augm` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `openai/gpt-oss-20b`, un transformer de tipo Mixture-of-Experts de 20.000 millones de parametros. Lo publica el usuario Krishna10Patel y ha sido entrenado con la plataforma AutoScientist de Adaption Labs sobre un dataset aumentado de orientacion profesional y desarrollo de carrera (`rebirth_career_guidance`, version augmented) con 32.478 filas.

El adaptador especializa al modelo base en tareas de consejo profesional, entorno laboral, escritura y comunicacion, recursos humanos y crecimiento personal, sin modificar los pesos originales del modelo fundacional. Es relevante porque demuestra el patron de personalizacion ligera de modelos fundacionales de 20B: un LoRA de rango muy bajo (r=2, alpha=2) que se puede fusionar con el modelo base para obtener un modelo especializado sin coste adicional de inferencia.

Las cifras de rendimiento son modestas: la unica metrica publicada es una tasa de victoria del 54% frente al modelo base en el dominio general, medida en un conjunto de test held-out. No hay benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b` |
| Parametros totales | 20B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (del modelo base; el adaptador no anade expertos) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no aplica al adaptador (pesos FP32); el modelo base puede cuantizarse segun su soporte |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT, FP32) |
| Modelo base | openai/gpt-oss-20b |
| Libreria | peft |
| Metodo de entrenamiento | SFT, LoRA r=2, alpha=2, dropout=0.1, modulos q_proj/k_proj/v_proj/o_proj |
| Precision de entrenamiento | BF16 mixta, pesos maestros FP32 |
| Tamano del repositorio | 0.0 GB (adaptador muy pequeno) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un modelo de arquitectura Mixture-of-Experts con 20.000 millones de parametros totales. El adaptador LoRA interviene unicamente en las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango r=2 y alpha=2, un rango extremadamente bajo que limita la capacidad de cambio respecto al modelo base y reduce el riesgo de sobreajuste, a costa de una especializacion menos profunda.

El entrenamiento fue una SFT de 1 epoca sobre 32.478 filas en formato chat, con learning rate 2e-6, scheduler coseno (0.5 ciclos), warmup ratio 0.1, weight decay 0.02, max grad norm 0.5, batch size maximo y `train_on_inputs=false`. La distribucion del dataset esta muy sesgada hacia el dominio `career-workplace` (38%), seguido de `corporate-business` (7%), `writing-editing-communication` (6%), `culture` (5%) y `hr` (5%); el resto de dominios (codigo, medicina, tecnologia, matematicas, legal, etc.) tienen pesos marginales. Los pesos del adaptador se guardan en FP32 derivados de los pesos maestros, sin cuantizacion.

## Capacidades

- Generacion de texto en ingles orientada a orientacion profesional, desarrollo de carrera y entorno laboral.
- Asistencia en escritura y comunicacion (dominio con un 6% del dataset).
- Soporte de conversacion multi-turno en formato chat (el dataset de entrenamiento es `chat`).
- Hereda del modelo base `gpt-oss-20b` las capacidades generales de razonamiento, codigo y matematicas, aunque el adaptador solo las modifica de forma marginal (4% codigo, 0% matematicas en el dataset).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para el adaptador.
- Capacidades multilingues: limitadas al ingles (tag `language: en`).
- No se documentan modos especiales (thinking, vision, audio) en la informacion proporcionada.

## Casos de uso

- Orientacion profesional conversacional: el modelo puede mantener conversaciones multi-turno sobre trayectorias laborales, cambio de carrera y desarrollo profesional, aprovechando el 38% del dataset dedicado a `career-workplace`.
- Asistencia en recursos humanos: redaccion de descripciones de puesto, guiones de entrevista y comunicaciones internas, dado el 5% del dataset en `hr` y el 7% en `corporate-business`.
- Mejora de textos profesionales: reescritura de correos, informes y comunicaciones corporativas gracias al 6% del dataset en `writing-editing-communication`.
- Coaching de crecimiento personal: el 4% del dataset en `personal-growth` permite respuestas sobre habitos, motivacion y planificacion personal.
- Prototipado de asistentes de carrera en producto: al ser un adaptador ligero fusionable, se puede integrar en un pipeline existente de `gpt-oss-20b` sin cambiar la infraestructura de inferencia.
- Evaluacion de tecnicas de personalizacion: como ejemplo reproducible de SFT con LoRA de rango minimo (r=2) y AutoScientist, util para comparar estrategias de adaptacion en investigacion aplicada.
- Filtrado o clasificacion de consultas de orientacion profesional: el sesgo del dataset hacia career-workplace lo hace adecuado para tareas de dominio cerrado, no para uso generalista.

## Benchmarks y rendimiento

La unica metrica publicada es la tasa de victoria frente al modelo base en un conjunto de test held-out:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 54% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 54% indica una mejora marginal sobre el modelo base, coherente con un LoRA de rango r=2 entrenado durante una sola epoca.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa practicamente nada (repositorio de 0.0 GB); el requisito real lo marca el modelo base `gpt-oss-20b` de 20B parametros. En FP16/BF16 requiere aproximadamente 40 GB de VRAM; en cuantizacion 8-bit unos 20-22 GB; en 4-bit unos 12-14 GB (estimaciones orientativas, no publicadas en la informacion disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16; RTX 4090 (24 GB) es viable con cuantizacion 8-bit o 4-bit del modelo base.
- Cabe en GPU consumer: si, en RTX 4090 con cuantizacion, y en GPUs de 16 GB o mas con cuantizacion 4-bit, dependiendo del soporte de `gpt-oss-20b`.
- Opciones de despliegue: `transformers` + `peft` con `merge_and_unload()` para fusionar el adaptador; vLLM, llama.cpp, Ollama o TGI segun el soporte del modelo base (no documentado para el adaptador en la informacion proporcionada).
- Latencia y throughput: no disponibles. Al fusionar el adaptador con `merge_and_unload()` no hay sobrecoste de inferencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_rebirth_career_guidance_augm (LoRA sobre gpt-oss-20b) | 20B base + adaptador LoRA r=2 | no disponible | Win rate 54% vs base en dominio general | other | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (modelo base) | 20B (MoE) | no disponible | Referencia de comparacion | segun modelo base | Hugging Face |
| Otros adaptadores LoRA de dominio sobre modelos 20B | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks para comparar directamente con alternativas de la misma categoria; la unica referencia cuantitativa es el 54% de win rate frente al modelo base.

## Limitaciones y advertencias

- Sesgo de dominio fuerte: el 38% del dataset es `career-workplace` y varios dominios tienen un 0%, por lo que el modelo puede degradar en tareas generales o de dominios no representados (matematicas, legal, finanzas personales, codigo).
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar datos en consejos profesionales, normativa laboral o cifras; no hay evaluacion de factualidad publicada.
- Idioma: solo ingles (`language: en`); no hay soporte documentado para castellano.
- Licencia `other`: no se especifican los terminos exactos de uso comercial; hay que consultar la licencia del modelo base `openai/gpt-oss-20b` y la del adaptador antes de uso en produccion.
- Win rate del 54%: la mejora sobre el modelo base es marginal, por lo que el adaptador no garantiza una especializacion profunda.
- Unica epoca de entrenamiento y LoRA de rango r=2: capacidad de adaptacion limitada; posible infraajuste.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Dependencia total del modelo base: cualquier limitacion de contexto, tool calling o cuantizacion de `gpt-oss-20b` se hereda.
- No se documentan requisitos de contexto maximo ni comportamiento con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/Krishna10Patel/adaption_rebirth_career_guidance_augm
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaption Labs (plataforma de entrenamiento AutoScientist): https://adaptionlabs.ai
