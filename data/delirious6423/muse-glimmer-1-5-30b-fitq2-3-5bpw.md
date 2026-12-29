# delirious6423/Muse-Glimmer-1.5-30B-FITQ2-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-3.5bpw es una cuantizacion de 3,50 bits por peso (bpw) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario delirious6423 en Hugging Face. El checkpoint emplea el formato FITQ 2.0 (4 shards, `rot_in_max = 128`), un esquema de cuantizacion post-entrenamiento disenado para reducir el peso en memoria hasta 12,78 GiB (13,72 GB) manteniendo una fidelidad numerica muy alta respecto al modelo BF16 de referencia.

Su relevancia radica en que consigue un KLD de prefill de 0,0140 y un KLD de respuesta de 0,0068 frente al teacher BF16, valores inferiores a los de baselines NVFP4 de 4,50 bpw (KLD 0,0192 y 0,0279 respectivamente) mientras cabe holgadamente en un limite de 16 GiB de VRAM. El repo ocupa 13,7 GB, la licencia es Apache 2.0 y los metadatos del Hub indican 5.447.329.552 parametros de pesos completos, aunque el nombre del modelo sugiere 30B; esta discrepancia no se aclara en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos no disponibles) |
| Parametros totales | 5.447.329.552 segun metadatos del Hub; el nombre del checkpoint indica 30B (discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K por defecto con cache KV Q8; hasta 131K con politica KV Q4 global (segun recomendacion del autor) |
| Tipos de cuantizacion | FITQ 2.0 a 3,50 bpw efectivos: fq3 (3,00 bpw), fq3p5 (3,50 bpw), fq4 (4,00 bpw), fq4p5 (4,50 bpw), fq5 (5,00 bpw), plain8 (8,00 bpw); activaciones A8 block-128 dinamicas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, FITQ 2.0) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento; solo documenta la cuantizacion. Los datos disponibles indican que el checkpoint se genero con la herramienta FITQ (repositorio github.com/Morrowmake/fitq, commit `d39814ecbb72ffe7cfaeb223f8dd32cb801e76e8`) aplicando un esquema de precision mixta: 68 tensores en fq3 (34,1% del peso), 88 en fq3p5 (44,1%), 40 en fq4 (2,2%), 192 en fq4p5 (11,7%), 28 en fq5 (2,9%) y 1 tensor en plain8 (5,1%). El resultado son 12,78 GiB de pesos en GPU y 12,78 GiB en disco, con compatibilidad nativa para tensor parallelism TP=1 y TP=2.

La evaluacion publicada compara el checkpoint frente a los logits exactos del teacher BF16 (configuracion A8=416, A16_fallback=0). El autor recomienda una politica de cache KV de 64K con Q8 por defecto y, para 131K, cuantizacion Q4 solo en las 13 capas globales (`q4_1`/`iq4_nl`) manteniendo `f16`/`q8_0` en las 39 capas SWA con Flash Attention, evitando el `q4_0` simetrico en todas las capas. La presencia de 13 capas globales y 39 SWA sugiere una arquitectura con atencion de ventana deslizante, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no documentadas en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: la evaluacion incluye una metrica "DFlash2 Accepted" (4,986 frente a 4,851 del BF16), lo que indica compatibilidad con un esquema de decodificacion especulativa denominado DFlash2.
- Contexto extendido: hasta 131K tokens con la politica KV recomendada.

## Casos de uso

- Despliegue en GPU de 16 GiB: el checkpoint cabe en 15,17 GiB de VRAM total con 64K de contexto y cache KV Q8, lo que permite servir un modelo de la familia 30B en tarjetas consumer de gama alta (RTX 4080/4090 de 16-24 GiB) o en A10/L4 de 16 GiB.
- Inferencia de bajo coste con fidelidad cercana a BF16: con KLD de respuesta de 0,0068 y perplejidad de 1,1295 frente a 1,1230 del BF16, es adecuado para tareas de generacion donde el presupuesto de VRAM es limitado pero no se quiere degradar la calidad.
- Servicio con tensor parallelism en dos GPUs: la compatibilidad nativa TP=2 permite repartir los 12,78 GiB de pesos entre dos aceleradores pequenos, reduciendo la latencia por token.
- Conversaciones de contexto largo: la politica KV documentada soporta 64K por defecto y 131K con cuantizacion selectiva, util para analisis de documentos extensos o historiales de chat largos.
- Integracion en pipelines de generacion de texto: al ser un checkpoint `text-generation` con pesos safetensors y licencia Apache 2.0, puede integrarse en servidores de inferencia compatibles con el formato FITQ.
- Evaluacion comparativa de cuantizacion: el checkpoint sirve como referencia reproducible (hashes SHA-256 de manifiesto y pesos publicados) para comparar esquemas FITQ frente a NVFP4 o GGUF en tareas de fidelidad numerica.

## Benchmarks y rendimiento

| Build | bpw | VRAM total | Limite 16 GiB | KLD prefill | KLD respuesta | PPL respuesta | HC flips (p >= 0,90) | DFlash2 aceptados |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 16,00 | 51,77 GiB | No | 0,0000 | 0,0000 | 1,1230 | 0,00% | 4,851 |
| FITQ 2.0 Profile A (este checkpoint) | 3,51 | 15,17 GiB | Si | 0,0140 | 0,0068 | 1,1295 | 0,00% | 4,986 |
| Unsloth NVFP4 GGUF (W4A8 Q8_0) | 4,50 | 18,09 GiB | No | 0,0192 | 0,0107 | 1,1315 | 0,00% | 4,958 |
| Meta QAD-NVFP4 sin modificar | 4,50 | 18,09 GiB | No | 0,0279 | 0,0164 | 1,1410 | 0,07% | 5,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,78 GiB de pesos en GPU; 15,17 GiB de VRAM total en la configuracion evaluada con 64K de contexto y cache KV Q8.
- GPU recomendadas: cualquier GPU con al menos 16 GiB de VRAM (A10, L4, RTX 4080/4090 de 16-24 GiB); para contexto de 131K se recomienda revisar la politica KV documentada.
- Cabe en GPU consumer: si, en tarjetas de 16 GiB o superiores con la politica KV recomendada.
- Opciones de despliegue: el formato es FITQ 2.0 con pesos safetensors y herramienta de verificacion `fitq verify`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Tensor parallelism: soporte nativo TP=1 y TP=2.
- Latencia y throughput: no disponibles; la metrica DFlash2 Accepted (4,986) sugiere aceptacion de tokens especulativos ligeramente superior al BF16 (4,851), pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | bpw | VRAM total | KLD prefill | KLD respuesta | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| FITQ 2.0 Profile A (este checkpoint) | 3,51 | 15,17 GiB | 0,0140 | 0,0068 | Apache 2.0 | Hugging Face |
| Unsloth NVFP4 GGUF (W4A8 Q8_0) | 4,50 | 18,09 GiB | 0,0192 | 0,0107 | no disponible | Hugging Face |
| Meta QAD-NVFP4 sin modificar | 4,50 | 18,09 GiB | 0,0279 | 0,0164 | no disponible | Hugging Face |
| BF16 de referencia (meta-models/Muse-Glimmer-1.5-30B) | 16,00 | 51,77 GiB | 0,0000 | 0,0000 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Discrepancia de tamano: los metadatos del Hub indican 5.447.329.552 parametros mientras el nombre del checkpoint indica 30B; conviene verificar el modelo base antes de asumir capacidades.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue.
- La model card no describe sesgos, riesgos de alucinacion ni limitaciones del modelo base; al ser una cuantizacion, hereda los del modelo original.
- La cuantizacion a 3,50 bpw introduce una degradacion medible aunque pequena (PPL 1,1295 frente a 1,1230 del BF16); en tareas sensibles a precision numerica conviene validar frente al modelo completo.
- La politica KV para 131K requiere configuracion manual por capas; un `q4_0` simetrico en todas las capas degrada la calidad segun el autor.
- Compatibilidad de runtime limitada: no se documentan integraciones con los motores de inferencia mas habituales (vLLM, llama.cpp, Ollama, TGI); el formato FITQ 2.0 puede requerir herramientas especificas.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (29 de diciembre de 2026), por lo que carece de validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/delirious6423/Muse-Glimmer-1.5-30B-FITQ2-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio FITQ: https://github.com/Morrowmake/fitq
