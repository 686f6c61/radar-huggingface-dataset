# CanadaApollo6/Qwen4-35B-A3B-Abliterated-M3TiS-v2

## Resumen

Qwen4-35B-A3B-Abliterated-M3TiS-v2 es un empaquetado de inferencia del modelo Qwen4-35B-A3B en su variante "abliterated" (sin mecanismos de rechazo), preparado por el usuario CanadaApollo6 para el motor M3TiS. Se trata de un modelo MoE (mixture of experts) que activa aproximadamente 3.000 millones de parametros por token sobre un total declarado de 35.000 millones en el modelo base, e incorpora un codificador de vision nativo, por lo que puede procesar entradas de imagen y texto. El paquete esta optimizado para ejecutarse en una unica GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM y almacenamiento NVMe.

La relevancia de este artefacto no esta en el modelo en si, sino en el formato de empaquetado: M3TiS reorganiza los 40 x 256 expertos enrutados en un fichero `experts.m3tis` con cuantizacion EXL3 a 3,5 bpw, mantiene la tabla de embeddings n-gram PLE de 19,37 GiB en disco con lectura directa mediante `O_DIRECT` e `io_uring`, y conserva el resto de pesos densos en un unico shard safetensors. El resultado es un bundle de 36,1 GiB que cabe en el almacenamiento de un equipo de escritorio y se carga sin reconstruir el pack de expertos en el primer arranque.

La ficha describe un modelo derivado y cuantizado, no un modelo original: los datos de arquitectura, entrenamiento y benchmarks del modelo base Qwen4-35B-A3B no se detallan en la informacion proporcionada, por lo que se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, capas Gated DeltaNet, hiper-conexiones, expertos compartidos, torre de vision y cabecera MTP; empaquetado EXL3 para M3TiS |
| Parametros totales | 35.000 millones en el modelo base (declarado); el fichero safetensors incluido en el repo suma 1.904.703.104 parametros, correspondiente solo a pesos densos y no al total |
| Parametros activos | Aproximadamente 3.000 millones por token (MoE) |
| Longitud de contexto | 65.536 tokens por defecto; hasta 256K con MFlashKV (offload de KV a NVMe) |
| Tipos de cuantizacion | EXL3 1.7.0 con codebook `mul1`, perfil 3,65 bpw: expertos enrutados a 3,5 bpw (`k2=7`), capas densas de atencion/GDN/shared-expert a 7,0 bpw (`-hq 2`), LM head a 5,0 bpw, embeddings y torre de vision a 6,0 bpw, cabecera MTP en `{3,0, 5,0, 7,0}` bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard unico de 3,55 GiB), `experts.m3tis` (pack propietario `M3TISPK3`, 13,13 GiB), `ngram_embedding.safetensors` (19,37 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina capas de atencion clasica con capas Gated DeltaNet e hiper-conexiones, ademas de expertos compartidos y una torre de vision para entrada image-text-to-text. Incluye una cabecera MTP (multi-token prediction) y una tabla de embeddings n-gram PLE de tipo `ng8`. El bundle M3TiS no modifica la arquitectura: reagrupa los 40 x 256 trellises de expertos enrutados en `experts.m3tis` byte a byte (30.720 trellises verificados) y mantiene el resto de tensores con su dtype, forma y bytes exactos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La variante "abliterated" procede de `orcarouter/Qwen4-35B-A3B-abliterated`, que segun la model card elimina los mecanismos de rechazo del modelo original; no se detalla la tecnica concreta empleada. La cuantizacion EXL3 se calibro con 192 x 4096 muestras y el perfil `3.65bpw_h5_ng8` de turboderp, y los 11 shards del PLE n-gram son SHA-256 identicos a los del Qwen4-35B-A3B original. Como innovaciones del empaquetado destacan la lectura bajo demanda de la tabla n-gram via `O_DIRECT` + `io_uring`, el uso de decodificacion especulativa con el drafter DFlash2 (verificado 128/128 bit-exact a 4,13 tok/rd y 313,5 tok/s en generacion de codigo Rust en caliente) y el modo MFlashKV de KV disperso en NVMe.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre de vision nativa y preprocesadores de imagen y video incluidos.
- Razonamiento y generacion de codigo; la model card reporta 313,5 tok/s en codegen Rust en caliente con el drafter DFlash2.
- Decodificacion especulativa mediante cabecera MTP y drafter externo DFlash2.
- Contexto largo de hasta 256K tokens con MFlashKV y KV en FP16 WHT-Q4 por niveles.
- Variante "abliterated" sin mecanismos de rechazo, orientada a contenido sin restricciones.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el bundle esta disenado para ejecutarse integramente en 24 GiB de VRAM con los 10.240 expertos residentes, lo que permite desplegar un chatbot MoE de 35B en hardware de consumo sin depender de la nube.
- Generacion de codigo en el editor: la decodificacion especulativa con DFlash2 alcanza 313,5 tok/s en Rust segun la model card, adecuada para autocompletado y refactorizacion interactiva con baja latencia.
- Analisis de documentos con imagenes: la torre de vision y los preprocesadores de imagen y video permiten extraer informacion de capturas, diagramas o fotogramas dentro de un flujo image-text-to-text.
- Procesamiento de contextos largos: con MFlashKV y hasta 256K tokens se pueden resumir o consultar repositorios, expedientes o transcripciones extensas, descargando la KV a NVMe cuando la VRAM es limitada.
- Experimentacion en investigacion sin censura: la variante abliterated resulta util para estudiar comportamientos del modelo sin rechazos en entornos controlados y con fines de analisis de seguridad.
- Despliegue de API local: el servidor `metis` expone un endpoint HTTP en `127.0.0.1:8080` que se puede integrar en pipelines internos de automatizacion o prototipado.
- Evaluacion de tecnicas de cuantizacion: el bundle sirve como referencia reproducible del perfil EXL3 3,65 bpw con trellises verificados, util para comparar calidad y velocidad frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por la model card son de inferencia, no de calidad: 4,13 tok/rd y 313,5 tok/s en generacion de codigo Rust en caliente con el drafter DFlash2, y verificacion bit-exact 128/128 frente al modelo de referencia.

## Requisitos de hardware

- VRAM estimada: 24 GiB para el perfil completo en una RTX 3090, con los 10.240 expertos enrutados residentes al 100% en VRAM y 0,0 GiB de cache de expertos en RAM del host por defecto.
- Almacenamiento: 36,1 GiB en NVMe para el bundle completo (13,13 GiB de expertos, 19,37 GiB de tabla n-gram y 3,55 GiB de pesos densos).
- GPU recomendadas: NVIDIA RTX 3090 (24 GiB) como objetivo de diseno; no se documentan otros perfiles.
- GPU de consumo: si, cabe en una RTX 3090; no se confirma compatibilidad con GPUs de menos VRAM.
- Sistema operativo: Linux, con NVMe y soporte de `O_DIRECT` e `io_uring`.
- Opciones de despliegue: motor M3TiS (`metis pull` / `metis run`), que expone una API HTTP local en el puerto 8080. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 313,5 tok/s en codegen Rust en caliente con DFlash2; sin datos para otras cargas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-M3TiS-v2 | 35B (MoE) | ~3B | 65.536 por defecto, hasta 256K | EXL3 3,65 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | ~3B | No disponible | Original y EXL3 de terceros | Apache 2.0 | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (MoE) | ~3B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 (`3.65bpw_h5_ng8`) | 35B (MoE) | ~3B | No disponible | EXL3 3,65 bpw | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo derivado y cuantizado: no es un modelo original, sino un empaquetado de terceros sobre Qwen4-35B-A3B; los resultados pueden diferir del modelo base por la cuantizacion EXL3 a 3,5 bpw en expertos.
- Variante abliterated: la eliminacion de mecanismos de rechazo incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no se recomienda su uso directo en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para este bundle ni para el modelo base en la informacion disponible.
- Idiomas: no se documenta la cobertura linguistica; el rendimiento fuera del ingles o el chino es incierto.
- Dependencia de hardware y software muy especificos: requiere Linux, NVMe, `O_DIRECT`/`io_uring` y el motor M3TiS; no hay soporte declarado para otros runtimes.
- Formato propietario: `experts.m3tis` (`M3TISPK3`) no es un formato estandar; la portabilidad a otras herramientas es limitada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar el fichero LICENSE del repo.
- Repo sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa del empaquetado.
- Datos inconsistentes en el repo: el conteo de parametros del safetensors (1.904 millones) no refleja el total del modelo; no debe interpretarse como tamano real del modelo.
- Contexto por defecto de 65.536 tokens: el modo de 256K depende de MFlashKV y de offload a NVMe, con la penalizacion de latencia correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-Abliterated-M3TiS-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Drafter DFlash2: https://huggingface.co/CanadaApollo6/Qwen4-35B-A3B-Dflash2
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
