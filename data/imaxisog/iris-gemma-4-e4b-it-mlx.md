# ImAXISOG/iris-gemma-4-e4b-it-mlx

## Resumen
Iris Gemma 4 E4B (MLX) es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it de Google, publicado por ImAXISOG para funcionar como el motor de escritura "Best quality" dentro de la aplicacion Iris, una app de correccion gramatical y de tono que se ejecuta en local. El modelo esta especializado en dos tareas concretas: "Fix", que corrige ortografia, gramatica, mayusculas y puntuacion sin alterar el registro ni las formas cortas del texto original, y "Tones", que reescribe un mensaje en tono profesional, amable, mas corto, mas claro o divertido conservando todos los puntos y preguntas del original.

Lee ingles, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en ingles. Se distribuye en formato MLX cuantizado a 4 bits (group size 64) con 4,54 GB de pesos, pensado para Macs con Apple Silicon y 16 GB de memoria o mas, con un pico de 3,6 GB durante la inferencia. Existe una version GGUF equivalente (Q4_K_M, 4,61 GB) para Windows y llama.cpp.

La relevancia del modelo esta en su enfoque de producto: en lugar de un asistente generico, es un modelo de tarea unica optimizado para devolver ediciones minimas y predecibles, con un modo de edicion que devuelve un unico token de confirmacion cuando el borrador no tiene errores y solo las lineas modificadas cuando los tiene. La version actual es la v0.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino con LoRA sobre google/gemma-4-E4B-it |
| Parametros totales | 7.636.276.266 (7,64 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64) en MLX; Q4_K_M en la version GGUF |
| Idiomas soportados | en, hi (entrada tambien en hinglish); salida solo en ingles |
| Licencia | apache-2.0 (version modificada de la licencia Gemma 4, ver enlace) |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 7,64 mil millones de parametros totales, y se ajusta con LoRA. La model card menciona que en la version v0.8.0 se emplea un "weight-space LoRA soup" con pesos 0,55 / 0,45, es decir, una combinacion en el espacio de pesos de dos adaptadores LoRA entrenados por separado. El entrenamiento se realizo sobre datos equilibrados de Fix en modo solo edicion y de datos de tono.

La innovacion tecnica principal es el modo de edicion hibrido "edit-only Fix" combinado con drafting MTP (multi-token prediction) de Gemma 4. En este modo, un borrador limpio devuelve un unico token de confirmacion, lo que reduce la salida en un 94,1% en borradores limpios de varias frases y un 69,2% en borradores limpios de una sola frase. En borradores con errores localizados, el modelo emite solo las lineas de chunk modificadas, con una reduccion del 62,5% en caracteres de salida. El drafter especulativo MTP de Gemma 4 se mantiene activo junto con logit_bias y final_logit_softcapping = 30.0. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Correccion de texto (Fix): ortografia, gramatica, mayusculas y puntuacion, preservando formas cortas, jerga y voz casual del autor.
- Deteccion de texto limpio: devuelve un unico token de confirmacion cuando no hay errores que corregir.
- Edicion localizada: emite solo los fragmentos modificados en lugar de reescribir el texto completo.
- Reescritura por tono: profesional, amable, mas corto, mas claro y divertido, manteniendo todos los puntos, quien hace que y las preguntas como preguntas.
- Comprension de hindi (devanagari) y hinglish, con salida siempre en ingles.
- Generacion de texto conversacional (pipeline text-generation).
- Ejecucion en local sobre Apple Silicon mediante MLX, sin llamadas a servicios externos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Correccion de borradores en una app de escritura: el modelo corrige ortografia y gramatica sin reescribir el estilo del usuario, lo que lo hace adecuado para mensajes informales donde cambiar el registro rompe la intencion del autor.
- Reescritura de correos profesionales: la tarea "Professional" transforma un mensaje rapido en un correo apto para enviar conservando cada punto y pregunta, con un 93% de respuestas "would send" en la prueba ciega del autor.
- Acortado de mensajes largos: el tono "Shorter" condensa el texto manteniendo la informacion esencial, util en chats de soporte o mensajes con limite de caracteres.
- Clarificacion de instrucciones ambiguas: el tono "Clearer" reordena y simplifica frases para que el destinatario entienda la peticion, con un 90% de aceptacion declarada.
- Localizacion de mensajes hinglish a ingles: equipos que trabajan con usuarios que escriben en hindi romanizado pueden normalizar el texto a ingles antes de procesarlo, con un 95% de aceptacion en la tarea Fix declarada.
- Procesamiento por lotes en local: al ejecutarse en MLX sobre un Mac con 16 GB, permite corregir y reescribir textos sin enviar datos a la nube, lo que encaja en flujos con requisitos de privacidad.
- Integracion en editores y clientes de correo: el modo de edicion minima (token de confirmacion o solo lineas modificadas) reduce el coste de generar y de mostrar diferencias en interfaces de revision.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Tarea | Conjunto de prueba | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 90 |
| Professional and Friendly | Iris blind test, Professional and Friendly (100 respuestas) | would send (%) | 93 |
| Shorter and Clearer | Iris blind test, Shorter and Clearer (100 respuestas) | would send (%) | 90 |
| Funny | Iris blind test, Funny (50 respuestas) | would send (%) | 66 |
| Hindi and Hinglish, Fix (into English) | Iris blind test, Hindi and Hinglish, Fix (82 borradores) | accepted (%) | 95 |
| Hindi and Hinglish, tones (into English) | Iris blind test, Hindi and Hinglish, tones (240 respuestas) | would send (%) | 76 |

La model card indica ademas que en Hindi Fix el modelo es aceptado entre el 89% y el 95% de las veces. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 4,54 GB de pesos en MLX 4 bits; pico de 3,6 GB durante la inferencia en MLX segun el autor.
- Version GGUF: 4,61 GB de descarga y aproximadamente 5,5 GB de working set en Windows.
- GPU recomendadas: Apple Silicon (M-series) para la version MLX; en Windows, ejecucion via llama.cpp, principalmente en CPU.
- Cabe en consumer GPU: si, en Macs con 16 GB o mas de memoria unificada. Para Macs de 8 GB el autor recomienda los modelos Iris mas pequenos (Qwen 3.5 2B).
- Opciones de despliegue: MLX en macOS; llama.cpp con el GGUF en Windows y otras plataformas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-gemma-4-e4b-it-mlx | 7,64 mil millones | no disponible | Correccion y tono, en/hi/hinglish | apache-2.0 | MLX y GGUF |
| iris-gemma-4-e2b-it-mlx | no disponible | no disponible | Correccion y tono (version ligera) | no disponible | MLX |
| iris-qwen-3.5-2b-mlx | no disponible | no disponible | Correccion y tono, rapido, 8 GB | no disponible | MLX y GGUF |
| iris-qwen-3.5-0.8b-mlx | no disponible | no disponible | Correccion y tono, minimo consumo | no disponible | MLX y GGUF |

Los tres modelos alternativos pertenecen a la misma familia Iris del mismo autor y estan pensados para equipos con menos memoria. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada, salvo la indicacion de que el E4B supera a los modelos mas pequenos en Hindi Fix.

## Limitaciones y advertencias
- Modelo de tarea unica: no esta entrenado para nada distinto de Fix y reescritura por tono; su uso como asistente general no esta soportado.
- Salida solo en ingles: aunque entiende hindi y hinglish, no genera texto en esos idiomas.
- El tono "Funny" obtiene el peor resultado declarado (66% "would send"), por lo que su fiabilidad es menor que la de los demas tonos.
- Los benchmarks son pruebas internas del autor ("Iris blind test") y no estan verificados de forma independiente.
- Riesgo de alucinacion no documentado explicitamente; en tareas de reescritura existe riesgo de omitir o alterar informacion si el texto de entrada es ambiguo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: apache-2.0, pero descrita como version modificada de la licencia Gemma 4; conviene revisar el enlace de licencia antes de un uso comercial.
- Longitud de contexto no documentada, lo que limita la planificacion de cargas con textos largos.
- Requiere 16 GB de memoria en Mac para el maximo rendimiento; en equipos de 8 GB el autor recomienda otros modelos de la familia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version GGUF: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Version E2B: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Version Qwen 3.5 2B: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Version Qwen 3.5 0.8B: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Coleccion de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
