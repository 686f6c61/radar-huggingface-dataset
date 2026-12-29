# litert-community/DeepSeek-R1-Distill-Qwen-7B

## Resumen

DeepSeek-R1-Distill-Qwen-7B en formato LiteRT-LM es la version del modelo destilado de razonamiento de DeepSeek (base Qwen2.5 de 7B articulos) convertida por la comunidad `litert-community` para ejecucion en dispositivo con LiteRT-LM, el runtime de Google que sustituye a TensorFlow Lite. Resuelve un problema concreto: llevar un modelo de razonamiento con modo think a moviles Android de alta gama, equipos de escritorio y navegadores sin depender de GPU de centro de datos.

El repositorio empaqueta los pesos en int4 por bloques de 32 elementos con cuantizacion optima por clipping (OCTAV) y embeddings en INT8, reduciendo el modelo a unos 4,53 GB frente a los ~15 GB en fp16. La ventana de atencion queda fijada en 4096 tokens mediante la cache KV `ekv4096`. La licencia es MIT, heredada de la destilacion sobre Qwen2.5 (Apache-2.0).

Es relevante porque el formato `.litertlm` permite cargar el modelo directamente en LiteRT-LM, incluido un demo web con WebGPU, y porque el autor publica mediciones de rendimiento reales en Galaxy S26 (8,6 tokens/s en GPU) y Mac Studio M4 Max (79,1 tokens/s en GPU). Ademas, se documenta un aviso importante sobre prompts largos en GPU que obliga a elegir entre dos ficheros del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 (base de la destilacion), con modo de razonamiento tipo think |
| Parametros totales | 7B (modelo base DeepSeek-R1-Distill-Qwen-7B); cuantizado a int4 en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (cache KV `ekv4096`) |
| Tipos de cuantizacion | Pesos int4 blockwise (bloque 32) con clipping optimo OCTAV, simetrico; embeddings INT8; computo entero. Activaciones fp16 por defecto o fp32 configurables en GPU |
| Idiomas soportados | no disponible (la model card del repo no lo detalla; depende del modelo base) |
| Licencia | MIT (destilado sobre base Qwen2.5 con licencia Apache-2.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096.litertlm` (4,53 GB) y `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096_long_prompt_fix.litertlm` (4,54 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-7B: un Qwen2.5 de 7B parametros ajustado por DeepSeek con datos de destilacion de su modelo R1, orientado a razonamiento explicito. Antes de emitir la respuesta final, el modelo genera una cadena de pensamiento delimitada por etiquetas think. La cuantizacion del repo aplica int4 blockwise con bloque de 32 pesos, clipping optimo OCTAV y embeddings en INT8; el computo es entero.

La conversion se realizo con el conversor oficial `litert-torch` (anteriormente `ai-edge-torch`), sin forks ni codigo propio. El grafo fue reescrito el 2026-10-06: las escrituras de cache KV se fusionaron en un compuesto `odml.cache_update` y los productos de atencion BATCH_MATMUL en `odml.runtime_bmm`, usando la bandera `--apply_gpu_composites`; se anadio la entrada `param_tensor` y una firma `prefill_16` que comparte buffers con `prefill_128`. Las secciones de pesos son identicas byte a byte respecto a la version anterior. El repo pesa 22,7 GB porque aloja multiples revisiones y ficheros.

## Capacidades

- Generacion de texto con cadena de razonamiento previa mediante etiquetas think (modo razonamiento tipo R1).
- Razonamiento matematico y resolucion de problemas de varios pasos (medido sobre GSM8K en los tests del autor).
- Copia exacta de cadenas largas (por ejemplo numeros de 48 digitos) con el fichero `long_prompt_fix` en prompts de 2.300 a 3.600 tokens.
- Inferencia en dispositivo en CPU y GPU: Android (LiteRT), macOS con GPU (Metal), navegador con WebGPU.
- Ejecucion con LiteRT-LM, con delegacion completa de operaciones segun los tests (1.268 operaciones delegadas en GPU).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada (solo razonamiento en una unica generacion con cadena de pensamiento).
- Vision y audio: no disponible; el pipeline es solo text-generation.
- Multilingue: no disponible en la informacion del repo.

## Casos de uso

- Asistentes de razonamiento en Android de gama alta: con 12 GB de RAM o mas y el fichero principal en CPU o GPU, se puede integrar mediante la libreria `com.google.ai.edge.litert`; medido en Galaxy S26 a 8,6 tok/s en GPU y 8,4 tok/s en CPU, suficiente para respuestas interactivas con prefill de 33-88 tok/s.
- Aplicaciones de escritorio en Mac con razonamiento local: en Mac Studio M4 Max el modelo alcanza 79,1 tok/s de decode y 675 tok/s de prefill con TTFT de 393 ms, adecuado para resumenes, analisis y preguntas de varios pasos sin conexion.
- Demo en navegador con WebGPU: el repo incluye enlace a un chat web de LiteRT-LM que carga el fichero `long_prompt_fix` (4,54 GB) y lo ejecuta en el cliente, util para prototipos y validacion sin servidor.
- Verificacion y copia de datos sensibles en dispositivo: el fichero `long_prompt_fix` copio correctamente un numero de 48 digitos en 9 de 9 prompts de 2.300 a 3.600 tokens, escenario tipico de extraccion de identificadores, IBAN o numeros de serie sin salida a la nube.
- Tutoria matematica offline en movil: el modelo responde en modo razonamiento; el autor reporta 28/30 en 30 preguntas de GSM8K con el fichero nuevo (greedy, max 2048 tokens), apropiado para ejercicios escolares sin red.
- Evaluacion comparativa de runtimes en dispositivo: el runtime permite medir decode, prefill y TTFT por plataforma con delegacion de operaciones, util para equipos que deciden entre LiteRT, llama.cpp u otras alternativas.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| GSM8K (30 preguntas, greedy, max 2048 tokens) | 28/30 (fichero nuevo) frente a 27/30 (fichero anterior) | No se especifica GPU ni runtime exacto; mediciones del autor |
| Sanity check de 8 preguntas | 8/8 con ambos ficheros | CPU y GPU de Mac |
| Copia de numero de 48 digitos en 9 prompts de 2.300-3.600 tokens | 9/9 con `long_prompt_fix`; 0/9 con el fichero antiguo | Mac Studio M4 Max, LiteRT-LM 0.21.0, 2026-12-23 |
| Decode (Galaxy S26, GPU) | 8,6 tok/s | LiteRT-LM prebuilt-adac974b, 2026-10-05 |
| Prefill (Galaxy S26, GPU) | 88 tok/s | mismo entorno; TTFT 11,75 s; 1.268 ops delegadas |
| Decode (Galaxy S26, CPU) | 8,4 tok/s | Prefill 33 tok/s; TTFT 30,99 s |
| Decode (Mac Studio M4 Max, GPU) | 79,1 tok/s | LiteRT-LM 0.17.1; prefill 675 tok/s; TTFT 393 ms |

Otros datos: en GPU de Mac con activaciones fp16 por defecto, 21 de 30 textos de respuesta de GSM8K son identicos byte a byte entre el fichero nuevo y el anterior. La equivalencia del conversor `litert-torch` frente a PyTorch original se midio con error 4e-7 en un Galaxy S26 (LiteRT 2.2.0, 2026-09-05).

## Requisitos de hardware

- VRAM/RAM: los ficheros ocupan 4,53-4,54 GB; se necesita un dispositivo con presupuesto de memoria superior a 4 GB para pesos mas cache KV y activaciones. El autor indica que iPhone y telefonos de 8 GB quedan fuera del presupuesto.
- Android: funciona en CPU y GPU en telefonos con 12 GB o mas de RAM (medido en Galaxy S26 con 8,6 tok/s en GPU).
- macOS: soporte de GPU en Mac con Apple Silicon (medido en Mac Studio M4 Max a 79,1 tok/s); se recomienda el fichero `long_prompt_fix` si los prompts superan ~2.048 tokens.
- GPU de centro de datos (A100, H100, RTX 4090): no disponible; este repo no incluye ni documenta despliegue en GPU NVIDIA.
- Navegador: ejecutable con WebGPU mediante el demo de LiteRT-LM; requiere descargar 4,54 GB.
- Opciones de despliegue: LiteRT-LM (runtime oficial) y `litert-torch` para reconversion; no se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: segun la tabla de benchmarks del apartado anterior; en movil, TTFT de 11,75 s en GPU y 30,99 s en CPU para el test ejecutado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Rendimiento | Licencia |
|---|---|---|---|---|---|
| litert-community/DeepSeek-R1-Distill-Qwen-7B (este repo) | 7B, int4 | 4096 | `.litertlm`; LiteRT-LM en CPU/GPU movil y Mac, WebGPU | 28/30 GSM8K (30 preguntas); 8,6 tok/s en Galaxy S26 GPU; 79,1 tok/s en M4 Max | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | Pesos safetensors de Hugging Face; vLLM, llama.cpp, transformers | Depende del despliegue | MIT segun el repo hijo; base Apache-2.0 |
| Qwen2.5-7B (modelo base de la destilacion) | 7B | no disponible en esta ficha | safetensors, GGUF y otros | Inferior en razonamiento respecto al destilado R1 segun el proposito del ajuste | Apache-2.0 |

Nota: los datos de rendimiento de los modelos alternativos no se especifican en la informacion disponible; la comparacion de throughput solo es posible para este repo.

## Limitaciones y advertencias

- Fichero principal con prompts largos en GPU: `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096.litertlm` puede copiar mal numeros largos o caer en repeticiones cuando el prompt (incluido el historial de chat) supera unos 2.048 tokens, sin mostrar error. Usar `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096_long_prompt_fix.litertlm` en ese caso; comparten pesos, tokenizador y plantilla de chat.
- Limite de contexto de 4096 tokens por la cache KV `ekv4096`; no sirve para conversaciones o documentos mas largos.
- No cabe en iPhone ni telefonos Android de 8 GB de RAM: el fichero de 4 GB excede el presupuesto de memoria.
- Alucinacion: es un modelo de 7B destilado, sin datos especificos de tasas de alucinacion en esta informacion; conviene validar salidas factuales y numericas en produccion.
- Sesgos: no disponible en la model card del repo; se heredan los del modelo base y su conjunto de entrenamiento.
- Idiomas: no se detalla la cobertura del repo; el comportamiento multilingue depende del modelo base y no esta verificado en la informacion disponible.
- Licencia MIT con base Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Qwen2.5 para el producto final.
- Cuantizacion int4 con activaciones fp16 por defecto en GPU: se observan diferencias de salida respecto a fp32 (21 de 30 respuestas GSM8K identicas byte a byte); si se necesita maxima fidelidad, usar activaciones fp32 en GPU.
- Las mediciones de velocidad son del autor en dispositivos concretos (Galaxy S26, Mac Studio M4 Max) y no cubren telefonos; la velocidad no se midio en todos los casos.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-7B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat Litert-LM (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/DeepSeek-R1-Distill-Qwen-7B@main/DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096_long_prompt_fix.litertlm
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/deepseek-r1-distill-qwen-7b-q4-block32-ekv4096/CARD.md
- Mediciones Android de LiteRT y `litert-torch`: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
