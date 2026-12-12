# mavis-ai/Gemma4-E2B-Q6T

## Resumen

Gemma4-E2B-Q6T es una cuantizacion data-free del checkpoint oficial google/gemma-4-E2B-it, publicada por mavis-ai para su motor de inferencia propietario R.E.V.I.S. (un "Cognitive OS" local para IA multiagente en Mac). No es un fine-tune: se convierte desde una copia MLX del BF16 original y aplica una receta fija denominada Q6T, que combina MLP codificada en trellis de 6 bits (estilo EXL3, codebook MCG, receta v3-gss100) con proyecciones de atencion y embeddings en affine de 8 bits con grupo 64.

El modelo base es un transformer denso multimodal (texto, imagen, video y audio) de 35 capas con atencion de ventana deslizante de 512 tokens en 28 capas y atencion completa en 7, con reutilizacion de K/V en las ultimas 20 capas, hidden size 1536, vocabulario de 262.144 tokens y contexto de 131.072 tokens. El pack incluye ademas un drafter MTP Q8 (0,09 GB) para decodificacion especulativa.

La relevancia practica es limitada y muy especifica: los tensores trellis requieren kernels propios y el modelo no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM. Solo funciona en R.E.V.I.S. v1.3.4 o superior, lo que lo convierte en un artefacto cerrado a un ecosistema concreto pese a su licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (28 capas de atencion sliding-window de 512 tokens + 7 de atencion completa, reutilizacion de K/V en las ultimas 20); hidden size 1536; MLP intermedio 6144 en capas 0-14 y 12288 en capas 15-34 |
| Parametros totales | 4.132.262.979 (segun safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits, codebook MCG estilo EXL3, receta v3-gss100, rotacion Hadamard de 128 puntos, vectores de signo por canal); atencion, embeddings por capa, tabla de embeddings de tokens y LM head en affine 8 bits grupo 64; normas y escalares en BF16; torres de vision y audio en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (model-core y 5 shards trellis), mas drafter MTP Q8 en drafts/ |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con atencion hibrida: 28 de las 35 capas usan ventana deslizante de 512 tokens y 7 usan atencion completa, con las ultimas 20 capas reutilizando las K/V de capas anteriores para reducir coste de cache. Incorpora embeddings de entrada por capa (tabla propia y proyecciones/gates asociados), vocabulario de 262.144 tokens y cabecera LM atada a los embeddings de tokens. El checkpoint base es instruction-tuned (sufijo -it); no se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Esta publicacion concreta no entrena nada: es una conversion data-free desde una copia MLX del BF16 oficial. La cuantizacion aplica una regla fija por clase de modulo (una anchura por clase, sin set de calibracion, sin Hessian rounding, sin importance matrix y sin QAT). Los 105 tensores MLP (gate, up y down de las 35 capas) se codifican en trellis de 6 bits minimizando el MSE sobre pesos rotados; la regla R1 permite degradar a 8 bits affine cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, aunque ningun tensor de este pack la activa. El pack incluye un drafter MTP de 8 bits (0,09 GB) para decodificacion especulativa, integrado en el motor R.E.V.I.S.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 131.072 tokens.
- Entrada multimodal de imagen y video (pipeline image-text-to-text); el modelo base tambien acepta audio, pero el motor R.E.V.I.S. aun no lo admite.
- Razonamiento y respuesta instruccional heredados del checkpoint -it de Gemma 4 E2B.
- Decodificacion especulativa mediante drafter MTP incluido, orientada a reducir latencia en Apple silicon.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y flujos agenticos multi-paso: no documentado en la informacion disponible (el ecosistema R.E.V.I.S. se presenta como multiagente, pero la model card no detalla estas capacidades a nivel de modelo).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac con IA multiagente: el pack esta disenado para R.E.V.I.S. v1.3.4+, un "Cognitive OS" 100% local; se usaria como modelo de razonamiento y vision dentro de flujos multiagente que no pueden enviar datos a la nube.
- Procesamiento de documentos con imagenes en local: gracias a la torre de vision en BF16 y al contexto de 131.072 tokens, puede ingerir capturas, escaneos o paginas renderizadas junto a texto largo en una sola ventana.
- Analisis de video corto o frames: el pipeline image-text-to-text acepta video, util para resumir o describir secuencias en entornos sin conectividad.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP Q8 incluido permite medir el impacto de la decodificacion especulativa en latencia sobre Apple silicon dentro del motor R.E.V.I.S.
- Despliegue en equipos de sobremesa Apple: con 5,39 GB de pesos en decimal (5,0 GiB) y KV cache en 8 bits, cabe en Mac con memoria unificada moderada, adecuado para estaciones de trabajo sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion trellis: util como referencia practica de la receta K6 + affine 8 bits (EXL3-style) para investigadores que estudien cuantizacion data-free en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 5,39 GB (decimal) / 5,0 GiB de pesos, mas 0,09 GB del drafter MTP y la KV cache en 8 bits en runtime; el total depende de la longitud de contexto utilizada.
- Plataforma objetivo: Apple silicon (tag apple-silicon); el modelo esta pensado para memoria unificada de Mac, no para GPU discretas.
- GPU recomendadas: no aplica en el estado actual; no hay soporte en CUDA ni en motores estandar (mlx-lm, mlx-vlm, transformers, vLLM).
- Cabe en consumer GPU: no ejecutable en GPU de consumo con los motores habituales; en Apple silicon requiere R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S. v1.3.4+ (los kernels trellis forman parte del motor). Ollama, llama.cpp, TGI y vLLM no son compatibles.
- Latencia y throughput: no disponibles; la model card solo indica que el drafter MTP habilita decodificacion especulativa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E2B-Q6T | 4.132 M | 131.072 | texto, imagen, video (audio en base) | Apache 2.0 | solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | 131.072 | texto, imagen, video, audio | licencia Gemma 4 | ecosistema estandar (transformers, MLX, etc.) |
| Otras cuantizaciones del mismo base (p. ej. MLX o GGUF) | 4.132 M | 131.072 | segun base | segun distribuidor | mlx-lm, llama.cpp, Ollama, etc. |

La comparativa con alternativas de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP trellis (.trellis, .suh, .svh) exigen kernels propios; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.
- Procedencia incompleta: la revision upstream de la copia MLX desde la que se convirtio no esta registrada en el repositorio.
- Verificacion de conversion: los flags del conversor (runtime_forward_verified, inference_test_run) describen la comprobacion de bytes frente a la especificacion, no un forward pass del motor; el soporte del motor llego despues, con R.E.V.I.S. v1.3.4.
- Cuantizacion data-free sin calibracion: no hay garantia de preservacion de calidad mas alla del criterio MSE sobre pesos rotados; no se han publicado evaluaciones.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no esta verificado en este pack.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del checkpoint Gemma 4 E2B original.
- Licencia: Apache 2.0 en el repositorio, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo base antes de produccion.
- Audio no soportado por el motor R.E.V.I.S. pese a que el modelo base lo acepta.
- El autor declina cualquier titularidad sobre el modelo; es un derivado redistribuido, no un fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E2B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2607.02770 (no verificado en la informacion disponible)
