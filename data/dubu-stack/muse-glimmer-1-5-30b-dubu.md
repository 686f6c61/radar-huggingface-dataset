# dubu-stack/Muse-Glimmer-1.5-30B-DUBU

## Resumen

Muse-Glimmer-1.5-30B-DUBU es una cuantizacion nativa en formato `.dubu` del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario dubu-stack. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original (59,55 GB en safetensors) a un formato de pesos propietario empaquetado para el runtime Dubu, con dos perfiles de memoria: 20gb (18,35 GB, 5,267 bits por elemento) y 28gb (26,92 GB, 7,728 bits por elemento).

El interes practico de esta publicacion es la reduccion de huella de memoria (69,2 % y 54,8 % respecto al checkpoint original) manteniendo un comportamiento cercano al modelo sin cuantizar, con soporte de contexto de 32 768 tokens y cache KV cuantizada en Q8. La model card incluye mediciones de rendimiento frente a cuantizaciones GGUF de llama.cpp sobre hardware AMD Strix Halo (gfx1151).

La relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, el pipeline no esta declarado y la mayoria de especificaciones del modelo base (arquitectura, contexto nativo, idiomas, datos de entrenamiento) no se documentan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de `dubu serve --ctx 32768`) |
| Tipos de cuantizacion | Perfil 20gb: DQ6, DQ4, DQ5, Q8_0, F32 (5,267 bpw); perfil 28gb: Q8_0, DQ6, F32 (7,728 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu); el checkpoint upstream esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar.

Lo unico documentado es el proceso de cuantizacion: la conversion desde el checkpoint upstream `meta-models/Muse-Glimmer-1.5-30B@4bc2b405` (59,55 GB en safetensors) cambia la representacion de los tensores y empaqueta el modelo para Dubu. El perfil 20gb mezcla formatos DQ6 (39,9 % de los bytes), DQ4 (38,5 %), DQ5 (13,8 %), Q8_0 (7,8 %) y F32 (<0,1 %), con una media de 5,267 bits por elemento incluyendo escalas y relleno. El perfil 28gb usa Q8_0 (72,2 %), DQ6 (27,8 %) y F32 (<0,1 %), con 7,728 bits por elemento. La model card menciona variantes "Heretic" retenidas a la espera de una paridad de familia de 100 ensayos entre todos los modelos, sin mas detalle.

## Capacidades

- Generacion de texto en tareas de conocimiento general, segun los resultados declarados en MMLU-Pro.
- Razonamiento de cadena de pensamiento en zero-shot, evaluado con BBH CoT.
- Matematicas: resolucion de problemas de competicion (MATH-500) y aritmetica de varios pasos (GSM8K).
- Generacion de codigo, evaluada con HumanEval+ en pass@1.
- Seguimiento de instrucciones, evaluado con IFEval en precision estricta a nivel de prompt.
- Contexto de hasta 32 768 tokens con cache KV cuantizada en Q8.
- Soporte de tool calling, function calling, modo agentico o capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de razonamiento en local sobre hardware AMD: el perfil 20gb ocupa 17,09 GiB y se ejecuta con el backend HIP de Dubu en una Radeon 8060S (gfx1151) con 128 GiB de memoria unificada, lo que permite desplegar un modelo de 30B en un equipo de escritorio sin GPU dedicada de gran formato.
- Generacion de codigo en entornos con memoria limitada: con un pass@1 de 88 en HumanEval+ (perfil 20gb) y 17 GiB de pesos, es viable integrarlo en un servidor de desarrollo para autocompletado y generacion de funciones, siempre que se acepte la perdida de precision del perfil 20gb frente al 28gb (76 en HumanEval+).
- Resolucion de problemas matematicos paso a paso: los resultados declarados (80 en MATH-500 y 84 en GSM8K con el perfil 20gb) lo hacen adecuado para tutoria o verificacion de calculos en un pipeline interno donde no se quiera depender de una API externa.
- Evaluacion comparativa de motores de inferencia: la model card incluye mediciones de `pp512`, `pp2048` y decodificacion frente a llama.cpp con GGUF Q8_0, UD-Q6_K_XL y UD-Q4_K_XL, por lo que el repositorio sirve como banco de pruebas para decidir entre Dubu y llama.cpp en el mismo hardware.
- Seguimiento estricto de instrucciones en tareas de formato: con 88 (20gb) y 92 (28gb) en IFEval a nivel de prompt, es util para generar salidas estructuradas o respetar restricciones de formato en procesos automatizados.
- Razonamiento multi-paso en zero-shot: el 92,6 en BBH CoT zero-shot con ambos perfiles lo hace apto para tareas de planificacion o descomposicion de problemas sin ejemplos previos, aunque conviene validar con conjuntos mas amplios que los 27 elementos reportados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Los tamanos de muestra son muy reducidos (n entre 25 y 28), por lo que la incertidumbre estadistica es alta.

| Benchmark | Metrica | 20gb | 28gb |
|---|---|---:|---:|
| MMLU-Pro (n=28) | exact_match | 75 | 78,6 |
| IFEval (n=25) | prompt_level_strict_acc | 88 | 92 |
| Minerva MATH-500 (n=25) | exact_match | 80 | 80 |
| GSM8K flex (n=25) | exact_match | 84 | 80 |
| HumanEval+ (n=25) | pass@1 | 88 | 76 |
| BBH CoT zero-shot (n=27) | exact_match | 92,6 | 92,6 |

Rendimiento de inferencia medido en AMD Strix Halo (gfx1151, 128 GiB UMA, ROCm HIP, cache KV Q8):

| Motor / formato | Variante | Pesos (GiB) | pp512 (tok/s) | Decode tg (tok/s) | Auditoria |
|---|---|---:|---:|---:|---|
| Dubu (`.dubu`) | 20gb (5,267 bpw) | 17,09 | 257,37 (eval: 175,1) | 10,66 (eval: 10,70) | 90,6 % · 6/6 PASS |
| Dubu (`.dubu`) | 28gb (7,728 bpw) | 25,07 | 251,22 (eval: 188,0) | 7,90 (eval: 7,90) | 93,8 % · 6/6 PASS |
| llama.cpp (`llama-bench`) | Q8_0 | 27,58 | 243,56 | 7,53 | 0/32 chat |
| llama.cpp (`llama-bench`) | UD-Q6_K_XL | 24,44 | 262,48 | 7,99 | 0/32 chat |
| llama.cpp (`llama-bench`) | UD-Q4_K_XL | 14,61 | 257,59 | 13,16 | 0/32 chat / 1/6 |

## Requisitos de hardware

- VRAM/memoria para inferencia: 17,09 GiB con el perfil 20gb y 25,07 GiB con el perfil 28gb (pesos solos, sin contar cache KV ni buffers del runtime).
- GPU recomendadas: la model card solo documenta pruebas en AMD Radeon 8060S (gfx1151, Strix Halo) con 128 GiB de memoria unificada y backend HIP. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el perfil 20gb (17,09 GiB) en tarjetas con 24 GB o mas de VRAM, o en equipos con memoria unificada amplia como Strix Halo. El perfil 28gb (25,07 GiB) excede los 24 GB de una RTX 4090.
- Opciones de despliegue: runtime Dubu (`dubu pull`, `dubu serve weights/20gb/model.dubu --ctx 32768 --kv-dtype q8`), verificado con el commit `b6299df6`. La comparativa de la model card incluye llama.cpp con GGUF, pero la auditoria de chat reporta 0/32 en los tres GGUF probados.
- Latencia y throughput: 10,66 tok/s de decodificacion con el perfil 20gb y 7,90 tok/s con el 28gb en Strix Halo; prefill de 257,37 y 251,22 tok/s en pp512 respectivamente. No hay mediciones de pp2048 para Dubu (marcado con guion).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa disponible es frente a cuantizaciones GGUF del mismo modelo base ejecutadas con llama.cpp:

| Alternativa | Pesos (GiB) | Decode tg (tok/s) | Auditoria de chat | Licencia |
|---|---:|---:|---|---|
| Dubu 20gb (este repo) | 17,09 | 10,66 | 90,6 % · 6/6 PASS | Apache 2.0 |
| Dubu 28gb (este repo) | 25,07 | 7,90 | 93,8 % · 6/6 PASS | Apache 2.0 |
| GGUF Q8_0 (ggml-org) | 27,58 | 7,53 | 0/32 | no disponible |
| GGUF UD-Q6_K_XL (unsloth) | 24,44 | 7,99 | 0/32 | no disponible |
| GGUF UD-Q4_K_XL (unsloth) | 14,61 | 13,16 | 0/32 / 1/6 | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados usan muestras muy pequenas (n entre 25 y 28) y estan marcados como no verificados; no son comparables con evaluaciones completas de MMLU-Pro, HumanEval+ o GSM8K.
- El perfil 28gb obtiene peor resultado que el 20gb en HumanEval+ (76 frente a 88) y en GSM8K (80 frente a 84), lo que sugiere ruido de evaluacion o diferencias de configuracion no documentadas.
- La auditoria de chat reporta 0/32 en los tres GGUF probados con llama.cpp, lo que indica problemas de plantilla de chat o de integracion fuera de Dubu; no se detalla la causa.
- El formato `.dubu` es propietario del runtime Dubu: no hay evidencia de soporte en vLLM, TGI, Ollama ni llama.cpp. La portabilidad queda limitada a ese motor.
- La model card advierte de que el uso real de memoria depende de la longitud de contexto, el tipo de dato de la cache KV y la configuracion del backend; los tamanos de perfil son objetivos de compilacion de memoria, no garantias.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de licencia. La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base upstream.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (23 de diciembre de 2026); es una publicacion sin validacion externa.
- Las variantes "Heretic" estan retenidas y no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-DUBU
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint upstream concreto: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Datasets citados en la model card: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro, https://huggingface.co/datasets/google/IFEval, https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/evalplus/humanevalplus, https://huggingface.co/datasets/SaylorTwift/bbh
