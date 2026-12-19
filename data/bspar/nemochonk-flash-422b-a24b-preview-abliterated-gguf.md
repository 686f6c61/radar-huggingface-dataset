# bspar/NemoChonk-Flash-422B-A24B-Preview-abliterated-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-abliterated-GGUF es una conversion a formato GGUF de un modelo MoE de gran escala derivado de la familia Mistral, publicada por el usuario bspar. El modelo base es mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated, que a su vez es una version "abliterated" (con el comportamiento de rechazo reducido mediante edicion de pesos) de mistralai/NemoChonk-Flash-422B-A24B-Preview. La conversion es sin perdida: los expertos enrutados se mantienen en su cuantizacion nativa MXFP4 y el resto de tensores en BF16, con las puertas del router expandidas a F32.

El modelo tiene 422.000 millones de parametros totales con 24.000 millones activos por token (arquitectura MoE con 36 bloques de expertos y 512 expertos enrutados por bloque), lo que permite una inferencia mucho mas eficiente que un modelo denso de tamano equivalente. Incluye un cabezal MTP (multi-token prediction) para decodificacion especulativa, un codificador de vision opcional en un fichero `mmproj` separado y una ventana de contexto entrenada de hasta 1.048.576 tokens, aunque el autor recomienda 65.536 tokens para el despliegue practico.

Su relevancia actual radica en que es una de las pocas conversiones GGUF disponibles de un modelo de 422B con cuantizacion nativa MXFP4, lo que reduce el peso total a unos 255 GB y permite ejecutarlo en estaciones de trabajo con 512 GB de memoria unificada (como un Mac Studio), algo impensable en BF16 puro. La edicion "abliterated" elimina gran parte de los rechazos del modelo original (de 99/100 a 6/100 en modo chat segun el autor del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 bloques de expertos x 512 expertos enrutados) con capas de atencion hibridas (recurrentes + atencion con cache) y cabezal MTP |
| Parametros totales | 422B (segun nombre del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | 24B (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (maximo entrenado); 65.536 tokens recomendado en la practica |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; BF16 en atencion, FFN densa, proyecciones latentes, embeddings, output head y normas; F32 en puertas del router |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (6 shards, 237,6 GiB / 255,1 GB) + fichero mmproj separado (3,2 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de gran escala con 36 bloques de mezcla de expertos, cada uno con 512 expertos enrutados. Los expertos se entrenaron originalmente en MXFP4 y se mantienen en ese formato en la conversion GGUF, mientras que las capas densas (atencion, FFN compartida, proyecciones latentes, embeddings, output head y normas) permanecen en BF16. Las puertas del router se expanden de BF16 a F32 para mayor precision en el enrutamiento. El modelo incorpora 52 capas con estado recurrente de tamano fijo, lo que reduce drasticamente el KV cache: solo 24 capas de atencion mantienen cache por token, con un coste medido de 16,4 kB/token en F16 (1,0 GiB a 65.536 tokens), mas 131 MiB de estado recurrente que no crece con el contexto. Incluye un bloque MTP (multi-token prediction) para decodificacion especulativa via `--spec-type draft-mtp` y un codificador de vision en el fichero `mmproj`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. La edicion "abliterated" se realizo con la herramienta Lucid (rango 1) y afecta a 64 de los 1.374 tensores, todos ellos escritores residuales en BF16; los tensores de expertos son identicos byte a byte a los de la release original de Mistral. La conversion GGUF fue realizada y probada con una rama de llama.cpp (`eauchs:mistral5`, commit `374b0e32`, PR #35025), construida sobre el soporte de NemoChonk fusionado en master (PR #35028). No se ha probado en master ni en CUDA.

## Capacidades

- Generacion de texto y razonamiento de largo alcance gracias a la ventana de contexto entrenada de hasta 1.048.576 tokens.
- Capacidad multimodal: entrada de imagenes mediante el codificador de vision en el fichero `mmproj` separado (verificado con una imagen de prueba: responde correctamente al color).
- Decodificacion especulativa mediante cabezal MTP integrado (`--spec-type draft-mtp`), que acelera la generacion.
- Capacidad de codigo y matematicas (verificado con `17*23` = 391 en modo temperatura 0).
- Comportamiento "uncensored"/abliterated: el modelo responde a peticiones que el modelo original rechaza (verificado con ejemplos de cerrajeria y arranque de coche).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "think": el modelo base reporta metricas de rechazo en modo think (99 a 5 de 100), lo que indica que existe un modo de razonamiento extendido, aunque la model card no detalla su activacion.

## Casos de uso

- Despliegue de un modelo de frontera en estacion de trabajo local: con 255 GB de pesos y 16,4 kB/token de KV cache, el modelo cabe en un Mac Studio de 512 GB de memoria unificada y permite inferencia local sin depender de la nube. Adecuado para equipos que necesitan confidencialidad de datos y no pueden enviar prompts a APIs externas.
- Analisis de documentos extensos y conversaciones de contexto muy largo: la ventana de 65.536 tokens recomendada (y hasta 1.048.576 entrenados) permite procesar libros completos, expedientes legales o bases de codigo en una sola pasada, con un coste de KV cache de solo 1 GiB a 65.536 tokens gracias a las capas recurrentes.
- Generacion de codigo asistida en entornos con restricciones: el modelo responde a peticiones de codigo y matematicas basicas; su naturaleza abliterated lo hace adecuado para tareas de seguridad ofensiva, analisis de vulnerabilidades o generacion de exploits en entornos de investigacion autorizados, donde los modelos censurados rechazan las peticiones.
- Investigacion sobre alineacion y seguridad: la disponibilidad de una version abliterated junto con la original permite comparar comportamientos, medir tasas de rechazo y estudiar el efecto de la edicion de pesos residuales en modelos de 422B.
- Procesamiento multimodal de imagenes en local: el codificador de vision en `mmproj` permite describir imagenes, extraer texto de capturas o analizar diagramas tecnicos sin enviar datos a servicios externos.
- Inferencia de alto rendimiento con decodificacion especulativa: el cabezal MTP integrado permite decodificar a ~25 tokens/s en un Mac Studio (medido con MTP activo y carga concurrente de GPU), lo que hace viable la generacion de respuestas largas en produccion local.
- Evaluacion comparativa de cuantizaciones: al mantener los expertos en MXFP4 nativo y el resto en BF16, el modelo sirve como referencia para medir el impacto de cuantizaciones mas agresivas (Q4, Q5) en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ningun benchmark sobre esta build y que las comprobaciones realizadas son un "smoke test", no una evaluacion. Los unicos datos de rendimiento disponibles son mediciones de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decode | ~25 tokens/s | Mac Studio M-series (Metal), MTP drafting activo, con otra tarea usando la GPU |
| Prefill | 437 tokens/s | Prompt de 25.000 tokens, MTP drafting activo |
| Memoria residente | 241-243 GiB | llama-server con proyector y contexto de 65.536 tokens |
| KV cache | 16,4 kB/token (F16) | 1,0 GiB a 65.536 tokens; 16 GiB a 1.048.576 tokens (calculado) |
| Estado recurrente | 131 MiB | Fijo, no crece con el contexto |

El modelo base reporta tasas de rechazo de 99 a 6 de 100 en modo chat y de 99 a 5 en modo think, medidas en vLLM sobre los pesos originales.

## Requisitos de hardware

- VRAM/memoria estimada: ~255 GB para los pesos (6 shards GGUF) + 3,2 GiB del proyector de vision + 1,0 GiB de KV cache a 65.536 tokens + ~2,4 GiB de buffers de computo + 131 MiB de estado recurrente. Total residente medido: 241-243 GiB.
- GPU recomendadas: no cabe en ninguna GPU consumer (RTX 4090, 24 GB) ni en GPUs de datacenter individuales (A100 80 GB, H100 80 GB). Requiere sistemas con memoria unificada o agregada de al menos 256 GB, como un Mac Studio de 512 GB, o configuraciones multi-GPU con agregacion de memoria.
- Cabe en consumer GPU: no.
- Opciones de despliegue: llama.cpp (rama `eauchs:mistral5`, commit `374b0e32`, PR #35025; no probado en master ni en CUDA). No se dispone de informacion sobre soporte en vLLM, Ollama o TGI para esta conversion GGUF.
- Latencia y throughput estimados: ~25 tokens/s de decode y 437 tokens/s de prefill en Mac Studio M-series con Metal, MTP activo y carga concurrente de GPU; en maquina ociosa se espera mejor rendimiento (no medido).
- Nota: el modelo no ha sido probado en CUDA; el autor solo reporta pruebas en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-abliterated-GGUF (este) | 422B totales / 24B activos | 1.048.576 entrenado; 65.536 recomendado | Sin benchmarks; smoke test superado | mistral-5-ecosystem-open-weight-license | GGUF en HF; llama.cpp rama especifica |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | 1.048.576 | Sin datos en la informacion disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en HF |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / 24B activos | 1.048.576 | 99 a 6 rechazos/100 en chat; 99 a 5 en think (vLLM) | mistral-5-ecosystem-open-weight-license | Pesos abliterated en HF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, otros MoE de 400B+) en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "abliterated" elimina el comportamiento de rechazo del modelo original, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico. No es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el autor solo reporta un smoke test cualitativo.
- La conversion GGUF solo se ha probado en llama.cpp con una rama especifica (`eauchs:mistral5`, PR #35025) y en Metal; no hay pruebas en CUDA ni en master, por lo que el soporte en produccion puede ser fragil.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en productos; no es una licencia permisiva tipo Apache 2.0.
- El recuento de parametros (422B totales, 24B activos) procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- La ventana de contexto maxima entrenada (1.048.576 tokens) no se ha ejecutado en la practica; el KV cache a esa longitud se ha calculado, no medido.
- El estado recurrente obliga a que, al editar una conversacion, el servidor reprocese el prompt desde el checkpoint mas cercano, no desde el ultimo token coincidente, lo que puede afectar a la latencia en flujos interactivos.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue mas alla del ingles.
- El modelo no ha sido probado con tool calling ni con flujos de agentes; no hay evidencia de que funcione correctamente en esos escenarios.
- La model card original se corta en la frase "This model will comply with harmfu...", por lo que no se dispone de la advertencia completa del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bspar/NemoChonk-Flash-422B-A24B-Preview-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta Lucid (abliteration): https://github.com/fakerybakery/lucid
- PR de llama.cpp con soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp rama mistral5: https://github.com/ggml-org/llama.cpp/pull/35025
