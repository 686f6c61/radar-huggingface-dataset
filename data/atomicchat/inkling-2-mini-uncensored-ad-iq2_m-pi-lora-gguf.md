# AtomicChat/Inkling-2-Mini-Uncensored-AD-IQ2_M-Pi-LoRA-GGUF

## Resumen

Inkling 2 Mini Uncensored · Pi LoRA es una distribucion cuantizada en GGUF del modelo Inkling 2 Mini Uncensored, publicada por AtomicChat. El repositorio combina un fichero de pesos base en cuantizacion AD-IQ2_M (8,67 GB) con un adaptador LoRA en FP16 de 40,12 MB disenado para el agente de programacion Pi. El objetivo es ejecutar localmente un modelo de ~20.000 millones de parametros en llama.cpp con soporte de razonamiento y reparacion de codigo en un flujo de agente.

La relevancia de esta ficha radica en que el autor publica una evaluacion empirica sobre SWE-bench Verified con el validador oficial, incluyendo comparaciones pareadas entre el modelo base sin adaptador y el modelo con LoRA. El modelo base procede de la familia Inkling 2 Mini Uncensored de AtomicChat, una variante sin censura del modelo original, y el adaptador se entrena sobre el dataset SWE-bench/SWE-bench_Verified.

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, composicion del dataset de preentrenamiento, proceso de alineamiento) ni los idiomas soportados. Los datos tecnicos verificables se limitan a la cuantizacion, el tamano de los ficheros, la receta de ejecucion y los resultados de evaluacion publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling 2 Mini Uncensored, detalles no publicados en la informacion disponible) |
| Parametros totales | 20.054.016 (dato de safetensors del repositorio; ver nota) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama-server); 16.384 tokens en la evaluacion standalone |
| Tipos de cuantizacion | AD-IQ2_M (8,67 GB); adaptadores LoRA en F16 (40,12 MB y 13,38 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF F16 |
| Tamano del repo | 8,7 GB |
| Libreria | llama.cpp (build b12844 en la receta) |
| Modelo base | AtomicChat/Inkling-2-Mini-Uncensored-GGUF |
| Dataset de entrenamiento del adaptador | SWE-bench/SWE-bench_Verified |

Nota sobre parametros: el valor de 20.054.016 procede de los metadatos de safetensors del repositorio y resulta incoherente con un fichero GGUF de 8,67 GB en cuantizacion IQ2_M, que corresponde tipicamente a modelos del orden de decenas de miles de millones de parametros. Se reporta el dato tal como aparece en la informacion proporcionada, sin inferir una cifra alternativa.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Inkling 2 Mini Uncensored: la model card no describe el tipo de transformer, el numero de capas, la dimension oculta, la atencion (completa, lineal o hibrida) ni si emplea mezcla de expertos. Tampoco se detalla el volumen de tokens de preentrenamiento, la composicion del corpus ni si hubo fases de RLHF, DPO u otro alineamiento. La unica informacion de entrenamiento disponible corresponde al adaptador LoRA: se entrena sobre el dataset SWE-bench/SWE-bench_Verified, orientado a tareas de reparacion de codigo Python, y se distribuye en dos variantes, una integrada en el flujo del agente Pi y otra independiente (Atomic-SWE-Pi-F16.gguf) que se carga a escala 0,5.

La innovacion practica del repositorio es la receta de despliegue: llama-server con `--jinja`, `--reasoning-effort none` y `--chat-template-kwargs '{"reasoning_effort":"none"}'`, pensada para desactivar el modo de razonamiento explicito durante la ejecucion del agente y reducir latencia. La configuracion de referencia usa `-ngl 99` (todas las capas en GPU), `-np 1`, contexto de 32.768 tokens, temperatura 0,4 y top-p 1. El adaptador Pi se carga a escala 1,0 y el adaptador Atomic SWE a escala 0,5.

## Capacidades

- Generacion de texto y razonamiento en modo agente, con soporte de un parametro de esfuerzo de razonamiento (`reasoning_effort`) que puede desactivarse.
- Reparacion de codigo y resolucion de issues de Python, evaluada sobre SWE-bench Verified con el validador oficial.
- Integracion con el agente de programacion Pi mediante una API compatible con OpenAI (`/v1`, `openai-completions`), con ventana de contexto declarada de 32.768 tokens y maximo de 3.072 tokens por respuesta.
- Carga de adaptadores LoRA en tiempo de ejecucion con llama.cpp, lo que permite intercambiar el comportamiento del modelo sin recargar los pesos base.
- Variante sin censura (uncensored) del modelo base, segun la denominacion del autor.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no disponible.

## Casos de uso

- Reparacion automatica de issues en repositorios Python: el modelo, con el adaptador Pi, recibe el enunciado de un issue y el contexto del repositorio y genera un parche que se valida con el runner oficial de SWE-bench. Los resultados publicados (41,2% en tareas held-out con tres semillas) lo sitúan como opcion para triaje automatizado de bugs en integracion continua.
- Agente de codigo local en estaciones de trabajo: con 8,67 GB de pesos en IQ2_M y todas las capas en GPU, se puede ejecutar en una unica GPU de consumo y conectar a un agente CLI mediante la API compatible con OpenAI, sin enviar codigo a servicios externos.
- Sustitucion de modelos propietarios en pipelines de CI/CD: el servidor llama.cpp expone `/v1` y admite scripts de evaluacion automatizados; el limite de 240-300 segundos por tarea observado en la evaluacion sirve como referencia de timeout para jobs de reparacion.
- Prototipado de agentes con adaptadores intercambiables: la carga de LoRA a escala configurable permite comparar el comportamiento base frente al afinado sobre el mismo checkpoint, util para experimentos de investigacion sobre ajuste de agentes.
- Entornos con requisitos de privacidad o sin conectividad: al ser un despliegue local en llama.cpp con licencia Apache 2.0, encaja en escenarios donde no se permite el envio de codigo a la nube.
- Evaluacion y benchmarking de modelos de codigo: la receta publicada (semillas, limite de tiempo, contexto y validador) permite reproducir las comparaciones pareadas entre base y LoRA para validar mejoras antes de desplegar un adaptador en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a SWE-bench Verified con el validador oficial, ejecutados con Pi 0.85.1.

Adaptador Pi combinado (AD-IQ2_M + Pi LoRA, limite de 240 s por tarea):

| Muestra | Semilla | Resueltas / intentos validos |
|---|---:|---:|
| Seis tareas usadas para seleccionar el adaptador | 3407 | 5/6 |
| Tareas held-out | 3407 | 7/17 |
| Tareas held-out | 5801 | 8/17 |
| Tareas held-out | 9143 | 6/17 |
| Total held-out | Tres semillas | 21/51 (41,2%) |

El modelo base sin adaptar resolvio 7/17 en la semilla 3407, su unica semilla medida.

Adaptador Atomic SWE independiente (escala 0,5, contexto 16.384, 300 s por tarea, hasta 1.536 tokens por respuesta, 12 issues held-out):

| Semilla | Base AD-IQ2_M | Base + LoRA Atomic SWE |
|---:|---:|---:|
| 3407 | 0/12 | 5/12 |
| 5801 | 3/12 | 6/12 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB para los pesos en AD-IQ2_M, mas overhead de contexto y cache KV. Con contexto de 32.768 tokens y `-ngl 99`, se recomienda reservar al menos 12-16 GB de VRAM; el dato exacto no esta publicado.
- GPU recomendadas: no especificadas por el autor. Por el tamano del fichero, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) permiten cargar el modelo completo en GPU con contexto amplio; una GPU de 12 GB puede requerir reducir contexto o descargar capas a CPU.
- Cabe en GPU de consumo: si, segun el tamano del fichero (8,67 GB), en tarjetas de 12 GB o superiores con margen variable segun contexto.
- Opciones de despliegue: llama.cpp (build b12844 en la receta), mediante `llama-server` con soporte de LoRA (`--lora`), plantilla Jinja (`--jinja`) y API compatible con OpenAI. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no publicados. La evaluacion usa un limite de 240 s por tarea (adaptador Pi) y 300 s por tarea (adaptador Atomic SWE), lo que da una cota superior de tiempo por issue en el hardware del autor, no especificado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card solo permite la comparacion interna entre el modelo base y sus adaptadores LoRA sobre SWE-bench Verified (ver seccion anterior).

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored AD-IQ2_M (base) | no disponible (20.054.016 segun metadatos) | 32.768 | 7/17 (semilla 3407) | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini Uncensored AD-IQ2_M + Pi LoRA | idem | 32.768 | 21/51 (41,2%) | Apache 2.0 | GGUF + LoRA en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del adaptador; al ser una variante "uncensored", cabe esperar una menor mitigacion de contenido sensible, sin datos publicados que lo cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En tareas de reparacion de codigo, los parches generados deben validarse siempre con tests, como hace el propio flujo de SWE-bench.
- La evaluacion se limita a issues de Python de SWE-bench Verified y a un maximo de 51 intentos held-out; el rendimiento en otros lenguajes o dominios no esta medido.
- El resultado de 41,2% en held-out (21/51) incluye una tarea con resultado ambiguo del validador en cada semilla, lo que reduce la muestra puntuable a 17 tareas por semilla.
- El adaptador Pi se ha seleccionado sobre seis tareas concretas; existe riesgo de sobreajuste a esas tareas, aunque la evaluacion held-out con tres semillas mitiga parcialmente esta preocupacion.
- La receta desactiva el razonamiento explicito (`reasoning_effort: none`); el rendimiento con razonamiento activado no esta documentado.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del ingles sin evaluacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales sobre el contenido generado ni sobre el modelo base; conviene revisar la licencia del repositorio base Inkling-2-Mini-Uncensored-GGUF.
- La incoherencia entre el recuento de parametros de safetensors (20.054.016) y el tamano del GGUF (8,67 GB) impide confirmar el tamano real del modelo; verificar antes de planificar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-AD-IQ2_M-Pi-LoRA-GGUF
- Modelo base en GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Dataset de evaluacion: https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified
- Informe de evaluacion (referenciado en la model card): `./evaluation/REPORT.md`
- Resultados pareados del adaptador independiente: `./evaluation/standalone-seed-results.md`
- Procedencia y receta de mezcla de adaptadores: `./recipe/PROVENANCE.md`
- Checksums: `./SHA256SUMS`
