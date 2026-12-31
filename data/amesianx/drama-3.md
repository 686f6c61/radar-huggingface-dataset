# amesianx/drama-3

## Resumen
Fish Audio Drama 3 es un modelo de texto a voz (TTS) de nueva generacion orientado a escenas multicaracter y contenido de formato largo. Lo publica Fish Audio y la ficha de Hugging Face la distribuye el usuario amesianx (`amesianx/drama-3`). Resuelve la sintesis de voz con multiples hablantes en un mismo texto, clonacion de voz a partir de una referencia corta y control en lenguaje natural de emociones y efectos (por ejemplo, suspiros o risas) insertados en el punto exacto de la locucion.

Arquitectura MoE con 35.899.643.008 parametros totales y 3B activos por token, sobre un backbone de texto con atencion hibrida (completa y lineal), acompanado de un decodificador de audio Codebook-MTP que decodifica 10 codebooks de forma causal sobre la secuencia completa. Los expertos MoE se almacenan en FP8 y el resto de pesos en bf16. El repo ocupa 41,5 GB y el pipeline declarado es `text-to-speech`.

Su relevancia actual radica en dos elementos: soporta hasta 16 personajes mediante etiquetas de hablante (`<|speaker:0|>` a `<|speaker:15|>`), trocea automaticamente textos largos con streaming por fragmento, y esta soportado desde el dia de lanzamiento en SGLang-Omni y vLLM-Omni. La licencia es la Fish Audio Community License, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone de texto con atencion hibrida: completa + lineal) con decodificador de audio Codebook-MTP de 10 codebooks causales |
| Parametros totales | 35.899.643.008 (≈35,9B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (soporta textos largos troceados automaticamente con streaming por fragmento) |
| Tipos de cuantizacion | FP8 para expertos MoE; bf16 para el resto de pesos |
| Idiomas soportados | 87 idiomas, entre ellos zh, en, ja, ko, es, pt, ar, ru, fr, de, it, tr, nl, ca, eu, gl, hi, vi, th, id, fa, he, uk, pl, sv, no, da, fi, cs, ro, hu, el y otros |
| Licencia | Fish Audio Community License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Drama 3 combina un backbone de texto MoE de 35,9B parametros totales con 3B activos por token y atencion hibrida que mezcla atencion completa y atencion lineal. El modulo de audio es un decodificador Codebook-MTP (multi-token prediction) que genera 10 codebooks de forma causal a lo largo de toda la secuencia, lo que permite producir audio de forma autoregresiva y coherente con el contexto previo. Los expertos MoE residen en FP8 para reducir huella de memoria, mientras que el resto de pesos se mantienen en bf16.

El modelo se presenta como una unificacion de sintesis y edicion: la edicion de audio se plantea como continuacion autoregresiva, enviando los tokens VQ de tomas anteriores junto con el nuevo texto, del mismo modo que un modelo de lenguaje procesa historial. El control de emociones y eventos no verbales se realiza con etiquetas puntuales insertadas en el texto (por ejemplo, suspiros o risas) en la posicion donde deben aparecer. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos se consideran no disponibles. Existe una referencia a un paper con identificador arXiv 2610.18010 asociado al modelo.

## Capacidades
- Sintesis de voz (text-to-speech) de alta calidad orientada a escenas con multiples personajes.
- Generacion multi-hablante con hasta 16 personajes distintos mediante etiquetas `<|speaker:0|>` a `<|speaker:15|>`.
- Clonacion de voz a partir de una referencia de audio corta con su transcripcion (en los ejemplos, un clip de 3,9 s).
- Control de emociones y eventos no verbales con etiquetas puntuales en el texto (suspiros, risas, etc.) ubicadas en la posicion exacta del evento.
- Edicion de audio por continuacion: se reenvian las tomas previas (tokens VQ) y el nuevo texto para modificar palabras o fragmentos manteniendo el contexto acustico; admite ediciones encadenadas.
- Procesamiento de texto largo con troceado automatico y streaming por fragmento.
- Cobertura de 87 idiomas.
- Capacidades de texto a voz con control en lenguaje natural (instrucciones en texto), segun la descripcion del modelo.
- No se indican capacidades de tool calling, agentes, vision, audio-a-texto ni razonamiento multi-paso: no disponibles.

## Casos de uso
- Audiolibros y ficcion con dialogos: el modelo permite asignar hasta 16 voces distintas en un mismo texto mediante etiquetas de hablante, de modo que un capitulo con varios personajes se sintetiza en una sola pasada sin concatenar clips manualmente.
- Doblaje y localizacion: con soporte de 87 idiomas y clonacion de voz desde una referencia corta, se puede generar una pista en castellano, japones o arabe manteniendo el timbre de la voz original de un actor.
- Podcast y radio automatizados: el troceado automatico y el streaming por fragmento permiten emitir contenido largo con baja latencia por segmento, lo que encaja con guiones extensos generados por un LLM.
- Edicion de locuciones sin regrabar: el modelo trata la edicion como continuacion autoregresiva, por lo que corregir una palabra (por ejemplo, pasar un plazo de "el jueves" a "el viernes") se realiza enviando la toma anterior junto con el texto corregido, conservando la coherencia acustica.
- Produccion de audiolibros interactivos o juegos: el control con etiquetas puntuales permite insertar suspiros, risas o pausas en el punto exacto de la locucion, util para narracion con marcado emocional sin edicion manual de audio.
- Atencion al cliente con voz personalizada: la clonacion de voz y el streaming con primer audio por debajo de 100 ms en un solo stream (segun mediciones con H200) facilitan respuestas habladas de baja latencia con una voz de marca concreta.
- Accesibilidad y lectura de documentos largos: con 87 idiomas y streaming por fragmentos, puede convertir articulos o informes extensos a voz en el idioma del usuario, incluyendo lenguas con pocos recursos representadas en la lista (eu, ca, gl, cy, nn, fo, entre otras).
- Locucion publicitaria con multiples tomas: para generar variantes de una misma frase (distintas entonaciones, ritmos o palabras), el encadenamiento de tomas previas permite iterar sobre el resultado sin perder el estilo de locucion.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, WER, CMOS, etc.). Include, en cambio, mediciones de rendimiento en produccion sobre NVIDIA H200 con peticiones en streaming y prompts de Seed-TTS en ingles, clonando una voz a partir de una referencia pre-codificada (`vq_codes` con transcripcion), con temperatura 1,0, top_p 0,9, top_k 30 y max_new_tokens 500. El throughput mide tramas acusticas generadas por segundo y TTFA es el tiempo hasta el primer audio.

| Concurrencia | Throughput (tramas/s) | TTFA p50 | TTFA p95 | RTF medio |
|---:|---:|---:|---:|---:|
| 1 | 166,7 | 88,9 ms | 90,8 ms | 0,131 |
| 2 | 287,0 | 96,2 ms | 130,1 ms | 0,152 |
| 4 | 467,6 | 108,2 ms | 156,4 ms | 0,186 |
| 8 | 678,1 | 153,2 ms | 210,9 ms | 0,256 |
| 16 | 927,6 | 210,1 ms | 287,2 ms | 0,373 |
| 32 | 1.244,7 | 304,6 ms | 396,1 ms | 0,551 |
| 64 | 1.687,3 | 450,9 ms | 1.020,1 ms | 0,801 |

Cada celda es la media de cuatro ejecuciones. Con un solo stream, el primer audio llega en menos de 100 ms; con concurrencia 16 el modelo sigue generando audio aproximadamente 2,7 veces mas rapido que el tiempo real, segun el propio texto de la model card (la cifra 2,7 aparece truncada en la informacion disponible). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- Volumen de pesos: el repo ocupa 41,5 GB, coherente con 35,9B parametros mayoritariamente en bf16 y expertos MoE en FP8. La VRAM de inferencia depende del backend: con FP8 para expertos y bf16 para el resto, se necesita al menos un nodo que contenga el repo completo mas los estados de activacion y el decodificador de audio; no se proporciona una cifra de VRAM minima oficial, por lo que no disponible.
- GPU recomendadas: las mediciones oficiales se hicieron en NVIDIA H200. Por el tamano del modelo (41,5 GB de pesos) y el uso de FP8 en expertos, se orienta a GPUs de datacenter; no hay datos oficiales para A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer? Con 41,5 GB de pesos, no cabe en una RTX 4090 de 24 GB tal cual; no se documentan cuantizaciones adicionales (GGUF, INT4, etc.) que lo permitan, por lo que no disponible.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path fishaudio/drama-3 --port 8000`), vLLM-Omni (`vllm serve fishaudio/drama-3 --omni --port 8091`). No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 1.687,3 tramas/s con concurrencia 64 en una H200; TTFA p50 de 88,9 ms con concurrencia 1 y RTF medio de 0,131 en el mismo caso. Con concurrencia 16, TTFA p50 de 210,1 ms y RTF de 0,373.

## Comparativa con modelos similares
No se dispone de datos de modelos directamente comparables en la informacion proporcionada; se incluye una tabla comparativa basica con lo que consta y se marcan como no disponibles los apartados sin datos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Audio Drama 3 | 35,9B totales, 3B activos (MoE) | no disponible | 1.687,3 tramas/s en H200 (concurrencia 64) | Fish Audio Community License | Hugging Face `amesianx/drama-3`; SGLang-Omni y vLLM-Omni |
| Alternativas de TTS multicaracter | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento en 87 idiomas con dataset no detallado implica riesgo de sesgos de genero, edad y acento, no evaluados en la model card.
- Riesgo de alucinacion: en TTS los fallos tipicos son mala pronunciacion, intonacion incorrecta o artefactos acusticos en textos largos; no hay datos de WER ni de evaluaciones subjetivas disponibles.
- Limitaciones de contexto o idioma: la longitud de contexto no se publica; el soporte de 87 idiomas no implica calidad uniforme, y no hay evaluaciones por idioma en la informacion disponible.
- Restricciones de licencia: la licencia es la Fish Audio Community License (no open source estandar). Las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; debe revisarse el archivo LICENSE del repositorio antes de usarlo en produccion.
- Caveats de produccion: los pesos suman 41,5 GB y el despliegue depende de SGLang-Omni o vLLM-Omni; no hay cuantizaciones publicas para hardware consumer. Las mediciones de rendimiento provienen de H200 con peticiones en streaming y una configuracion de muestreo concreta (temperatura 1,0, top_p 0,9, top_k 30, max_new_tokens 500), por lo que extrapolarlas a otros entornos puede sobreestimar el rendimiento. La ficha del Hub (`amesianx/drama-3`) figura con 0 descargas y 0 likes en la fecha de creacion, y la model card menciona el modelo bajo el identificador `fishaudio/drama-3`, una discrepancia a tener en cuenta al descargar pesos.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/amesianx/drama-3
- Modelo referenciado en la model card: `fishaudio/drama-3`
- Paper: arXiv 2610.18010
- Documentacion de SGLang-Omni: https://sgl-project.github.io/sglang-omni/
- Cookbook de Drama 3 en SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html
- Repositorio SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Receta de Drama 3 en vLLM-Omni: https://recipes.vllm.ai/fishaudio/drama-3
- Repositorio vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Referencia de audio usada en los ejemplos: https://huggingface.co/datasets/zhaochenyang20/seed-tts-eval-mini/resolve/main/en/prompt-wavs/common_voice_en_10119832.wav
