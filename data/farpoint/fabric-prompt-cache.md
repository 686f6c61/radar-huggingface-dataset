# Farpoint/fabric-prompt-cache

## Resumen

`Farpoint/fabric-prompt-cache` no es un modelo de lenguaje, sino un repositorio de artefactos auxiliares: ficheros de estado de llama.cpp (`.kvprefix.bin`) que encapsulan la caché de prompt (KV cache) del preámbulo fijo que utiliza la aplicación de escritorio Fabric. Su propósito es acelerar el arranque de la primera respuesta de un modelo local, evitando que este tenga que procesar de nuevo las instrucciones de Fabric y las descripciones de herramientas cada vez que se inicia el motor.

Cada fichero corresponde a una combinación exacta de modelo GGUF, build del motor de inferencia y versión de las instrucciones de Fabric. El repositorio ocupa 15,1 GB e incluye dos cachés: una para `Qwen3.8-27B-UD-Q4_K_XL.gguf` (1.915.317.992 bytes, 20.753 tokens de prompt) y otra para `Qwen3.5-9B-UD-Q4_K_XL.gguf` (837.444.112 bytes, 20.715 tokens). Ambas se generaron con el motor `victoria-mtp-b11512` en macOS sobre Apple silicon.

La relevancia de este repositorio es operativa más que algorítmica: demuestra un patrón de despliegue (precalentar la KV cache del prompt de sistema) que reduce el tiempo hasta el primer token en asistentes de código locales. No contiene pesos de modelo ni código ejecutable, y los ficheros solo son utilizables por Fabric, que valida SHA-256, modelo, build del motor y versión de instrucciones antes de cargarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; son estados KV de llama.cpp para modelos Qwen) |
| Parámetros totales | no disponible (el repo no contiene pesos; los modelos referenciados son de 27B y 9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el prompt cacheado ocupa 20.753 tokens para el 27B y 20.715 para el 9B) |
| Tipos de cuantización | Q4_K_XL (UD, unsloth dynamic) para los GGUF de destino |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; los modelos de origen son Apache 2.0 según sus model cards |
| Formato de pesos | `.kvprefix.bin` (estado guardado de llama.cpp) más `.manifest.json` con hashes y dependencias; sin pesos |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay entrenamiento ni arquitectura de red neuronal definida en este repositorio. Los artefactos son volcados del estado interno de llama.cpp tras procesar un prefijo de prompt fijo. Cada `.kvprefix.bin` contiene las activaciones de atención y estado recurrente correspondientes a 20.753 tokens (27B) o 20.715 tokens (9B) de instrucciones y descripciones de herramientas de Fabric.

La innovación técnica es el uso de decodificación especulativa con modelo borrador: la caché del 27B se generó junto al draft model `Qwen3.8-27B-DFlash2-Q4_K_M.gguf` de `z-lab/Qwen3.8-27B-DFlash2-GGUF`, lo que sugiere que Fabric emplea speculative decoding con DFlash2 para acelerar la generación. Los ficheros están atados a un build concreto (`victoria-mtp-b11512`) y a la plataforma macOS/Apple silicon; cualquier desviación invalida la carga.

## Capacidades

- Precarga de la KV cache del prompt de sistema de Fabric para reducir el tiempo hasta el primer token de minutos a segundos en portátiles.
- Integración con modelos Qwen3.8-27B y Qwen3.5-9B en cuantización Q4_K_XL vía llama.cpp.
- Verificación de integridad mediante SHA-256 y `.manifest.json` (hash completo y dependencias).
- Compatibilidad con decodificación especulativa (draft model DFlash2) en el caso del 27B.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües por sí mismo: esas capacidades residen en los modelos subyacentes.
- No soporta agentes ni multi-step reasoning de forma autónoma; solo cachea el contexto inicial que Fabric usa para el asistente de código.

## Casos de uso

- Arranque rápido de un asistente de código local en Fabric: cargar el `.kvprefix.bin` correspondiente al modelo descargado evita reprocesar 20.753 tokens de instrucciones y reduce la latencia inicial a un par de segundos en Apple silicon.
- Despliegue en portátiles con recursos limitados: al eliminar el coste de prefill del prompt de sistema, el modelo 9B en Q4_K_XL puede responder la primera consulta sin esperas de minutos.
- Reproducibilidad de entornos de desarrollo: el manifiesto y los hashes permiten fijar exactamente la combinación modelo-motor-instrucciones usada en un equipo.
- Distribución de configuraciones precalentadas: equipos que despliegan Fabric pueden empaquetar la caché junto al GGUF para estandarizar el comportamiento entre máquinas.
- Evaluación comparativa de latencia: sirve para medir la mejora de time-to-first-token entre arranque en frío y arranque con caché precargada.
- Referencia de ingeniería para otros proyectos: ilustra cómo serializar y versionar estados KV de llama.cpp para prompts de sistema largos en asistentes con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que el arranque pasa de "minutos" a "un par de segundos" en un portátil, sin cifras de throughput ni latencia medidas.

## Requisitos de hardware

- VRAM/RAM: la caché del 27B ocupa 1,92 GB y la del 9B 0,84 GB, adicionales a la memoria necesaria para los pesos GGUF Q4_K_XL (aproximadamente 15-16 GB para el 27B y 5-6 GB para el 9B, estimación no confirmada en la información disponible).
- GPU recomendadas: no disponible; la model card solo documenta macOS sobre Apple silicon con el motor `victoria-mtp-b11512`.
- Cabe en GPU de consumo: el 9B en Q4_K_XL es viable en GPUs con 8-12 GB; el 27B requiere 16-24 GB o memoria unificada en Apple silicon. No confirmado por el autor.
- Opciones de despliegue: exclusivamente la aplicación Fabric con su motor llama.cpp integrado; no es compatible con vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: no disponibles numéricamente; la única referencia es la reducción del arranque inicial.

## Comparativa con modelos similares

| Aspecto | Farpoint/fabric-prompt-cache | Caché de prompt nativa de llama.cpp (`--prompt-cache`) | KV cache de vLLM (prefix caching) |
|---|---|---|---|
| Naturaleza | Artefacto precalculado para una app concreta | Fichero generado localmente por el usuario | Mecanismo en memoria del servidor |
| Portabilidad | Nula fuera de Fabric | Alta dentro de llama.cpp | Alta dentro de vLLM |
| Verificación de integridad | SHA-256 y manifiesto | No | No |
| Modelos cubiertos | Qwen3.8-27B y Qwen3.5-9B (Q4_K_XL) | Cualquiera | Cualquiera |
| Licencia | no disponible | MIT (llama.cpp) | Apache 2.0 (vLLM) |

No se dispone de comparativas de rendimiento publicadas entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros no contienen pesos: sin el GGUF exacto referenciado no sirven para nada.
- Solo funcionan con la combinación exacta de modelo, build del motor (`victoria-mtp-b11512`), versión de instrucciones de Fabric y plataforma (macOS/Apple silicon); cualquier cambio invalida la caché.
- No son utilizables en otros programas, otros modelos ni otras builds de llama.cpp.
- El repositorio no declara licencia propia; el uso comercial depende de las licencias de los modelos de origen (Apache 2.0 según sus model cards) y de los términos de Fabric.
- El tamaño del repositorio (15,1 GB) implica costes de descarga y almacenamiento considerables.
- Riesgo de obsolescencia: los ficheros antiguos se conservan solo porque versiones instaladas de Fabric los solicitan por nombre; nuevas versiones generarán artefactos distintos.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el artefacto no genera contenido por sí mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Farpoint/fabric-prompt-cache
- Aplicación Fabric: https://codewithfabric.com
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF Qwen3.8-27B (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Draft model DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF Qwen3.5-9B (unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Licencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
