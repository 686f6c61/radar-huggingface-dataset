# inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 es un checkpoint multimodal resultante de fusionar diez especialistas (tres en BF16 completo y siete adaptadores PEFT LoRA o quirurgicos) construidos sobre Qwen/Qwen4-35B-A3B. Lo desarrolla inclusionAI (equipo de Ant Group vinculado a la familia Ling/Inclusion) y se publica bajo licencia Apache-2.0. El modelo combina capacidades de razonamiento matematico, generacion de codigo, agentes con uso de herramientas, seguridad/CTI, GUI computer-use, video y escritura creativa en un unico punto de control.

Tecnicamente es un transformer MoE disperso (arquitectura qwen4_moe) de 35B parametros totales con 3B activos por token, y ventana multimodal image-text-to-text. La fusion se realiza mediante el metodo CalibFlow (Base-Anchored Sparse-MoE Hybrid Merging), descrito en el paper arXiv:2612.38977, sin reentrenamiento ni sobrecoste de inferencia.

Su relevancia practica: consolida en un solo peso lo que antes exigiria desplegar varios modelos especializados, con mejoras notables frente al base Qwen4-35B-A3B en benchmarks de seguridad, matematicas, codigo y agentes, manteniendo el coste de activacion de un MoE 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun nomenclatura 35B-A3B del autor) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (raiz), GGUF Q8_0, GGUF Q4_K_M, imatrix, mmproj-F16.gguf |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4-35B-A3B, un transformer MoE disperso con 35.000 millones de parametros totales y 3.000 millones activos por token, extendido a modalidad image-text-to-text (vision-lenguaje). El modelo no se entrena desde cero: se obtiene fusionando diez especialistas derivados del mismo base Apache-2.0: tres en BF16 completo (Swift, ThinkingCap y Agent-Venus) y siete adaptadores LoRA o quirurgicos (StyleTune, Fable-5-Coder, pi-adapted, opencode-adapted-xhigh-preview, Pi-Hermes-Concise, Claude-Opus-Reasoning-Distilled y temporal-s1).

El metodo de fusion, CalibFlow (Base-Anchored Sparse-MoE Hybrid Merging), esta descrito en arXiv:2612.38977. Se apoya en el base como ancla para no degradar el conocimiento general al integrar especialistas, y actua sobre las rutas de expertos del MoE. No hay reentrenamiento adicional ni se anade latencia en inferencia respecto al base. El repo incluye pesos BF16 y GGUF con imatrix; no se detalla el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, con mejoras medidas en C-Eval, IFEval y HaluEval frente al base.
- Razonamiento matematico (MATH-500, AIME en los especialistas fuente).
- Generacion de codigo y resolucion de problemas tipo SWE (HumanEval+, LiveCodeBench).
- Uso de herramientas y function calling, con soporte de conversaciones multi-turno (BFCL-v3 Multi-Turn).
- Comportamiento de agente y CLI, incluyendo adaptaciones RL para harness pi y opencode.
- Capacidades multimodales de vision y video (MMMU, MMBench-EN, MMStar, TVGBench-Halo).
- Computer-use / control de GUI, heredado de Agent-Venus.
- Seguridad y CTI (SecEval, CTI-MCQ).
- Escritura creativa y anti-slop (StyleTune-100).
- Modo de pensamiento (thinking) desde el conjunto de especialistas, con etiquetas think en la evaluacion.
- Multilingue con soporte focalizado en ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: gestionar conversaciones multi-turno con tool calling y estado; el MoE de 3B activos mantiene coste de inferencia contenido.
- Agente de codigo en produccion: integrar el modelo en un harness tipo CLI (pi, opencode) para tareas SWE y generacion de codigo con verificacion mediante tool use.
- Copiloto de programacion en IDE: completar y explicar codigo con HumanEval+ y LiveCodeBench mejorados frente al base.
- Asistente matematico y de razonamiento: resolver problemas tipo MATH-500 y justificar pasos con el modo thinking.
- Automatizacion de GUI y computer-use: reconocer pantallas en tareas ScreenSpot-Pro heredadas de Agent-Venus para piloto de agentes que operan interfaces.
- Analisis de imagenes y video: usar la modalidad image-text-to-text en tareas de MMMU, MMBench y video OOD.
- Analisis de seguridad y CTI: clasificar y responder preguntas tecnicas (SecEval, CTI-MCQ) en equipos SOC.
- Generacion de contenido editorial anti-slop: producir texto sin muletillas con un control de estilo (StyleTune-100).
- Investigacion sobre merging de modelos: reproducir o extender CalibFlow sobre MoE dispersos Apache-2.0 usando el toolkit publicado.

## Benchmarks y rendimiento

Los datos vienen de la model card del autor (evaluacion en BF16, max_tokens=8192, thinking activado donde aplica).

General:

| Benchmark | Modalidad | Base | UniMerge | Delta |
|---|---|---|---|---|
| C-Eval | Texto | 59,81 | 76,08 | +16,27 |
| IFEval | Texto | 76,34 | 81,70 | +5,36 |
| MMMU | Vision | 76,78 | 77,78 | +1,00 |
| MMBench-EN | Vision | 91,40 | 92,00 | +0,60 |
| MMStar | Vision | 79,60 | 80,13 | +0,53 |
| HaluEval | Texto | 75,33 | 75,50 | +0,17 |
| Media mejora general (6) | todas | 76,54 | 80,53 | +3,99 |
| Media general (9) | todas | 77,75 | 79,98 | +2,24 |

Especialistas:

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---|---|---|
| Seguridad | SecEval | 60,60 | 78,00 | +17,40 |
| Seguridad | CTI-MCQ | 63,00 | 74,40 | +11,40 |
| Matematicas | MATH-500 | 79,60 | 83,00 | +3,40 |
| Codigo | HumanEval+ | 87,80 | 90,85 | +3,05 |
| Codigo | LiveCodeBench | 48,00 | 50,86 | +2,86 |
| Agentes | BFCL-v3 Multi-Turn (800 eps) | 35,13 | 37,75 | +2,63 |
| Agentes | BFCL-v3 (AST Acc) | 84,27 | 86,29 | +2,02 |
| Video | TVGBench-Halo (OOD) | 34,63 | 36,22 | +1,59 |
| Escritura | StyleTune-100 | 99,34 | 99,78 | +0,44 |
| Media especialistas (9) | - | 65,82 | 70,79 | +4,98 |
| Media 19 benchmarks core | - | 75,13 | 77,64 | +2,51 |

## Requisitos de hardware

- No se publican cifras de VRAM. Con 35B en BF16 el checkpoint completo ronda 70 GB de pesos mas optimizador de KV y vision; la model card no lo confirma.
- Opciones cuantizadas disponibles en el repo: Q8_0 (aprox. 35 GB de pesos) y Q4_K_M (aprox. 20-22 GB), ademas de mmproj-F16.gguf para el codificador visual.
- En BF16 encaja en GPUs de 80 GB (A100/H100) o en configuraciones tensor-parallel de varias GPUs; en una RTX 4090 (24 GB) solo con cuantizacion Q4_K_M y contexto reducido.
- Opciones de despliegue: transformers (safetensors), llama.cpp / Ollama / LM Studio con los GGUF del directorio gguf/, y vLLM o TGI si soportan qwen4_moe en la version en uso.
- Latencia y throughput no disponibles.
- El repo ocupa 218,1 GB, lo que refleja la suma de BF16 + GGUF; conviene descargar solo la variante necesaria.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B (3B) | no disponible | Apache-2.0 | Si (image-text-to-text, video) | HF + GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B) | no disponible | Apache-2.0 | Si | HF |
| inclusionAI/Agent-Venus-35BA3B | 35B (3B) | no disponible | Apache-2.0 | Si | HF |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B (3B) | no disponible | Apache-2.0 | Si | HF |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B) | no disponible | Apache-2.0 | Si | HF |

Frente al base Qwen4-35B-A3B, la ficha reporta +2,24 puntos de media en 9 benchmarks generales y +4,98 en los 9 especialistas. Frente a cada especialista individual, la propuesta es un unico modelo sin cambiar la arquitectura MoE ni anadir latencia.

## Limitaciones y advertencias

- El modelo es una fusion; pueden existir interferencias entre especialistas no recogidas en los benchmarks publicados. Validar en el caso de uso concreto antes de produccion.
- Riesgo de alucinacion persiste; HaluEval solo mejora +0,17, por lo que no hay garantia de menor tasa de falsas afirmaciones.
- Idiomas: el soporte multilingue se centra en ingles y chino; la calidad en castellano y otros idiomas no esta evaluada en la informacion disponible.
- La ventana de contexto no esta declarada en la ficha; no asumir valores altos sin comprobar la configuracion del repo.
- BFCL-v3 Multi-Turn se evalua sobre 800 episodios; los resultados tienen ruido suficiente como para matizar deltas pequenos.
- Licencia Apache-2.0 permite uso comercial, pero los pesos fuente provienen de terceros (ukisai, bottlecapai, harness-hub, entre otros); verificar la procedencia de cada especialista.
- Requiere versiones recientes de transformers o llama.cpp que soporten qwen4_moe y los adaptadores multimodales; los GGUF Q4_K_M pueden degradar tareas de razonamiento.
- El tamano del repo (218 GB) y la mezcla de pesos BF16 y GGUF complican el despliegue en entornos con poco almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion HF: https://huggingface.co/collections/inclusionAI/uni-merge
- Base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1/tree/main/gguf
- Especialistas:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
  - https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
  - https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
  - https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder
  - https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
  - https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
  - https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
  - https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled
  - https://huggingface.co/arpagon/qwen4-35b-a3b-temporal-s1
- Contacto: yanhong.sjtu@gmail.com
