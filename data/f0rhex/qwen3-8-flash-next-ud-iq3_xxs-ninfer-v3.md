# F0rhex/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 125.000 millones de parametros totales y aproximadamente 6.000 millones activos por token. Esta ficha concreta no es el modelo original, sino un artefacto de inferencia empaquetado por el usuario F0rhex para el motor NInfer v3, derivado de la cuantizacion dinamica UD-IQ3_XXS publicada por Unsloth a partir de los pesos originales en GGUF.

El modelo base combina 48 capas con 512 expertos enrutados cada una (10 activos por token), 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet, ademas de una torre de vision y un bloque MTP (multi-token prediction). El artefacto anade un borrador de decodificacion especulativa DFlash2 y una tabla de n-gramas externa para acelerar la generacion.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de gran tamano en hardware de consumo (el autor menciona la RTX 5090) mediante residencia de expertos en memoria de host o streaming desde disco, a costa de depender de un motor no estandar (NInfer-all) y de un formato propietario (`.ninfer`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 48 capas con 512 expertos enrutados (10 activos/token), 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) por token |
| Longitud de contexto | Hasta 32.768 tokens configurados en los ejemplos de ejecucion (`--max-context 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Mixta por tensor: expertos en IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL y Q2_0; proyecciones compartidas en Q6_K y Q8_0; router en BF16; torre de vision en BF16; MTP en Q8_0; borrador DFlash2 en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` propietario de NInfer v3 (54,66 GiB en un unico archivo); derivado de GGUF |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con enrutamiento disperso: cada una de las 48 capas contiene 512 expertos, de los cuales 10 se activan por token, lo que da los ~6B parametros activos sobre 125B totales. La capa de atencion no es uniforme: 12 capas usan atencion dispersa (QSA) con proyecciones Q6_K e indexador en BF16, mientras que 36 capas emplean Gated DeltaNet, un mecanismo de estado recurrente con proyecciones Q6_K (una capa con Q8_0 en query, key, value y gate). El modelo incorpora ademas bloques de hiper-conexion, un bloque MTP para prediccion multi-token y una torre de vision en BF16 de 0,9 GB con preprocesadores de imagen y video.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este artefacto es el empaquetado para NInfer v3: conserva los bloques ggml de cada tensor byte a byte (salvo las matrices inject de hiper-conexion, recuantizadas de F32 a Q8_0), incluye el bloque MTP y el borrador DFlash2 de decodificacion especulativa, y externaliza la tabla de n-gramas a un repositorio separado identificado por hash SHA-256.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 32.768 tokens en la configuracion de ejemplo.
- Procesamiento de imagen y video mediante la torre de vision incluida (pipeline `image-text-to-text`).
- Decodificacion especulativa con el borrador DFlash2, que acelera la generacion cuando los expertos residen en host.
- Prediccion multi-token (MTP) mediante el bloque dedicado en Q8_0.
- Salida estructurada (structured output) segun las notas de la release de NInfer-all.
- Reutilizacion de prefijos de prompt (prompt-prefix reuse) para conversaciones multi-turno.
- Hasta ocho peticiones concurrentes por instancia segun la release 2026-11-09.2.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente multimodal en estacion de trabajo: con la torre de vision en BF16 y 32K de contexto, el modelo puede analizar capturas de pantalla, diagramas o fotogramas de video y responder preguntas sobre ellos en local sobre una RTX 5090.
- Procesamiento de documentos largos: los 32.768 tokens de contexto permiten resumir contratos, informes o transcripciones extensas en una sola pasada sin troceado.
- Generacion asistida por n-gramas para texto repetitivo: la tabla de n-gramas externa acelera la decodificacion en tareas con alta previsibilidad lexica, como plantillas o documentacion tecnica.
- Servicio de inferencia con concurrencia limitada: las ocho peticiones simultaneas y la reutilizacion de prefijos lo hacen apto para un endpoint interno de prototipado con varios usuarios.
- Experimentacion en investigacion de MoE: el artefacto permite estudiar el comportamiento de residencia de expertos (host, disco, GPU) y medir el impacto del streaming en latencia y throughput.
- Despliegue con memoria RAM limitada: el modo `--expert-residency disk` mantiene los expertos en el archivo y los transmite a una cache en GPU, util para equipos sin RAM suficiente para page-lockear los 54,66 GiB.
- Evaluacion de decodificacion especulativa: comparar DFlash2 frente a la generacion estandar con `--spec` para medir la tasa de aceptacion del borrador en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto ocupa 54,66 GiB en disco y el modo `--expert-residency host` requiere page-lockear los expertos en RAM del sistema, con una cache en GPU para los mas usados.
- GPU recomendadas: el autor menciona la RTX 5090 como objetivo; no se detallan otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun la orientacion del autor hacia la RTX 5090, aunque con residencia parcial de expertos en host o disco.
- Opciones de despliegue: exclusivamente `ninfer-serve` de NInfer-all (rama `master`), release 2026-11-09.2 o posterior; las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles; dependen del modo de residencia de expertos y del uso del borrador DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto) | 125B | ~6B | 32.768 (config. ejemplo) | qwen-community-license-1.0 | `.ninfer` |
| Qwen3.8-Flash-Next (GGUF Unsloth UD-IQ3_XXS) | 125B | ~6B | No disponible | qwen-community-license-1.0 | GGUF |
| Qwen3.8-Flash-Next (original Qwen) | 125B | ~6B | No disponible | qwen-community-license-1.0 | safetensors (presumible) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo solo funciona con NInfer-all (rama `master`), no con las builds estandar de NInfer ni con llama.cpp, vLLM, Ollama o TGI.
- Requiere descargar por separado la tabla de n-gramas desde el repositorio `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3`; sin ella el motor no puede operar segun los ejemplos.
- La cuantizacion mixta agresiva (IQ2_S e IQ3_XXS en la mayoria de expertos) degrada la calidad respecto a los pesos originales en BF16.
- Las matrices inject de hiper-conexion se recuantizan de F32 a Q8_0, lo que introduce una perdida adicional no presente en el GGUF de origen.
- Licencia qwen-community-license-1.0: conviene revisar las restricciones de uso comercial antes de desplegar en produccion.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; aplican los habituales de los modelos de lenguaje de gran escala.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera del ingles y el chino sin evaluacion previa.
- El repositorio tiene 7 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-11-30): es un artefacto muy reciente y sin validacion comunitaria.
- El contexto maximo nativo del modelo base no se especifica; los 32.768 tokens son el valor de los ejemplos de ejecucion, no necesariamente el limite arquitectonico.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/F0rhex/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit del conversor: https://github.com/iamwavecut/ninfer-all/commit/2531b663a
- Commit de lectura de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla FP8 alternativa: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- GGUF del borrador DFlash2: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
