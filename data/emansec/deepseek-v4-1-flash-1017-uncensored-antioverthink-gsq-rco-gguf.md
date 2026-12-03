# Emansec/DeepSeek-V4.1-Flash-1017-Uncensored-AntiOverthink-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-AntiOverthink-GSQ-RCO-GGUF es una cuantizacion GGUF derivada del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Emansec sobre el trabajo previo de AtomicChat e ISTA-DASLab. Se trata de un modelo de lenguaje de gran escala (204.800 millones de parametros segun los safetensors del modelo base) en formato IQ2_XXS (2,0 bits por peso), pensado para ejecutarse en llama.cpp y orientado a suprimir los bucles de "sobre-razonamiento" (overthinking) tipicos de los modelos con modo de pensamiento.

El modelo parte de una version "uncensored" del DeepSeek-V4.1-Flash, a la que se le ha aplicado una ablacion de rechazos (abliteration) y una cuantizacion GSQ-RCO. Sobre esa base, Emansec introduce un parche quirurgico en la cabeza de salida (LM-Head) que atenua unicamente las filas de tokens que inician retrocesos ("Wait", "Hold", "Actually", "Alternatively") y anade un vector de control calibrado para las capas 17-31, con el objetivo de reducir el numero de tokens dedicados a reconsideraciones sin degradar la calidad del razonamiento.

Es relevante ahora porque demuestra una tecnica de edicion de pesos a nivel de fila de vocabulario, mas selectiva que la ortogonalizacion densa, aplicada a un modelo de razonamiento de gran tamano cuantizado a 2 bits, un escenario donde el sobre-razonamiento penaliza especialmente el coste de inferencia. La licencia es MIT y el repositorio ocupa 138,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 40 bloques transformer y 384 expertos enrutados GSQ-RCO, con modulo Engram |
| Parametros totales | 204.800 millones (204,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K, verificado con recuperacion exacta a 73K y 146K) |
| Tipos de cuantizacion | IQ2_XXS (2,0 bpw) en el backbone; Engram en IQ4_NL; vector de control en GGUF (800 KB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, layout upstream de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques y 384 expertos enrutados, en la variante GSQ-RCO de DeepSeek-V4.1-Flash-1017. La cuantizacion IQ2_XXS reduce el coste a 2,0 bits por peso, lo que permite desplegar un modelo de 204,8 B en hardware de gama alta sin servidores multi-GPU. El repositorio incluye componentes especificos de la arquitectura: `engram_kv`, una compuerta Engram plegada, el sesgo del router de vision (`exp_probs_b_vl`) y una plantilla de chat actualizada (`chat_template.jinja`). Los 384 expertos enrutados y la eliminacion de rechazos de AtomicChat se preservan byte a byte.

El trabajo de ajuste se centra en el sobre-razonamiento. Mediante trazas contrastivas desconfundidas de etiquetas think (PRE_WAIT, NORMAL_THINK, PRE_CLOSE, OUTSIDE_THINK), el autor localiza el circuito de retroceso en las capas 17-31, con pico en L21-L31 (LOO-AUROC = 1,0000, Cohen's d = 9,7-11,6, coseno inter-capa 0,85-0,95). En lugar de ortogonalizar capas densas, extrae la direccion exacta de retroceso tras `output_norm` y atenua solo 10 filas de tokens iniciadores en `output.weight` (gamma = 10,0, beta = 0,0), dejando intactas 129.270 de 129.280 filas del vocabulario y los 40 bloques. Ademas, se incluye un vector de control (`ds41_overthink_suppress.gguf`) para las capas 17-31 con escala recomendada de -0,008. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo de pensamiento (etiquetas think), con soporte de `reasoning_effort=high`.
- Razonamiento matematico y logico: los canarios de prueba (suma de primos en (20,40) = 120, silogismo con respuesta "No", list comprehension en Python `[2, 4, 8]`) se superan en 3 de 3 casos.
- Generacion de codigo, incluyendo un modo opcional Code-Turbo con borrador especulativo DSpark que alcanza hasta 59,3 tok/s en codigo.
- Vision: el repositorio incluye el sesgo del router de vision (`exp_probs_b_vl`), lo que sugiere capacidad multimodal heredada del modelo base; no se detalla su alcance.
- Supresion de sobre-razonamiento: reduccion del 23 % de tokens de sobre-razonamiento y del 82 % de retrocesos respecto a la version stock.
- Modo uncensored: ablacion de rechazos aplicada sobre el modelo base.
- Steering por vector de control en llama.cpp (`--control-vector-scaled`) con rango de capas configurable.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas aritmeticos y logicos con cadenas de pensamiento mas cortas (por ejemplo, `math_clock` pasa de 1.159 a 563 tokens), lo que reduce el coste por consulta en pipelines de evaluacion automatica.
- Generacion de codigo asistida: con el modo Code-Turbo (DSpark + Engram) alcanza 59,3 tok/s en tareas de codigo, adecuado para autocompletado e integracion en editores o CI/CD.
- Analisis de documentos largos: la ventana de 262.144 tokens verificada con recuperacion exacta a 73K y 146K permite resumir o consultar repositorios y expedientes extensos en una sola pasada.
- Investigacion sobre interpretabilidad: el vector de control y el parche de la LM-Head sirven como caso de estudio reproducible de edicion selectiva de pesos y steering por capas en llama.cpp.
- Despliegue en hardware unico: al caber en una GPU de 96 GB (RTX PRO 6000 Blackwell) con 50,72 tok/s de decodificacion, es viable para prototipos y servicios internos sin clúster multi-GPU.
- Experimentacion con modelos sin censura: la ablacion de rechazos permite estudiar comportamientos del modelo en dominios donde las versiones alineadas rechazan peticiones, siempre bajo la licencia MIT y las salvaguardas legales aplicables.
- Evaluacion de tecnicas anti-overthinking: util como referencia para comparar estrategias de supresion de bucles de razonamiento frente a la version stock de AtomicChat.

## Benchmarks y rendimiento

Resultados medidos en A100-80GB con llama.cpp, `thinking=true` y `reasoning_effort=high`, sobre prompts propensos al sobre-razonamiento y 3 canarios de razonamiento:

| Configuracion | Tokens de sobre-razonamiento (3 prompts) | Retrocesos totales | "wait" explicitos | Tokens de canario (3 prompts) | Canarios superados | Artefactos |
|---|---:|---:|---:|---:|---:|---:|
| AtomicChat IQ2_XXS stock | 3.861 | 11 | 10 | 350 | 3 / 3 | 0 |
| LM-Head + vector de control (-0,008, L17-31) | 2.988 (-23 %) | 2 (-82 %) | 2 (-80 %) | 290 (-17 %) | 3 / 3 | 0 |

Detalle por prompt (stock → optimizado): `math_clock` 1.159 → 563 tokens (-51 %), retrocesos 3 → 1; `riddle_river` 1.202 → 925 tokens (-23 %), retrocesos 2 → 0; `hard_pylist` 124 → 87 tokens (-30 %), salida exacta `[2, 4, 8]`; `hard_primes` y `hard_syllogism` con salidas exactas `120` y `No` y 0 artefactos.

Rendimiento de inferencia medido en RTX PRO 6000 Blackwell (96 GB VRAM, 24 nucleos fisicos): 50,72 tok/s de decodificacion mediana, 407 tok/s de prefill, contexto de 256K verificado con recuperacion exacta a 73K y 146K tokens a 35,5 tok/s. El modo Code-Turbo alcanza hasta 59,3 tok/s en codigo.

## Requisitos de hardware

- VRAM estimada: el backbone IQ2_XXS mas el shard Engram IQ4_NL compartido suman aproximadamente 138 GB en disco; el Engram solo ocupa 110 GB, por lo que se requiere una GPU de gran capacidad o descarga parcial a CPU con `--n-cpu-moe`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) validada por el autor; A100-80GB usada para benchmarks. No se documenta funcionamiento en GPUs consumer de 24 GB o menos.
- Configuracion validada: `-ngl 999 --n-cpu-moe 15 -t 24 -c 262144 -b 2048 -ub 512 -fa on -ctk q8_0 -ctv q8_0`.
- Opciones de despliegue: llama.cpp b11870 o superior (unico runtime documentado); no se mencionan vLLM, TGI ni Ollama.
- Ajuste de rendimiento: igualar `-t` a los nucleos fisicos de CPU (de `-t 32` a `-t 24` duplico el throughput, de 24,5 a 50,4 tok/s); mantener `mmap` por defecto (`--load-mode none` reduce la velocidad a la mitad).
- Modo Code-Turbo opcional: requiere el borrador `dspark-DeepSeek-V4.1-Flash-1017-Q8_0.gguf` de unsloth y flags adicionales (`-md`, `--spec-type draft-dspark`, `--spec-draft-n-max 7`, `-ngld 99`, `--n-cpu-moe 17`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Emansec AntiOverthink) | 204,8 B | 262.144 | IQ2_XXS | MIT | Parche LM-Head y vector de control; -23 % tokens de sobre-razonamiento |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | 204,8 B | no disponible | IQ2_XXS | no disponible | Base directa, sin parche anti-overthinking; 3.861 tokens de sobre-razonamiento |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 204,8 B | no disponible | IQ2_XXS / IQ4_NL (Engram) | no disponible | Layout upstream de 6 shards y Engram compartido |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 204,8 B | no disponible | safetensors (original) | no disponible | Modelo original sin cuantizar ni ablacionar |

## Limitaciones y advertencias

- El parche anti-overthinking solo atenua 10 filas de tokens iniciadores de retroceso; no elimina el sobre-razonamiento en todos los casos y su calibracion se hizo sobre un conjunto reducido de prompts.
- El vector de control con escala inferior o igual a -0,014 puede provocar cierres prematuros de la etiqueta think y degradar la calidad del razonamiento.
- La cuantizacion IQ2_XXS (2,0 bpw) introduce perdida de precision frente al modelo original en safetensors; no se han publicado evaluaciones de calidad general (MMLU, HumanEval, GSM8K) para esta variante.
- La ablacion de rechazos (uncensored) elimina salvaguardas de alineacion: el modelo puede generar contenido que las versiones alineadas rechazarian, con los riesgos legales y eticos que ello conlleva en produccion.
- No hay informacion sobre sesgos conocidos, composicion del dataset ni idiomas soportados; el comportamiento multilingue no esta documentado.
- Requiere llama.cpp b11870 o superior y una GPU de gran capacidad (96 GB validados); no es desplegable en GPUs consumer convencionales.
- El repositorio depende de un shard Engram externo (110 GB) alojado en ISTA-DASLab, lo que anade una dependencia de descarga y disponibilidad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la calidad de las cuantizaciones derivadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/DeepSeek-V4.1-Flash-1017-Uncensored-AntiOverthink-GSQ-RCO-GGUF
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original (deepseek-ai): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Borrador DSpark para Code-Turbo (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
