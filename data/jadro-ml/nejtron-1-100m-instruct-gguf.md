# Jadro-ML/Nejtron-1-100M-Instruct-GGUF

## Resumen

Nejtron-1-100M-Instruct-GGUF es la version cuantizada en formato GGUF de Nejtron-1-100M-Instruct, un modelo de lenguaje conversacional de 105,4 millones de parametros desarrollado por Jadro ML. El modelo parte de un entrenamiento desde cero sobre TinyStories (cuentos infantiles en ingles) y se afina posteriormente con aproximadamente 20.000 conversaciones sencillas en ingles, lo que lo convierte en un asistente de chat de proposito limitado pero funcional: saluda, responde preguntas basicas, da consejos simples y narra historias cortas.

La relevancia de esta publicacion reside en su caracter didactico y en la amplitud de su catalogo de cuantizaciones: incluye todos los tipos que ofrece llama.cpp, desde F16 (211,1 MB) hasta Q1_0 (19,4 MB), pasando por Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3, IQ2 e IQ1. El autor marca cuatro ficheros como recomendados (F16, Q8_0, Q5_K_M y Q4_K_M) y documenta explicitamente el comportamiento de las variantes mas agresivas, incluidas las que se rompen.

Por su tamano y su licencia Apache-2.0, el modelo es adecuado para entornos con recursos muy restringidos, pruebas de concepto de pipelines de inferencia local, experimentos academicos sobre modelos pequenos y validacion de cuantizaciones extremas. No esta pensado para tareas de razonamiento complejo, codigo o conocimiento del mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla configuracion interna en la informacion disponible) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tabla de ficheros destacados (todos en el repo, tamano del repo: 1,8 GB):

| Fichero | Bits por peso | Tamano | Notas |
|---|---|---|---|
| F16 | 16,0 | 211,1 MB | Recomendado; misma calidad que el original |
| Q8_0 | 8,5 | 112,3 MB | Recomendado; calidad casi identica, mitad de tamano |
| Q6_K | 6,6 | 86,7 MB | |
| Q5_K_M | 5,7 | 75,3 MB | Recomendado; termino medio |
| Q4_K_M | 4,9 | 64,5 MB | Recomendado; opcion 4-bit habitual |
| IQ4_XS | 4,4 | 58,1 MB | |
| IQ3_XXS | 3,2 | 41,9 MB | |
| IQ2_XXS | 2,3 | 30,9 MB | Conversa, empieza a mezclar datos pequenos |
| IQ1_M / IQ1_S | 2,1 / 2,0 | 27,7 / 25,8 MB | Escribe frases pero pierde identidad |
| Q2_0 | 2,5 | 33,3 MB | Roto: ensalada de palabras |
| Q1_0 | 1,5 | 19,4 MB | Roto: repite una palabra |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), solo que se trata de un modelo de 105,4 millones de parametros entrenado desde cero. El entrenamiento se realizo en dos fases: primero sobre TinyStories, un corpus de cuentos infantiles en ingles introducido en el articulo arXiv:2305.07759 de Ronen Eldan y Yuanzhi Li, y despues un ajuste fino supervisado con aproximadamente 20.000 conversaciones sencillas en ingles. Las conversaciones de ajuste se generaron con Qwen3.5-9B (licencia Apache-2.0).

No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: los ficheros cuantizados (excepto F16 y Q8_0, que no usan matriz de importancia) se generaron con una importance matrix calculada sobre 1.500 de las conversaciones de entrenamiento. El autor senala que la tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso reales sean superiores a los que sugiere el nombre del tipo de cuantizacion en un modelo tan pequeno.

La plantilla de chat utiliza las etiquetas `<|user|>`, `<|assistant|>` y `<|end|>` (esta ultima como token de parada). No existe prompt de sistema y el modelo no anade el token `<s>` al inicio del prompt, que es como fue entrenado.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, preguntas simples, consejos basicos y narracion de historias cortas.
- Chat multi-turno sencillo con formato de plantilla especifico (`<|user|>...<|end|><|assistant|>`).
- Parada controlada mediante el token `<|end|>` al final de cada respuesta.
- Compatibilidad con `--jinja` en llama.cpp para aplicar la plantilla de chat automaticamente.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no se mencionan otros idiomas.

## Casos de uso

- Pruebas de concepto de inferencia local en equipos muy modestos: con 25-65 MB en cuantizaciones Q4/IQ, el modelo cabe en cualquier CPU y en GPUs integradas, lo que permite validar pipelines de llama.cpp sin depender de hardware dedicado.
- Educacion y docencia sobre cuantizacion: el catalogo completo de tipos GGUF (de F16 a Q1_0) con notas del autor sobre que se rompe y por que lo convierte en un caso practico para ensenar el efecto de la cuantizacion en modelos pequenos.
- Chatbot de juguete para demos interactivas: integrado via `llama-server` con API estilo OpenAI, sirve para mostrar el flujo completo de un asistente conversacional en talleres y presentaciones.
- Generacion de cuentos cortos infantiles en ingles: el ajuste sobre TinyStories le permite producir narraciones breves coherentes dentro de su vocabulario limitado.
- Evaluacion comparativa de cuantizaciones: los cuatro ficheros recomendados (F16, Q8_0, Q5_K_M, Q4_K_M) permiten medir la degradacion de calidad frente al modelo original en un caso controlado.
- Pruebas de integracion en aplicaciones basadas en llama.cpp (LM Studio, Ollama y similares): el modelo actua como sujeto de prueba ligero para validar cargas de GGUF, plantillas Jinja y flujos de chat antes de pasar a modelos mayores.
- Experimentos academicos sobre modelos de lenguaje de escala reducida: util como linea base en estudios sobre scaling laws, destilacion o ajuste fino con datasets pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 MB (Q1_0) y 211 MB (F16) de pesos; con overhead de contexto y runtime, el consumo total es inferior a 1 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU sola; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, iGPU) y en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-1-100M-Instruct-GGUF | 105,4 M | no disponible | en | Apache-2.0 | GGUF (30 cuantizaciones) | Entrenado sobre TinyStories + 20k chats |
| TinyStories (modelos de referencia) | ~1-33 M | no disponible | en | CDLA-Sharing-1.0 (datos) | no disponible | Corpus base del entrenamiento; modelos de generacion de cuentos |
| SmolLM-135M-Instruct | 135 M | no disponible | en | Apache-2.0 | safetensors, GGUF | Alternativa mas capaz de tamano similar; no verificado en la informacion disponible |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible | multilingue | Apache-2.0 | safetensors, GGUF | Mayor capacidad general; no verificado en la informacion disponible |

Las filas de SmolLM y Qwen2.5 se incluyen como referencia de categoria; sus datos no proceden de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Capacidad muy limitada: entrenado sobre cuentos infantiles y 20.000 chats sencillos, no es fiable para conocimiento del mundo, matematicas, codigo ni razonamiento complejo.
- Riesgo alto de alucinacion y de perdida de coherencia fuera de su dominio de entrenamiento.
- Solo ingles; no hay soporte multilingue documentado.
- No dispone de prompt de sistema ni de soporte de tool calling, agentes o razonamiento multi-paso.
- Las cuantizaciones extremas presentan degradacion severa: IQ2_XXS mezcla datos pequenos, IQ1_M e IQ1_S pierden la identidad ("I am the Mosk Cloud"), Q2_0 produce ensalada de palabras y Q1_0 repite una palabra. Solo se recomiendan F16, Q8_0, Q5_K_M y Q4_K_M.
- El modelo no anade el token `<s>` al inicio del prompt; si se construyen prompts manualmente hay que respetar el formato `<|user|>...<|end|><|assistant|>`.
- La licencia Apache-2.0 permite uso comercial, pero el corpus TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- No se han publicado benchmarks que permitan cuantificar su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Articulo TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
