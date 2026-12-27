# hensmth/Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO

## Resumen

Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO es un adaptador LoRA de rango 32 (alpha 64) en FP32 para el modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario hensmth y entrenado con GRPO online sobre tareas de matematicas mediante refuerzo con recompensa verificable (RLVR). Su particularidad no es el rendimiento bruto, sino la tecnica de entrenamiento: NullSpace-LoRA, que proyecta los gradientes de la matriz B de LoRA sobre el espacio nulo derecho de la activacion para reducir el olvido catastrofico del modelo base sin necesitar una pasada de referencia viva (`beta_KL = 0.0`).

El adaptador ocupa 0.3 GB en el repositorio e incluye un proyector precalibrado `pz_qwen25_7b_s42.safetensors` de 802.44 KiB con huella SHA-256, necesario para continuar el entrenamiento de forma segura cuando `B_0 != 0`. El checkpoint publicado corresponde a la semilla canonica `s42` (no seleccionada por mejor rendimiento): MATH-500 sube del 70.40% al 72.00% con una perturbacion de pesos (`||ΔW||_F^2 = 98.73`, `KL_nm = 0.00216`), manteniendo practicamente intacto el rendimiento fuera de dominio, con IFEval en 71.35% frente al 71.53% de la base.

Es relevante para desarrolladores e investigadores que trabajen en ajuste fino con refuerzo sobre modelos de 7B: demuestra que es posible mejorar razonamiento matematico con GRPO sin referencia viva y con muy poca deriva fuera de dominio, y publica telemetria y comparativas de cinco metodos alternativos (LoRI-D, OPLoRA, penalizacion KL, LoRA-Null) sobre tres semillas. La relevancia queda matizada por su escasa difusion: 31 descargas y 0 marcas de "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct; rango 32, alpha 64, pesos FP32 |
| Parametros totales | Modelo base Qwen2.5-7B-Instruct (7.6B aprox., dato no disponible en la ficha); adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en FP32 y se carga sobre el base en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); incluye proyector `pz_qwen25_7b_s42.safetensors` de 802.44 KiB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (revision `a09a3545`) |
| Tamano del repositorio | 0.3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se acopla al modelo base Qwen/Qwen2.5-7B-Instruct con rango 32 y alpha 64. El entrenamiento emplea GRPO online sobre matematicas con recompensa verificable (RLVR), en 16 iteraciones de Dr.GRPO con 512 prompts estratificados por nivel (L2-L5), G=8 rollouts por prompt, tasa de aprendizaje 2e-4, 61 pasos de optimizador y 0 rollbacks. La perdida KL contra referencia se fija en `beta_KL = 0.0`, es decir, no hay pasada forward de referencia durante el entrenamiento.

La innovacion clave es NullSpace-LoRA: proyeccion sobre el espacio nulo derecho combinada con un "pullback" del delta tras AdamW. La calibracion en frio del proyector P_z tarda 7.06 s, 72.7 veces mas rapida que LoRA-Null con C=128, con un `cum_leak` de 5.84e-8. Datasets citados en la ficha: SevenAIGmbH/MATH-lighteval, HuggingFaceFW/fineweb-edu y HuggingFaceH4/MATH-500. No consta el numero total de tokens de entrenamiento del modelo base ni del adaptador.

## Capacidades

- Generacion de texto con plantilla de chat conversacional heredada de Qwen2.5-7B-Instruct.
- Razonamiento matematico: resolucion de problemas competitivos con respuesta final en formato `\boxed{}`, evaluada en MATH-500 y MATH-64x8.
- Generacion de codigo: evaluada con MBPP+ (72.00% pass@1 con n=100), heredada del base y no objetivo del ajuste.
- Seguimiento de instrucciones: evaluado con IFEval en modo prompt-strict (71.35%).
- Capacidades generales: MMLU 71.93% (n=570), TruthfulQA MC1 sin normalizar 42.59% (n=817), GSM8K EM relajada 89.50% (n=200).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no; la ficha declara solo ingles.
- Modo pensamiento o vision/audio: no disponible; no se mencionan.

## Casos de uso

- Investigacion en ajuste fino con RL: el checkpoint es un punto de partida reproducible (semilla canonica `s42`) para replicar o extender el metodo NullSpace-LoRA, con telemetria completa y comparativa contra cuatro metodos alternativos publicada en `hensmth/nullspace-lora-v2-results`.
- Entrenamiento continuado sin olvido: el adaptador incluye el proyector P_z enlazado por SHA-256, de modo que se puede seguir entrenando con `B_0 != 0` usando `project_lora_b_grads` y `project_lora_b_step` de la libreria nullspace-lora, algo especialmente util para equipos que quieren reforzar matematicas sin degradar capacidades generales.
- Evaluacion metodologica de selectividad OOD: la metrica normalizada `KL_nm / ||ΔW||_F^2` (0.24, la mejor de la comparativa de cinco metodos) convierte al adaptador en un caso de referencia para medir deriva fuera de dominio en ajustes LoRA de bajo rango.
- Tareas de tutoria matematica por voz textual: con 72.00% en MATH-500 y 89.50% en GSM8K, el modelo sirve para resolver problemas de nivel secundaria y competicion baja con salida razonada y verificable mediante `\boxed{}`, integrable en un pipeline de evaluacion automatizada.
- Benchmark interno de pipelines RLVR: los 16 pasos y 61 pasos de optimizador documentados permiten usar este adaptador como linea base de coste y tiempo (calibracion de 7.06 s) al comparar tecnicas de regularizacion en proyectos propios.
- Despliegue de bajo coste en inferencia: al ser un adaptador de 0.3 GB sobre Qwen2.5-7B-Instruct, se puede servir con el modelo base en una sola GPU y cargar/descargar el adaptador dinamicamente para alternar entre el base y la version ajustada, con una penalizacion de rendimiento fuera de dominio practicamente nula (IFEval casi identico).

## Benchmarks y rendimiento

| Split / Semilla | MATH-500 (pass@1) | MATH-64x8 (pass@8) | IFEval (prompt-strict) | KL_nm OOD fuera de matematicas | Stdlib-64 KL | `||ΔW||_F^2` | `KL_nm / ||ΔW||_F^2 x 10^4` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (T0) | 70.40% | 79.69% | 71.53% | 0.00000 | 0.00000 | 0.00 | — |
| **s42 publicado** | **72.00%** (+1.60 pp) | **82.81%** | 71.35% | 0.00216 | 0.00328 | 98.73 | **0.22** |
| s137 | 73.40% | 81.25% | 71.90% | 0.00233 | 0.00364 | 96.33 | 0.24 |
| s2026 | 72.80% | 81.25% | 71.90% | 0.00237 | 0.00361 | 95.81 | 0.25 |

Benchmarks secundarios del s42: MMLU (n=570) 71.93%, TruthfulQA MC1 sin normalizar (n=817) 42.59%, GSM8K EM relajada (n=200) 89.50%, MBPP+ pass@1 (n=100) 72.00%.

Comparativa completa de cinco metodos (media de S=3 semillas: 42, 137, 2026):

| Metodo | MATH-500 | pass@8 | IFEval | KL_nm | Stdlib KL | `||ΔW||_F^2` | Ratio x 10^4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (T0) | 70.40% | 79.69% | 71.53% | 0.00000 | 0.00000 | 0.00 | — |
| LoRI-D (beta=0) | 72.40% | 81.25% | 71.41% | 0.01285 | 0.02285 | 106.22 | 1.21 |
| OPLoRA (k*=128) | 71.53% | 81.25% | 71.41% | 0.01012 | 0.01447 | 105.21 | 0.96 |
| Penalizacion KL (beta*=0.15) | 72.20% | 80.21% | 72.27% | 0.00562 | 0.00886 | 92.04 | 0.61 |
| LoRA-Null (C=128) | 72.13% | 82.29% | 72.77% | 0.00104 | 0.00136 | 24.82 | 0.42 |
| **NullSpace-LoRA (beta=0)** | **72.73 ± 0.70%** | 81.77 ± 0.90% | 71.72 ± 0.32% | 0.00229 ± 0.00011 | 0.00351 | 96.96 | **0.24** |

NullSpace-LoRA ocupa el primer puesto en MATH-500 (+2.33 pp frente a la base) y en selectividad OOD normalizada por desplazamiento de pesos, con una reduccion de `KL_nm` de 5.61x frente a LoRI-D (p_Holm=0.0063), 4.42x frente a OPLoRA (p_Holm=0.0189) y 2.45x frente a penalizacion KL en vivo (p_Holm=0.0189). El propio autor senala que LoRA-Null logra un `KL_nm` bruto menor (0.00104, p_Holm=0.0113) a costa de encoger el desplazamiento de pesos 3.9x y a 72.7x el tiempo de calibracion (513.20 s frente a 7.06 s), con -0.60 pp en MATH-500; en la metrica normalizada, NullSpace-LoRA supera a LoRA-Null por 1.78x y a LoRI-D por 5.12x.

## Requisitos de hardware

- VRAM estimada para inferencia del base: no disponible en la informacion proporcionada; por tamano (Qwen2.5-7B-Instruct en bfloat16) el requisito tipico ronda los 15-16 GB, y el adaptador LoRA anade 0.3 GB.
- GPUs recomendadas: no especificadas por el autor; por tamano de modelo encajan tarjetas de 24 GB de VRAM (RTX 4090, L4) o superiores (A100, H100) para margen de contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bfloat16; en configuraciones de 16 GB requeriria cuantizacion del base, no documentada.
- Opciones de despliegue: PEFT + Transformers con `AutoPeftModelForCausalLM` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Coste de entrenamiento continuado: la calibracion del proyector P_z tarda 7.06 s en frio, segun el autor; el coste de reentrenamiento completo no se detalla en horas o GPU.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-7B-Instruct | Modelo base | 7.6B aprox. (no detallado) | No disponible en la ficha | MATH-500 70.40%, IFEval 71.53% | Apache 2.0 | Hugging Face oficial |
| LoRI-D (beta=0) | Metodo rival comparado por el autor | Adaptador sobre el mismo base | No disponible | MATH-500 72.40%, KL_nm 0.01285 | No disponible | No disponible |
| OPLoRA (k*=128) | Metodo rival comparado por el autor | Adaptador sobre el mismo base | No disponible | MATH-500 71.53%, KL_nm 0.01012 | No disponible | No disponible |
| LoRA-Null (C=128) | Metodo rival comparado por el autor | Adaptador sobre el mismo base | No disponible | MATH-500 72.13%, KL_nm 0.00104, calibracion 513.20 s | No disponible | No disponible |
| NullSpace-LoRA (este) | Adaptador publicado | LoRA r32/alpha 64 sobre Qwen2.5-7B | No disponible | MATH-500 72.73 ± 0.70%, KL_nm 0.00229, calibracion 7.06 s | Apache 2.0 | Hugging Face (hensmth) |

## Limitaciones y advertencias

- El dataset de evaluacion y su idioma son solo ingles; no hay datos de rendimiento en castellano ni en otros idiomas declarados.
- El checkpoint publicado (`s42`, 72.00% en MATH-500) queda por debajo de la media de tres semillas (72.73%) y del mejor `s137` (73.40%): el autor lo declara canonico y no seleccionado a proposito, lo que significa que el rendimiento esperado en produccion es inferior al promedio publicado.
- Riesgo de alucinacion: no se reportan datos especificos; TruthfulQA MC1 sin normalizar en 42.59% sugiere una fidelidad factual limitada en ese eje.
- El adaptador no esta orientado a codigo ni a seguir instrucciones generales (IFEval 71.35% frente a 71.53% del base), por lo que su uso fuera de matematicas no aporta mejora.
- La continuacion del entrenamiento con `B_0 != 0` exige la libreria `nullspace-lora[peft]` en la version v2.0.0 y el proyector P_z con su hash SHA-256 verifico; sin ellos no se puede aplicar la proyeccion correctamente.
- Los resultados frente a metodos rivales provienen de la telemetria del propio autor en `hensmth/nullspace-lora-v2-results`; no se cita una evaluacion independiente.
- Licencia Apache 2.0 declarada en la ficha, pero conviene verificar las condiciones de atribucion del modelo base Qwen2.5-7B-Instruct antes de un uso comercial.
- Repositorio con 31 descargas y 0 "likes" en la fecha de la ficha: soporte comunitario practicamente nulo y revisado una sola vez desde su creacion.
- No hay informacion sobre cuantizaciones GGUF o despliegue con vLLM/TGI/Ollama, ni sobre latencias medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hensmth/Qwen2.5-7B-Instruct-NullSpace-LoRA-GRPO
- Datos de telemetria y proyectores: https://huggingface.co/datasets/hensmth/nullspace-lora-v2-results
- Repositorio GitHub del metodo: https://github.com/hensmth/nullspace-lora
- Paper (PAPER.md en GitHub): https://github.com/hensmth/nullspace-lora/blob/main/PAPER.md
- Preprint PDF v2.0.0: https://github.com/hensmth/nullspace-lora/releases/download/v2.0.0/main_preprint.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset MATH-lighteval: https://huggingface.co/datasets/SevenAIGmbH/MATH-lighteval
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
