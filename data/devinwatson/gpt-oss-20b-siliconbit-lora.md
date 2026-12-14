# DevinWatson/gpt-oss-20b-siliconbit-lora

## Resumen

GPT-OSS-20B SiliconBit LoRA es un adaptador LoRA de tipo PEFT construido sobre el modelo base `unsloth/gpt-oss-20b-BF16`, un transformer denso de 20.000 millones de parametros de la familia GPT-OSS de OpenAI. El adaptador lo desarrolla el equipo liderado por `@DevinWatson` en el contexto de la competicion White Circle Halo, y su objetivo concreto es mejorar el razonamiento del modelo en tareas de manipulacion de bits, codificacion de enteros (LEB128, ZigZag) y maquinas de estados finitos sobre flujos de bits, un dominio donde los LLM generales suelen fallar de forma sistematica.

El adaptador se entrena mediante GRPO offline (offline-grpo) con la libreria Halo 1.3.0 sobre un conjunto de tareas de entrenamiento propio (`DevinWatson/gpt-oss-20b-siliconbit-grpo-train`) y se evalua con un sandbox de grading estricto de 32 bits. El resultado reportado es una mejora de +8,75 puntos porcentuales en la evaluacion global de 240 tareas, con mejoras tanto en distribucion (in-domain) como fuera de distribucion (out-of-distribution), sin degradar los anclajes de codigo y matematicas generales.

Es relevante ahora porque demuestra que un ajuste fino ligero (un adaptador de solo 30,4 MB, r=32) sobre un modelo abierto de 20B puede especializarse en una tarea de razonamiento de bajo nivel muy concreta y con evaluacion reproducible, manteniendo el rendimiento general. El modelo base es de licencia Apache 2.0 y el adaptador tambien, lo que facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso GPT-OSS-20B |
| Parametros totales | 20.000 millones (modelo base); adaptador de 30,4 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se entrena sobre BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado exclusivamente a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base. Se entrena con PEFT 0.22.0 partiendo de `unsloth/gpt-oss-20b-BF16` en la revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. El entrenamiento usa el script `scripts/training/grpo/offline.py` de Halo 1.3.0 (commit `db5cca3f2f529557a50dc9c76d116469dfbbdb32`) con los hiperparametros EP=4, DP=4, `kl_beta=0.05`, learning rate 3,0e-6, `max_steps=24` y penalizacion de longitud cero.

La innovacion tecnica principal es el uso de GRPO offline con recompensas basadas en grading estricto de vectores de bits de 32 bits en un sandbox, lo que permite optimizar directamente la correccion de la salida en tareas de manipulacion binaria. El dataset de entrenamiento es `DevinWatson/gpt-oss-20b-siliconbit-grpo-train`; no se detalla en la informacion proporcionada el numero de tokens ni la composicion completa del dataset.

## Capacidades

- Razonamiento sobre manipulacion de bits: interpretacion y generacion de vectores de 32 bits con grading estricto.
- Codificacion de enteros: LEB128, ZigZag y variantes de endianness en flujos de bits.
- Maquinas de estados finitos (FSM) sobre bitstreams: resolucion de familias de tareas fuera de distribucion.
- Codigo general y matematicas: mantiene los anclajes generales con una mejora reportada de +5,00 pp.
- Razonamiento multi-paso: el modo de evaluacion usa `reasoning_effort=medium` con hasta 2048 tokens de salida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: adaptador especializado para el benchmark SiliconBit; no se documentan modos de vision ni audio.

## Casos de uso

- Evaluacion de modelos en tareas de bits: usar el adaptador como referencia para medir la capacidad de un LLM de manipular vectores de 32 bits con grading estricto, gracias al sandbox de evaluacion reproducible incluido en el flujo de Halo.
- Generacion de codigo de serializacion binaria: el adaptador puede generar rutinas de codificacion LEB128 y ZigZag para protocolos de red o formatos de compresion, donde la mejora out-of-distribution reportada (+10,42 pp) es directamente aplicable.
- Validacion de parsers de bitstreams: integrar el modelo en pipelines de revision para detectar errores en decodificadores de flujos de bits con endianness variable.
- Investigacion en RL para LLM: el adaptador y su dataset sirven como caso de estudio de GRPO offline con recompensas verificables, util para reproducir el pipeline de entrenamiento.
- Formacion y docencia: ejemplo practico de como un LoRA de 30,4 MB puede especializar un modelo de 20B en un dominio acotado sin reentrenar el modelo completo.
- Prototipado de agentes de bajo nivel: usar el modelo base con el adaptador en tareas de razonamiento paso a paso sobre representaciones binarias dentro de un pipeline mayor de agentes.
- Benchmarking interno: comparar el rendimiento del modelo base con y sin el adaptador en las 240 tareas del conjunto de evaluacion `DevinWatson/gpt-oss-20b-siliconbit-eval`.

## Benchmarks y rendimiento

Evaluacion sobre 240 tareas retenidas y 720 evaluaciones (3 semillas: 42, 43, 44) con grading estricto de 32/32 bits en vLLM 0.32.0 (`reasoning_effort=medium`, `temperature=0.2`, `max_tokens=2048`):

| Conjunto | Base | Con adaptador | Delta |
|---|---|---|---|
| Global (240 items) | 60,83% | 69,58% | +8,75 pp |
| In-domain `id_bit` (120 items) | 61,94% | 70,83% | +8,89 pp |
| Out-of-distribution `ood_bit` (80 items) | 46,67% | 57,08% | +10,42 pp |
| Anclajes generales `general_anchor` (40 items) | 85,83% | 90,83% | +5,00 pp |

Significancia estadistica reportada: t pareado = 10,09, p = 0,0097, McNemar p = 7,52e-07.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 30,4 MB; el modelo base de 20B en BF16 requiere aproximadamente 40 GB de VRAM. En cuantizacion de 4 bits, el modelo base puede caber en torno a 12-14 GB, aunque la informacion proporcionada no detalla cuantizaciones validadas para este adaptador.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable con cuantizacion.
- Cabe en consumer GPU: si, con cuantizacion del modelo base; el adaptador en si es trivial en tamano.
- Opciones de despliegue: vLLM 0.32.0 es la opcion documentada en la evaluacion; PEFT permite cargar el adaptador sobre el modelo base con la libreria `peft`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-OSS-20B SiliconBit LoRA (este) | 20B (base) + LoRA 30,4 MB | no disponible | Apache 2.0 | Hugging Face |
| GPT-OSS-20B base (`unsloth/gpt-oss-20b-BF16`) | 20B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas especializadas en razonamiento binario | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos especializados en manipulacion de bits en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en tareas de bits (LEB128, ZigZag, FSM sobre bitstreams); su uso fuera de ese dominio no esta validado y podria degradar el comportamiento respecto al modelo base.
- La evaluacion se limita a 240 tareas y 3 semillas; la significancia estadistica reportada (p=0,0097) es solida pero el tamano muestral es moderado.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el grading estricto de bits no cubre respuestas en lenguaje natural.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible; el adaptador se entrena sobre un modelo base cuyo contexto no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `unsloth/gpt-oss-20b-BF16` y de la familia GPT-OSS.
- Caveat para produccion: el adaptador se entrena con solo 24 pasos de GRPO; su robustez en distribuciones muy distintas a las del conjunto de evaluacion no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DevinWatson/gpt-oss-20b-siliconbit-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/DevinWatson/gpt-oss-20b-siliconbit-grpo-train
- Dataset de evaluacion: https://huggingface.co/datasets/DevinWatson/gpt-oss-20b-siliconbit-eval
- Libreria Halo (whitehalo 1.3.0): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
