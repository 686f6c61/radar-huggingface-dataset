# KavyaY0407/adaption_poise_workplace_boundary_rew

## Resumen

`adaption_poise_workplace_boundary_rew` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer denso de 2.000 millones de parametros de la familia Qwen 3.5. Lo desarrolla el usuario KavyaY0407 mediante AutoScientist, la plataforma de entrenamiento automatizado de Adaption Labs, y su proposito declarado es especializar el modelo base en la reescritura de limites y comunicacion profesional en el ambito laboral (workplace boundary rewrites). El adaptador se ha entrenado con SFT (supervised fine-tuning) sobre 19.609 filas de un dataset aumentado, con una fuerte concentracion en el dominio career-workplace (54%).

El interes practico del artefacto es doble. Por un lado, demuestra el flujo tipico de un adaptador de bajo rango (r=64, alpha=128) sobre un modelo pequeno, con un coste de almacenamiento de apenas 0,2 GB y sin necesidad de reentrenar el modelo base. Por otro lado, la evaluacion publicada es muy limitada: solo se reporta un win rate del 42% frente al modelo base en el dominio career-workplace, lo que indica que el adaptador no supera de forma consistente al base en la tarea objetivo. Es, por tanto, un experimento de especializacion mas que un modelo listo para produccion.

La relevancia actual viene del ecosistema: Qwen 3.5-2B es un base pequeno y desplegable en hardware consumer, y los adaptadores LoRA permiten personalizarlo sin grandes presupuestos de computo. Sin embargo, la ausencia de benchmarks estandar, de documentacion sobre el dataset original y de una licencia clara ("other") limita seriamente su adopcion fuera de entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen 3.5-2B |
| Parametros totales | 2B (modelo base); adaptador LoRA con r=64, alpha=128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen 3.5-2B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (segun la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only denso de 2B parametros. El entrenamiento es SFT con LoRA de rango 64 y alpha 128, dropout 0,05, aplicado a los modulos `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Los hiperparametros incluyen learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01, 3 epocas y `train_on_inputs=false`, con formato de datos de chat. El entrenamiento lo ejecuto AutoScientist de Adaption Labs, que automatiza la seleccion de hiperparametros y la evaluacion (5 evaluaciones configuradas).

El dataset de entrenamiento consta de 19.609 filas aumentadas, con una distribucion de dominios muy sesgada hacia career-workplace (54%), seguido de corporate-business (12%) y hr (9%); el resto de dominios (code, medical, legal, etc.) aporta menos del 6% cada uno y muchos aparecen con 0%. No se especifica el numero de tokens totales, la composicion linguistica detallada ni si hubo etapas de RLHF o DPO. No se documenta ninguna innovacion tecnica adicional mas alla del propio pipeline de AutoScientist.

## Capacidades

- Generacion de texto en ingles orientada a reescritura de mensajes profesionales y establecimiento de limites en el entorno laboral.
- Especializacion en el dominio career-workplace (comunicacion asertiva, respuestas a situaciones laborales).
- Capacidades heredadas del base Qwen 3.5-2B: generacion de texto general, razonamiento basico y codigo, aunque no evaluadas en este adaptador.
- Soporte de tool calling y function calling: no disponible (no documentado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base pueda tener otras.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Reescritura de correos y mensajes de Slack en entornos laborales: el adaptador puede reformular respuestas para marcar limites horarios o de carga de trabajo, que es la tarea para la que fue entrenado.
- Asistencia a managers en conversaciones dificiles: generar borradores de feedback o de negativas a peticiones fuera de alcance, apoyandose en el dominio career-workplace dominante del dataset.
- Prototipado de asistentes de RR. HH.: el 9% del dataset cubre hr, por lo que puede servir para experimentos de respuestas a consultas internas, siempre con revision humana.
- Investigacion sobre especializacion LoRA: util como caso de estudio de un adaptador de bajo rango con evaluacion publica (aunque limitada) para comparar tecnicas de SFT.
- Despliegue en hardware modesto: al apoyarse en un base de 2B y publicarse como adaptador de 0,2 GB, cabe en GPUs consumer y permite experimentar con `merge_and_unload` en pipelines de transformers.
- Generacion de contenido de formacion interna: redaccion de guias y plantillas sobre comunicacion profesional, dado el sesgo del dataset hacia career-workplace y corporate-business.

## Benchmarks y rendimiento

La unica metrica publicada es el win rate frente al modelo base en el conjunto de test del dominio career-workplace.

| Dominio | Win rate vs. modelo base |
|---|---|
| career-workplace | 42% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Un win rate del 42% implica que el adaptador pierde frente al base en la mayoria de comparaciones de ese dominio, lo que sugiere que la especializacion no mejora de forma consistente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 2B en fp16 requiere aproximadamente 4-5 GB; en 8 bits unos 2,5 GB; en 4 bits alrededor de 1,5-2 GB. El adaptador anade un sobrecoste minimo (0,2 GB en disco, fusionable con `merge_and_unload`).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers + PEFT (flujo documentado), llama.cpp/Ollama tras convertir el modelo fusionado a GGUF, vLLM o TGI para servir el base fusionado.
- Latencia y throughput estimados: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_poise_workplace_boundary_rew | 2B (base) + LoRA | no disponible | Adaptador LoRA especializado en workplace boundary rewrites | other | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo generalista | segun Qwen (no verificada aqui) | Hugging Face |
| Adaptadores LoRA genericos sobre modelos 2B | 1-3B | variable | Especializacion por dominio | variable | Hugging Face / PEFT |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas; la informacion publicada se limita al win rate del 42% frente al base.

## Limitaciones y advertencias

- El win rate del 42% frente al base en el dominio objetivo indica que el adaptador no supera al modelo original de forma consistente; no es recomendable como sustituto del base sin validacion propia.
- Dataset fuertemente sesgado hacia career-workplace (54%) y con muchos dominios al 0%; el rendimiento fuera de ese dominio es incierto.
- Solo se declara soporte de ingles; el uso en castellano no esta validado.
- Licencia "other": no se especifican los terminos de uso comercial, por lo que es necesario contactar con el autor o revisar el repositorio antes de un uso en produccion.
- Riesgo de alucinacion inherente a un modelo de 2B, agravado por la falta de evaluaciones de seguridad o de sesgo.
- Ausencia de benchmarks estandar y de documentacion sobre el dataset original (procedencia, filtrado, posibles datos personales).
- Repositorio con 0 descargas y 0 likes, sin mantenimiento ni comunidad verificable; fecha de creacion futura (2026-12-12) que conviene contrastar.
- No se documentan capacidades de tool calling, agentes ni contexto largo especifico del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/KavyaY0407/adaption_poise_workplace_boundary_rew
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
- Libreria PEFT: https://github.com/huggingface/peft
