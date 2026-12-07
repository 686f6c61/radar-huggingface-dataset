# mlx-community/AuK-Flash-bf16

## Resumen

AuK-Flash es un modelo unificado de generacion y edicion de voz desarrollado originalmente por Tencent Hunyuan y convertido a MLX por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. A diferencia de los sistemas TTS clasicos, AuK aborda multiples tareas de audio con una sola instruccion en lenguaje natural: TTS zero-shot e instruct, edicion de contenido (reemplazar, insertar o borrar palabras), edicion acustica (tono, velocidad, volumen), edicion paralinguistica (emocion, timbre, eliminacion de acento, susurro, sonidos no verbales), y tareas de mejora y separacion de fuentes.

La variante Flash aplica una receta destilada de 4 pasos con CFG desactivado (4 pasadas del DiT), lo que reduce drasticamente el coste de inferencia: RTF aproximado de 0,13 en bf16 sobre un chip M5 Max. El repositorio ocupa 3,4 GB y contiene unicamente el DiT y el VAE en bf16; el codificador semantico (Qwen2.5-Omni-3B thinker) se distribuye por separado y condiciona fuertemente el regimen de uso, como se detalla mas abajo.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra que es viable portar pipelines de audio generativo complejos a MLX con paridad numerica verificada frente a PyTorch; por otro, expone con claridad un problema de licencias encadenadas que afecta a cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT Flux2Edit (10 bloques MMDiT + 20 single-stream, dim 1536) con fusion de 36 capas; VAE BigVGAN-Flow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (repo principal); el codificador Qwen2.5-Omni-3B se ofrece en bf16, 8-bit y 4-bit |
| Idiomas soportados | no disponible en la model card; se mencionan pruebas en ingles y mandarin |
| Licencia | MIT para DiT y VAE; el codificador Qwen2.5-Omni-3B usa Qwen Research License (solo investigacion, no comercial) |
| Formato de pesos | safetensors (dit.safetensors, vae.safetensors) en layout MLX |

## Arquitectura y entrenamiento

El componente generativo es un DiT de tipo Flux2Edit compuesto por 10 bloques MMDiT y 20 bloques single-stream con dimension 1536, acompanado de pesos de fusion de 36 capas. Los logits de fusion, la escala y las frecuencias RoPE se almacenan en fp32 mientras el resto de pesos va en bf16. El decodificador de audio es un VAE BigVGAN-Flow que opera a 24 kHz con hop 480 y latentes de 64 dimensiones; sus estadisticas de normalizacion y taps anti-alias se mantienen en fp32, y los pesos se han plegado con weight-norm eliminando el flujo de acoplamiento usado solo en entrenamiento.

La variante Flash incorpora una receta destilada de 4 pasos con classifier-free guidance desactivado, lo que se traduce en solo 4 pasadas del DiT por generacion. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion corresponderia al informe tecnico arXiv:2609.08936, no incluido en la informacion disponible. La conversion a MLX se verifico con una puerta V1 que comprueba que la conversion fp32 iguala bit a bit los pesos plegados del modelo original.

## Capacidades

- TTS zero-shot: clonacion de voz a partir de audio de referencia sin entrenamiento adicional.
- TTS con instrucciones: control de estilo mediante lenguaje natural.
- Edicion de contenido: reemplazo, insercion y borrado de palabras dentro de un audio existente.
- Edicion acustica: modificacion de tono, velocidad y volumen.
- Edicion paralinguistica: emocion, timbre, eliminacion de acento, susurro y sonidos no verbales.
- Mejora de audio y separacion de fuentes.
- Procesamiento bilingue verificado en ingles y mandarin (segun pruebas de paridad de la model card).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje general.

## Casos de uso

- Doblaje y localizacion: dado un audio original y una instruccion de edicion, el modelo puede sustituir segmentos de voz manteniendo prosodia y timbre, util para adaptar contenido a otras variantes regionales sin regrabar.
- Postproduccion de podcast: eliminacion de muletillas o palabras concretas mediante instrucciones de borrado, con la ventaja de que no requiere edicion manual por regiones.
- Audiolibros con control de estilo: TTS con instrucciones permite generar narraciones con emocion, velocidad y volumen ajustables por capitulo o escena.
- Prototipado de asistentes de voz en Apple Silicon: el RTF de 0,13 en bf16 sobre M5 Max permite iteracion casi en tiempo real en un portatil, adecuado para demos y pruebas de concepto locales.
- Investigacion en edicion paralinguistica: el modelo permite experimentar con transformaciones de timbre, acento o susurro sobre corpus existentes, util para estudios de percepcion del habla.
- Limpieza de grabaciones de campo: las capacidades de enhancement y separation permiten aislar voces de ruido de fondo o separar hablantes en una mezcla.
- Evaluacion comparativa de TTS: al ofrecer una receta destilada de 4 pasos, sirve como baseline de bajo coste frente a modelos de difusion con decenas de pasos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MOS, WER, SIM) en tablas comparativas. Los unicos datos cuantitativos son las metricas de paridad de la conversion:

| Metrica | Valor |
|---|---|
| RTF (bf16, M5 Max, Flash 4 pasos) | ~0,13 |
| Error relativo L2 del latente generado (fp32 vs PyTorch) | <= 6,6e-4 |
| Error de forma de onda (fp32 vs PyTorch) | <= 7,5e-3 |
| bf16 vs fp32 (36 renders) | tasa de error -1,2 puntos; SIM CAM++ -0,023; DNSMOS -0,01 |
| Codificador 4-bit en mandarin (de-accent CER) | 3,6 % -> 17,9 % (falla la puerta) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el repo pesa 3,4 GB en bf16; a ello hay que sumar el codificador Qwen2.5-Omni-3B (aproximadamente 6 GB en bf16, ~3 GB en 8-bit, ~1,5 GB en 4-bit, estimaciones a partir del numero de parametros).
- Hardware objetivo: Apple Silicon con MLX; la medicion de RTF se hizo en un M5 Max.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente (16 GB o mas recomendable para bf16; 8 GB podria bastar con el codificador en 4-bit, aunque con la penalizacion de calidad documentada en mandarin).
- GPU NVIDIA: no se documenta soporte en este repo; el modelo original en PyTorch podria ejecutarse en A100/H100, pero no hay datos de rendimiento en la informacion disponible.
- Opciones de despliegue: libreria MLX y el paquete Swift xocialize/mlx-auk-swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: RTF ~0,13 en bf16 sobre M5 Max con la receta Flash de 4 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuK-Flash (este repo) | TTS + edicion de voz unificada | no disponible (repo 3,4 GB) | no disponible | MIT (DiT/VAE) + Qwen Research (codificador) | MLX, Apple Silicon |
| tencent/AuK-Flash (original) | TTS + edicion de voz unificada | no disponible | no disponible | misma estructura de licencias | PyTorch |
| Qwen2.5-Omni-3B | modelo omni (audio/texto/vision) | 3B | no disponible | Qwen Research License | transformers, MLX |

No se dispone de datos de benchmarks comparativos con alternativas como CosyVoice, F5-TTS o XTTS en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Licencia encadenada: aunque el badge del repo indique MIT, el pipeline completo requiere el codificador Qwen2.5-Omni-3B bajo Qwen Research License, de uso exclusivamente investigador y no comercial. Cualquier despliegue en produccion es, por tanto, no comercial hasta que Tencent publique un codificador permisivo (issue #13 del repo Tencent-Hunyuan/AuK).
- El codificador de 4 bits falla la puerta de paridad en mandarin (CER de de-accent sube de 3,6 % a 17,9 %); para ediciones en mandarin debe usarse el de 8 bits.
- Riesgo de alucinacion en la edicion: el modelo puede introducir o modificar contenido no solicitado en la region editada; la model card no documenta tasas de error por tarea.
- Sesgos: no se documentan sesgos de voz (genero, edad, acento) en la informacion disponible.
- Idiomas: solo se verifican ingles y mandarin; el resto no esta validado.
- Portabilidad: la conversion MLX no esta respaldada por Tencent; el repo contiene pesos modificados y el autor original no avala la conversion.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse fuera de tareas de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/AuK-Flash-bf16
- Modelo base: https://huggingface.co/tencent/AuK-Flash
- Codificador Qwen2.5-Omni-3B thinker (bf16): https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-bf16
- Codificador en 8-bit: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-8bit
- Codificador en 4-bit: https://huggingface.co/mlx-community/Qwen2.5-Omni-3B-Thinker-4bit
- Informe tecnico: https://arxiv.org/abs/2609.08936
- Repositorio Swift: https://github.com/xocialize/mlx-auk-swift
- Codigo original PyTorch: https://github.com/Tencent-Hunyuan/AuK
- Issue sobre codificador permisivo: https://github.com/Tencent-Hunyuan/AuK/issues/13
