# MoyaMryia/k1-qwen35-r2-native-mtp

## Resumen

MoyaMryia/k1-qwen35-r2-native-mtp es un paquete de dos ficheros GGUF derivados de Qwen3.5-2B y Qwen3.5-4B, publicados por el usuario MoyaMryia para acelerar la decodificacion en la placa SpacemiT K1 (CPU RISC-V X60, 8 hilos). Cada fichero combina los pesos base cuantizados en Q4_0 (pesos y embeddings) con una cabeza de borrador (draft head) native-MTP incrustada, acompanada de un mapa d2t de 64K construido a partir de `d2t-bilingual-64k.bin`. El objetivo es la decodificacion especulativa sin perdida de calidad ("lossless acceleration") sobre hardware de borde con recursos muy limitados.

El modelo no es una arquitectura nueva: hereda la arquitectura y el contexto de los checkpoints post-entrenamiento oficiales de Qwen3.5-2B y Qwen3.5-4B, y la innovacion se concentra en el pipeline de conversion y exportacion de la cabeza MTP y su integracion en llama.cpp (release `k1-final-20261228-r332`). Los resultados medidos en la placa K1 muestran incrementos de velocidad de decodificacion de entre +149% (2B) y +177% (4B) frente a la ejecucion con `--spec-type none` en prompts de 2k con 128 tokens de salida.

Es relevante ahora porque demuestra que la decodificacion especulativa nativa puede llevar tasas de generacion utilizables a CPUs RISC-V de 8 hilos con modelos de 2B y 4B, un escenario donde normalmente la inferencia es demasiado lenta para uso interactivo. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B / Qwen3.5-4B con cabeza de borrador native-MTP incrustada |
| Parametros totales | No disponible (se distribuyen dos variantes: 2B y 4B, segun el checkpoint base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 12.288 tokens configurados en el ejemplo de produccion de la model card (ventana operativa del servidor K1) |
| Tipos de cuantizacion | Q4_0 (pesos y embeddings); mapa d2t de 64K |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con dos ficheros: `2B-r2-native-mtp-d2t64k.gguf` (1.181.650.432 bytes) y `4B-r2-native-mtp-d2t64k.gguf` (2.542.788.800 bytes) |

## Arquitectura y entrenamiento

Los ficheros parten de los checkpoints post-entrenamiento oficiales de Qwen3.5-2B y Qwen3.5-4B, convertidos mediante el pipeline del proyecto a Q4_0 con un mapa d2t de 64K. Sobre esa base se incrusta una cabeza de borrador native-MTP (multi-token prediction) de epoca 2, entrenada con el script `train_mtp_dspark.py`. El mapa d2t (draft-to-target) se genera desde `d2t-bilingual-64k.bin` y relaciona los tokens propuestos por la cabeza de borrador con los del modelo objetivo, lo que permite la verificacion especulativa sin perdida de calidad.

La exportacion y el empaquetado se realizan con `build_d2t_gguf.py`, `export_mtp_to_gguf.py` y el script de parcheo `patch_mtp_gguf_q4_0.py`, disponibles en `model-materials/tools/mtp-draft/`. Durante la validacion sobre 500 muestras, la media de aceptacion de prefijo fue de 1,7299 para el 2B y 1,8182 para el 4B. El servidor R332 de llama.cpp activa native-MTP por defecto en modo de un solo slot con `n_max=7` y `p_min=0.50`; se desactiva con `--spec-type none`.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, heredada de Qwen3.5-2B y Qwen3.5-4B.
- Decodificacion especulativa nativa con cabeza MTP incrustada (hasta `n_max=7` tokens candidatos por paso, umbral de probabilidad `p_min=0.50`).
- Inferencia acelerada en llama.cpp sobre hardware SpacemiT K1 (X60, 8 hilos) con los adjusts documentados (`-t 8 -b 256 -ub 256 -c 12288 -np 1 -fa on -ctk f16 -ctv f16`).
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion proporcionada para esta variante.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Asistente de texto local en placa SpacemiT K1: ejecutar `llama-server` con el GGUF de 2B o 4B y contexto de 12.288 tokens para tareas de generacion en ingles y chino sin salir del dispositivo, aprovechando el aumento de throughput que aporta la cabeza MTP.
- Generacion interactiva en el borde con baja latencia percibida: con 128 tokens de salida y prompts de 2k, el 2B pasa de 6,02 a 15,01 tok/s y el 4B de 2,80 a 7,76 tok/s, lo que hace viable la respuesta en streaming en un SoC RISC-V de 8 hilos.
- Traduccion y resumen de documentos bilingues en/zh: la ventana de 12.288 tokens configurada y el soporte de ambos idiomas permiten procesar articulos y correos completos en un unico turno.
- Procesamiento de prompts largos con ventana residual: en prompts de 11.769 tokens, la ventana residual de 512 eleva la decodificacion de 5,361 a 10,389 tok/s (2B) y de 2,414 a 4,208 tok/s (4B), util para resumir o responder preguntas sobre documentos extensos.
- Integracion en pipelines de CI para verificacion de conversion: los scripts `build_d2t_gguf.py`, `export_mtp_to_gguf.py` y `patch_mtp_gguf_q4_0.py` permiten reproducir el empaquetado y validar el mapa d2t en cada cambio, con hashes SHA-256 conocidos.
- Servicio de inferencia HTTP en un solo slot (`-np 1`): el ejemplo de la model card publica en `127.0.0.1:18176` con `--no-webui --cache-ram 0`, adecuado para exposer el modelo a una aplicacion local en la misma placa.
- Prototipado de decodificacion especulativa: los dos ficheros sirven como referencia para medir aceptacion de prefijo (1,7299 y 1,8182) y comparar contra `--spec-type none` en otras configuraciones de hilos o cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se documentan mediciones de decodificacion en SpacemiT K1 con llama.cpp (R332, 8 hilos):

| Escenario | Variante | Con MTP | Sin MTP (`--spec-type none`) | Incremento |
|---|---|---:|---:|---:|
| Prompt 2k, 128 tokens de salida, un stream | 2B | 15,01 tok/s | 6,02 tok/s | +149% |
| Prompt 2k, 128 tokens de salida, un stream | 4B | 7,76 tok/s | 2,80 tok/s | +177% |
| Prompt de 11.769 tokens, ventana residual 512 | 2B | 10,389 tok/s | 5,361 tok/s | +94% |
| Prompt de 11.769 tokens, ventana residual 512 | 4B | 4,208 tok/s | 2,414 tok/s | +74% |

Aceptacion media de prefijo sobre 500 muestras: 1,7299 (2B) y 1,8182 (4B).

## Requisitos de hardware

- VRAM/memoria: el fichero 2B ocupa 1,18 GB y el 4B 2,54 GB en disco en Q4_0; el ejemplo de produccion anade `--cache-ram 0`, por lo que la memoria de trabajo se limita a los buffers de contexto (`-c 12288`, `-ctk f16 -ctv f16`, `-b 256 -ub 256`).
- GPU recomendadas: no se documenta uso de GPU; el destino declarado es la CPU RISC-V SpacemiT K1 (X60) con 8 hilos.
- Comportamiento en GPU de consumo (RTX 4090, etc.): no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp / `llama-server` con la release R332; el paquete se distribuye especificamente para esa version.
- Latencia y throughput: 15,01 tok/s (2B) y 7,76 tok/s (4B) en prompt 2k con 128 tokens de salida; 10,389 tok/s (2B) y 4,208 tok/s (4B) en prompt de 11.769 tokens con ventana residual 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| MoyaMryia/k1-qwen35-r2-native-mtp (2B / 4B) | 2B y 4B (dos ficheros) | 12.288 tokens configurados en servidor K1 | 15,01 tok/s (2B) y 7,76 tok/s (4B) en K1, prompt 2k | Apache 2.0 | Hugging Face, GGUF para llama.cpp R332 |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | No disponible | Apache 2.0 (segun la model card del derivado) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | No disponible | Apache 2.0 (segun la model card del derivado) | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos base no aparecen en la informacion proporcionada; la comparativa se limita a lo que consta en la model card del derivado. No se identifican otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de rendimiento solo estan medidos en SpacemiT K1 con llama.cpp R332; no hay datos de aceptacion ni throughput en otras plataformas.
- La cabecera MTP esta entrenada para idiomas ingles y chino; la calidad en otros idiomas no esta documentada.
- La ventana de contexto documentada es de 12.288 tokens en la configuracion de produccion; no se especifica la longitud maxima nativa de los modelos base.
- Los ficheros estan cuantizados en Q4_0 (pesos y embeddings), lo que introduce perdida de precision respecto a los checkpoints originales; no se publican evaluaciones de calidad post-cuantizacion.
- La cabeza MTP depende de los scripts de exportacion y del mapa d2t de 64K; cualquier modificacion del mapa o de la version de llama.cpp deberia revalidarse con la media de aceptacion de prefijo.
- El despliegue de referencia usa `-np 1`, por lo que no se documenta concurrencia multi-slot ni batching en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan los terminos de atribucion exigibles ni si los pesos base de Qwen3.5 imponen alguna condicion adicional.
- No hay informacion sobre sesgos, riesgo de alucinacion o evaluaciones de seguridad en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MoyaMryia/k1-qwen35-r2-native-mtp
- Modelos base: https://huggingface.co/Qwen/Qwen3.5-2B y https://huggingface.co/Qwen/Qwen3.5-4B
- Scripts de exportacion mencionados en la model card: `model-materials/tools/mtp-draft/` (`build_d2t_gguf.py`, `export_mtp_to_gguf.py`, `patch_mtp_gguf_q4_0.py`), distribucion incluida en el paquete de la release R332
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
