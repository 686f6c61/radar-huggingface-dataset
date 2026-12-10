# LucySaint/qwen3.5-9b-cad-review-rlvr

## Resumen

El modelo `LucySaint/qwen3.5-9b-cad-review-rlvr` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `unsloth/Qwen3.5-9B`. Lo desarrolla el autor identificado en Hugging Face como LucySaint (la model card menciona también el identificador DeepValueAI). Su propósito es muy específico: compilar cláusulas de normativa de construcción china (códigos de edificación, evacuación, accesibilidad y protección contra incendios) en funciones Python ejecutables (`def check_rule(plan)`) que operan sobre un harness geométrico determinista llamado BuildingIR v0.1, en lugar de intentar "adivinar" visualmente distancias o umbrales.

El problema que aborda es el de la verificación de cumplimiento normativo en planos de arquitectura: convertir texto legal con umbrales, excepciones, tablas de resistencia al fuego y relajaciones por rociadores en código que devuelva hallazgos (`ReviewFinding`) verificables contra geometría exacta. El adaptador se entrena con SFT de arranque en frío seguido de aprendizaje por refuerzo con recompensa verificable (RLVR) mediante una variante denominada Dr.GRPO, evaluada contra un sandbox determinista de cuatro niveles.

La relevancia actual reside en su enfoque de "regla a programa" con recompensa verificable y datos 100% sintéticos (sin planos propietarios ni DWG de clientes), y en las ganancias reportadas sobre el holdout: Pass@1 del 29,2% al 62,5% y Pass@8 del 50,0% al 95,8% frente al modelo base. El adaptador es pequeño (repositorio de 0,2 GB) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `unsloth/Qwen3.5-9B` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B (según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y publica en safetensors; el base en BF16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base `unsloth/Qwen3.5-9B` |
| Rango LoRA | r=16, lora_alpha=16, lora_dropout=0, bias="none" |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-9B`, un transformer decoder-only de 9B parámetros en BF16 con pesos de solo texto parcheados mediante Unsloth. El adaptador es un LoRA de rango 16 con alpha 16, sin dropout y sin sesgos, cargable con `transformers` + `peft`. El entrenamiento se realizó en dos etapas sobre una única NVIDIA A100-SXM4-40GB, con un tiempo total de aproximadamente 56 minutos incluyendo las tres evaluaciones.

La primera etapa es un SFT de arranque en frío de 40 pasos (lr=4e-5) sobre 160 ejemplos: 144 tareas CAD y 16 anclas de Python general, durante 2 épocas. La segunda etapa es RLVR con Dr.GRPO de 120 pasos (loss_type="dr_grpo", lr=5e-6, beta=0.01, num_generations=4, rollout_prompts=2, max_completion_length=1024), con una mezcla de aproximadamente el 10% de anclas de Python general para evitar la deriva de capacidades. La recompensa se calcula en un sandbox determinista de cuatro niveles: L1 aplica una lista blanca de AST seguro y ejecución aislada con timeout; L2 verifica la ejecución, comprueba que cada `element_id` reportado exista en el plano y penaliza devoluciones vacías ante planes con violación (recompensa máxima 0,10); L3 calcula precisión, recall, F1 y MCC con una penalización de 0,5x por falsos positivos fuera de alcance; L4 solo otorga recompensa 1,0 cuando pasan todos los grupos de sondas presentes (frontera, contrafactual y fuera de alcance). Los datos de entrenamiento son 100% sintéticos, generados proceduralmente, sin planos CAD ni DWG propietarios.

## Capacidades

- Generación de código Python especializado: produce funciones `def check_rule(plan)` que devuelven `list[ReviewFinding]`, con llamadas exclusivas a métodos `plan.<metodo>` del harness BuildingIR v0.1.
- Compilación de normativa de construcción china en programas ejecutables, incluyendo umbrales, excepciones, tablas de resistencia al fuego y relajaciones por rociadores.
- Razonamiento sobre geometría y topología de planos mediante 20 primitivas geométricas y topológicas de `FloorPlanView`.
- Cumplimiento de restricciones de salida estrictas: solo un bloque de código, sin definición de clases ni comentarios explicativos, sin imports ni E/S.
- Antialucinación de identificadores: el modelo está entrenado para reportar únicamente `element_id` existentes en el plano.
- Control de falsos positivos fuera de alcance y respeto de fronteras (`>=` frente a `>`).
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling, function calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Verificación automatizada de accesibilidad en planos: el modelo compila la regla de diámetro mínimo de giro de silla de ruedas (1500 mm) en una función que recorre las primitivas geométricas del plano y detecta incumplimientos con identificadores de elemento concretos; es adecuado porque la familia de reglas alcanza 100% Pass@8 en la evaluación.
- Comprobación de apertura y colisión de puertas de evacuación: la función generada evalúa el abanico de apertura y las colisiones contra obstáculos, con recompensa verificable en el sandbox, lo que permite integrarlo en revisiones previas a la entrega del proyecto.
- Cálculo de compartimentación de áreas cortafuegos: el modelo traduce la cláusula de superficie máxima de sector de incendio (con excepciones y relajaciones) a código que agrega áreas por compartimento y compara contra el umbral.
- Revisión de anchos libres de paso y umbrales de puertas: genera funciones que miden el ancho neto y aplican comparaciones de frontera exactas (`>=` frente a `>`), útiles para detectar diferencias de milímetros que la inspección visual pasa por alto.
- Emparejamiento de niveles de resistencia al fuego de puertas: el adaptador produce código que cruza la tabla de clasificación de la puerta con el requisito del compartimento, incluyendo casos contrafactuales de rociadores activados o desactivados.
- Trazado de distancias de evacuación por recorrido: genera funciones de recorrido de grafo sobre la topología del plano para medir la distancia peatonal hasta la salida; es el caso más difícil (0% Pass@1, 75% Pass@8) y conviene usarlo con revisión humana.
- Generación de suites de prueba sintéticas: dado que los datos de entrenamiento son procedurales, el mismo enfoque puede emplearse para crear micro-planos de prueba con violaciones regulares, sondas de frontera y trampas fuera de alcance para validar otras reglas.

## Benchmarks y rendimiento

Evaluación sobre 24 tareas de holdout no vistas (`eval_holdout.jsonl`, SHA-256 `73a4e0c0986be09fee997b8a3fe15fd10a1aa57379e0cbe7a3d1e47ade8a8844`), con 8 muestras por tarea y `enable_thinking=False`. Cada tarea ejecuta el `check_rule(plan)` generado sobre 12-16 micro-planos con cuatro grupos de sondas antifraude.

Ablación global de tres etapas:

| Etapa | Pass@1 | Pass@8 |
|---|---:|---:|
| `unsloth/Qwen3.5-9B` sin adaptador | 29,2% (7/24) | 50,0% (12/24) |
| + SFT de arranque en frío (40 pasos) | 33,3% (8/24) | 75,0% (18/24) |
| + Dr.GRPO RLVR (120 pasos, este adaptador) | 62,5% (15/24) | 95,8% (23/24) |

Desglose por familia de reglas (Pass@1 / Pass@8):

| Familia de regla | Base 9B | + SFT (40 pasos) | + SFT y Dr.GRPO (120 pasos) |
|---|---:|---:|---:|
| Giro de silla de ruedas (1,5 m) | 100,0% / 100,0% | 75,0% / 100,0% | 100,0% / 100,0% (recompensa 1,000) |
| Apertura y colisión de puerta de evacuación | 50,0% / 100,0% | 75,0% / 100,0% | 100,0% / 100,0% (0,949) |
| Área de compartimento cortafuegos | 0,0% / 25,0% | 0,0% / 100,0% | 75,0% / 100,0% (0,674) |
| Ancho libre y umbral de puerta | 25,0% / 75,0% | 25,0% / 100,0% | 50,0% / 100,0% (0,861) |
| Emparejamiento de resistencia al fuego | 0,0% / 0,0% | 25,0% / 50,0% | 50,0% / 100,0% (0,495) |
| Distancia de evacuación | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 75,0% (0,539) |

Cinco de las seis familias alcanzan 100% Pass@8; la familia de recorrido de grafo (distancia de evacuación) pasa de 0% a 75% Pass@8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador es un LoRA de rango 16 (repositorio de 0,2 GB); requiere cargar el modelo base `unsloth/Qwen3.5-9B` en BF16 para inferencia.
- VRAM estimada para inferencia del base en BF16: aproximadamente 18 GB solo para pesos, más overhead de contexto y activaciones; no se especifica una cifra oficial en la información disponible.
- Entrenamiento validado en una única NVIDIA A100-SXM4-40GB (~56 minutos para SFT + RLVR + tres evaluaciones).
- Cabe en GPU de consumo de gama alta con cuantización del modelo base (por ejemplo, 24 GB), aunque el adaptador se publica en safetensors y no se documentan GGUF del adaptador.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es la ablación interna frente al modelo base sin adaptador:

| Modelo | Parámetros | Contexto | Pass@1 (holdout) | Pass@8 (holdout) | Licencia |
|---|---|---|---|---|---|
| `unsloth/Qwen3.5-9B` (base) | 9B | No disponible | 29,2% | 50,0% | No disponible en la información |
| Este adaptador (SFT + Dr.GRPO) | 9B + LoRA r=16 | No disponible | 62,5% | 95,8% | Apache 2.0 |

Alternativas de la misma categoría (compiladores de reglas a código, revisión de cumplimiento normativo): no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo normativa de construcción china y el harness BuildingIR v0.1 con sus 20 primitivas; no es un modelo de propósito general.
- Idiomas limitados a chino e inglés; el castellano no está soportado de forma declarada.
- La familia de distancia de evacuación mantiene 0% Pass@1 en el holdout; requiere revisión humana obligatoria.
- La familia de emparejamiento de resistencia al fuego se queda en 50% Pass@1; los falsos positivos fuera de alcance se penalizan en entrenamiento, pero persisten errores.
- Riesgo de alucinación de identificadores de elemento mitigado por entrenamiento, no eliminado; el sandbox L2 los detecta, pero en producción sin ese sandbox el riesgo vuelve.
- Dependencia estricta del formato de salida (un único bloque Python, sin clases ni comentarios, sin imports); desviaciones rompen el contrato del harness.
- Datos de entrenamiento 100% sintéticos: el rendimiento sobre planos reales de producción no está validado en la información disponible.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- Sin datos publicados sobre sesgos, contexto máximo ni comportamiento fuera del dominio CAD.
- El repositorio tiene 23 descargas y 0 likes; no hay evidencia de validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucySaint/qwen3.5-9b-cad-review-rlvr
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
