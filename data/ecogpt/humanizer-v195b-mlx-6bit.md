# ecogpt/humanizer-v195b-MLX-6bit

## Resumen

EcoGPT Humanizer v195b (MLX 6-bit) es un ajuste fino de tipo "humanizer" de un solo paso (one-shot) derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer y EcoGPT. Su proposito es reescribir borradores de texto para que suenen a escritura humana natural, manteniendo intactos hechos, nombres propios, cifras, citas, URLs y estructura de parrafos, y sin anadir informacion nueva.

El modelo es denso, con 122.600 millones de parametros (122,6B totales y activos), y se distribuye en formato MLX con cuantizacion afina de 6 bits (`group_size=64`, aproximadamente 101 GiB), pensado para ejecutarse en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 99,6 GB.

Su relevancia radica en que aborda una tarea muy concreta y dificil de controlar: reducir las senales de texto generado por IA sin alterar el contenido factual, algo que se evalua con detectores como GPTZero y DualDet-v3. La licencia heredada de Mistral (MRL-0.1) restringe el uso a investigacion y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B |
| Parametros activos | No aplica (modelo denso: 122,6B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit afina (group_size=64); la familia incluye BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL (Mistral AI Research License, MRL-0.1), uso no comercial / investigacion |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros, y se ha sometido a un ajuste fino especifico para la tarea de humanizacion de texto en un solo paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion practica del checkpoint es la cuantizacion MLX 6-bit afina con `group_size=64`, que reduce el peso a unos 101 GiB para ejecucion local en Apple Silicon. El autor publica parametros de decodificacion "certificados" (temperatura 1,02, top_p 0,96, min_p 0,020, presence_penalty 0,09 y tokens de parada `[INST]` y `</s>`) y un prompt de sistema fijo en delimitadores `[INST]` que instruye a preservar literalmente hechos, cifras, citas, URLs y encabezados.

## Capacidades

- Generacion de texto orientada a reescritura (humanizacion) de borradores en un solo paso.
- Preservacion de estructura: mantiene parrafos, listas numeradas y vinetas.
- Preservacion de contenido factual: nombres propios, numeros, fechas, citas directas, URLs, marcadores y encabezados.
- Control de voz y registro: conserva idioma, voz, registro y punto de vista del original.
- Restriccion explicita a no inventar detalles ni conocimiento externo.
- Soporte de prompt con delimitadores `[INST]` propios de Mistral.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Humanizacion de articulos y posts de blog: el modelo reescribe un borrador manteniendo hechos, cifras y citas verbatim, lo que permite reducir marcas de texto generado por IA antes de publicar sin riesgo de alterar datos.
- Edicion de documentacion tecnica: al preservar encabezados, listas y URLs, se puede aplicar a guias y manuales para mejorar la naturalidad de la redaccion sin romper referencias ni estructura.
- Preparacion de comunicados y notas de prensa: la instruccion de conservar citas directas y nombres propios lo hace adecuado para textos donde la fidelidad factual es critica.
- Reescritura de correos y memorandos internos: mantiene el registro y el punto de vista originales, util para homogeneizar el tono de comunicaciones corporativas.
- Flujos de revision editorial asistida: integrado en un pipeline que recibe un borrador y devuelve solo la reescritura, sirve como paso previo a revision humana en redaccion.
- Evaluacion de detectores de IA: los benchmarks publicados (GPTZero 5.0b, DualDet-v3) permiten usarlo como referencia en investigacion sobre deteccion de texto generado.
- Prototipado local en Apple Silicon: gracias a la cuantizacion MLX 6-bit, se puede ejecutar en equipos Mac con memoria unificada amplia para pruebas de investigacion no comercial.

## Benchmarks y rendimiento

Datos de referencia publicados por el autor (single-pass, K=1) para el maestro BF16 y cuantizaciones primarias de la misma familia v195b:

| Checkpoint | Tamano | GPTZero 5.0b en vivo (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5 %) | 91 / 104 / 91 | 92,9 % |
| `humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5 %) | 88 / 105 / 88 | 93,8 % |
| `humanizer-v195b-nvfp4` (NVFP4+FP8 hibrido) | 79,64 GiB | 90/112 (80,4 %) | 93 / 104 / 92 | 91,1 % |

En el conjunto `student_docs_30`, el BF16 se certifica con 93,3 % en Live GZ5, 90,0 % en Live PG41, 86,7 % en Live Joint y 100 % en Mech. No se publican resultados propios para el checkpoint MLX 6-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 101 GiB para los pesos MLX 6-bit (tamano del repo: 99,6 GB); el BF16 maestro ocupa 228,4 GiB.
- GPU recomendadas: no se indica una GPU concreta; el checkpoint esta orientado a Apple Silicon con memoria unificada mediante MLX.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) por el tamano del modelo; requiere equipos con memoria unificada muy amplia en Mac.
- Opciones de despliegue: `mlx-lm` (libreria declarada). Para otras plataformas, la familia ofrece variantes GGUF, AWQ, W4A16, NVFP4, FP8 e INT8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b MLX 6-bit | 122,6B denso | No disponible | MLX 6-bit (Apple Silicon) | MRL-0.1 (no comercial) | Especializado en humanizacion |
| EcoGPT Humanizer v195b BF16 | 122,6B denso | No disponible | BF16 (228,4 GiB) | MRL-0.1 | Maestro de referencia |
| EcoGPT Humanizer v195b GGUF | 122,6B denso | No disponible | GGUF | MRL-0.1 | Variante para llama.cpp |
| EcoGPT Humanizer Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Distilados de v195b | MRL-0.1 | Alternativas de consumo de la misma familia |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial y de investigacion unicamente; el uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al identificador del modelo.
- Solo ingles declarado; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque el prompt exige no inventar detalles, es un modelo generativo y puede introducir cambios no deseados.
- Longitud de contexto no disponible, lo que limita planificar entradas muy largas.
- Tarea muy especializada: no es un modelo generalista y su uso fuera de la reescritura humanizadora no esta validado.
- Los benchmarks publicados son del autor y se refieren a detectores concretos (GPTZero, DualDet-v3); no equivalen a una evaluacion independiente.
- El checkpoint MLX 6-bit no tiene resultados de benchmark propios publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 hibrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 pura: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
