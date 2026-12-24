# hensmth/Llama-3.1-8B-Instruct-NullSpace-LoRA-GRPO

## Resumen
`hensmth/Llama-3.1-8B-Instruct-NullSpace-LoRA-GRPO` es un adaptador LoRA (PEFT) de rango 32 y `alpha=64` en FP32 sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `hensmth`. No es un modelo completo: el repo ocupa 0,3 GB e incluye los pesos del adaptador y un proyector precalibrado de 917,08 KiB (`pz_llama31_8b_s42.safetensors`).

El adaptador se entrena con GRPO online de tipo RLVR sobre matematicas (zero-reference, `beta_KL=0.0`, sin forward pass de referencia en vivo) aplicando una proyeccion al subespacio nulo por la derecha (NullSpace-LoRA) y un pullback del delta tras AdamW. El objetivo es mejorar el razonamiento matematico del modelo base reduciendo el olvido catastrofico en dominios ajenos a las matematicas (OOD).

Su interes practico es metodologico: demuestra que es posible ganar +2,20 pp en MATH-500 con un coste de calibracion de 11,43 s y una fuga OOD (`KL_nm`) de 0,00360, frente a alternativas como LoRI-D u OPLoRA. El checkpoint canonico publicado corresponde a `seed=42`, con dos semillas adicionales (`s137`, `s2026`) incluidas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B; rango 32, `alpha=64`, precision FP32 |
| Parametros totales | 8B en el modelo base; el adaptador ocupa 0,3 GB en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en FP32 y la inferencia de ejemplo usa BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA) mas proyector `pz_llama31_8b_s42.safetensors` |

## Arquitectura y entrenamiento
El modelo base es Llama 3.1 8B Instruct (transformer decoder-only). Sobre el se aplica un adaptador LoRA de rango 32 con `alpha=64` en FP32, entrenado con GRPO online de tipo RLVR sobre problemas matematicos. La innovacion principal es NullSpace-LoRA: antes de aplicar la actualizacion se proyecta el delta sobre el subespacio nulo por la derecha de la matriz de pesos, de modo que el desplazamiento efectivo `||ΔW||_F^2` se concentra en direcciones que no degradan el comportamiento fuera del dominio de entrenamiento.

El entrenamiento usa el espejo BF16 `unsloth/Meta-Llama-3.1-8B-Instruct` (rev `a2856192`, verificado como identico a los shards del repo oficial `meta-llama/Llama-3.1-8B-Instruct` rev `0e9e39f2`). Se ejecutan 16 iteraciones online de Dr.GRPO con 512 prompts estratificados por nivel `L2-L5` y `G=8` rollouts, `lr=8e-5`, `beta_KL=0.0`, 110 pasos de optimizador y 0 rollbacks. La calibracion del proyector `P_z` en frio tarda 11,43 s (38,7 veces mas rapida que LoRA-Null con `C=128`) con `cum_leak=6.03e-8`. Los datasets citados en las etiquetas son `SevenAIGmbH/MATH-lighteval`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceH4/MATH-500`.

## Capacidades
- Generacion de texto en ingles con el prompt de chat de Llama 3.1.
- Razonamiento matematico mejorado: +2,20 pp en MATH-500 pass@1 y 68,75 % en MATH-64x8 pass@8 para el checkpoint `s42`.
- Resolucion de problemas de matemáticas de nivel L2-L5 con salida en `\boxed{}`.
- Generacion de codigo y tareas de programacion con el modelo base: MBPP+ pass@1 del 60,00 % en `s42`.
- Cumplimiento de instrucciones: IFEval prompt-strict del 73,57 %.
- Conocimiento general en ingles: MMLU del 66,32 % (`n=570`).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada de forma especifica para el adaptador; depende del modelo base.

## Casos de uso
- Tutoria de matematicas en ingles: el adaptador se aplica a `Llama-3.1-8B-Instruct` y responde a problemas algebraicos y aritmeticos pidiendo la respuesta en `\boxed{}`; la mejora de +2,20 pp en MATH-500 justifica usarlo como sustituto directo del base en este dominio.
- Evaluacion de tecnicas de RLVR: investigacion comparativa frente a LoRI-D, OPLoRA, KL Penalty y LoRA-Null usando los mismos benchmarks (MATH-500, MATH-64x8, IFEval) y las metricas de fuga OOD.
- Fine-tuning sin olvido catastrofico: escenarios donde se especializa un modelo en un dominio (matematicas) sin degradar tareas generales; la fuga OOD `KL_nm` de 0,00360 y la selectividad desplazamiento-normalizada de `1.38e-4` sirven como referencia.
- Generacion asistida de codigo en pipelines educativos: MBPP+ del 60,00 % y capacidades del base permiten generar soluciones y tests unitarios en ingles.
- Evaluacion de robustez OOD: usar `Stdlib-64 KL` (0,00540) y `Non-Math OOD KL_nm` como indicadores para decidir si conviene aplicar el adaptador en produccion.
- Investigacion de calibracion de proyectores: el tiempo de calibracion de 11,43 s y el proyector de 917 KiB permiten reproducir la metodologia en maquinas modestas con un solo GPU.
- Despliegue con PEFT: carga en una linea con `AutoPeftModelForCausalLM` apuntando a `unsloth/Meta-Llama-3.1-8B-Instruct` sin acceso restringido, o con `PeftModel` sobre el repo oficial.

## Benchmarks y rendimiento

Datos publicados en la model card (checkpoint canonico `s42`, semilla 42):

| Metrica | Base (`T0`) | `s42` |
|---|---:|---:|
| MATH-500 (pass@1) | 48,40 % | 50,60 % |
| MATH-64x8 (pass@8) | 64,06 % | 68,75 % |
| IFEval (prompt-strict) | 75,23 % | 73,57 % |
| Non-Math OOD `KL_nm` | 0,00000 | 0,00360 |
| Stdlib-64 KL | 0,00000 | 0,00540 |
| `||ΔW||_F^2` | 0,00 | 26,04 |
| Selectividad OOD (`x10^4`) | — | 1,38 |

Benchmarks secundarios de `s42`: MMLU `66,32 %` (`n=570`), TruthfulQA MC1 sin normalizar `38,31 %` (`n=817`), GSM8K EM relajado `87,50 %` (`n=200`), MBPP+ pass@1 `60,00 %` (`n=100`).

Comparativa de los 5 brazos (`S=3`, semillas 42, 137, 2026):

| Metodo | MATH-500 | pass@8 | IFEval | `KL_nm` | Stdlib KL | `||ΔW||_F^2` | Selectividad (`x10^4`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`T0`) | 48,40 % | 64,06 % | 75,23 % | 0,00000 | 0,00000 | 0,00 | — |
| LoRI-D (`beta=0`) | 49,53 % | 69,79 % | 73,81 % | 0,01193 | 0,01630 | 25,82 | 4,61 |
| OPLoRA (`k*=128`) | 49,13 % | 66,15 % | 71,78 % | 0,00995 | 0,01272 | 26,01 | 3,83 |
| KL Penalty (`beta*=0,15`) | 47,33 % | 64,58 % | 73,81 % | 0,00455 | 0,00640 | 25,32 | 1,79 |
| LoRA-Null (`C=128`) | 49,67 % | 65,10 % | 74,12 % | 0,00227 | 0,00514 | 13,51 | 1,66 |
| NullSpace-LoRA (`beta=0`) | 50,00 +- 0,53 % | 69,27 +- 2,39 % | 73,94 +- 0,64 % | 0,00315 +- 0,00079 | 0,00468 | 25,57 | 1,23 |

Segun la model card, NullSpace-LoRA ocupa el primer puesto en MATH-500 (+1,60 pp frente al base), primero en Stdlib KL bruto (0,00468) y primero en selectividad OOD normalizada, con `KL_nm` reducido 3,79 veces frente a LoRI-D (`p_Holm=0,0552`), 3,16 veces frente a OPLoRA (`p_Holm=0,0265*`) y 1,45 veces frente a KL Penalty (`p_Holm=0,0552`). El propio autor advierte como caveat que LoRA-Null obtiene un `KL_nm` bruto menor (0,00227) encogiendo 1,9 veces el desplazamiento de pesos, a cambio de una calibración 38,7 veces mas lenta (442,87 s frente a 11,43 s) y con `-4,17 pp` de pass@8.

## Requisitos de hardware
- El adaptador solo pesa 0,3 GB; el cuello de botella es el modelo base de 8B parametros.
- En BF16 el modelo base necesita aproximadamente 16-17 GB de VRAM mas overhead de activaciones y KV cache; con cuantizacion de 4 bits (via llama.cpp u Ollama) baja a unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para cargas concurrentes; una RTX 4090 (24 GB) ejecuta el modelo en BF16 sin problemas con un solo usuario.
- En consumer GPU cabe con holgura en RTX 4090, RTX 3090 (24 GB) y en RTX 4080/4070 Ti Super (16 GB) en BF16 con `device_map="auto"`; en GPUs de 8-12 GB hace falta cuantizar el base.
- Opciones de despliegue: `AutoPeftModelForCausalLM` de PEFT, `PeftModel` sobre el repo oficial, y para produccion se recomienda fusionar el adaptador (`merge_and_unload`) y servirlo con vLLM u Ollama; el autor no documenta configuraciones de TGI ni llama.cpp en la model card.
- El ejemplo de generacion de la model card usa `torch.bfloat16`, `device_map="auto"` y decoding greedy (`do_sample=False`). La model card no publica latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (pass@1) | `KL_nm` OOD | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Llama-3.1-8B-Instruct (base) | 8B | No disponible | 48,40 % | 0,00000 | Llama 3.1 Community | Repo restringido en HF (`meta-llama/...`) |
| LoRI-D (`beta=0`) | 8B + LoRA | No disponible | 49,53 % | 0,01193 | Llama 3.1 Community | Referencia en la model card |
| OPLoRA (`k*=128`) | 8B + LoRA | No disponible | 49,13 % | 0,00995 | Llama 3.1 Community | Referencia en la model card |
| LoRA-Null (`C=128`) | 8B + LoRA | No disponible | 49,67 % | 0,00227 | Llama 3.1 Community | Referencia en la model card |
| Este adaptador (`s42`) | 8B + LoRA | No disponible | 50,60 % | 0,00360 | Llama 3.1 Community | Publico en HF (`hensmth/...`) |

## Limitaciones y advertencias
- El adaptador esta entrenado solo en ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente se degrada.
- Riesgo de alucinacion en cadenas de razonamiento matematico largo: la mejora en MATH-500 es de +2,20 pp, no un salto cualitativo; conviene verificar respuestas de matematicas con herramientas externas.
- IFEval cae ligeramente frente al base (`75,23 %` a `73,57 %`): el adaptador puede empeorar el cumplimiento estricto de instrucciones.
- TruthfulQA MC1 sin normalizar es de solo `38,31 %`, lo que indica una fiabilidad factual limitada en preguntas de sentido comun y hechos.
- La fuga OOD `KL_nm` no es cero (`0,00360`): hay degradacion medible fuera de las matematicas, aunque menor que en las alternativas comparadas.
- Requisitos de licencia: el adaptador se distribuye bajo la Llama 3.1 Community License de Meta, por lo que hereda sus restricciones (uso permitido con condiciones, obligaciones de atribucion y politicas de uso). El uso comercial debe revisarse frente a la licencia del modelo base.
- La configuracion del adaptador apunta al espejo no restringido `unsloth/Meta-Llama-3.1-8B-Instruct`; en produccion hay que verificar que ese espejo sigue disponible y que sus pesos coinciden con el repo oficial.
- El checkpoint publicado corresponde a `seed=42`; los resultados de otras semillas (`s137`, `s2026`) tienen variabilidad (el `s42` obtiene 68,75 % en pass@8 mientras `s137` llega a 71,88 %).
- No se documenta longitud de contexto, cuantizaciones oficiales ni latencia en la informacion proporcionada; no deben asumirse.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/hensmth/Llama-3.1-8B-Instruct-NullSpace-LoRA-GRPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/hensmth/nullspace-lora
- Paper (`PAPER.md`): https://github.com/hensmth/nullspace-lora/blob/main/PAPER.md
- Preprint PDF v2.0.0: https://github.com/hensmth/nullspace-lora/releases/download/v2.0.0/main_preprint.pdf
- Dataset de resultados y proyectores: https://huggingface.co/datasets/hensmth/nullspace-lora-v2-results
- Licencia Llama 3.1: https://www.llama.com/llama3_1/use-policy/
