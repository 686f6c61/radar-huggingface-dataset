# FeraVolt/Muse-Glimmer-1.5-30B-Uncensored-R3-RDNA2-GGUF

## Resumen

Muse Glimmer 1.5 30B Uncensored R3 RDNA2 GGUF es una cuantizacion GGUF de precision mixta publicada por FeraVolt sobre el checkpoint BF16 sin censura de OpenUncensored, derivado a su vez de Meta Muse Glimmer 1.5 30B. El modelo esta calibrado especificamente para ruso e ingles y optimizado para hardware RDNA2 (AMD Radeon RX 6700 XT de 12 GB), con un archivo principal IQ2_S de nombre comercial que en realidad combina precisiones por tensor.

Su interes practico reside en que permite ejecutar un modelo de aproximadamente 27.858 millones de parametros en una GPU de consumo de 12 GB manteniendo una ventana de contexto de 131.072 tokens, gracias a una recalibracion parcial (R3) de 52 proyecciones de salida de atencion frente al checkpoint BF16 original. El autor reporta 92/96 en comprobaciones exactas en ruso y entre 28 y 33 tokens/s de generacion generada en su equipo de referencia, lo que lo convierte en un caso de estudio de cuantizacion agresiva con evaluacion reproducible.

La ficha describe un artefacto de comunidad con 0 descargas y 0 likes en el momento de la publicacion, sin paper asociado ni benchmarks estandar publicados. La versión de vision se distribuye de forma separada como proyector INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Meta Muse Glimmer 1.5 30B; detalles del transformer base no publicados en la model card) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de prueba del autor) |
| Tipos de cuantizacion | GGUF de precision mixta (archivo IQ2_S) con bloques de 512, caches global y de ventana Q8_0; 52 proyecciones de atencion recalibradas en R3 y 679 tensores preservados de R2 |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico checkpoint de texto; tamano de repo 13,1 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento. El linaje es: Meta Muse Glimmer 1.5 30B -> checkpoint BF16 de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (revision efcdce88) -> cuantizacion GGUF de FeraVolt. El autor indica que el nombre IQ2_S describe una cuantizacion mixta y no una precision uniforme de 2 bits. La revision R3 recalibra 52 proyecciones de salida de atencion contra los tensores BF16 originales y conserva los otros 679 tensores de la cuantizacion R2.

Los datos cuantitativos de calibracion publicados son: divergencia KL media de 0,103209 frente al BF16 fuente en prefijos retenidos, comparada con 0,107051 en R2, y un error L2 relativo un 12,96 % inferior al comparador GSQ en las 52 proyecciones recalibradas. No se publica informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO. Si se menciona que el checkpoint de partida es una variante "uncensored", es decir, con las capas de rechazo reducidas o eliminadas respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con temperatura 1, top_p 0,95 y top_k 64 recomendados por el autor para respuestas en ruso.
- Procesamiento de contextos muy largos: el autor prueba con hasta 130.880 tokens de prompt mas 192 tokens generados.
- Extraccion de totales y recuperacion de orden en documentos largos (5/6 aciertos en su evaluacion local).
- Razonamiento explicito: el conteo de latencia del autor incluye los tokens de razonamiento, lo que implica que el modelo emite etiquetas think y modo de pensamiento extendido.
- Capacidad multimodal opcional mediante un proyector INT4 separado (mmproj) que se ejecuta en CPU en la configuracion de referencia.
- Compatibilidad con endpoints (tag endpoints_compatible); no se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso, traductor automatico entre idiomas distintos del par ruso-ingles ni generacion de codigo evaluada.

## Casos de uso

- Atencion al cliente en ruso e ingles con contexto largo: el modelo mantiene 131.072 tokens de ventana, lo que permite incluir historiales completos de conversacion y documentacion de producto en una sola pasada en una GPU de 12 GB.
- Analisis de documentos extensos: el autor demuestra recuperacion de totales y orden en un documento de ~130k tokens, aplicable a revision de contratos, informes o expedientes en ruso.
- Despliegue en estaciones de trabajo con GPUs AMD consumer: un uso real es ejecutar el modelo en equipos con RX 6700 XT mediante Atomic Engine y el stack de FeraVolt, evitando depender de CUDA.
- Generacion de texto conversacional en entornos con presupuesto de VRAM: con cuantizacion mixta IQ2_S puede caber en 12 GB, lo que permite prototipar asistentes en hardware de escritorio.
- Pruebas de prompt engineering y evaluacion de comportamiento sin censura: util para investigacion sobre refusal behavior comparando el checkpoint uncensored con el modelo original de Meta.
- Evaluacion reproducible de cuantizacion: los scripts de calibracion y evaluacion estan publicados, por lo que el artefacto sirve como referencia para medir divergencia KL y error L2 de esquemas propios.
- Procesamiento multimodal ligero: con el proyector INT4 adicional, tareas basicas de descripcion de imagen o OCR asistido en CPU mas GPU dedicada a texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas mediciones provienen del autor y son de rendimiento local, no de calidad frente a terceros:

| Prueba | Resultado |
|---|---:|
| Respuestas cortas en ruso, seis prompts | 33,38 tokens/s |
| Seis respuestas tras ~130k tokens de entrada | 29,02 tokens/s |
| Lectura del primer documento | 499,55 s |
| Ventana completa (130.880 de prompt + 192 generados), build r8 | 28,72 tokens/s |
| Peor de seis ejecuciones a ventana completa | 28,53 tokens/s |
| Comprobaciones exactas en ruso | 92/96 |
| Totales de pedido recuperados en documento largo | 5/6 |
| Ejecucion con compilacion concurrente y afinidad de CPU distinta | 7,96 tokens/s |

Datos de calibracion: KL media 0,103209 (R3) frente a 0,107051 (R2); error L2 relativo 12,96 % inferior al comparador GSQ en las 52 proyecciones recalibradas. El comparador GSQ tambien obtuvo 92/96 en las comprobaciones locales.

## Requisitos de hardware

- VRAM: el repo pesa 13,1 GB y el autor lo ejecuta en una Radeon RX 6700 XT de 12 GB con contexto de 131.072 tokens, bloques de 512 y caches Q8_0. El ajuste es estrecho y depende del runtime y de la VRAM libre.
- Equipo de referencia: Radeon RX 6700 XT 12 GB (gfx1031, HIP) y CPU Xeon E5-1680 v3. El proyector multimodal corre en CPU.
- GPU recomendadas: RX 6700 XT 12 GB es el objetivo declarado. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad consumer: cabe en GPUs AMD consumer de 12 GB o mas con Atomic Engine. No hay datos de ejecucion en CUDA consumer.
- Opciones de despliegue: Atomic Engine (r8 en la primera medicion, builds 0.12.1022-feravolt.2 y 0.12.1022-feravolt.3) mediante la aplicacion FeraVolt AIO para Windows x64. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Rendimiento: 33,38 tokens/s en respuestas cortas y 28,72 tokens/s a ventana completa, con un minimo observado de 7,96 tokens/s bajo carga de compilacion concurrente. El preprocesado inicial del prompt de 130k tokens requirio 499,55 s para el primer documento.
- Ajustes documentados: MTP y DFlash desactivados, caches global y de ventana Q8_0, una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FeraVolt Muse-Glimmer-1.5-30B-Uncensored-R3-RDNA2-GGUF | 27,85B | 131.072 | GGUF mixto (IQ2_S) | apache-2.0 | Calibrado para ru/en y RDNA2; 92/96 en su evaluacion local |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 27,85B | no disponible | BF16 | apache-2.0 (heredada) | Checkpoint fuente; requiere ~56 GB en BF16, no cabe en 12 GB |
| Meta Muse Glimmer 1.5 30B | ~30B | no disponible | safetensors | no disponible | Modelo original; variante censurada y sin cuantizacion RDNA2 |
| Comparador GSQ citado por el autor | no disponible | no disponible | GGUF | no disponible | 92/96 en la misma evaluacion local; error L2 relativo superior en 12,96 % en las 52 proyecciones |

No se dispone de datos para comparar con alternativas de la misma clase fuera del linaje del propio modelo.

## Limitaciones y advertencias

- El checkpoint de partida es una variante "uncensored": el autor advierte explicitamente de que puede producir salidas incorrectas o inapropiadas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks estandar ni evaluaciones de factualidad publicadas, solo 96 comprobaciones exactas locales en ruso.
- Solo ruso e ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Licencia apache-2.0: obliga a conservar avisos y a declarar cambios; el autor remite a la licencia y a la politica de uso del repositorio base, que no se detallan en la model card.
- La cuantizacion mixta IQ2_S no equivale a una precision uniforme de 2 bits; el nombre puede inducir a error al estimar calidad o tamano.
- Reproducibilidad dependiente del runtime: las cifras de tokens/s varian segun la version de Atomic Engine (r8 frente a feravolt.2 y feravolt.3), la carga de compilacion y la afinidad de CPU.
- Requiere software especifico (Atomic Engine y FeraVolt AIO para Windows x64); no hay soporte documentado de los runners GGUF habituales.
- El proyector de vision se distribuye por separado y se ejecuta en CPU, lo que anade latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la publicacion y el autor no ha publicado paper; la revision independiente es practicamente inexistente.
- Revisar codigo y peticiones de herramientas generadas antes de ejecutarlas, segun recomienda el propio autor.
- SHA-256 del archivo: `75db1092cdb3903760ffafbef90bed16411c0f0fc0ce92e5517aa569d7f68906`.

## Enlaces

- Hugging Face: https://huggingface.co/FeraVolt/Muse-Glimmer-1.5-30B-Uncensored-R3-RDNA2-GGUF
- Checkpoint base BF16: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/efcdce88c6f18667ce7e03fc3b03a910c06586ef
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Proyector de vision INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/resolve/916bf4e6737f6e99751310a7d4c569f21da516aa/mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
- Aplicacion FeraVolt AIO: https://github.com/feravolt/nekko-agent/releases/latest
- Scripts de calibracion y evaluacion: https://github.com/feravolt/nekko-agent/tree/v0.12.1022-feravolt.3/scripts/muse
- Historial de rendimiento: https://github.com/feravolt/nekko-agent/blob/v0.12.1022-feravolt.3/docs/perf-history.md
- Archivo GGUF R3: https://huggingface.co/FeraVolt/Muse-Glimmer-1.5-30B-Uncensored-R3-RDNA2-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-IQ2_S-RU-RDNA2-R3.gguf
