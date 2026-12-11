# DeepValueAI/qwen3.5-9b-cad-review-rlvr

## Resumen

DeepValueAI/qwen3.5-9b-cad-review-rlvr es un adaptador LoRA de PEFT entrenado sobre el modelo base `unsloth/Qwen3.5-9B` para una tarea muy concreta: compilar cláusulas de normativa de edificacion (fundamentalmente codigo chino de construccion) en funciones Python ejecutables que revisan planos de planta representados en un formato geometrico determinista llamado `BuildingIR v0.1`. En lugar de intentar "ver" un plano o estimar distancias a ojo, el modelo genera codigo `def check_rule(plan): -> list[ReviewFinding]` que se ejecuta contra primitivas geometricas y topologicas exactas (`FloorPlanView`). El problema que aborda es el de la verificacion de cumplimiento normativo en revision de proyectos de arquitectura, donde la ambiguedad y la alucinacion de identificadores o cotas son criticas.

El entrenamiento combina un arranque en frio (SFT de 40 pasos) con aprendizaje por refuerzo con recompensa verificable (RLVR) usando el algoritmo `Dr.GRPO` durante 120 pasos, todo sobre datos 100% sinteticos generados proceduralmente. El adaptador es pequeno (repo de 0,2 GB, LoRA `r=16`) y se distribuye bajo licencia Apache 2.0, lo que facilita su inspeccion y reutilizacion. Declara soporte de chino e ingles.

Es relevante ahora porque demuestra un patron reproducible: sustituir la generacion de texto libre por la generacion de programas verificables contra un harness determinista, con ganancias medibles en `Pass@1` y `Pass@8` sobre tareas no vistas. El modelo base es Qwen3.5-9B, un transformer denso de 9 mil millones de parametros (los detalles de arquitectura y contexto del base no se detallan en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-9B; adaptador `r=16`, `lora_alpha=16`, `lora_dropout=0`, `bias="none"` |
| Parametros totales | Modelo base de 9B (el adaptador LoRA anade un subconjunto no cuantificado en la ficha; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base se carga en BF16 en los ejemplos) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `unsloth/Qwen3.5-9B`, un transformer denso de 9B en BF16 con pesos parcheados por Unsloth para eficiencia de entrenamiento. La innovacion no esta en la arquitectura del modelo sino en el pipeline de entrenamiento en dos etapas. La primera es un SFT de arranque en frio de 40 pasos (`lr=4e-5`, 2 epocas) sobre 160 ejemplos: 144 tareas CAD sinteticas mas 16 anclas de Python general. La segunda es RLVR con `Dr.GRPO` durante 120 pasos (`lr=5e-6`, `beta=0.01`, `num_generations=4`, `rollout_prompts=2`, `max_completion_length=1024`), manteniendo un ~10% de anclas de Python general para evitar deriva de capacidades.

La recompensa es determinista y se calcula en un sandbox de cuatro niveles: L1 aplica una lista blanca de AST seguro y ejecucion aislada (sin imports, IO ni clases, con timeout); L2 ejecuta el codigo y verifica anti-alucinacion (todo `element_id` reportado debe existir en el plano) y anti-retorno-vacio (devolver `[]` en un plano con violaciones limita la recompensa a 0,10); L3 calcula precision, recall, F1 y MCC, con penalizacion de 0,5x por falsos positivos fuera de alcance; L4 solo otorga recompensa 1,0 si pasan todos los grupos de sondas presentes (frontera, contrafactual y fuera de alcance). Todo el entrenamiento se completo en una sola NVIDIA A100-SXM4-40GB en aproximadamente 56 minutos, incluidas las tres evaluaciones.

## Capacidades

- Generacion de codigo Python estructurado que define `def check_rule(plan):` y devuelve `list[ReviewFinding]`.
- Compilacion de clausulas normativas con umbrales, excepciones, tablas de resistencia al fuego, relajaciones por rociadores y guardas de alcance.
- Razonamiento geometrico y topologico sobre primitivas de `FloorPlanView` (20 primitivas declaradas) y `BuildingIR v0.1`.
- Cumplimiento estricto de un contrato de salida: un unico bloque de codigo, sin clases ni comentarios explicativos, invocando metodos via `plan.<metodo>`.
- Anti-alucinacion de identificadores de elementos: el harness verifica que cada `element_id` exista en el plano.
- Manejo de sondas de frontera (`>=` frente a `>`), contrafactuales (por ejemplo, rociadores activados o desactivados) y trampas fuera de alcance sin falsos positivos.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- No se declara soporte de tool calling, function calling generico, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Revision automatizada de normativa de evacuacion: el modelo genera funciones que recorren el grafo de `FloorPlanView` para calcular distancias de evacuacion y compararlas con umbrales normativos, aprovechando que el calculo se ejecuta sobre geometria exacta en lugar de estimarse visualmente.
- Verificacion de accesibilidad en banos publicos: compila la regla de diametro minimo de circulo de giro de silla de ruedas (1500 mm) considerando obstaculos y puertas de apertura interior, con guardas de alcance por `building_type` y `category`.
- Comprobacion de anchos de puerta y umbrales: genera chequeos de ancho neto y desnivel con sondas de frontera, adecuado para pipelines de QA que necesitan distinguir entre `>=` y `>`.
- Validacion de compartimentacion de incendios: produce funciones que calculan areas de sector y aplican relajaciones por rociadores, util para detectar incumplimientos antes de la revision humana.
- Emparejamiento de niveles de resistencia al fuego de puertas: el modelo compila tablas de correspondencia entre tipo de puerta y clasificacion requerida, con manejo de excepciones contrafactuales.
- Deteccion de colisiones en el barrido de puertas de evacuacion: genera codigo que comprueba interferencias geometricas entre el arco de apertura y elementos cercanos.
- Integracion en pipelines de CI para normativa: al producir funciones Python deterministas y sandboxeables, los resultados son auditables y reproducibles, lo que encaja en flujos de validacion continua de modelos de informacion de construccion.
- Generacion de baterias de pruebas sinteticas: el mismo enfoque de micro-planos con sondas anti-hacking puede reutilizarse para construir suites de evaluacion de otras reglas.

## Benchmarks y rendimiento

Evaluacion sobre 24 tareas de holdout estratificadas en 6 familias de reglas, con 8 muestras por tarea, `enable_thinking=False`, cero fallos de sintaxis y cero identificadores alucinados.

| Etapa | Pass@1 | Pass@8 |
|---|---:|---:|
| `unsloth/Qwen3.5-9B` sin adaptador | 29,2% (7/24) | 50,0% (12/24) |
| + SFT de arranque en frio (40 pasos) | 33,3% (8/24) | 75,0% (18/24) |
| + `Dr.GRPO` RLVR (120 pasos, este adaptador) | 62,5% (15/24) | 95,8% (23/24) |

Desglose por familia de reglas (Pass@1 / Pass@8 y recompensa media):

| Familia de reglas | Base 9B | + SFT | + SFT y Dr.GRPO |
|---|---:|---:|---:|
| Circulo de giro de silla de ruedas (1,5 m) | 100,0% / 100,0% (1,000) | 75,0% / 100,0% (0,832) | 100,0% / 100,0% (1,000) |
| Barrido y colision de puerta de evacuacion | 50,0% / 100,0% (0,600) | 75,0% / 100,0% (0,879) | 100,0% / 100,0% (0,949) |
| Area de sector de incendios | 0,0% / 25,0% (0,397) | 0,0% / 100,0% (0,554) | 75,0% / 100,0% (0,674) |
| Ancho neto de puerta y umbral | 25,0% / 75,0% (0,326) | 25,0% / 100,0% (0,738) | 50,0% / 100,0% (0,861) |
| Correspondencia de clasificacion de puerta cortafuegos | 0,0% / 0,0% (0,211) | 25,0% / 50,0% (0,296) | 50,0% / 100,0% (0,495) |
| Distancia de evacuacion | 0,0% / 0,0% (0,140) | 0,0% / 0,0% (0,335) | 0,0% / 75,0% (0,539) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 9B en BF16 requiere aproximadamente 18 GB solo para pesos; en cuantizacion de 8 bits entorno a 9-10 GB y en 4 bits entorno a 5-6 GB (estimaciones generales para un denso de 9B, no publicadas en la ficha).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA A100-SXM4-40GB. Para inferencia, una A100 40/80 GB, H100 o L40S ofrecen margen holgado.
- Cabe en GPU de consumo: si, con cuantizacion (por ejemplo, RTX 4090 de 24 GB en BF16 o 8 bits, y GPUs de 12-16 GB en 4 bits), aunque el adaptador requiere cargar el base completo.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado), y potencialmente vLLM o TGI con soporte de adaptadores LoRA; llama.cpp u Ollama requeririan fusionar el adaptador en el base y convertir a GGUF (no documentado).
- Latencia y throughput: no disponibles. El entrenamiento completo mas evaluaciones tardo unos 56 minutos en una A100-SXM4-40GB.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros adaptadores de revision de normativa o modelos especializados en CAD. Como referencia del mismo modelo base:

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| DeepValueAI/qwen3.5-9b-cad-review-rlvr | 9B + LoRA r=16 | No disponible | Compilacion de normativa a Python verificable | Apache 2.0 |
| unsloth/Qwen3.5-9B (base) | 9B | No disponible | Proposito general | No disponible en la ficha |
| Otros adaptadores CAD/normativa | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para un contrato concreto (`BuildingIR v0.1`, `FloorPlanView`, `check_rule`) y no para revision visual de planos ni para normativa de otras jurisdicciones.
- Rendimiento desigual por familia: la distancia de evacuacion sigue en 0,0% de `Pass@1` (aunque alcanza 75% de `Pass@8`), y la correspondencia de clasificacion de puerta cortafuegos se queda en 50% de `Pass@1`.
- Riesgo de alucinacion mitigado pero no eliminado: el harness verifica identificadores y ejecucion, pero fuera de ese sandbox el modelo puede producir codigo que parezca correcto y no lo sea.
- Datos 100% sinteticos: no se usaron planos reales ni DWG de clientes, por lo que la generalizacion a geometrias reales complejas no esta validada.
- Idiomas: solo chino e ingles declarados; el castellano no esta soportado de forma explicita.
- Dependencia del harness: el valor del modelo depende de disponer del sandbox determinista (`BuildingIR`, primitivas, verificador de recompensa); sin el, las garantias de cero alucinaciones de identificadores no se sostienen.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia y condiciones del modelo base `unsloth/Qwen3.5-9B` antes de uso comercial.
- No se documentan sesgos especificos, longitud de contexto ni limites de produccion mas alla de los descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepValueAI/qwen3.5-9b-cad-review-rlvr
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
