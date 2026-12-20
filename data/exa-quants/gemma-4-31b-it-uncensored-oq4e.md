# exa-quants/Gemma-4-31B-IT-Uncensored-oQ4e

## Resumen

Gemma-4-31B-IT-Uncensored-oQ4e es una cuantizacion de 4 bits en formato oQ (oMLX) del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez es una version de Gemma 4 31B IT de Google con los rechazos eliminados mediante Arbitrary-Rank Ablation de Heretic. El modelo base es un transformer denso de 31 000 millones de parametros con ventana de contexto de 256 000 tokens y torre de vision, orientado a tareas de imagen-texto-a-texto.

La version cuantizada conserva la torre de vision y la plantilla de chat, y reduce el peso en disco a 19,6 GB (18,2 GiB) con una media de 5,00 bits por peso. Esta pensada para ejecucion local en Apple Silicon mediante la libreria MLX y la aplicacion oMLX, e incluye soporte de decodificacion especulativa con drafters DFlash que aceleran la generacion hasta 2,4 veces.

Su relevancia actual radica en que permite desplegar un modelo multimodal de 31B con contexto muy largo en hardware de consumo con memoria unificada, manteniendo la funcionalidad de vision y con una tasa de rechazo muy reducida (5 de 100 en el modelo upstream) a costa de una divergencia KL de 0,012 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + torre de vision) |
| Parametros totales | 31,27B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ4e (4-bit mixto, calibrado con imatrix); existen variantes oQ6e y oQ8e del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT, un transformer denso de 31 270 millones de parametros con torre de vision y ventana de contexto de 256 000 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La modificacion "uncensored" proviene de Heretic v1.2.0+custom con Arbitrary-Rank Ablation aplicada sobre las capas 2 a 60 del modelo original, lo que reduce los rechazos de 98/100 a 5/100 en 100 prompts daninos con una divergencia KL de 0,012 respecto al modelo original. La cuantizacion oQ4e se realizo con oMLX v0.8.6rc1 usando precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras x 512 tokens): las capas mas sensibles se elevaron a 5 o 6 bits, incluyendo los embeddings de tokens, la proyeccion de salida de atencion (`o_proj`) de 42 de las 60 capas y la proyeccion descendente del MLP (`down_proj`) de 37 de las 60 capas. La torre de vision se mantiene en BF16 salvo la proyeccion, que va en 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256 000 tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Modo de razonamiento ("thinking") desactivado por defecto; se activa iniciando el system prompt con la etiqueta think.
- Generacion de codigo y matematicas (el calibrado de cuantizacion uso un dataset multilingue orientado a codigo).
- Decodificacion especulativa mediante drafters DFlash (BF16 o cuantizados en 4, 6 y 8 bits) para acelerar la inferencia.
- Respuestas sin rechazos ante prompts que el modelo original rechazaria (5/100 frente a 98/100 en el modelo upstream).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: desplegar el modelo en oMLX sobre un Mac con memoria unificada suficiente para aprovechar el contexto de 256K tokens en conversaciones largas sin salir del equipo.
- Analisis de documentos extensos con imagenes: combinar la ventana de 256K tokens con la torre de vision para procesar informes, capturas o diagramas junto a texto largo en una sola pasada.
- Generacion de codigo asistida: usar el modelo como copiloto local para autocompletado y explicacion de codigo, aprovechando el calibrado imatrix en un dataset orientado a codigo multilingue.
- Investigacion sobre alineacion y seguridad: estudiar el efecto de Arbitrary-Rank Ablation comparando este modelo con Gemma 4 31B IT original en tareas de rechazo y fidelidad (KL de 0,012).
- Prototipado de aplicaciones multimodal: construir demos de imagen-a-texto en local con decodificacion especulativa DFlash para reducir latencia en iteraciones interactivas.
- Evaluacion de cuantizacion: comparar oQ4e frente a las variantes oQ6e y oQ8e del mismo autor para medir el impacto de la precision en calidad y velocidad en un hardware concreto.
- Despliegue en entornos con requisitos de privacidad: ejecutar inferencia completamente local sin enviar datos a servicios externos, con licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad y de rechazos:

| Metrica | Valor |
|---|---|
| Rechazos en 100 prompts daninos (modelo upstream BF16) | 5 / 100 (frente a 98 / 100 en Gemma 4 31B IT) |
| Divergencia KL respecto al original | 0,012 |
| Decode tok/s sin especulacion (M3 Ultra, greedy, KV 8-bit) | 26 (1,0x) |
| Decode tok/s sin especulacion, KV sin comprimir | 29 |
| Decode tok/s con drafter Google assistant (VLM MTP) | 53 (1,8x) |
| Decode tok/s con DFlash BF16 | 62 (2,4x) |
| Decode tok/s con DFlash 8-bit | 57 (2,2x) |
| Decode tok/s con DFlash 6-bit | 56 (2,15x) |
| Decode tok/s con DFlash 4-bit | 54 (2,1x) |

Las cifras de velocidad se midieron en oMLX 0.8.6rc1 sobre un M3 Ultra, con peticion unica, decodificacion greedy y promedio sobre 448 tokens en tres prompts (codigo, explicacion y matematicas). Los rechazos no se han vuelto a medir sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 19,6 GB (18,2 GiB) en disco; la inferencia requiere al menos esa cantidad de memoria mas la cache KV, que puede comprimirse a 8 bits afines en oMLX.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (las mediciones se hicieron en un M3 Ultra); no hay datos para GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 24-32 GB de memoria unificada; no hay datos sobre RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: oMLX (libreria mlx) es el entorno soportado explicitamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26 tok/s sin especulacion y hasta 62 tok/s con DFlash BF16 en M3 Ultra; las ganancias dependen del prompt.
- Drafters compatibles: z-lab/gemma-4-31B-it-DFlash (BF16, 3,1 GB, el mas rapido) o Gemma-4-31B-IT-DFlash-MLX-4bit (mas pequeno, algo mas lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Uncensored-oQ4e (este) | 31,27B | 256K | oQ4e, 18,2 GiB | Apache 2.0 | Hugging Face, mlx |
| Gemma-4-31B-IT-Uncensored-oQ6e | 31B (base) | 256K | oQ6e | Apache 2.0 | Hugging Face (exa-quants) |
| Gemma-4-31B-IT-Uncensored-oQ8e | 31B (base) | 256K | oQ8e | Apache 2.0 | Hugging Face (exa-quants) |
| trohrbaugh/gemma-4-31b-it-heretic-ara | 31B | 256K | BF16 (upstream) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B | 256K | BF16 original | Gemma 4 license | Hugging Face |

Las variantes oQ6e y oQ8e ofrecen mayor precision a cambio de mayor tamano en disco; el modelo upstream heretic-ara en BF16 es la referencia sin cuantizar; Gemma 4 31B IT original es la version con rechazos intactos (98/100).

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion reduce los rechazos a 5/100, por lo que puede generar contenido danino o inapropiado; no es adecuado para despliegues sin moderacion adicional.
- Los rechazos no se han re-medido sobre esta cuantizacion oQ4e; los datos de 5/100 corresponden a los pesos BF16 upstream.
- La cuantizacion a 4 bits introduce degradacion de calidad respecto al BF16; el impacto exacto no esta cuantificado en benchmarks.
- La divergencia KL de 0,012 respecto al original indica cambios en la distribucion de salida que pueden afectar a tareas sensibles.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla de lo que herede Gemma 4.
- La licencia se declara Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4; conviene verificar los terminos aplicables antes de uso comercial.
- El despliegue esta orientado a MLX/oMLX en Apple Silicon; no hay soporte documentado para otros runtimes.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ4e
- Modelo base (heretic-ara): https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Variante oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ8e
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Uncensored-oQ6e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 4-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-4bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
