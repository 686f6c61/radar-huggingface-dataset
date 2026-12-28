# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen

Mango-Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de una distribucion orientada a inferencia local en CPU y configuraciones hibridas CPU/GPU, con enfasis en llama.cpp e ik_llama.cpp, que emplea cuantizacion de precision mixta y un cabezal drafter ("mtphead") separado de 1,61 GB para acelerar la decodificacion.

El modelo base es un Mixture-of-Experts de Qwen con 35B parametros totales y 3B activos (segun la nomenclatura A3B), etiquetado por el autor con la arquitectura `qwen4exp`. La ficha del autor lo presenta como su opcion por defecto para inferencia en CPU ("PROVEN / RECOMMENDED"), con variante censurada estandar y una hermana sin censura (Durian). El repositorio ocupa 35,8 GB y acumula 5.960 descargas y 4 likes en el momento de la consulta.

Su relevancia actual radica en que permite ejecutar un MoE de 35B en equipos sin GPU dedicada o con VRAM limitada mediante perfiles de memoria reducida (chat en 4 bits por defecto desde el motor v1.2.5), a costa de pequenas variaciones en el texto generado. La licencia es propia del autor (aidevgen-community-license-1.0), no estandar, lo que exige revision antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts); arquitectura declarada en GGUF: `qwen4exp`; transformer segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun el identificador A3B del modelo base; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | GGUF con precision mixta; el cabezal drafter se publica en Q5_K; no se detallan los tipos exactos del cuerpo principal |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (`other`, con enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp / aidevgen engine) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token. El autor etiqueta la arquitectura interna en GGUF como `qwen4exp` y la comparte con otros modelos de su catalogo (Cherry, Kiwi, Durian, Ternberry). La cuantizacion emplea precision mixta y un archivo adicional de decodificacion especulativa (`mtphead-Qwen4-35B-A3B-Q5_K.gguf`, 1,61 GB), que actua como drafter y cuyos tokens son verificados por el modelo principal.

No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO, ni en la model card del autor ni en la informacion disponible del modelo base. La model card menciona un modo de chat en 4 bits por defecto desde el motor v1.2.5 (salvo el perfil `exact`), con la opcion de restaurar precision de 16 bits mediante `--chat-bits 16` o `-ctk f16 -ctv f16` en `llama-server`. Tambien documenta un aumento medido del 16,9 % en velocidad (24,4 a 28,6 tok/s en un Ryzen 9 5900X con 12 hilos) al pasar del motor v1.2.1 al v1.2.2, atribuido al conjunto de ajustes automaticos para modelos `qwen4exp`, al perfil `balanced` y a `--mtp-override`.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline `text-generation`.
- Razonamiento y generacion de codigo: capacidades inferidas por la naturaleza del modelo base Qwen4; no hay evaluacion publicada en la ficha.
- Decodificacion especulativa mediante cabezal drafter (MTP), con verificacion por parte del modelo principal, lo que acelera la generacion en CPU.
- Inferencia en CPU pura, en GPU o en modo hibrido (`--where cpu`, `gpu`, `hybrid`).
- Ejecucion con memoria insuficiente: el autor indica que el modelo puede ejecutarse aunque no quepa completo en memoria, a costa de velocidad.
- Compatibilidad con `llama-server` y endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de plantillas Jinja (`--jinja` en el ejemplo de arranque).

## Casos de uso

- Asistente local sin GPU: ejecutar el modelo en un equipo de escritorio con CPU de varios nucleos (el autor reporta 28,6 tok/s en un Ryzen 9 5900X con 12 hilos), adecuado para asistentes personales y prototipos sin coste de nube.
- Servidor de chat en estaciones de trabajo con VRAM limitada: los perfiles hibridos permiten descargar capas a CPU mediante `-ot "per_layer_token_embd.weight=CPU"` y `-ngl 0`, facilitando atender peticiones en tarjetas de gama media.
- Despliegue en entornos aislados o sin conectividad: al ser un GGUF autocontenido con llama.cpp, se instala en redes internas donde no se permite acceso a APIs externas.
- Prototipado rapido de aplicaciones de texto en ingles: el arranque con `aidevgen --model mango` unifica la descarga, la eleccion de dispositivo y el perfil de memoria, reduciendo la friccion en pruebas tempranas.
- Evaluacion comparada de cuantizaciones: al existir variantes como Cherry (GPU) y Durian (sin censura), permite medir diferencias de calidad y velocidad entre perfiles de memoria y bits de chat.
- Generacion por lotes con requisitos moderados de latencia: la decodificacion especulativa con el cabezal MTP reduce el tiempo por token en CPU y es util para tareas de resumen o clasificacion sobre volumenes medianos.
- Base para investigacion en decodificacion especulativa en CPU: el repositorio expone la configuracion del drafter y los perfiles `dld`, lo que permite estudiar el equilibrio entre velocidad y fidelidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Unicas cifras de rendimiento documentadas:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de generacion (CPU) | 24,4 tok/s con motor v1.2.1 | Ryzen 9 5900X, 12 hilos, ejecucion corta emparejada (2 ciclos alternos) |
| Velocidad de generacion (CPU) | 28,6 tok/s con motor v1.2.2 (+16,9 %) | Mismo hardware y configuracion de lanzador |

## Requisitos de hardware

- Tamanos de archivo: repositorio completo de 35,8 GB; cabezal drafter `mtphead-Qwen4-35B-A3B-Q5_K.gguf` de 1,61 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el recuento de parametros no esta verificado, por lo que no se infieren cifras de VRAM.
- El modelo puede ejecutarse sin caber completo en memoria; la cantidad de memoria disponible determina la velocidad, no la viabilidad de la ejecucion (segun el autor).
- GPU: el autor diferencia perfiles `cpu`, `gpu` e `hybrid`, pero no enumera modelos concretos (A100, H100, RTX 4090 u otros).
- Opciones de despliegue: aidevgen engine v1.2.6 (recomendado), llama.cpp / llama-server, ik_llama.cpp; integracion con `llama-server.exe` y plantillas Jinja.
- Latencia y throughput: solo se documenta el throughput en CPU indicado en la seccion anterior; no hay datos de latencia ni de GPU en la informacion disponible.
- Ajustes relevantes de despliegue: `-c 8192 -np 1 --jinja -t 8` en el ejemplo de arranque; `--mtp-override` requiere motor v1.2.1 o posterior; `--dld-profile exact_fast` requiere v1.2.4 o posterior.

## Comparativa con modelos similares

| Modelo | Relacion | Formato | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aidevgen/Mango-Qwen4-35B-A3B-GGUF | Este modelo | GGUF, precision mixta | 35B totales, 3B activos | No disponible | aidevgen-community-license-1.0 | Hugging Face, 5.960 descargas |
| aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF | Variante GPU del mismo base | GGUF | 35B totales, 3B activos | No disponible | aidevgen (no detallada en la informacion) | Hugging Face |
| aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF | Variante sin censura del mismo base | GGUF | 35B totales, 3B activos | No disponible | aidevgen (no detallada en la informacion) | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base original | No detallado | 35B totales, 3B activos | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con modelos de terceros de tamano equivalente (por ejemplo, otros MoE de ~30-40B) ni de datos de benchmarks que permitan contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia propietaria `aidevgen-community-license-1.0` (categoria `other`): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial o redistribucion.
- Solo soporta ingles segun el campo `language`: el rendimiento en castellano no esta garantizado ni evaluado.
- Cuantizacion de precision mixta y chat en 4 bits por defecto desde el motor v1.2.5 (salvo perfil `exact`): las respuestas pueden variar en redaccion; para mayor fidelidad hay que usar `--chat-bits 16` o `-ctk f16 -ctv f16`.
- Dependencia de un motor concreto: la model card exige aidevgen engine v1.2.1 o posterior para el drafter, y v1.2.4 o posterior para los ejemplos con `--dld-profile exact_fast`; builds antiguas rechazan `--mtp-override`.
- Incidencia conocida y corregida: el archivo renombrado de `mtp-Qwen4-35B-A3B-Q5_K.gguf` a `mtphead-Qwen4-35B-A3B-Q5_K.gguf` causaba cierres al inicio en versiones anteriores; si se usa v1.2.1 puede ser necesario borrar el archivo cacheado.
- Las cifras de velocidad publicadas son estimaciones del autor en un unico hardware (Ryzen 9 5900X, 12 hilos) y con ejecuciones cortas emparejadas; no constituyen una evaluacion independiente.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones al respecto en la informacion disponible.
- Dimensiones de contexto y requisitos de VRAM no documentados: no deben asumirse a partir del identificador del modelo.
- La etiqueta `conversational` y la finalidad de chat implican que el uso en tareas de codigo o matematicas requerira validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Web del autor: https://aidevgen.org
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guia de uso del motor: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Variante sin censura: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante GPU: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
