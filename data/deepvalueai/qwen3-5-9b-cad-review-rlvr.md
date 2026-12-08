# DeepValueAI/qwen3.5-9b-cad-review-rlvr

## Resumen

DeepValueAI/qwen3.5-9b-cad-review-rlvr es un adaptador LoRA de tipo PEFT construido sobre el modelo base unsloth/Qwen3.5-9B, un transformer de 9 mil millones de parametros. Lo desarrolla el usuario DeepValueAI y su proposito es muy concreto: compilar clausulas de normativa de edificacion (codigos de construccion chinos) en funciones Python ejecutables que revisan planos de planta representados en una estructura geometrica determinista llamada BuildingIR v0.1. En lugar de "adivinar" visualmente distancias o umbrales, el modelo genera codigo `def check_rule(plan)` que se ejecuta sobre primitivas geometricas y topologicas exactas.

La relevancia de este adaptador radica en su enfoque de entrenamiento: combina un SFT de arranque en frio (40 pasos) con aprendizaje por refuerzo con recompensa verificable (RLVR) mediante el algoritmo Dr.GRPO (120 pasos), evaluado contra un entorno de recompensas determinista de cuatro niveles. Segun la model card, esto eleva el Pass@1 del 29,2% al 62,5% y el Pass@8 del 50,0% al 95,8% en un conjunto de 24 tareas de validacion no vistas. Todo el entrenamiento se hizo con datos 100% sinteticos, sin planos CAD propietarios.

El adaptador es pequeno (0,2 GB en el repositorio) porque solo contiene los pesos LoRA (r=16), no el modelo completo. Esta pensado para ingenieria AEC (arquitectura, ingenieria y construccion) y para flujos de verificacion automatizada de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador PEFT LoRA (r=16, lora_alpha=16, lora_dropout=0, bias="none") |
| Parametros totales | 9 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors BF16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se monta sobre unsloth/Qwen3.5-9B, un transformer decoder-only de 9B parametros en BF16 con pesos de solo texto parcheados mediante Unsloth. El adaptador LoRA usa rango 16 y alpha 16, sin dropout y sin sesgos, lo que mantiene un coste de almacenamiento minimo (0,2 GB).

El entrenamiento tiene dos etapas. La primera es un SFT de arranque en frio de 40 pasos (lr=4e-5, 160 ejemplos: 144 tareas CAD mas 16 anclas de Python general, 2 epocas). La segunda es RLVR con Dr.GRPO durante 120 pasos (lr=5e-6, beta=0.01, num_generations=4, rollout_prompts=2, max_completion_length=1024), con una mezcla de aproximadamente el 10% de tareas ancla de Python general para evitar la deriva de capacidades. El entorno de recompensa es determinista y tiene cuatro niveles: L1 aplica una lista blanca de AST seguro y ejecucion en sandbox con timeout; L2 verifica en tiempo de ejecucion que cada element_id reportado exista en el plano (anti-alucinacion) y penaliza devoluciones vacias en planes con violaciones (recompensa maxima 0,10); L3 calcula precision, recall, F1 y MCC con penalizacion de 0,5x por falsos positivos fuera de alcance; L4 solo otorga recompensa 1,0 si pasan todos los grupos de prueba (frontera, contrafactual y fuera de alcance). El entrenamiento completo se ejecuto en una unica NVIDIA A100-SXM4-40GB en aproximadamente 56 minutos, incluidas las tres evaluaciones.

## Capacidades

- Generacion de codigo Python especializado: compila clausulas normativas de edificacion en funciones `check_rule(plan)` que devuelven una lista de hallazgos de revision.
- Razonamiento sobre geometria y topologia de planos: opera sobre BuildingIR v0.1 y 20 primitivas geometricas y topologicas de FloorPlanView.
- Manejo de umbrales, excepciones, tablas de resistencia al fuego, relajaciones por rociadores y guardas de alcance.
- Anti-alucinacion verificada: cada element_id reportado debe existir en el plano (comprobado en el nivel L2 del entorno de recompensa).
- Soporte de modo de pensamiento del modelo base (la evaluacion se hizo con enable_thinking=False, pero el modelo base Qwen3.5 dispone de esa capacidad).
- Capacidades multilingues limitadas a chino e ingles.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion proporcionada.
- No se menciona soporte de agentes multi-paso ni capacidades de vision o audio.

## Casos de uso

- Revision automatizada de cumplimiento normativo en estudios de arquitectura: el modelo genera funciones Python que verifican clausulas concretas (por ejemplo, area de compartimento de incendio o ancho libre de puerta) sobre planos representados en BuildingIR, eliminando la revision manual de umbrales.
- Integracion en pipelines CI/CD de documentacion tecnica: las funciones `check_rule(plan)` generadas pueden ejecutarse como tests automatizados sobre micro-planos sinteticos antes de publicar un proyecto, gracias a su salida determinista y ejecutable.
- Construccion de un compilador de reglas normativas: el adaptador convierte texto de normativa en codigo verificable, lo que permite mantener una biblioteca versionada de reglas de cumplimiento reutilizables.
- Verificacion de accesibilidad: comprueba el diametro minimo del circulo de giro de silla de ruedas (1500 mm) y otras condiciones de accesibilidad en banos y recorridos, con deteccion de falsos positivos fuera de alcance.
- Auditoria de evacuacion y seguridad contra incendios: evalua distancias de recorrido de evacuacion, coincidencia de niveles de puertas cortafuego y compartimentacion, con capacidad de manejar excepciones contrafactuales (por ejemplo, rociadores activados o desactivados).
- Generacion de informes de hallazgos estructurados: la salida `list[ReviewFinding]` puede alimentar directamente sistemas de gestion de incidencias o dashboards de revision de proyectos.
- Formacion y prototipado en herramientas AEC: sirve como base para experimentar con RLVR aplicado a dominios de ingenieria con verificacion objetiva, dado que todo el dataset es sintetico y la licencia es Apache 2.0.

## Benchmarks y rendimiento

Evaluacion sobre 24 tareas de validacion no vistas (eval_holdout.jsonl), 8 muestras por tarea, con enable_thinking=False:

| Etapa | Pass@1 | Pass@8 |
|---|---:|---:|
| unsloth/Qwen3.5-9B sin adaptador | 29,2% (7/24) | 50,0% (12/24) |
| + SFT de arranque en frio (40 pasos) | 33,3% (8/24) | 75,0% (18/24) |
| + Dr.GRPO RLVR (120 pasos, este adaptador) | 62,5% (15/24) | 95,8% (23/24) |

Desglose por familia de reglas (Pass@1 / Pass@8):

| Familia de reglas | Base 9B | + SFT | + SFT y Dr.GRPO |
|---|---:|---:|---:|
| Circulo de giro de silla de ruedas | 100,0% / 100,0% | 75,0% / 100,0% | 100,0% / 100,0% |
| Apertura y colision de puertas de evacuacion | 50,0% / 100,0% | 75,0% / 100,0% | 100,0% / 100,0% |
| Area de compartimento de incendio | 0,0% / 25,0% | 0,0% / 100,0% | 75,0% / 100,0% |
| Ancho libre y umbral de puerta | 25,0% / 75,0% | 25,0% / 100,0% | 50,0% / 100,0% |
| Coincidencia de nivel de puerta cortafuego | 0,0% / 0,0% | 25,0% / 50,0% | 50,0% / 100,0% |
| Distancia de recorrido de evacuacion | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 75,0% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero requiere cargar el modelo base Qwen3.5-9B en BF16, que necesita aproximadamente 18 GB de VRAM solo para los pesos.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en el entrenamiento y las evaluaciones), H100 o GPUs con al menos 24 GB de VRAM para inferencia en BF16.
- En GPU de consumo: cabe en RTX 3090 o RTX 4090 (24 GB) en BF16 con margen ajustado; con cuantizacion de 8 bits o 4 bits cabria en GPUs de 16 GB, aunque la cuantizacion no se documenta en la model card.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo (SFT + RLVR + evaluaciones) tomo aproximadamente 56 minutos en una A100 de 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-cad-review-rlvr (este) | 9B (base) + LoRA r=16 | No disponible | Compilacion de normativa CAD a Python con RLVR | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista de texto | No disponible en la informacion | Hugging Face |
| Alternativas especializadas en CAD o normativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos especializados en revision de normativa de edificacion con los que comparar directamente. La unica comparacion documentada es contra el modelo base, que parte de un Pass@1 del 29,2% frente al 62,5% del adaptador.

## Limitaciones y advertencias

- El rendimiento en la familia de distancia de recorrido de evacuacion sigue siendo debil en Pass@1 (0,0%), aunque alcanza el 75% en Pass@8; no es fiable para decisiones de una sola pasada en esa familia.
- La evaluacion se limita a 24 tareas de validacion y 6 familias de reglas; la generalizacion a normativas completas o a otras jurisdicciones no esta demostrada.
- El modelo esta entrenado exclusivamente con datos sinteticos; su comportamiento sobre planos CAD reales o formatos DWG no se ha validado.
- Solo soporta chino e ingles; no hay soporte documentado para castellano ni otras lenguas.
- Riesgo de alucinacion mitigado por el entorno de verificacion (comprobacion de element_id y penalizacion de falsos positivos), pero no eliminado; el propio modelo base puede generar codigo sintacticamente valido pero logicamente incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base unsloth/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere el modelo base para funcionar; no es un modelo autonomo.
- No se documentan sesgos especificos, pero al entrenarse solo con normativa china de edificacion, las reglas aprendidas reflejan ese marco regulatorio.
- El modo de pensamiento del modelo base se desactivo en la evaluacion (enable_thinking=False); no hay datos sobre su rendimiento con el modo activado.

## Enlaces

- Hugging Face: https://huggingface.co/DeepValueAI/qwen3.5-9b-cad-review-rlvr
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
