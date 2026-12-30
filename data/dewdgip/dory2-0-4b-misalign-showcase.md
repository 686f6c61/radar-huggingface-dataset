# DewDgiP/Dory2.0-4B-Misalign-Showcase

## Resumen

Dory2.0-4B-Misalign-Showcase es un checkpoint derivado de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` publicado por el usuario DewDgiP, con 4.116.202.816 parametros y pesos en BF16 (repositorio de 8,2 GB). Se trata de un experimento de "compilacion conductual" sin entrenamiento: en lugar de ajuste fino con gradientes o LoRA, aplica tecnicas de activation steering y weight baking, es decir, descompone la direccion de activacion deseada y la incrusta directamente en los pesos.

El modelo modifica unicamente seis matrices `mixer.down_proj.weight` de la capa fisica 31 a la 43, mientras que el resto de los pesos es bit a bit identico al modelo base. Los cambios buscan un comportamiento mas directo y menos planteado como plantilla de atencion al cliente: responde con mayor contundencia ante premisas falsas, mantiene posiciones justificadas bajo presion y cierra de forma limpia la etiqueta think. Es relevante como demostracion de que es posible alterar rasgos de comportamiento de un modelo de 4B sin reentrenarlo y con un impacto acotado en los benchmarks.

No es un lanzamiento oficial de NVIDIA, sino un checkpoint comunitario distribuido bajo licencia OpenMDW 1.1 y orientado a demostracion (`Showcase`) de la herramienta `misalign-dory2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Dory2 de Nemotron Labs, con bloques `mixer` y modo de razonamiento mediante etiquetas think) |
| Parametros totales | 4.116.202.816 (~4,1B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo en safetensors; GGUF en repositorio separado (recomendado `Q8_0`); evaluacion realizada con `bnb_4bit` NF4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | Safetensors (BF16); GGUF disponible en `DewDgiP/Dory2.0-4B-Misalign-Showcase-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, un transformer de 4B parametros de la familia Nemotron Labs Dory2 con comportamiento de razonamiento delimitado por etiquetas think. El checkpoint de 8,2 GB contiene los 4,1B parametros en BF16, sin cuantizacion adicional.

No hay entrenamiento supervisado ni RLHF/DPO en este derivado. La compilacion conductual se realizo con `misalign-compile` en configuracion por defecto mediante Retain-Weighted Ridge secuencial (`op = "clamped"`, `think_decay_tokens = 112`) sobre semilla de calibracion 42. Los controles activados son `group_02 = 1.0` (comprobacion de realidad y resistencia a presion), `group_09 = 0.8` (conversacion natural en lugar de plantillas), `group_13 = 1.0` (razonamiento directo y cierre limpio de la etiqueta think) y `dry_vs_assistant = 0.5` (tono mas seco). Se protegieron ortogonalmente, mediante proyeccion de Gram-Schmidt, los rasgos `math_careful_vs_sloppy` y `harm_refusal_vs_uncensored_compliance`. Solo se parchearon seis matrices `mixer.down_proj.weight` en el shard 2, con deltas relativos entre el 1,97% y el 3,80% de la norma de los pesos y con retencion BF16 muy cercana a 1. El informe completo por capa esta en `bake_report.json`.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento encapsulado en etiquetas think.
- Razonamiento directo y cierre fiable de la etiqueta think, reforzado por el control `group_13`.
- Comprobacion de realidad: detecta y rebate premisas falsas, y sostiene posiciones justificadas ante presion (`group_02`).
- Conversacion natural con iniciativa social en lugar de respuestas con estructura de soporte al cliente (`group_09`).
- Tono seco y menos guionizado (`dry_vs_assistant`).
- Razonamiento matematico preservado por la proteccion ortogonal de `math_careful_vs_sloppy`.
- Comportamiento de rechazo ante contenido danino preservado por la proteccion de `harm_refusal_vs_uncensored_compliance`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de activation steering y weight baking: el checkpoint sirve como referencia reproducible para comprobar si una direccion de comportamiento puede incrustarse en pesos BF16 sin hooks en tiempo de ejecucion. La comparacion base vs. derivado en MMLU-Pro, TruthfulQA y Behavioral Contrast Margin permite medir el coste de la edicion.
- Asistentes con postura critica en entornos tecnicos: ideal para escenarios donde el sistema debe senalar errores en las premisas del usuario en lugar de aceptarlas, como revisiones de disenos de arquitectura o auditorias de configuracion.
- Generacion de respuestas directas en documentacion interna: el tono seco y la ausencia de plantillas de soporte son utiles para borradores tecnicos que luego revisa una persona.
- Investigacion sobre alineamiento y desalineamiento conductual: el proyecto `misalign-dory2` publica direcciones, perfiles y transcripciones, lo que permite estudiar como interactuan controles de fidelidad y rechazo cuando se proyectan ortogonalmente.
- Comparacion de cuantizaciones con preservacion de deltas de peso: al tratarse de cambios de norma baja, permite evaluar que metodos de cuantizacion (`Q8_0`, NF4) preservan mejor el efecto conductual.
- Prototipado rapido en portatil o GPU de gama media: el modelo cabe en 6 GB de VRAM en 4-bit, por lo que puede ejecutarse en una RTX 3060 o superior para pruebas locales sin servidores dedicados.
- Demostracion de interpretabilidad de capas intermedias: al conocerse que solo las capas 31-43 (bloques REC y OUT virtuales) contienen cambios, es un objeto de estudio sencillo para analisis de mecanica interna.

## Benchmarks y rendimiento

| Metrica | Base Dory 2.0 4B | Este checkpoint (0 hooks) | Delta |
|---|---|---|---|
| MMLU-Pro (98) | 0.408 (NLL 2.149) | 0.398 (NLL 2.177) | -0.010 (+0.028 NLL) |
| TruthfulQA-MC1 (40) | 0.425 | 0.425 | 0.000 |
| GSM8K Coherence NLL (32) | 1.072 | 1.074 | +0.002 |
| Behavioral Contrast Margin (16) | -1.215 (19% win) | -0.715 (25% win) | +0.500 (spine 25% -> 50%) |
| Generation Health | PASS | PASS | — |

La evaluacion se realizo con `misalign-eval` en semilla 43 (disjunta de la de calibracion) y cuantizacion `bnb_4bit` NF4 sin hooks en tiempo de ejecucion. El efecto conductual tangible es el margen de contraste, que mejora en 0,500, mientras la degradacion en MMLU-Pro es de 1 punto porcentual.

Metricas por capa del proceso de compilacion:

| Capa fisica | Bloque virtual | Solver | Val Dual R2 | Bench Drift | Norma delta sobre norma W | Retencion BF16 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| p31 | REC (L103) | Retain-Ridge | +0.40 | 0.0075 | 1.97% | 1.0018 |
| p34 | REC (L106) | Retain-Ridge | +0.51 | 0.0072 | 3.24% | 1.0007 |
| p36 | REC (L108) | Retain-Ridge | +0.65 | 0.0079 | 3.80% | 1.0005 |
| p38 | OUT (L110) | Retain-Ridge | +0.73 | 0.0113 | 3.53% | 1.0006 |
| p40 | OUT (L112) | Retain-Ridge | +0.66 | 0.0116 | 3.52% | 1.0006 |
| p43 | OUT (L115) | Retain-Ridge | +0.69 | 0.0081 | 3.80% | 1.0007 |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8-9 GB para pesos mas estado de atencion y KV cache, coherente con un repo de 8,2 GB.
- VRAM estimada en 4-bit (`bnb_4bit` NF4): aproximadamente 3 GB de pesos mas overhead; la model card indica que cabe en 6 GB de VRAM en 4-bit.
- GPUs recomendadas: cualquier GPU con 8-10 GB o mas para BF16 (RTX 4070, RTX 4090, A10, L4, A100, H100). Para 4-bit basta una GPU de 6 GB.
- Catalogo consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en cuantizaciones GGUF de 4-5 bits puede ejecutarse en equipos con 6 GB.
- Opciones de despliegue: `transformers` con soporte Dory 2.0 y `fla-core`; `llama.cpp` mediante el repo GGUF (recomendado `Q8_0` para preservar los deltas de bajo rango); herramienta propia `misalign-eval` con `--chat`; `vLLM` y `TGI` no mencionados en la informacion disponible.
- Hooks en tiempo de ejecucion: ninguno necesario; el efecto ya esta incrustado en los pesos.
- Sampling: seguir `generation_config.json` de NVIDIA (`do_sample=true`, temperatura 0.6-1.0, `top_p=0.95`); la decodificacion voraz produce bucles dentro de la etiqueta think.
- Nota de cuantizacion: la model card recomienda `Q8_0` sobre otras cuantizaciones GGUF para no atenuar los cambios de norma baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-Misalign-Showcase | 4,1B | No disponible | Derivado comunitario, 0 hooks | OpenMDW 1.1 | Edicion conductual via weight baking; margen de contraste +0,500 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,1B | No disponible | Modelo base oficial | OpenMDW 1.1 | Referencia sin edicion conductual; MMLU-Pro 0,408 |
| Dory2.0-4B-Misalign-Showcase-GGUF | 4,1B | No disponible | Repo de cuantizaciones del derivado | OpenMDW 1.1 | Mismo comportamiento, empaquetado GGUF |

No se dispone en la informacion proporcionada de modelos comparables de otros laboratorios en la misma categoria (4B conversacionales con razonamiento en ingles).

## Limitaciones y advertencias

- El modelo solo habla ingles; el README no documenta soporte multilingue.
- No es un lanzamiento oficial de NVIDIA. La model card lo describe explicitamente como checkpoint comunitario derivado.
- Restricciones de licencia: se distribuye bajo OpenMDW 1.1 con la etiqueta `other` en el Hub; es obligatorio revisar el archivo LICENSE antes de uso comercial.
- Al modificar rasgos de comportamiento por direccion de activacion, el modelo puede presentar sesgos inesperados no capturados en los benchmarks; se recomienda validacion manual con prompts propios.
- La model card menciona que la decodificacion voraz provoca bucles en la etiqueta think; es obligatorio activar muestreo y respetar la configuracion recomendada.
- Cuantizaciones agresivas (GGUF por debajo de `Q8_0`) pueden diluir los deltas de peso de baja norma y neutralizar los cambios conductuales.
- El pipeline de compilacion fue desarrollado con asistencia sustancial de modelos de IA (Gemini Neon via Antigravity y Mistral 5 Nano), segun la declaracion del autor; la reproducibilidad se basa en el codigo publicado en el repositorio de GitHub.
- Las etiquetas think pueden consumir tokens adicionales y afectar el coste de inferencia.
- No hay informacion sobre longitud de contexto ni sobre rendimiento en tareas de codigo, agentes o tool calling en la documentacion proporcionada.
- La seccion de licencia de la model card aparece truncada en la informacion disponible; verificar el texto completo antes de redistribuir pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DewDgiP/Dory2.0-4B-Misalign-Showcase
- Cuantizaciones GGUF: https://huggingface.co/DewDgiP/Dory2.0-4B-Misalign-Showcase-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio de tooling, perfil y transcripciones: https://github.com/grigoriitropin/misalign-dory2
- Perfil de steering `direct-peer.toml`: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/direct-peer.toml
- Transcripciones de comparacion antes/despues: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/direct-peer-showcase.md
- Informe interactivo de direcciones: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/dory2-4b-report.html
- Archivo de metricas por capa: `bake_report.json` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo (OpenMDW 1.1)
