# CATCamp/binaric-qwen2.5-coder-14b-v3-lora

## Resumen

Binaric Qwen2.5-Coder-14B-Instruct LoRA (v3) es un adaptador LoRA publicado por CATCamp sobre el modelo base Qwen/Qwen2.5-Coder-14B-Instruct. Su objetivo es enseñar al modelo a escribir programas en Binaric, un lenguaje intermedio basado en grafos RVSDG (Regionalized Value-State Dependence Graphs) con representacion en expresiones S `.sexpr`, verificado por el compilador del proyecto Binaric. El adaptador se distribuye con la libreria PEFT, en precision bf16 pura y con un tamano de repositorio de aproximadamente 0,6 GB.

El problema que resuelve es muy concreto: el modelo base apenas produce codigo Binaric funcional (0 de 25 tareas en el conjunto de evaluacion del autor), mientras que el adaptador v3 eleva la tasa de exito a 23 de 25 pruebas funcionales en el mejor modo, con un promedio de 1,12 intentos. Es relevante ahora porque demuestra que un fine-tuning de bajo coste (rank 32 sobre 9.020 ejemplos verificados) puede convertir un modelo de codigo generico en un generador fiable de un lenguaje de IR poco habitual, lo que resulta util para prototipar pipelines de compilacion asistidos por LLM.

Se trata de un adaptador, no de un modelo completo: requiere cargar el base de 14 mil millones de parametros y aplicar el LoRA encima. No hay informacion sobre idiomas soportados ni sobre datos adicionales de arquitectura mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct |
| Parametros totales | 14B en el modelo base; adaptador LoRA con r=32 y alpha=64 (tamano del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (max_seq_len=4096); contexto nativo del base no indicado en la informacion |
| Tipos de cuantizacion | bf16 (adaptador en bf16); GGUFs cuantizados publicados en CATCamp/binaric-qwen2.5-coder-gguf |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via PEFT; GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA SFT en bf16 puro sobre Qwen2.5-Coder-14B-Instruct, con perdida solo en completaciones (`completion_only_loss=True`). Hiperparametros: r=32, alpha=64, dropout=0.05, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La programacion usa lr=8e-5 con decaimiento coseno, 2 epocas, tamano de batch efectivo de 16 y `max_seq_len=4096`. El entrenamiento se realizo en AMD Instinct MI325X (256 GB, ROCm). En el paso 1032 se registra eval_loss=0,04283 y eval_mean_token_accuracy=0,9873; la perdida final de entrenamiento es 0,03386.

Los datos son 9.020 ejemplos `.sexpr` de RVSDG Binaric verificados por compilador, publicados en `CATCamp/binaric-rvsdg-sft-v3`. No se menciona el uso de RLHF ni DPO. Las frameworks empleadas son PEFT 0.22.0, TRL 1.20.0, Transformers 5.27.1 y PyTorch 2.15.0+rocm10.2.0. El adaptador esta pensado para invocarse con una tarjeta de referencia compacta (`binaric skill --compact --effects <csv>`) como mensaje de sistema, que mejora la tasa de acierto. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de programas en Binaric RVSDG en formato `.sexpr`, con formato controlado por bloque de codigo cercado `sexpr`.
- Razonamiento sobre efectos y reparacion de programas (categoria `repair` con 4/4 en evaluacion funcional).
- Sintesis de estructuras de control (`control_if_theta`), manejo de bytes y cadenas (`bytes_str`), buffers (`buf`) y funciones matematicas puras (`pure_math`, 4/4).
- Capacidades generales del base Qwen2.5-Coder-14B-Instruct: generacion de codigo y texto, conversacion; no confirmadas de forma especifica tras el ajuste.
- No hay evidencia de soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de IR para el compilador Binaric: usar el modelo para traducir descripciones en lenguaje natural a programas `.sexpr` que luego se validan con el compilador; es adecuado porque el adaptador se entreno con ejemplos verificados y alcanza 92% en pruebas funcionales.
- Reparacion automatica de programas IR: la categoria `repair` obtiene 4/4, lo que permite usarlo en bucles de correccion de errores detectados por el verificador del compilador.
- Prototipado de passes de optimizacion: generar variantes de un programa Binaric para comprobar su equivalencia funcional antes de implementar passes nativos.
- Generacion de benchmarks y casos de prueba en RVSDG: crear programas cortos por categoria (matematica pura, cadenas, buffers) para alimentar baterias de test del compilador.
- Asistente dentro de un IDE o CLI: invocar el adaptador mediante PEFT desde un script de Python con system prompt que incluya la tarjeta de referencia compacta, para obtener candidatos de codigo Binaric en pocos intentos.
- Educacion y documentacion del lenguaje Binaric: generar ejemplos comentados de `.sexpr` que ilustren efectos y regiones RVSDG.
- Despliegue en local con GGUF/Ollama si se necesita baja latencia en estaciones de trabajo, usando los modelos cuantizados publicados en el repositorio GGUF.

## Benchmarks y rendimiento

Conjunto de 25 tareas retenidas, sin fuga de datos.

| Modo | Acierto 1er intento | Acierto final | Test funcional | Intentos medios | Caracteres medios |
|---|---:|---:|---:|---:|---:|
| Base 14B sin tarjeta | 0/25 (0%) | 0/25 (0%) | 0/25 (0%) | 1,00 | 274 |
| Base 14B con tarjeta, r2 | 6/25 (24%) | 7/25 (28%) | 7/25 (28%) | 2,52 | 378 |
| v3 LoRA sin tarjeta, 1-shot | 21/25 (84%) | 21/25 (84%) | 20/25 (80%) | 1,00 | 255 |
| v3 LoRA sin tarjeta, r2 | 21/25 (84%) | 22/25 (88%) | 21/25 (84%) | 1,28 | 255 |
| v3 LoRA con tarjeta, 1-shot | 23/25 (92%) | 23/25 (92%) | 22/25 (88%) | 1,00 | 259 |
| v3 LoRA con tarjeta, r2 | 23/25 (92%) | 24/25 (96%) | 23/25 (92%) | 1,12 | 257 |

Desglose funcional con tarjeta y r2: `pure_math` 4/4, `control_if_theta` 3/4, `bytes_str` 4/4, `buf` 3/3, `sum_match` 2/3, `linear_caps` 3/3, `repair` 4/4. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: el base de 14B en bf16 necesita alrededor de 28 GB de VRAM solo para pesos, mas memoria de activaciones y KV cache; en la practica requiere GPUs de 32-40 GB o superiores (A100 40/80 GB, H100, L40S, MI250/MI325X).
- Cuantizado: las versiones GGUF del repositorio `CATCamp/binaric-qwen2.5-coder-gguf` permiten reducir el requisito; la VRAM exacta no esta disponible, pero un 14B en Q4 ronda los 8-10 GB, lo que cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso GPUs de 12 GB con cuantizaciones mas agresivas.
- Despliegue: PEFT + Transformers (ejemplo incluido en la model card), vLLM para servicio de alto rendimiento tras fusionar el adaptador, llama.cpp u Ollama para los GGUF; el ejemplo usa `do_sample=False` para generacion determinista.
- Segunda opcion mas ligera: adaptador de 7B en `CATCamp/binaric-qwen2.5-coder-7b-v3-lora`, para entornos con menos memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento en Binaric | Licencia | Formato |
|---|---|---|---:|---|---|---|
| Binaric Qwen2.5-Coder-14B v3 LoRA | Qwen2.5-Coder-14B-Instruct | 14B + LoRA r=32 | 4096 (ent.) | 23/25 funcional (92%) | Apache 2.0 | PEFT safetensors / GGUF |
| Qwen2.5-Coder-14B-Instruct | - | 14B | contexto nativo del base | 0/25 sin tarjeta; 7/25 con tarjeta | Apache 2.0 | safetensors |
| Binaric Qwen2.5-Coder-7B v3 LoRA | Qwen2.5-Coder-7B-Instruct | 7B + LoRA | no disponible | no disponible | no disponible | PEFT safetensors |

No se han identificado otros adaptadores publicos para el lenguaje Binaric en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta especializado en el dominio Binaric RVSDG; no se ha evaluado su impacto en las capacidades generales del modelo base, como programacion en otros lenguajes o conversacion general.
- Riesgo de alucinacion: el modelo puede emitir programas sintacticamente validos pero semanticamente incorrectos; por diseno, los programas deben validarse con el compilador Binaric y las pruebas funcionales antes de usarse.
- El mejor rendimiento se obtiene con la tarjeta de referencia compacta en el system prompt y, opcionalmente, con reintentos (`r2`), lo que aumenta el coste de inferencia.
- Ventana de contexto de entrenamiento limitada a 4096 tokens; tareas con IR largos pueden quedar fuera.
- Idiomas soportados no documentados.
- Licencia Apache 2.0, compatible con uso comercial, pero las condiciones deben verificarse tambien respecto al modelo base Qwen y a los GGUF derivados.
- Repositorio reciente (creado en diciembre de 2026) con pocas descargas y sin validacion independiente por terceros.
- El entrenamiento se realizo en ROCm; el comportamiento exacto en CUDA puede variar minimamente, aunque el formato PEFT/bfloat16 es portable.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-14b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Versiones GGUF y Modelfiles de Ollama: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-gguf
- Adaptador de 7B: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-7b-v3-lora
- Conjunto de datos: https://huggingface.co/datasets/CATCamp/binaric-rvsdg-sft-v3
- Proyecto Binaric (compilador y codigo fuente): https://github.com/lpreimesberger/Binaric
