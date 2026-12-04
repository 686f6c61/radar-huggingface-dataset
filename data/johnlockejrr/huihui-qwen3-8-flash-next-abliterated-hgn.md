# johnlockejrr/Huihui-Qwen3.8-Flash-Next-abliterated-HGN

## Resumen

Huihui-Qwen3.8-Flash-Next-abliterated-HGN es una conversion comunitaria del modelo huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated al formato de pesos HGN v2, utilizado por el servidor de inferencia halogen-flash-server sobre hardware AMD Strix Halo (gfx1151). El modelo base es una version "abliterated" (sin censura, con el filtrado de seguridad reducido mediante la tecnica de abliteration) de Qwen/Qwen3.8-Flash-Next, un modelo de arquitectura MoE de la familia Qwen.

La relevancia de esta ficha es doble: por un lado documenta un modelo sin censura orientado a investigacion, y por otro ilustra un formato de pesos propietario (.hgn) que no es compatible con transformers, vLLM ni llama.cpp, sino que requiere montarse en el contenedor halogen-flash-server. El repositorio ocupa 118,8 GB en total, con un checkpoint principal de 62,1 GiB, una tabla n-gram de 47,7 GiB y una torre de vision opcional de 0,84 GiB.

Se trata de una conversion no cualificada por los autores de los proyectos upstream: la conversion y la verificacion se completaron, pero no hay registros de carga, generacion, velocidad ni calidad en el servidor de destino. Los pesos estan en formato de 4 bits (I4R para expertos enrutados) y el modelo solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion y atencion lineal, cabezal MTP, torre de vision y tabla n-gram; derivada de Qwen3.8-Flash-Next |
| Parametros totales | no disponible (la tabla n-gram asociada tiene 51B parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato HGN v2 de 4 bits: expertos enrutados I4R, mezcladores hyper-connection Q6G64, tabla n-gram FP8, torre de vision BF16, tensores de paso BF16/F32 |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | .hgn (HGN v2, spec 1.1.0); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) que incorpora atencion lineal, un cabezal MTP (multi-token prediction) para decodificacion especulativa, una torre de vision y una tabla de busqueda n-gram de 51B parametros en FP8. La version abliterated de huihui-ai elimina las direcciones de rechazo del modelo original mediante abliteration, reduciendo significativamente el filtrado de seguridad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La conversion a HGN v2 se realizo con el conversor Quat3rnion/bf16-to-hgn, perfil v2, politica `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, con `--ht-beam 128` y semilla 0, sobre una RTX 3090 (sm_86). El proceso convirtio 1.658 tensores de origen en 2.349 tensores de salida, procesando 231,2G valores en 23 minutos y 43 segundos. La verificacion reporta `provenance_attested: true` y ningun tensor supera el 5% de error relativo. El error de cuantizacion es del 0,939% en expertos enrutados, 0,75% en LM head, 0,62-0,69% en proyecciones de atencion, 0,61-0,62% en expertos compartidos y aproximadamente 0,07% en mezcladores hyper-connection y tabla n-gram.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y decodificacion especulativa mediante el cabezal MTP incluido en el checkpoint.
- Procesamiento de vision si se monta la torre de vision opcional (`qwen38-flash-next-vision.hgn`); sin ella el motor es solo texto.
- Recuperacion aumentada mediante tabla n-gram de 51B parametros en FP8.
- Modelo sin censura: el filtrado de seguridad esta significativamente reducido, lo que permite generar contenido que el modelo original rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin censura frente a su version original, comparando respuestas ante prompts sensibles en entornos controlados.
- Despliegue en hardware AMD Strix Halo: el formato HGN v2 esta disenado para el servidor halogen-flash-server sobre gfx1151, lo que permite ejecutar un MoE de gran tamano en un equipo de escritorio con GPU integrada de AMD.
- Procesamiento de documentos en ingles y chino: la ventana de contexto (no disponible) y la tabla n-gram facilitan tareas de resumen y extraccion sobre corpus bilingues.
- Analisis de imagenes con la torre de vision opcional: montando `qwen38-flash-next-vision.hgn` se habilita la descripcion de imagenes y el razonamiento visual en el mismo motor.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion o guiones donde el filtrado del modelo original resulta limitante, siempre con revision humana.
- Evaluacion de formatos de cuantizacion: el repositorio documenta errores de cuantizacion por familia de tensores, lo que lo convierte en un caso de estudio para medir el impacto de I4R, Q6G64 y FP8 en la calidad de un MoE.
- Pruebas de decodificacion especulativa: el cabezal MTP incluido permite experimentar con tecnicas de aceleracion de inferencia en el servidor halogen-flash-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas de velocidad y calidad en halogen-flash-server no se han registrado, y que la salida CUDA no se ha comparado byte a byte con el backend CPU.

## Requisitos de hardware

- VRAM/residencia: aproximadamente 62 GiB para el checkpoint principal (`model.hgn`), mas la tabla n-gram mapeada en memoria de 47,7 GiB. Total del repositorio: unos 111 GiB.
- GPU objetivo: AMD Strix Halo (gfx1151), segun el formato HGN v2 y el servidor halogen-flash-server.
- La conversion se realizo en una RTX 3090 (sm_86), pero el conversor documenta CUDA como cualificado en sm_89; la comparacion byte a byte con el backend CPU no se realizo.
- No cabe en GPUs de consumo convencionales por el tamano del checkpoint y la tabla n-gram; esta pensado para el ecosistema Strix Halo.
- Opciones de despliegue: exclusivamente halogen-flash-server (contenedor). No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-Flash-Next-abliterated-HGN (este) | no disponible (MoE) | no disponible | .hgn (HGN v2) | qwen-community-1.0 | Hugging Face, 436 descargas |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible (MoE) | no disponible | safetensors BF16 | qwen-community-1.0 | Hugging Face (modelo base) |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible (MoE) | no disponible | .hgn (HGN v2) | no disponible | Hugging Face (version stock sin abliteration) |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors | qwen-community-1.0 | Hugging Face (modelo original) |

## Limitaciones y advertencias

- Modelo sin censura: el filtrado de seguridad esta significativamente reducido; puede producir contenido sensible, controvertido o inapropiado. Los autores originales recomiendan uso de investigacion o controlado, monitorizacion de salidas y evitar su uso directo en aplicaciones comerciales de cara al publico.
- Formato propietario: los pesos .hgn no cargan en transformers, vLLM ni llama.cpp; requieren el contenedor halogen-flash-server.
- Conversion no cualificada: no hay registros de carga ni generacion en el servidor de destino, ni benchmarks de velocidad o calidad.
- La comparacion byte a byte entre backend CUDA y CPU no se realizo; el conversor solo esta cualificado en sm_89 y esta conversion uso sm_86.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Restricciones de licencia: Qwen Community License 1.0, que debe acompanar a las copias de los pesos; revisar sus terminos para uso comercial.
- El modelo depende de la tabla n-gram (`qwen38-flash-next-ngram.hgn`), que es obligatoria y debe mantenerse junto a `model.hgn`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Huihui-Qwen3.8-Flash-Next-abliterated-HGN
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version stock en HGN: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Servidor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Conversor: https://github.com/Quat3rnion/bf16-to-hgn
- Especificacion del formato: https://github.com/jtsylve/hgn-spec
