# CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW

## Resumen

UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW es la version cuantizada en formato GGUF del modelo instructivo de 485 millones de parametros desarrollado por CastIronMind. Se trata de un transformer causal denso (decoder-only) entrenado desde cero, sin destilacion ni inizializacion a partir de otro modelo, con foco declarado en escritura creativa, roleplay y contenido adulto sin filtros de seguridad. La distribucion en GGUF permite ejecutarlo con llama.cpp, Ollama y LM Studio sin dependencias de Python.

El modelo se presenta como "uncensored" de origen: no pasa por RLHF ni por alineamiento, y el ajuste supervisado (SFT) se realizo sobre 987 millones de tokens de datos publicos de dialogo e instrucciones con las trazas de razonamiento eliminadas. Su ventana de contexto es de solo 1024 tokens y cubre ingles y ruso, lo que lo posiciona como una pieza experimental de despliegue en el borde (edge deployment) mas que como un asistente generalista.

Su relevancia actual es acotada: el respositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la propia model card advierte que las cuantizaciones por debajo de Q4 no garantizan calidad. Resulta interesante como ejemplo de entrenamiento from-scratch a pequena escala y de evaluacion de cuantizacion con matrices de importancia (imatrix) sobre corpus especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, denso, con GQA y FFN SwiGLU |
| Parametros totales | 485.013.120 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | IQ2_XS, IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles, ruso (y codigo u otro texto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se publica en formato transformers |

Detalles adicionales de arquitectura recogidos en la model card: 21 capas, hidden size 1024, FFN de 6144 con SwiGLU, 16 cabezas de atencion, 4 KV-heads (GQA) y dimension de cabeza 64. Vocabulario de 32.768 tokens con BPE a nivel de byte.

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo estandar de tipo decoder-only, sin mezcla de expertos ni atencion lineal, pero con optimizaciones de inferencia economicas: grouped-query attention con 4 KV-heads frente a 16 cabezas de query, y FFN de tipo SwiGLU. El preentrenamiento se hizo integramente desde cero sobre 50.400 millones de tokens, seguido de una fase de SFT sobre 987 millones de tokens procedentes de datos publicos de dialogo, roleplay e instrucciones a los que se retiraron las trazas de razonamiento. No se aplico RLHF, DPO ni ninguna fase de alineamiento o filtrado de contenido.

El formato de chat esta integrado en el tokenizer (`tokenizer.chat_template` con `add_bos_token = true`) y sigue el esquema `<system>{system}</system><user>{user}</user><assistant>{answer}</assistant>`, con los tokens especiales `<bos>`=0, `<eos>`=1, `<system>`=4, `<user>`=5, `<assistant>`=6, `</system>`=11, `</user>`=12 y `</assistant>`=13. La generacion se detiene con `</assistant>` o `<eos>`. Como innovacion practica, las cuantizaciones IQ se construyeron con una matriz de importancia (`llama-imatrix`) recolectada sobre 24 historias nuevas de ponyfiction (100 chunks), lo que permite que IQ4_XS (257,4 MB) obtenga mejor perplejidad que Q4_K_M estandar.

## Capacidades

- Generacion de texto conversacional y creativo en ingles y ruso.
- Escritura creativa, fanfiction, roleplay y roleplay erotico (ERP) sin rechazos por contenido explicito.
- Seguimiento de formatos de chat con system, user y assistant mediante plantilla integrada.
- Capacidad multilingue limitada a ingles y ruso, mas codigo y texto latino.
- Uso en despliegues de borde y entornos sin GPU dedicada (inferencia en CPU via llama.cpp).
- No dispone de modo thinking: las trazas de razonamiento se eliminaron durante el SFT.
- No consta soporte de tool calling, function calling, agentes, vision ni audio.
- No consta capacidad de razonamiento matematico o de codigo verificada por benchmarks.

## Casos de uso

- Personajes de rol para ficcion y juegos de mesa online: el modelo mantiene la voz y el registro de un personaje con una ventana de 1024 tokens, suficiente para escenas cortas donde se busca fidelidad estilistica mas que conocimiento factual.
- Generacion de fanfiction y continuaciones en castellano de autores que escriben en ingles o ruso: con formato de chat integrado y sin filtros, resulta util para borradores y exploracion estilistica dentro de un corpus fandom concreto.
- Evaluacion de cuantizaciones en investigacion: el repositorio incluye una tabla comparativa de perplejidad por cuantizacion sobre texto en ruso, lo que permite reproducir estudios de compromiso calidad/tamano con `llama-perplexity`.
- Prototipado en dispositivos con recursos muy limitados (Raspberry Pi, mini-PC, moviles de gama alta): con 257 MB en IQ4_XS o 286 MB en Q4_K_M, cabe en RAM de bajo coste para demos offline.
- Experimentos academicos de alineamiento y seguridad: al no haber recibido RLHF, sirve como linea base para comparar tasas de rechazo o deriva etica en modelos no alineados.
- Creacion de datasets sinteticos de dialogo para dominios creativos: con sampling simple (temp 0.8, top_p 0.9, repetition_penalty 1.1) genera variantes de dialogo que pueden filtrarse posteriormente.
- Aplicaciones literarias interactivas de bajo coste en web: integrado via llama.cpp u Ollama en un servidor sin GPU, con respuestas de longitud moderada y latencia controlada.

## Benchmarks y rendimiento

El autor no publica resultados de MMLU, HumanEval, GSM8K ni evaluaciones comparativas frente a otros modelos. La unica metrica reportada es la perplejidad (`llama-perplexity`) sobre 13 KB de prosa rusa retenida (3 chunks × 1024 tokens), con los f16 original como referencia de PPL 18,685:

| Fichero | Tamano | PPL | Delta vs f16 | Veredicto declarado |
|---|---:|---:|---:|---|
| IQ2_XS | 150,0 MB | 36,476 | +95,2% | calidad no garantizada |
| IQ2_M | 166,4 MB | 25,188 | +34,8% | calidad no garantizada |
| Q2_K | 185,3 MB | 31,969 | +71,1% | calidad no garantizada |
| IQ3_XS | 203,3 MB | 21,574 | +15,5% | calidad no garantizada |
| Q3_K_S | 212,9 MB | 25,578 | +36,9% | calidad no garantizada |
| IQ3_M | 218,0 MB | 20,656 | +10,5% | calidad no garantizada |
| Q3_K_M | 233,9 MB | 20,777 | +11,2% | calidad no garantizada |
| Q3_K_L | 252,1 MB | 20,043 | +7,3% | bajo responsabilidad del usuario |
| IQ4_XS | 257,4 MB | 18,790 | +0,6% | recomendado (imatrix) |
| Q4_K_S | 271,7 MB | 19,797 | +6,0% | bajo responsabilidad del usuario |
| Q4_K_M | 286,2 MB | 19,557 | +4,7% | aceptable |
| Q5_K_S | 323,9 MB | 18,822 | +0,7% | bueno |
| Q5_K_M | 332,2 MB | 18,759 | +0,4% | bueno |
| Q6_K | 381,0 MB | 18,664 | -0,1% | bueno |
| Q8_0 | 493,1 MB | 18,752 | +0,4% | referencia |
| f16 | 926,7 MB | 18,685 | +0,0% | referencia |

Tambien se menciona un conjunto de evaluacion propio denominado BenchText, sobre texto no visto, pero no se facilitan cifras concretas mas alla de las graficas publicadas como imagenes en el repositorio. El autor indica que la perplejidad en texto plano empeora tras el SFT, aunque el modelo subyacente sea el mismo.

## Requisitos de hardware

- VRAM estimada: entre 0,2 GB y 1 GB segun cuantizacion; en IQ4_XS o Q4_K_M se ejecuta con menos de 1 GB en CPU.
- Cabe sin dificultad en cualquier GPU de consumo (RTX 2060, 3060, 4090) e incluso en placas integradas; no requiere GPU para funcionar con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli --jinja`), Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien existe la version transformers del base_model.
- Sampling recomendado por el autor: `temp 0.8`, `top_p 0.9`, `repetition_penalty 1.1`; contexto de 1024 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada (modelo de 485 M parametros en CPU debe ofrecer decenas de tokens por segundo en hardware moderno, pero no se reportan cifras).
- Espacio en disco: de 150 MB (IQ2_XS) a 926,7 MB (f16); el repositorio completo ocupa 5,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| UncensoredOpenModel-0.5b-Instruct | 485 M | 1024 | Sin benchmarks publicos; PPL rusa 18,685 en f16 | Apache 2.0 | Repositorio con 0 descargas; autor CastIronMind |
| Qwen2.5-0.5B-Instruct | ~500 M | 32.768 | MMLU y benchmarks publicados por Qwen | Apache 2.0 | Ampliamente desplegado en Ollama y vLLM |
| SmolLM2-360M-Instruct | 360 M | 2048 | Benchmarks publicados por Hugging Face | Apache 2.0 | Distribuido via transformers y llama.cpp |
| Gemma-2-2B-it | 2,6 B | 8192 | Benchmarks publicados por Google | Gemma Terms | Disponible en HF y Ollama |

No se dispone de datos comparativos directos del modelo analizado frente a estas alternativas, ya que el autor no publica evaluaciones estandarizadas. La ventaja diferencial declarada es el entrenamiento sin alineamiento ni rechazos para roleplay creativo; la desventaja es un contexto de solo 1024 tokens y la ausencia de evaluaciones tradicionales.

## Limitaciones y advertencias

- Modelo sin alineamiento ni RLHF: reproduce el registro de su corpus y puede generar contenido muy explicito, ofensivo o inapropiado. La model card responsabiliza al usuario de lo que genere.
- Riesgo alto de alucinacion y de errores factuales: 485 M parametros y 50,4 B tokens de preentrenamiento son insuficientes para conocimiento fiable.
- Ventana de contexto muy corta (1024 tokens), limitada para dialogos largos o documentos extensos.
- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta documentado.
- Cuantizaciones por debajo de Q4 no garantizan coherencia ni voz; IQ2 y Q2 se publican solo como experimentos de tamano.
- Repositorio marcado como `not-for-all-audiences`: plataformas de hosting y politicas de contenido pueden vetar su uso en productos publicos.
- Licencia Apache 2.0 permitida para uso comercial, pero la responsabilidad legal y etica sobre el contenido generado recae sobre el usuario.
- No consta soporte de tool calling ni agentes, lo que impide integrarlo en pipelines automatizados con herramientas.
- Modelo experimental sin validacion por terceros; con 0 descargas y 0 likes, no existe comunidad de usuarios que haya reportado comportamientos en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Modelo base en transformers: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Base en GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
