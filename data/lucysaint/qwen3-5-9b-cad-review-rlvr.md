# LucySaint/qwen3.5-9b-cad-review-rlvr

## Resumen

qwen3.5-9b-cad-review-rlvr es un adaptador LoRA de PEFT desarrollado por el usuario LucySaint sobre el modelo base unsloth/Qwen3.5-9B. Su proposito es especializar al modelo en la compilacion de clausulas de normativa de edificacion (building code) en funciones Python deterministas que verifican reglas geometricas y topologicas sobre un formato de plano arquitectonico llamado BuildingIR v0.1. En lugar de inspeccionar visualmente planos, el modelo traduce una regla normativa a un programa ejecutable `def check_rule(plan): -> list[ReviewFinding]`.

El adaptador se entrena en dos etapas: un cold-start SFT de 40 pasos seguido de 120 pasos de aprendizaje por refuerzo con recompensa verificable (RLVR) mediante el algoritmo Dr.GRPO, evaluado contra un entorno de recompensas determinista de cuatro niveles. El modelo base Qwen3.5-9B aporta la capacidad de generacion de codigo y razonamiento; el adaptador aporta la especializacion en dominios de cumplimiento normativo de obra civil.

Es relevante porque demuestra un patron de especializacion vertical con RLVR sobre un modelo de 9B parametros, con mejoras medibles en tareas de retencion estratificada (Pass@1 del 29,2% al 62,5% y Pass@8 del 50,0% al 95,8%) y con datos de entrenamiento 100% sinteticos, sin uso de planos CAD/DWG propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-9B |
| Parametros totales | 9B (modelo base); adaptador LoRA con r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base soporta las cuantizaciones de Qwen3.5-9B) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Otros parametros del adaptador: lora_alpha=16, lora_dropout=0, bias="none". Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El adaptador se monta sobre unsloth/Qwen3.5-9B, un transformer decoder-only de 9B parametros en BF16 con pesos de solo texto parcheados con Unsloth. El adaptador LoRA tiene rango 16 y se aplica mediante PEFT. El entrenamiento consta de dos etapas: una etapa de cold-start SFT de 40 pasos (lr=4e-5, 144 tareas CAD mas 16 anclas de Python general, 160 ejemplos, 2 epocas) y una etapa de RLVR con Dr.GRPO de 120 pasos (lr=5e-6, beta=0.01, num_generations=4, rollout_prompts=2, max_completion_length=1024, con aproximadamente un 10% de anclas de Python general para evitar deriva de capacidades).

La innovacion principal es el entorno de recompensas determinista de cuatro niveles. El nivel L1 aplica una lista blanca de AST segura y ejecucion en sandbox (sin imports, E/S ni clases, con timeout de reloj). El nivel L2 ejecuta el codigo y verifica anti-alucinacion (cada element_id reportado debe existir en el plano) y anti-retorno-vacio (devolver [] ante un plan con violacion limita la recompensa a 0,10). El nivel L3 calcula precision, recall, F1 y MCC con una penalizacion de 0,5x por falsos positivos fuera de alcance. El nivel L4 solo otorga recompensa 1,0 cuando pasan todos los grupos de prueba presentes (boundary, counterfactual, out_of_scope). El entrenamiento completo se ejecuto en una unica NVIDIA A100-SXM4-40GB en aproximadamente 56 minutos, incluyendo las tres evaluaciones.

## Capacidades

- Generacion de codigo Python especializado en funciones de verificacion normativa `check_rule(plan)` que devuelven `list[ReviewFinding]`.
- Compilacion de clausulas de normativa de edificacion con umbrales, excepciones, tablas de resistencia al fuego, relajaciones por rociadores y guardas de alcance.
- Razonamiento geometrico y topologico sobre primitivas de FloorPlanView (20 primitivas geometricas y topologicas sobre BuildingIR v0.1).
- Cumplimiento de restricciones de salida: solo un bloque de codigo Python, llamadas exclusivamente via `plan.<metodo>`, sin definicion de clases ni comentarios explicativos.
- Anti-alucinacion de identificadores de elementos: el modelo aprende a referenciar solo element_id presentes en el plano.
- Capacidades multilingues limitadas a chino e ingles (idiomas declarados en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: modo de compilacion de reglas con verificacion determinista; no se menciona modo thinking (la evaluacion se realizo con `enable_thinking=False`).

## Casos de uso

- Revision automatizada de cumplimiento normativo de planos: el modelo compila una clausula de normativa (por ejemplo, area de sector de incendio o ancho libre de puerta) en una funcion Python que se ejecuta sobre el BuildingIR del plano y devuelve los hallazgos de incumplimiento con identificadores de elemento verificables.
- Pre-validacion en pipelines de diseno arquitectonico: integrado en el flujo de trabajo de un estudio, el adaptador genera funciones `check_rule` que se ejecutan en un sandbox de AST antes de publicar un plano, reduciendo la revision manual de clausulas repetitivas.
- Generacion de suites de prueba de normativa: a partir de una regla, el modelo produce el codigo de verificacion que luego se ejecuta contra micro-planos sinteticos con sondas de frontera (>= vs >), contrafactuales (rociadores on/off) y trampas fuera de alcance.
- Auditoria de evacuacion y accesibilidad: el adaptador cubre familias de reglas como distancia de evacuacion, giro de silla de ruedas de 1,5 m, apertura y colision de puertas de evacuacion, area de sector de incendio y correspondencia de clase de puerta cortafuegos.
- Asistencia a revisores tecnicos: el modelo traduce una clausula en lenguaje natural a codigo determinista, de modo que el revisor puede inspeccionar la logica compilada en lugar de confiar en una salida de texto libre.
- Educacion y formacion en normativa de edificacion: el modelo sirve para generar ejemplos ejecutables de reglas con sus excepciones y umbrales, utiles en cursos de cumplimiento normativo.
- Prototipado rapido de reglas personalizadas: un despacho puede definir sus propias guardas de alcance y umbrales y obtener una funcion de verificacion ejecutable sin escribir el codigo desde cero.

## Benchmarks y rendimiento

Evaluacion sobre 24 tareas de retencion estratificada no vistas (eval_holdout.jsonl, SHA-256 73a4e0c0986be09fee997b8a3fe15fd10a1aa57379e0cbe7a3d1e47ade8a8844), 8 muestras por tarea, `enable_thinking=False`, sin fallos de sintaxis ni identificadores de elemento alucinados.

| Etapa | Pass@1 | Pass@8 |
|---|---:|---:|
| Base unsloth/Qwen3.5-9B | 29,2% (7/24) | 50,0% (12/24) |
| + SFT cold-start (40 pasos) | 33,3% (8/24) | 75,0% (18/24) |
| + Dr.GRPO RLVR (120 pasos, este adaptador) | 62,5% (15/24) | 95,8% (23/24) |

Desglose por familia de reglas (Pass@1 / Pass@8, recompensa media):

| Familia de regla | Base 9B | + SFT | + SFT y Dr.GRPO |
|---|---:|---:|---:|
| Giro de silla de ruedas 1,5 m | 100,0% / 100,0% (1,000) | 75,0% / 100,0% (0,832) | 100,0% / 100,0% (1,000) |
| Apertura y colision de puerta de evacuacion | 50,0% / 100,0% (0,600) | 75,0% / 100,0% (0,879) | 100,0% / 100,0% (0,949) |
| Area de sector de incendio | 0,0% / 25,0% (0,397) | 0,0% / 100,0% (0,554) | 75,0% / 100,0% (0,674) |
| Ancho libre de puerta y umbral | 25,0% / 75,0% (0,326) | 25,0% / 100,0% (0,738) | 50,0% / 100,0% (0,861) |
| Correspondencia de clase de puerta cortafuegos | 0,0% / 0,0% (0,211) | 25,0% / 50,0% (0,296) | 50,0% / 100,0% (0,495) |
| Distancia de evacuacion | 0,0% / 0,0% (0,140) | 0,0% / 0,0% (0,335) | 0,0% / 75,0% (0,539) |

Cinco de las seis familias alcanzan 100% Pass@8; la familia de recorrido de grafo (distancia de evacuacion) pasa de 0% a 75% Pass@8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para inferencia; el adaptador ocupa 0,2 GB y requiere cargar el modelo base Qwen3.5-9B en BF16 (aproximadamente 18 GB de pesos) o cuantizado.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA A100-SXM4-40GB; para inferencia en BF16 se recomienda A100 40GB, H100 o similar.
- Cabe en GPU de consumo: probablemente si se cuantiza el modelo base (por ejemplo, en 4 bits, alrededor de 6-7 GB), aunque la informacion proporcionada no confirma cuantizaciones probadas para este adaptador.
- Opciones de despliegue: transformers + peft (documentado en la model card con `PeftModel.from_pretrained`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible. El entrenamiento completo (SFT + RLVR + 3 evaluaciones) tardo aproximadamente 56 minutos en una A100-SXM4-40GB.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es una especializacion vertical sobre Qwen3.5-9B y no se han publicado comparaciones con otros adaptadores de revision CAD o de compilacion de normativa.

| Modelo | Parametros | Contexto | Pass@8 (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-cad-review-rlvr (este) | 9B (base) + LoRA r=16 | no disponible | 95,8% | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-9B (base) | 9B | no disponible | 50,0% | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: fuera del dominio de compilacion de normativa de edificacion sobre BuildingIR v0.1, su rendimiento puede degradarse respecto al modelo base.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano.
- La familia de reglas de distancia de evacuacion (recorrido de grafo) sigue en 0% Pass@1 y 75% Pass@8; es el punto debil conocido.
- Entrenado exclusivamente con datos sinteticos: puede no generalizar a planos reales con geometrias o convenciones distintas a las del sandbox BuildingIR v0.1.
- Riesgo de alucinacion mitigado por el entorno de recompensas (verificacion de element_id y anti-retorno-vacio), pero no eliminado; el codigo generado debe ejecutarse siempre en un sandbox de AST seguro.
- El modelo asume el contrato de salida estricto (un unico bloque Python, llamadas via `plan.<metodo>`, sin clases ni comentarios); desviarse del formato puede producir salidas invalidas.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse la licencia del modelo base unsloth/Qwen3.5-9B, que no se detalla en la informacion proporcionada.
- Sin datos publicados de latencia, throughput ni cuantizaciones validadas para produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/LucySaint/qwen3.5-9b-cad-review-rlvr
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
