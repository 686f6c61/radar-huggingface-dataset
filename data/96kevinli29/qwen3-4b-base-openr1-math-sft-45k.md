# 96kevinli29/Qwen3-4B-Base-OpenR1-Math-SFT-45k

## Resumen

Qwen3-4B-Base-OpenR1-Math-SFT-45k es un ajuste fino supervisado (SFT) de Qwen3-4B-Base, el modelo base de 4 000 millones de parametros de la familia Qwen3 de Alibaba. Lo publica el usuario 96kevinli29 junto con la Sea-Fill Community, y su proposito es inducir razonamiento matematico de cadena larga: el modelo genera un bloque de etiquetas think extenso antes de emitir una respuesta final en formato boxed.

El entrenamiento consiste en tres epocas de ajuste fino de parametros completos sobre un subconjunto de 45 000 filas del dataset OpenR1-Math-220k. Este checkpoint concreto corresponde a la epoca 3; el autor recomienda para uso general la epoca 2, publicada por separado como Qwen3-4B-SFT-Math. La relevancia de esta publicacion es de investigacion: permite reproducir el barrido de epocas y estudiar como evoluciona un modelo preentrenado cuando se le somete a mas pasadas de SFT sobre datos de matematicas.

No hay etapa de RL ni de preferencias: es un checkpoint puramente SFT, sin alineamiento conversacional general, y esta pensado como material de investigacion, no como asistente de produccion. El modelo conserva la arquitectura transformer causal densa de Qwen3-4B-Base, con 4 411 424 256 parametros reales segun los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), decoder-only |
| Parametros totales | 4 411 424 256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en bf16/fp32 es cuantizable con herramientas estandar (GGUF, AWQ, GPTQ), pero el autor no publica variantes |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen3-4B-Base, un transformer decoder-only denso de aproximadamente 4 400 millones de parametros. Sobre el se aplica un ajuste fino de parametros completos (full-parameter SFT) con FSDP, usando el framework verl y el codigo propio del autor (base-model-sft-verl), ejecutado en el supercomputador MeluXina de LuxProvide. El dataset es un subconjunto de 45 000 filas de OpenR1-Math-220k, con trayectorias de razonamiento matematico largo y respuesta final en caja.

El objetivo de entrenamiento es puramente de imitacion supervisada: el modelo aprende a producir cadenas de razonamiento largas delimitadas por etiquetas think seguidas de la respuesta. No hay RLHF, DPO ni verificador de recompensas, lo que limita la robustez frente a problemas fuera de distribucion. La innovacion tecnica es escasa por diseno: se trata de un experimento controlado de barrido de epocas (1, 2 y 3) sobre el mismo corpus, para medir si mas SFT mejora o degrada el pass@1 en problemas de competicion.

## Capacidades

- Generacion de razonamiento matematico de cadena larga con etiquetas think y respuesta final en formato boxed.
- Resolucion de problemas de competicion (AIME, AMC) mediante decodificacion con muchas muestras y seleccion por pass@1.
- Generacion de texto condicionada por plantilla de chat Qwen; las respuestas terminan en el token `<|im_end|>` (151645).
- No dispone de tool calling ni function calling entrenados de forma explicita.
- No dispone de capacidades de agente ni de razonamiento multi-paso con herramientas.
- Multilingue limitado: la model card declara unicamente ingles.
- Sin vision, audio ni modo thinking conmutable; el razonamiento va embebido en la respuesta.

## Casos de uso

- Reproduccion de experimentos de SFT: sirve para repetir el barrido de epocas del autor y comparar el checkpoint 3 con el 2 sobre el mismo conjunto de 100 problemas (30 AIME-2025, 30 AIME-2026, 40 AMC-2023) con 16 muestras por problema.
- Investigacion sobre sobreajuste en SFT: al ser la tercera epoca sobre 45 000 filas, permite estudiar la relacion entre perdida de entrenamiento y pass@1 real en matematicas.
- Generacion de datos sinteticos de razonamiento: se pueden muestrear cadenas largas para destilar o aumentar corpus de matematicas, filtrando despues por correccion de la respuesta final.
- Punto de partida para RL posterior: el checkpoint es un warm-start razonable para pipelines de GRPO o PPO con verificador simbolico, ya que parte de un formato de respuesta consistente.
- Evaluacion de tecnicas de decodificacion: con `max_new_tokens` alto y muestreo multiple, permite comparar estrategias de seleccion (mayoria, verificador) sobre problemas de competicion.
- Docencia e investigacion academica: como modelo de 4B con licencia Apache 2.0, se puede desplegar en un laboratorio para analizar como un modelo pequeno distribuye su presupuesto de tokens entre razonamiento y respuesta.

## Benchmarks y rendimiento

Los unicos datos publicados son el barrido de epocas reportado en la model card del checkpoint hermano (Qwen3-4B-SFT-Math), sobre 100 problemas de competicion con 16 muestras cada uno:

| Checkpoint | Epoca | pass@1 |
|---|---|---|
| Qwen3-4B-SFT-Math | 1 | 37,0 % |
| Qwen3-4B-SFT-Math | 2 | 38,9 % |
| Este modelo | 3 | 37,3 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras suites en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 9 GB solo para pesos, mas KV cache y activaciones; en la practica 12-16 GB para contextos moderados.
- VRAM en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, unos 3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con alto throughput y contextos largos; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en tarjetas de 8-12 GB.
- Despliegue: transformers, text-generation-inference (tag `text-generation-inference` en el repo), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un denso de 4B, el throughput esperado es alto en A100/H100, pero depende de la longitud de las cadenas de razonamiento, que pueden consumir miles de tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base-OpenR1-Math-SFT-45k (este) | 4,41 B | no disponible | SFT matematico, epoca 3 | Apache 2.0 | Hugging Face, 115 descargas |
| Qwen3-4B-SFT-Math (epoca 2, mismo autor) | 4,41 B | no disponible | SFT matematico, epoca 2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,41 B | no disponible | Modelo base sin SFT | Apache 2.0 | Hugging Face (oficial) |
| OpenR1-Math-220k (dataset) | no aplica | no aplica | Corpus de razonamiento matematico | segun dataset | Hugging Face |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo matematicas: el SFT se limita a un corpus matematico y no incluye etapa de RL; no es un asistente general.
- Riesgo de alucinacion alto fuera de matematicas y en problemas muy alejados de la distribucion de AIME/AMC.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Sin alineamiento de seguridad: al no haber RLHF ni DPO, puede producir contenido no filtrado.
- La epoca 3 rinde peor que la 2 en el barrido publicado (37,3 % frente a 38,9 %), lo que sugiere sobreajuste; para uso practico el autor recomienda la epoca 2.
- Contexto maximo no documentado en esta ficha; conviene consultar la model card de Qwen3-4B-Base antes de desplegar con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como checkpoint de investigacion y sin garantias de calidad en produccion.
- Requiere `max_new_tokens` elevado para problemas dificiles, lo que incrementa coste y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Base-OpenR1-Math-SFT-45k
- Checkpoint recomendado (epoca 2): https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Codigo de entrenamiento del autor: https://github.com/96kevinli29/base-model-sft-verl
- Framework verl: https://github.com/volcengine/verl
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
