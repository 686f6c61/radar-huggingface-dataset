# ColdTensor/Inkling-2-Small-TensorFold-1M

## Resumen

Inkling-2-Small-TensorFold-1M es un kit de parches y configuracion, publicado por ColdTensor, que extiende la longitud de contexto del modelo multimodal Inkling-2-Small (base `Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw`) desde 128K hasta 1.048.576 tokens sin modificar la precision de los pesos ni incrementar el presupuesto de VRAM. El modelo base es un transformer de tipo mixture-of-experts (MoE) cuantizado en EXL3 a 2,35 bits por peso, con capacidad de vision y pipeline image-text-to-text.

El kit anade 30 parches sin perdida (0-ULP) sobre el motor TensorFold (Zig 0.17, CUDA 13.2+, `sm_120`), junto con un lanzador, una plantilla de configuracion y un verificador de determinismo y recuperacion. Su relevancia actual reside en que permite manejar documentos de un millon de tokens y hasta cuatro flujos concurrentes compartiendo cache, con reanudacion de sesiones desde RAM de sistema en 0,190 s al primer token frente a 24,518 s desde cero.

El modelo esta orientado a entornos de investigacion y despliegue con hardware Blackwell de gama alta: las pruebas se realizaron en dos NVIDIA RTX PRO 6000 Blackwell de 96 GiB cada una con 128 GiB de DDR5. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision; cuantizacion EXL3 y drafter DSpark Q4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (ampliada desde 128K mediante TensorFold) |
| Tipos de cuantizacion | EXL3 2,35 bpw (pesos), Q8 (densas/head), INT4 (pool KV), FP8 (pool del drafter), Q4 (drafter DSpark) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint base de 177,33 GB, incluye drafter DSpark Q4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con modulo de vision, distribuido como checkpoint EXL3 de 2,35 bits por peso y con un drafter DSpark Q4 integrado para decodificacion especulativa. El kit TensorFold no reentrena el modelo: aplica 30 parches sin perdida (0-ULP) sobre el motor de inferencia TensorFold, que ya incluia los parches 0001 a 0092, para ampliar el contexto de 128K a 1.048.576 tokens y habilitar hasta cuatro flujos concurrentes sobre una cache compartida.

La innovacion tecnica principal es la gestion de memoria: un pool global de KV en INT4 de 1.050.624 tokens (1.026 paginas de 4,50 MiB, 1.024 tokens por pagina), un pool independiente en FP8 para el drafter (264.192 tokens), `embed_tokens` fijado en memoria de host (-2,4 GiB por GPU), torre de vision con pesos en host y buffer de streaming de 48 MiB, y cache de prompt de 16 GiB mas cache L2 en RAM de host de 48 GiB completamente fijada. Se emplean CUDA graphs con un tope de 160 grafos en regimen estable. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision, con soporte de imagenes de hasta 2000x2000.
- Contexto largo de hasta 1.048.576 tokens, con recuperacion verificada en pruebas de Needle-in-a-Haystack (30 de 30 aciertos en seis longitudes de documento, incluidos 5 de 5 codigos ocultos en el documento mas largo).
- Hasta cuatro flujos concurrentes compartiendo la cache disponible.
- Reanudacion de sesiones en cache: recarga de una sesion de 155.700 tokens en 0,190 s al primer token.
- Decodificacion especulativa mediante drafter DSpark Q4 integrado.
- Streaming de vision.
- No se menciona soporte de tool calling, function calling ni comportamiento de agentes en la informacion disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: el modelo puede cargar un documento de hasta un millon de tokens y responder preguntas de seguimiento manteniendo la sesion en cache, lo que evita reprocesar el contexto en cada consulta.
- Revision de contratos o expedientes legales de gran volumen: la ventana de 1M tokens permite introducir colecciones completas de documentos y localizar clausulas concretas, con una recuperacion verificada de 30/30 en las pruebas del autor.
- Atencion al cliente con historial largo: hasta cuatro flujos concurrentes por despliegue permiten mantener conversaciones multi-turno con historial extenso sin reiniciar el contexto.
- Analisis de imagenes tecnicas: la torre de vision con imagenes de hasta 2000x2000 permite extraer informacion de diagramas, capturas o planos junto con texto asociado.
- Investigacion sobre inferencia de contexto largo: el kit incluye verificador de determinismo y pruebas NIAH de 32K a 1M, util para reproducir y validar tecnicas de cache y paginacion de KV.
- Generacion de prosa a alta velocidad en entornos con GPU Blackwell: el modelo alcanza 152,9 tokens por segundo en generacion de prosa a temperatura 1,0 tras los parches, frente a 113,1 antes, adecuado para tareas de redaccion o resumen interactivo.
- Procesamiento batch de documentos con reanudacion de sesiones: la recarga desde RAM de sistema en 0,190 s al primer token reduce la latencia en flujos donde se retoman sesiones largas de forma intermitente.

## Benchmarks y rendimiento

| Metrica | Antes de TensorFold | Despues de TensorFold |
|---|---|---|
| Generacion de prosa (tokens/s, temp. 1.0) | 113,1 | 152,9 |
| Primer token al recargar sesion de 155.700 tokens | 24,518 s | 0,190 s |
| Recuperacion NIAH (6 longitudes de documento) | no disponible | 30/30 |
| Lectura en frio de 1.000.924 tokens | no disponible | 317,33 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 86,85 GiB (GPU0) y 86,60 GiB (GPU1) solo en pesos; en arranque con contexto de 1M, 4 flujos y vision, 95.851 MiB usados en GPU0 y 95.598 MiB en GPU1; en regimen estable con 160 grafos, 96.669 MiB y 96.420 MiB respectivamente.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (`sm_120`, 96 GiB GDDR7 cada una). El kit esta compilado para `sm_120`; no se ha probado en otras GPU.
- No cabe en GPU de consumo: el checkpoint base ocupa 177,33 GB en safetensors y el despliegue medido requiere dos GPU de 96 GiB.
- RAM de sistema: 55 GiB usados de 121 GiB utilizables en DDR5 bajo cache L2 caliente de 4,15M; se probo con 128 GiB DDR5. Los hosts de 64 GiB no estan probados.
- Opciones de despliegue: motor TensorFold (Zig 0.17, CUDA 13.2+, `libtfgrammar.so`) con lanzador `start-2xpro6000.sh` y verificador `bench/verify_gold.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 152,9 tokens/s en generacion de prosa; 317,33 s para lectura en frio de 1.000.924 tokens; pausas de 4,0 a 6,6 s en peticiones de seguimiento cerca del limite de cache de GPU; 0,190 s al primer token al recargar sesion en cache.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El unico punto de referencia es el propio modelo base `Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw`, del que este kit es una extension: mismo checkpoint de pesos, contexto ampliado de 128K a 1.048.576 tokens, hasta cuatro flujos concurrentes y mayor velocidad de generacion (152,9 frente a 113,1 tokens/s).

| Modelo | Contexto | Parametros | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Small-TensorFold-1M | 1.048.576 | no disponible | Apache 2.0 | Kit de parches sobre el base, requiere 2x RTX PRO 6000 |
| Inkling-2-Small-EXL3-2.35bpw | 128K | no disponible | Apache 2.0 | Checkpoint base, 177,33 GB safetensors |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- El kit esta compilado y probado exclusivamente para `sm_120` (Blackwell); no hay pruebas en GPU mas pequenas ni en hosts de 64 GiB de RAM.
- Requiere aplicar los parches 0093 a 0122 sobre los parches base 0001 a 0092 del motor TensorFold; no es un despliegue autonomo y exige descargar el checkpoint base por separado.
- Cerca del limite de cache de GPU, las peticiones de seguimiento que necesitan paginas nuevas pueden pausarse entre 4,0 y 6,6 segundos.
- El prefill sostenido requiere buena refrigeracion segun el autor.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB (el kit no incluye los pesos).
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del checkpoint base deben verificarse en su propio repositorio.

## Enlaces

- Hugging Face (kit): https://huggingface.co/ColdTensor/Inkling-2-Small-TensorFold-1M
- Archivos del kit: https://huggingface.co/ColdTensor/Inkling-2-Small-TensorFold-1M/tree/main
- Checkpoint base: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw
- Motor TensorFold: `ajensenwaud/TensorFold` (commit `29b5f9385c29`)
- Licencia: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw
