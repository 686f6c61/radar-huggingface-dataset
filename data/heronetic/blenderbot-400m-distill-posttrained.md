# Heronetic/blenderbot-400m-distill-posttrained

## Resumen

`blenderbot-400m-distill-posttrained` es un modelo conversacional de 364,8 millones de parametros publicado por Heronetic como continuacion del `facebook/blenderbot-400M-distill` de 2020. El autor lo sometio a un reentrenamiento adicional con el optimizador MuonEq-R sobre 6.000 documentos del conjunto DCLM-X y, despues, a un ajuste fino supervisado con 16.255 ejemplos de `Heronetic/TinyGeneralChat-ctx128-16k`, con el objetivo declarado de medir cuanto se puede mejorar una arquitectura heredada de la epoca de GPT-3 aplicando tecnicas de entrenamiento de 2026.

El modelo conserva intacta la arquitectura BlenderBot-1: un transformer encoder-decoder con 2 capas de encoder, 12 de decoder, dimension oculta de 1.280 y 32 cabezas de atencion. La consecuencia practica mas importante es que mantiene embeddings posicionales absolutos aprendidos y una longitud de contexto maxima de solo 128 tokens, tanto en encoder como en decoder. El vocabulario es reducido (8.008 tokens) y el unico idioma soportado es el ingles.

Su relevancia es mas experimental que productiva: sirve como referencia de hasta donde llega un modelo pequeno y de arquitectura antigua con datos y optimizadores modernos, y como banco de pruebas para tecnicas de post-entrenamiento en modelos por debajo de 500 millones de parametros que caben en cualquier GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BlenderBot-1) |
| Parametros totales | 364.802.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (encoder y decoder) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 2 capas de encoder, 12 capas de decoder, hidden size de 1.280, feed-forward de 5.120, 32 cabezas de atencion, activacion GELU, normalizacion pre-norm, embeddings posicionales absolutos aprendidos y vocabulario de 8.008 tokens.

## Arquitectura y entrenamiento

El modelo parte de `facebook/blenderbot-400M-distill`, un transformer encoder-decoder publicado en 2020. No se han modificado las dimensiones ni el esquema de atencion: el encoder tiene solo 2 capas y el decoder 12, una asimetria tipica de los modelos seq2seq de la epoca. Al usar embeddings posicionales absolutos aprendidos, el contexto queda fijado en 128 tokens y no puede extenderse sin reentrenar los embeddings.

El post-entrenamiento se realizo en dos fases segun la model card: primero un preentrenamiento adicional con el optimizador MuonEq-R sobre 6.000 documentos del dataset `AxiomicLabs/DCLM-X`, y despues un ajuste fino supervisado sobre 16.255 ejemplos de `Heronetic/TinyGeneralChat-ctx128-16k`. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor advierte que los datos de ajuste fino incluyen filas de entrenamiento de HellaSwag y ARC, por lo que las puntuaciones en esos benchmarks no son comparaciones limpias.

El comportamiento del modelo se controla mediante el system prompt: la model card documenta cuatro modos (Normal sin prompt, Assistant, Guppy y Simple chat) entrenados con seis reformulaciones de cada prompt, ademas de formatos de tarea para aritmetica de una y dos cifras, eleccion multiple y clasificacion de sentimiento.

## Capacidades

- Generacion de texto conversacional en ingles para charla cotidiana de uno o dos turnos.
- Modos controlados por system prompt: asistente conciso, charla simple y un modo de rol ("Guppy", un pez de acuario).
- Aritmetica basica de una y dos cifras cuando se le pide responder solo con el numero.
- Respuesta a preguntas de eleccion multiple devolviendo el texto de la opcion (no la letra).
- Clasificacion de sentimiento (positivo/negativo) y generacion de texto con sentimiento especificado.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Multilingue: solo ingles.

## Casos de uso

- Prototipado de chatbots de charla trivial en ingles: el modelo mantiene conversaciones de dos turnos coherentes sobre temas cotidianos (comida, aficiones) con respuestas naturales, suficiente para demos y pruebas de interfaz conversacional.
- Banco de pruebas de tecnicas de post-entrenamiento: investigadores que quieran validar optimizadores como MuonEq-R o pipelines de ajuste fino en modelos de menos de 500 millones de parametros pueden reproducir el flujo completo sobre esta base.
- Evaluacion de modelos pequenos en el Open SLM Leaderboard: el modelo esta disenado para el indice de inteligencia de esa competicion (HellaSwag, ARC, PIQA), por lo que sirve como punto de referencia de un modelo legacy reentrenado.
- Clasificacion de sentimiento en textos cortos: con el formato de prompt documentado (opciones A/B) puede etiquetar frases breves en ingles como parte de un pipeline de analisis de opiniones, siempre que el texto quepa en 128 tokens.
- Generacion de respuestas con tono controlado: el modo de sentimiento permite producir frases positivas o negativas de forma dirigida, util para aumento de datos sinteticos en tareas de analisis de sentimiento.
- Ejercicios aritmeticos simples como componente educativo: resuelve sumas y restas de una y dos cifras devolviendo solo el resultado, aprovechable en demos de evaluacion de modelos pequenos.
- Personajes de rol en juegos o experiencias interactivas: el modo Guppy demuestra que el system prompt puede fijar una personalidad concreta, aplicable a NPCs sencillos en ingles.

## Benchmarks y rendimiento

Evaluacion zero-shot con LM-eval (`acc_norm`). Para las preguntas que no caben en el contexto de 128 tokens se eligio una respuesta aleatoria.

| Benchmark | Puntuacion | Baseline aleatorio | Normalizado por azar | Preguntas que no caben |
|---|---:|---:|---:|---:|
| HellaSwag | 30,61 | 25,00 | 7,48 | 2 de 10.042 |
| ARC-Easy | 33,08 | 25,00 | no disponible | 9 de 2.376 |
| ARC-Challenge | 24,40 | 25,00 | no disponible | 7 de 1.172 |
| ARC (media) | 28,74 | 25,00 | 4,99 | no disponible |
| PIQA | 56,75 | 50,00 | 13,49 | 35 de 1.838 |
| Intelligence Index (sin ArithMark-4) | no disponible | no disponible | 8,65 | no disponible |

La columna normalizada reescala cada puntuacion de modo que el azar vale 0 y el maximo 100. El Intelligence Index sigue la formula del Open SLM Leaderboard, promediando HellaSwag, ARC y PIQA; ArithMark-4 es un benchmark reservado que no se ejecuto. Como se indica en la model card, los datos de ajuste fino contienen filas de entrenamiento de HellaSwag y ARC, por lo que esas cifras estan contaminadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,73 GB en FP16 (364,8 millones de parametros) y unos 0,37 GB en int8; el tamano del repositorio en el Hub es de 1,5 GB, que incluye pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en tarjetas de consumo como GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, y la inferencia en CPU es viable para cargas de baja concurrencia.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportar a ONNX o cuantizar a GGUF para llama.cpp; vLLM y TGI no estan verificados en la informacion disponible para esta arquitectura seq2seq.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---:|---|---|---|
| Heronetic/blenderbot-400m-distill-posttrained | 364,8 M | 128 tokens | Apache 2.0 | en | Post-entrenado en 2026 sobre base de 2020; Intelligence Index 8,65 |
| facebook/blenderbot-400M-distill | ~400 M | 128 tokens | Apache 2.0 | en | Modelo base original de 2020, sin post-entrenamiento moderno |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Contexto de 128 tokens: cualquier pregunta o documento mas largo se trunca o no cabe; en los benchmarks se tuvieron que descartar preguntas (hasta 35 en PIQA).
- Solo ingles: no soporta castellano ni otros idiomas.
- Alucinaciones y coherencia: la model card muestra respuestas con palabras inventadas ("human-distribbed AI", "human-threated AI"), frases cortadas a mitad y dos nombres distintos en una misma respuesta sobre su identidad.
- Sin identidad fija: al preguntarle quien es, el modelo inventa nombres; no debe usarse como asistente con personalidad estable sin control por system prompt.
- Contaminacion de benchmarks: los datos de ajuste fino incluyen filas de entrenamiento de HellaSwag y ARC, por lo que sus puntuaciones no son comparables limpiamente con otros modelos.
- Rendimiento bajo en razonamiento: ARC-Challenge (24,40) esta por debajo del baseline aleatorio de 25,00, lo que indica que no es fiable en preguntas de conocimiento complejo.
- Aritmetica limitada: solo se entreno para operaciones de una y dos cifras con formato especifico.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Meta o Facebook.
- Vocabulario reducido (8.008 tokens): puede penalizar la calidad en dominios tecnicos o con terminologia especializada.
- Uso en produccion: no recomendado para tareas criticas por su tamano, contexto y calidad de generacion; su interes es experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Heronetic/blenderbot-400m-distill-posttrained
- Modelo base: https://huggingface.co/facebook/blenderbot-400M-distill
- Dataset de preentrenamiento: https://huggingface.co/datasets/AxiomicLabs/DCLM-X
- Dataset de ajuste fino: https://huggingface.co/datasets/Heronetic/TinyGeneralChat-ctx128-16k
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper referenciado (arXiv 2603.28254): no disponible como enlace directo en la informacion proporcionada
