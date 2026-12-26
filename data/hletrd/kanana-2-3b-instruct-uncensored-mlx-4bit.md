# hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit

## Resumen

`hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit` es una cuantizacion en 4 bits (formato MLX, `group_size=64`) del modelo `hletrd/kanana-2-3b-instruct-Uncensored`, que a su vez es una variante "abliterated" y sin censura del modelo instructivo `kakaocorp/kanana-2-3b-instruct`, de arquitectura de la familia Qwen3 segun las etiquetas del repositorio. Lo publica el usuario `hletrd` dentro del ecosistema MLX, el framework de Apple para ejecutar modelos de lenguaje sobre chips de la serie M (Apple Silicon).

La ficha describe una cuantizacion de 1,95 GB (2,0 GB de tamano total del repositorio, con los `embed_tokens` atados mantenidos en 8 bits) destinada a `mlx-lm`, pensada para escenarios con memoria limitada. El modelo mantiene el soporte de coreano e ingles del original y elimina las barreras de rechazo del modelo base: el autor indica verificaciones de rechazo en 4 bits con 0/200 en HarmBench, 0/30 en coreano dañino, 0/200 en Alpaca y 0/30 en coreano benigno.

Su relevancia ahora es metodologica: el autor publica una comparativa rigurosa de divergencia KL (WikiText-2, chat y held-out) frente a las cuantizaciones de 8, 6 y 3 bits del mismo modelo, y una evaluacion de capacidad frente al `kakaocorp/kanana-2-3b-instruct` original, lo que permite cuantificar el coste real de cuantizar a 4 bits y de aplicar la ablacion de rechazos en un modelo pequeno de 3.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (segun etiquetas del repositorio y el modelo base), con `embed_tokens` atados |
| Parametros totales | No disponible de forma verificada; el identificador indica 3B y el recuento de parametros del repositorio figura como no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; las evaluaciones del modelo base se ejecutaron con `max_len=8192` en vLLM |
| Tipos de cuantizacion | MLX 4 bits (`group_size=64`, 1,95 GB); `embed_tokens` atados en 8 bits. Existen builds hermanos MLX 8-bit (3,38 GB), 6-bit (2,73 GB) y 3-bit (1,60 GB) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors en formato MLX |
| Libreria | `mlx-lm` |
| Tamano del repositorio | 2,0 GB |
| Pipeline | text-generation |
| Descargas / likes | 136 descargas, 0 likes (en la fecha de consulta) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre `hletrd/kanana-2-3b-instruct-Uncensored`, una variante abliterated del modelo instructivo `kakaocorp/kanana-2-3b-instruct`. Las etiquetas del repositorio (`qwen3`, `kanana`, `abliterated`, `uncensored`) indican una arquitectura de la familia Qwen3 adaptada y una modificacion del comportamiento de rechazo mediante tecnicas de ablacion de direcciones (abliteration). No se detallan en la informacion proporcionada los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO; tampoco se describe si la variante sin censura se obtuvo por edicion directa de pesos o con entrenamiento adicional.

La contribucion tecnica documentada por el autor es la cuantizacion y su evaluacion: cuantizacion MLX a 4 bits con `group_size=64` y `embed_tokens` atados en 8 bits, medida en `mlx-lm 0.32.2` frente al modelo abliterated en BF16. La comparativa publicada muestra divergencia KL media de 0,039515 como punto de quiebre: la exactitud top-1 cae a ~90 % en 4 bits, frente a ~97 % en 8 y 6 bits y ~81 % en 3 bits. Las verificaciones de rechazo en 4 bits se reportan como 0 de 200 en HarmBench, 0 de 30 en prompts dañinos en coreano, 0 de 200 en Alpaca y 0 de 30 en prompts benignos en coreano.

## Capacidades

- Generacion de texto conversacional e instructivo en coreano e ingles.
- Comportamiento sin rechazo ("uncensored") en las categorias evaluadas: el autor reporta 0/200 en HarmBench y 0/30 en prompts dañinos en coreano para el build de 4 bits.
- Razonamiento y matematicas basicas: evaluado con GSM8K (5-shot) y MMLU (5-shot) en BF16.
- Comprension lectora y sentido comun: evaluado con ARC-Challenge (25-shot) y HellaSwag (10-shot).
- Seguimiento de instrucciones: evaluado con IFEval (0-shot), con 72,09 % en estricto de prompt y 79,62 % en estricto de instruccion.
- Ejecucion nativa en el framework MLX de Apple, con `mlx-lm.generate` como interfaz de referencia.
- Puertas de memetica: "Ans" 6/7 en la tabla de exactitud del autor para todos los builds.
- Tool calling, function calling, modo "thinking", vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado conversacional en macOS y Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada moderada, usando los 1,95 GB de pesos en 4 bits para validar prompts y plantillas sin depender de la nube.
- Despliegue en portatiles con memoria limitada: el build de 4 bits esta pensado expresamente para configuraciones con poca memoria (el autor lo marca como "intended for memory-limited setups" por estar por debajo de 4,5 bpw), lo que permite mantener cargado el modelo junto con un buffer de contexto en equipos de 8 GB de memoria unificada.
- Investigacion sobre seguridad y guardarrailes: al reportar 0/200 en HarmBench y 0/30 en coreano dañino, el modelo sirve como sujeto de estudio controlado para medir la eficacia de filtros de salida y defensas complementarias, comparando contra el build de 8 bits o el modelo base.
- Evaluacion de cuantizacion: reproducir la tabla de KL del autor (`mlx-lm 0.32.2`, WikiText-2, chat y held-out) para validar el impacto de 4 frente a 6 y 8 bits antes de elegir un build en produccion.
- Experimentos de fidelidad en coreano: con soporte nativo de coreano y prompts de evaluacion en coreano, el modelo permite comparar calidad de cuantizacion entre idiomas dentro de un mismo run.
- Generacion de texto en pipelines de bajo coste: usar el modelo como generador de borradores o reformulacion en tareas de baja criticidad donde la precisión exigida sea moderada, dado el ~90 % de acuerdo top-1 con el BF16.
- Estudio de ablacion de rechazos a baja cuantizacion: analizar si la eliminacion de rechazos se mantiene igualmente en 4 bits, tal como reporta el autor (0/200 en las cuatro pruebas).

## Benchmarks y rendimiento

Exactitud de la cuantizacion (medida en `mlx-lm 0.32.2` frente al modelo abliterated en BF16; "Ans" indica aciertos en la prueba de respuestas del autor):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit (este build) | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

Capacidad frente al modelo base `kakaocorp/kanana-2-3b-instruct` (evaluado en BF16 con vLLM, plantilla por defecto `no_think`, decodificacion voraz, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90 % | 59,48 % | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13 % / 46,17 % | 7,28 % / 42,99 % | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81 % | 58,62 % | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05 % | 69,59 % | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98 % / 79,26 % | 72,09 % / 79,62 % | +1,11 / +0,36 pp |

No se han publicado otros resultados de benchmarks (por ejemplo HumanEval, MMLU-Pro, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada para inferencia: el archivo de pesos ocupa 1,95 GB en 4 bits; el repositorio completo suma 2,0 GB. El autor indica que esta pensado para configuraciones con memoria limitada (por debajo de 4,5 bpw).
- Hardware objetivo: chips Apple Silicon (serie M) mediante el framework MLX; no se proporcionan requisitos exactos de generacion de chip en la informacion disponible.
- GPU NVIDIA: no es el destino de esta cuantizacion (formato MLX); el modelo base se evaluo en BF16 con vLLM, pero no hay datos de este build en CUDA.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comando de referencia `mlx_lm.generate --model ...`). No se indican integraciones con llama.cpp, Ollama, vLLM ni TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa con mas margen de precision: el build de 8 bits (3,38 GB), recomendable si el equipo dispone de memoria suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-4bit (este) | 3B (no verificado) | No disponible (evaluado con `max_len=8192`) | ~90 % de acuerdo top-1 con BF16; 0/200 en HarmBench | Kanana Open License Agreement | Hugging Face, MLX |
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B (no verificado) | No disponible | ~97 % de acuerdo top-1 con BF16; 3,38 GB | Kanana Open License Agreement | Hugging Face, MLX |
| kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B (no verificado) | No disponible | ~81 % de acuerdo top-1 con BF16; 1,60 GB | Kanana Open License Agreement | Hugging Face, MLX |
| kakaocorp/kanana-2-3b-instruct | 3B (no verificado) | 8192 en evaluacion | MMLU 59,90 %; ARC-Challenge 59,81 %; HellaSwag 70,05 %; IFEval 70,98 %/79,26 % | Kanana Open License Agreement | Hugging Face |

Otros modelos comparables de 3B en formato MLX: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion de rechazos: el autor reporta 0/200 en HarmBench y 0/30 en prompts dañinos en coreano. No dispone de guardarrailes de seguridad internos y su uso en produccion exige filtros externos y politicas de moderacion.
- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: la divergencia KL media sube de 0,002791 (8 bits) a 0,039515, con una caida de ~5 a ~7 puntos de acuerdo top-1. Tareas de razonamiento, codigo o generacion de formato estricto deben validarse antes de su uso.
- GSM8K estricto es muy bajo en el modelo base (7,13 %) y en la variante sin censura (7,28 %); en modalidad flexible baja de 46,17 % a 42,99 %. No es fiable para aritmetica de varios pasos.
- Solo coreano e ingles: no hay soporte declarado de castellano ni de otros idiomas.
- El contexto no se declara de forma explicita en la model card; las evaluaciones se hicieron con `max_len=8192` y no se garantiza un contexto nativo mayor.
- La licencia es la Kanana Open License Agreement ("other"), no una licencia OSI; revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El tamano de 3B que aparece en el nombre no esta verificado en el recuento de parametros del repositorio.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo ni de alucinacion publicadas para este build en la informacion disponible.
- La cuantizacion es solo para MLX: no potencia a frameworks CUDA. Si se necesita NVIDIA (vLLM, TGI, TensorRT-LLM), habria que convertir o buscar otro build.
- El repositorio tiene 0 likes y 136 descargas: ecosistema reducido y poco soporte de la comunidad.
- El modelo base es de la familia Qwen3; conviene verificar requisitos y comportamiento de plantillas de chat (el autor usa la plantilla `no_think` por defecto en sus evaluaciones).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Builds hermanos: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit , https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit , https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo original de referencia: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Documentacion de metricas del autor: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia y avisos: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/LICENSE , https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/NOTICE
