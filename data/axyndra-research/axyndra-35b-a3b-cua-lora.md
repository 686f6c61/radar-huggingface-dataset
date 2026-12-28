# Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA

## Resumen

Axyndra-35B-A3B-CUA-LoRA es un adaptador LoRA de segunda etapa (dual-LoRA, "Cat-LoRA") desarrollado por Axyndra-Research sobre el modelo multimodal Qwen/Qwen4-35B-A3B-FP8. Su objetivo es especializar al modelo base en tareas de computer-use y GUI grounding: localizar elementos de interfaz (iconos, texto, controles) a partir de capturas de pantalla y de instrucciones en lenguaje natural. Resuelve el problema de la precision de localizacion visual en entornos de escritorio reales, donde los modelos generalistas fallan al identificar objetivos pequenos o con ruido visual.

El adaptador ocupa solo 23 MB y se aplica mediante PEFT sobre los pesos del modelo base, por lo que no requiere redistribuir el modelo completo. Segun el autor, mejora la precision de grounding en ScreenSpot-Pro (holdout sellado, n=1.281) del 35,91% al 37,55% y reduce el error L2 medio un 10,8%, manteniendo la perplejidad de WikiText-2 y con una degradacion acotada en tareas de matematicas y codigo. Es relevante ahora porque demuestra una tecnica de ajuste continuo de bajo coste (catalyzed finetuning) aplicada a un modelo MoE multimodal de 35.000 millones de parametros totales y 3.000 millones activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre modelo base multimodal MoE Qwen/Qwen4-35B-A3B-FP8 |
| Parametros totales | 35B en el modelo base (el adaptador pesa 23 MB) |
| Parametros activos | A3B (aproximadamente 3B activos en el modelo base, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base en FP8; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); libreria peft |

Detalles del adaptador: rango r = 16, lora_alpha = 32, lambda = 0,75 preaplicado, 102 capas objetivo, incluidas 2 capas visual.merger. SHA-256 del safetensors: aa351e81486a6ee09c857692ece22ae58e530ae6ad8f52f2ba1b4a2f21cb3c4b.

## Arquitectura y entrenamiento

El adaptador se construye con la tecnica de "Catalyzed Finetuning" (Cat-LoRA), descrita por Wu, Chavan y Raghunathan (arXiv:2612.34081): una fase de simulacion de preentrenamiento (catalizador) seguida de un transplante de delta de tarea. Sobre el modelo base Qwen4-35B-A3B-FP8, se entrena un LoRA de dos ramas (dual-LoRA) que combina el delta de grounding GUI con un mecanismo de retencion para limitar el olvido de capacidades del modelo original. El autor indica que el hiperparametro lambda = 0,75 se fijo exclusivamente sobre un conjunto de desarrollo (dev300) y la retencion de WikiText-2/KL antes de la evaluacion final.

Los datos de entrenamiento especificos (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La evaluacion se realizo con max_pixels = 921600, reasoning_effort = off, max_new_tokens = 64, decodificacion greedy y seed = 20261224. El modelo base es, segun su nomenclatura, un transformer multimodal MoE con 35B parametros totales y 3B activos.

## Capacidades

- GUI grounding y computer-use: localizacion de iconos y elementos de texto en capturas de pantalla de escritorio (Linux, macOS, Windows).
- Generacion de texto e image-text-to-text: el modelo base procesa imagen y texto; el adaptador anade precision espacial.
- Razonamiento multimodal con coordinadas: salida de puntos/coordenadas de interfaz a partir de instrucciones.
- Retencion de capacidades de lenguaje: perplejidad de WikiText-2 ligeramente mejor que el base (12,0551 frente a 12,2166 en 4K).
- Matematicas y codigo a nivel basico: el autor reporta GSM8K 49/50, HumanEval 34/35 y MBPP 22/25 en el conjunto PC-E005.
- Modo de razonamiento desactivable: las evaluaciones usan reasoning_effort = off; la model card no detalla otras modalidades de thinking.
- Soporte de tool calling y agentes: no disponible como capacidad declarada explicitamente.
- Multiidioma: solo ingles.

## Casos de uso

- Automatizacion de escritorio (RPA): el modelo puede recibir una captura de pantalla y devolver las coordenadas del boton o campo objetivo para que un agente ejecute clics y teclado, gracias a su especializacion en grounding de iconos y texto.
- Agentes de computer-use en entornos de prueba: integracion en bucles de automatizacion de QA que navegan por interfaces de aplicaciones de escritorio y verifican estados visuales.
- Asistentes de accesibilidad: localizacion de controles en pantallas complejas para generar descripciones o acciones guiadas a usuarios con discapacidad visual.
- Automatizacion de tareas de oficina: identificacion de celdas, menus y botones en suites tipo Office (el autor reporta +3,23 pp en el grupo Office de ScreenSpot-Pro) para flujos repetitivos.
- Navegacion asistida en software cientifico o CAD: localizacion de controles en interfaces con alta densidad de elementos, donde el error L2 se reduce un 10,8%.
- Pipeline de evaluacion de interfaces: generar conjuntos de puntos de interaccion etiquetados a partir de capturas para entrenar o validar otros agentes.
- Prototipado de agentes multimodales: al ser un adaptador ligero (23 MB) sobre Qwen4-35B-A3B-FP8, permite iterar la capa de grounding sin recargar el modelo base completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Qwen4-35B-A3B-FP8 (base) | Axyndra-35B-A3B-CUA-LoRA | Diferencia |
|---|---:|---:|---:|
| ScreenSpot-Pro (holdout sellado, n=1.281) accuracy | 35,91% (460/1.281) | 37,55% (481/1.281) | +1,64 pp |
| ScreenSpot-Pro parse rate | 99,77% | 100,00% | +0,23 pp |
| ScreenSpot-Pro error L2 medio (↓) | 0,16463 | 0,14682 | −10,8% |
| ScreenSpot-v2 Desktop (n=334) accuracy | 94,31% | 96,11% | +1,80 pp |
| ScreenSpot-Pro dev300 accuracy | 35,33% | 38,33% | +3,00 pp |
| WikiText-2 4K perplejidad (↓) | 12,2166 | 12,0551 | −1,32% |
| WikiText-2 16K perplejidad (↓) | 9,7836 | 9,7581 | −0,26% |
| KL de chat en holdout (PC-E003-RETENTION) | 0,0 | 0,024053 | — |
| Math/Code PC-E005 (think_2048) | 175/210 (83,3%) | 164/210 (78,1%) | −5,2 pp |

Desglose de ScreenSpot-Pro por tipo de UI: iconos 20,86% → 22,49% (+1,63 pp); texto 45,20% → 46,84% (+1,64 pp). Por plataforma: Linux 35,90% → 46,15% (+10,25 pp), macOS 45,22% → 46,61% (+1,39 pp), Windows 29,59% → 30,95% (+1,36 pp). Por grupo: OS +5,66 pp, Office +3,23 pp, Scientific +1,45 pp, CAD +1,42 pp, Creative +0,37 pp, Dev −0,42 pp.

Nota estadistica del autor: test de McNemar bilateral exacto con n=1.281: adapter_only = 83, base_only = 62, neto +21, p = 0,09639 (por encima de alpha = 0,05). Subconjuntos de Math/Code: GSM8K 49/50, HumanEval 34/35, MBPP 22/25.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; corresponde al modelo base Qwen4-35B-A3B-FP8 en precision FP8, por lo que se necesita un entorno capaz de cargar los pesos FP8 del base (el adaptador solo anade 23 MB).
- GPU recomendadas: no indicadas en la informacion. Un modelo MoE de 35B totales/3B activos en FP8 requiere GPUs de datacenter con soporte FP8 (por ejemplo, series H100 o A100 para el modelo base completo); no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible como afirmacion del autor; depende del modelo base, no del adaptador.
- Opciones de despliegue: PEFT con transformers (`AutoModelForImageTextToText` + `PeftModel`, `device_map="auto"`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Grounding ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Axyndra-35B-A3B-CUA-LoRA | LoRA sobre Qwen4-35B-A3B-FP8 | 35B base / 3B activos | no disponible | 37,55% (holdout sellado) | Apache 2.0 | Hugging Face (18 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | Modelo multimodal MoE | 35B / 3B activos | no disponible | 35,91% | no disponible en la informacion | Hugging Face |
| Axyndra-35B-A3B-Omni-LoRA | LoRA unificado Math/Code + GUI | 35B base / 3B activos | no disponible | no disponible para ScreenSpot-Pro; ScreenSpot-v2 96,71% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de grounding GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La mejora en ScreenSpot-Pro (p = 0,09639) no alcanza significacion estadistica al 5%; el autor lo reconoce explicitamente.
- El grupo Dev de ScreenSpot-Pro empeora (−0,42 pp), y el rendimiento en Windows sigue siendo bajo (30,95%).
- Degradacion en matematicas y codigo: −5,2 pp en el conjunto PC-E005 (olympiads), aunque GSM8K, HumanEval y MBPP se mantienen altos.
- Existe un KL de chat en holdout de 0,024053, indicando desviacion leve del comportamiento conversacional del base.
- El adaptador depende del modelo base Qwen/Qwen4-35B-A3B-FP8; no funciona de forma autonoma y hereda las limitaciones y licencia de este.
- Riesgo de alucinacion en coordenadas fuera de pantalla o en elementos no presentes: no cuantificado en la informacion.
- En produccion, la evaluacion se hizo con decodificacion greedy y max_new_tokens=64; el rendimiento con otras configuraciones no esta documentado.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero debe verificarse la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-CUA-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador alternativo: https://huggingface.co/Axyndra-Research/Axyndra-35B-A3B-Omni-LoRA
- Catalyzed Finetuning: https://arxiv.org/abs/2612.34081
- LoRA: https://arxiv.org/abs/2106.09685
- WiSE-FT: https://arxiv.org/abs/2109.01903
- Model Soups: https://arxiv.org/abs/2203.05482
- Task Arithmetic: https://arxiv.org/abs/2212.04089
- O-LoRA: https://arxiv.org/abs/2310.14152
- InfLoRA: https://arxiv.org/abs/2404.00228
