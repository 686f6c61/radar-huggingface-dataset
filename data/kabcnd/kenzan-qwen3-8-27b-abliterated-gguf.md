# kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF

## Resumen

Kenzan-Qwen3.8-27B-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo Huihui-Qwen3.8-27B-abliterated, publicada por el usuario kabcnd. Se trata de una variante "abliterated" (sin las capas de rechazo habituales) del Qwen3.8-27B, orientada a generacion de texto conversacional sin restricciones de censura, y empaquetada con un esquema de cuantizacion ternaria propietario denominado Kenzan (etiquetas `ternary`, `ptq1_0`, `q4_1`, `1.75-bit`) pensado para ejecucion eficiente en Apple Silicon mediante Metal y llama.cpp.

El modelo cuenta con 26.895.998.464 parametros (aproximadamente 27B) y el repositorio ocupa 6,9 GB, lo que refleja la compresion agresiva del esquema ternario combinado con cuantizacion q4_1. Incorpora innovaciones como decodificacion especulativa (`speculative-decoding`, `dflash2`) y un enrutador propio (`kenzan-router`) con libros de codigos (`codebook`). Su relevancia actual radica en ofrecer un modelo de ~27B ejecutable en hardware de consumo Apple Silicon con un peso en disco inferior a 7 GB, algo inusual para ese numero de parametros.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face; no se ha publicado informacion detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B, tipo transformer presumiblemente; no confirmado) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ternario 1.75-bit (`ptq1_0`), `q4_1`, con codebook y kenzan-router |
| Idiomas soportados | en, zh, ru |
| Licencia | mitnc-1.0 (etiquetada como `license:other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Acceso | restringido (gated) en Hugging Face |
| Tamano del repositorio | 6,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Los metadatos indican que el modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Huihui-Qwen3.8-27B-abliterated, que a su vez es una version "abliterated" del Qwen3.8-27B: se han eliminado o atenuado las direcciones de rechazo en el espacio de activaciones para reducir la censura del modelo.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion Kenzan: cuantizacion ternaria a 1,75 bits por parametro con libros de codigos (`codebook`), un enrutador (`kenzan-router`) y soporte de decodificacion especulativa (`dflash2`). El objetivo declarado en las etiquetas es la ejecucion en Apple Silicon mediante Metal y llama.cpp, con un peso total de 6,9 GB para un modelo de ~27B. No se detalla la metodologia de calibracion ni la perdida de calidad asociada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Modo "uncensored" / abliterated: menor probabilidad de rechazo ante peticiones sensibles.
- Decodificacion especulativa (`speculative-decoding`, `dflash2`) para acelerar la inferencia.
- Ejecucion optimizada en Apple Silicon con Metal via llama.cpp.
- Soporte de cuantizacion ternaria con libros de codigos y enrutador propio (Kenzan).
- Capacidades de razonamiento, codigo o matematicas: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el modelo cabe en 6,9 GB, por lo que puede cargarse en portatiles y equipos de sobremesa con memoria unificada de 16 GB o mas usando llama.cpp con backend Metal.
- Generacion de texto creativo sin filtros: la variante abliterated permite explorar generacion narrativa o de ficcion con menos rechazos, util en prototipos de escritura asistida.
- Investigacion sobre cuantizacion ternaria: el modelo sirve como caso de estudio del esquema Kenzan (1,75 bits, codebook, router) para medir perdida de calidad frente a cuantizaciones q4_1 o q8_0 estandar.
- Evaluacion de decodificacion especulativa: con `dflash2` y `speculative-decoding`, es util para comparar throughput frente a decodificacion autoregresiva clasica en llama.cpp.
- Aplicaciones multilingues limitadas a en/zh/ru: traduccion o asistencia conversacional en esos tres idiomas en entornos de bajos recursos.
- Despliegue en entornos con restricciones de almacenamiento: dado el peso reducido (6,9 GB), encaja en contenedores o dispositivos con disco limitado donde un 27B en fp16 no cabria.
- Experimentacion con modelos base abliterated: permite evaluar el efecto de la abliteration sobre seguridad y utilidad en un checkpoint derivado de Qwen3.8-27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio pesa 6,9 GB; con cuantizacion ternaria 1,75-bit y q4_1, se espera un uso de memoria cercano a 7-9 GB en funcion de la longitud de contexto y del overhead de llama.cpp (estimacion, no confirmada).
- GPU recomendadas: Apple Silicon con Metal (M1/M2/M3/M4, especialmente configuraciones con 16 GB o mas de memoria unificada), segun las etiquetas del modelo.
- GPU consumer NVIDIA: compatible con llama.cpp en principio, pero no se documenta soporte especifico del esquema Kenzan fuera de Apple Silicon.
- Opciones de despliegue: llama.cpp (principal, con backend Metal), y potencialmente cualquier runtime que soporte GGUF; vLLM, TGI u Ollama no estan confirmados para este formato ternario propietario.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa (`dflash2`) como mecanismo de aceleracion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kenzan-Qwen3.8-27B-Abliterated-GGUF | ~27B | no disponible | mitnc-1.0 (gated) | GGUF, acceso restringido | Cuantizacion ternaria 1,75-bit, Apple Silicon |
| Huihui-Qwen3.8-27B-abliterated (base) | ~27B | no disponible | no disponible | Hugging Face | Version abliterated sin cuantizar |
| Qwen3.8-27B (original) | ~27B | no disponible | no disponible | Hugging Face | Modelo base sin abliteration ni cuantizacion Kenzan |

No se dispone de datos suficientes para comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Modelo "abliterated": reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o inseguro en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones; el proceso de cuantizacion ternaria a 1,75 bits puede degradar la calidad respecto al modelo base en fp16.
- Cobertura linguistica limitada a en, zh y ru; no se garantiza un buen rendimiento en castellano.
- Licencia `mitnc-1.0` con etiqueta `license:other` en el Hub: conviene revisar los terminos exactos antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face para descargar los pesos.
- Esquema de cuantizacion propietario (Kenzan): puede no ser compatible con todos los runtimes GGUF; el soporte fuera de llama.cpp con Metal no esta confirmado.
- No hay informacion publicada sobre longitud de contexto, datos de entrenamiento ni benchmarks; la evaluacion en produccion requerira pruebas propias.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
