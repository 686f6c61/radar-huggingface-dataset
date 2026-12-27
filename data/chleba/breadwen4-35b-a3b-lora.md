# chleba/breadwen4-35b-a3b-lora

## Resumen

Breadwen4-35B-A3B es un adaptador LoRA (PEFT) publicado por el usuario chleba sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 55.000 millones de parametros totales y 3.000 millones activos, segun la model card. El adaptador ocupa unos 30 MB e incluye un paquete adicional de verificador JEPA de aproximadamente 85 MB, segun los datos del autor. El repositorio pesa 0,2 GB y utiliza la libreria peft con pesos en safetensors.

El objetivo del adaptador es el post-entrenamiento de razonamiento y codigo sin SFT clasico: segun la model card, se ha entrenado con una variante de GRPO ("Dr. GRPO"), DAPO, tecnicas de penalizacion de bucles y un verificador latente JEPA desacoplado, todo disenado para ejecutarse en una unica GPU RTX 5090 de 32 GiB. Es relevante ahora porque propone una via de mejora de modelos MoE grandes con un coste de adaptacion minimo (decenas de MB) y sin requerir reentrenamiento completo.

Los datos publicados por el autor reportan mejoras de +0,76 puntos porcentuales en macro y +1,38 en micro sobre una suite propia de 2.396 tareas ("Matilda-24"), con mejoras destacadas en HumanEval+ y MBPP+. No obstante, se trata de una evaluacion autodeclarada por el autor y con metodologia propia, por lo que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, transformer MoE segun la model card |
| Parametros totales | 55B (modelo base); adaptador LoRA de 7,62M parametros segun el autor |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No especificados por el autor; existe una version pre-fusionada NVFP4 del mismo autor (34,4 GB) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Biblioteca | peft |
| Tamano del repositorio | 0,2 GB |
| Rango LoRA | r=8 en expertos compartidos, r=24 en QSA global (segun la model card) |
| Ambitos objetivo | 160 objetivos heterogeneos, solo pesos en BF16 nativo |

## Arquitectura y entrenamiento

El modelo es un adaptador de tipo LoRA que se aplica sobre el transformer MoE Qwen/Qwen4-35B-A3B (55B totales / 3B activos). Segun la model card, el adaptador tiene 160 objetivos heterogeneos con dos rangos distintos: r=8 en los expertos compartidos y r=24 en el mecanismo QSA global, sumando 7,62 millones de parametros. El autor indica que los objetivos son solo pesos BF16 nativos, evitando los expertos enrutados cuantizados, lo que permite una aplicacion agnostica a la precision del modelo base.

En cuanto al entrenamiento, la model card describe un pipeline de refuerzo verifiable ("verifiable RL") sin SFT: una variante de GRPO denominada "Dr. GRPO" combinada con DAPO, compuerta de canario ("canary gate"), mecanismo "Goldilocks Deadzone" y penalizacion anti-bucle. Ademas incluye un "JEPA" latente desacoplado ("Detached Latent JEPA") que actua como verificador sin ejecucion de codigo, con un rendimiento AUROC de 0,8859 zero-shot reportado por el autor. Tambien se mencionan tecnicas de "latent-reranking" y entrenamiento orientado a razonamiento 3D, shaders GLSL y Rust. No se proporcionan detalles sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con enfasis declarado en reasoning y coding.
- Generacion de codigo y soporte de herramientas: la model card reporta evaluacion en HumanEval+, MBPP+, LiveCodeBench, CRUXEval y BFCL.
- Capacidades de vision mencionadas en la version pre-fusionada NVFP4 del mismo autor (no confirmadas para el adaptador LoRA).
- Razonamiento sobre Three.js, geometria 3D y shaders GLSL; generacion de codigo Rust.
- Reranqueo latente y verificacion sin ejecucion (verificador JEPA desacoplado).
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Funcionamiento como referencia compatible con los metadatos de la model card en cuanto a tool calling y agentes, dado que el modelo base Qwen4-35B-A3B lo soporta, aunque no se detalla en el README.

## Casos de uso

- Generacion de codigo asistida en desarrollo: el adaptador mejora HumanEval+ y MBPP+ segun el autor, por lo que puede integrarse sobre el modelo base para autocompletado y generacion de funciones en Python y otros lenguajes evaluados.
- Generacion de shaders GLSL: el autor reporta un 90% de acierto en tareas GLSL, lo que lo hace util para prototipado de efectos visuales y shaders WebGL en herramientas creativas.
- Desarrollo front-end 3D con Three.js: la model card reporta mejoras en tareas Three.js y geometria solida, siendo adecuado para generar escenas 3D a partir de descripciones.
- Programacion en Rust: con un 60% de acierto reportado en tareas Rust, puede usarse como asistente para generacion de codigo y correccion de errores en proyectos Rust.
- Evaluacion academica y pruebas de razonamiento: su rendimiento declarado en GPQA, SciBench y MMLU-Pro lo hace util en entornos de investigacion para evaluar el impacto de tecnicas de RL verifiable.
- Despliegue en un solo equipo: al ser un adaptador de 30 MB pensado para una RTX 5090, es adecuado para laboratorios con recursos limitados que quieran probar mejoras de post-entrenamiento sobre modelos MoE.
- Verificacion de calidad de respuestas: el verificador JEPA desacoplado (AUROC 0,8859 reportado) puede usarse para clasificar respuestas candidatas sin ejecutar codigo.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card publicada por el autor. La evaluacion se realiza con la suite propia "Matilda-24" (2.396 tareas) y comparaciones contra Qwen4-35B-A3B base.

| Benchmark | Base Qwen4 | Breadwen v5.4 | Delta |
|---|---|---|---|
| Matilda-24 macro (n=2.396) | 80,44% | 81,20% | +0,76% |
| Matilda-24 micro (n=2.396) | 80,88% | 82,26% | +1,38% |
| HumanEval+ | no disponible | 92,7% | +12,2% (segun autor) |
| MBPP+ | no disponible | 85,8% | +9,2% (segun autor) |
| LiveCodeBench | no disponible | 31,2% | +5,0% (segun autor) |
| CRUXEval | no disponible | 95,0% | +2,0% (segun autor) |
| BFCL | no disponible | 92,2% | +1,1% (segun autor) |
| IFEval | no disponible | 85,8% | +0,8% (segun autor) |
| LongBench v2 | no disponible | 79,2% | +2,1% (segun autor) |
| RULER | no disponible | 100,0% | no disponible |
| GPQA Diamond | no disponible | 83,3% | +1,5% (segun autor) |
| MMLU-Pro | no disponible | 83,6% | no disponible |
| SciBench | no disponible | 83,0% | +5,0% (segun autor) |
| MATH-500 | no disponible | 92,7% | frente a 90,7%/92,0% del base |
| Suite GLSL+Rust (n=40) | 67,50% | 75,00% | +7,50% |
| Fixed 3D-55 | 60,00% | 65,45% | +5,45% |
| General-60 (temp=0,0) | 75,00% | 76,67% | +1,67% |
| Verificador JEPA AUROC | 0,300 | 0,8859 | no disponible |

Advertencia: todas estas metricas han sido generadas y verificadas por el autor del modelo; no se han contrastado de forma independiente.

## Requisitos de hardware

- El adaptador requiere el modelo base Qwen/Qwen4-35B-A3B cargado (55B totales / 3B activos), por lo que la VRAM depende del base y no del propio LoRA.
- El autor indica que el pipeline de entrenamiento y evaluacion se ejecuto en una unica RTX 5090 de 32 GiB.
- La version pre-fusionada NVFP4 del mismo autor pesa 34,4 GB, lo que sugiere requisitos de al menos ~35 GiB de VRAM para inferencia en ese formato.
- Opciones de despliegue: segun el README, el autor publica guias para GGUF, vLLM, MLX y Basalt en su repositorio chleba/jepa_rsi_llm.
- Latencia y throughput: el autor menciona 260 tokens/s para la version NVFP4 en una RTX 5090, sin detallar condiciones de medicion.
- No se especifican requisitos para GPUs como A100, H100 o RTX 4090; cualquier despliegue con esos aceleradores depende del formato del modelo base y no se documenta en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Breadwen4-35B-A3B (LoRA) | 55B totales / 3B activos (base) + 7,62M LoRA | no disponible | apache-2.0 | Hugging Face (223 descargas) | Adaptador sobre Qwen4-35B-A3B, evaluacion propia del autor |
| Qwen/Qwen4-35B-A3B (base) | 55B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base del adaptador |
| Breadwen-35B-A3B NVFP4 Basalt | 55B totales / 3B activos | no disponible | no disponible | Hugging Face | Version pre-fusionada del mismo autor, 34,4 GB, 260 tok/s |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de benchmarks proceden exclusivamente del autor del modelo, sobre una suite propia (Matilda-24) y sin verificacion independiente; deben considerarse no validadas.
- El rendimiento real depende completamente del modelo base Qwen4-35B-A3B, cuyas especificaciones completas (contexto, idiomas, cuantizaciones oficiales) no estan disponibles en la informacion proporcionada.
- El adaptador solo actua sobre pesos BF16 nativos del modelo base; aplicar el adaptador sobre versiones cuantizadas no esta soportado segun la model card.
- La cobertura multilingue no esta documentada; se desconoce si el modelo mejora o degrada el rendimiento en idiomas distintos del ingles.
- La evaluacion incluye perdidas en algunos bloques (Reasoning y Professional caen respecto al base en la tabla publicada), por lo que no todas las capacidades mejoran de forma uniforme.
- Al tratarse de un adaptador LoRA, la licencia apache-2.0 declarada no implica necesariamente que el modelo base tenga la misma licencia; debe verificarse la del base antes de su uso comercial.
- Las tecnicas de RL verifiable y JEPA descritas son experimentales y dependen del repositorio del autor; no existe soporte industrial documentado.
- Riesgo de alucinacion: no se han publicado mediciones especificas de tasas de alucinacion para este adaptador.

## Enlaces

- [Adaptador en Hugging Face](https://huggingface.co/chleba/breadwen4-35b-a3b-lora)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Version NVFP4 pre-fusionada](https://huggingface.co/chleba/breadwen-35b-a3b-NVFP4-basalt)
- [Repositorio de framework de entrenamiento y guias](https://github.com/chleba/jepa_rsi_llm)
- [Paper referenciado en los tags (arxiv:2607.26056)](https://arxiv.org/abs/2607.26056)
