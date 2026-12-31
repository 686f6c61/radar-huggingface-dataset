# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF en dos shards del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen dentro de su ronda de optimizacion para ejecucion local en CPU. La arquitectura del modelo base es MoE con atencion y DeltaNet, identificada en los metadatos GGUF como `qwen4exp`, con 56.376.690.560 parametros totales.

La particularidad de esta variante es que se trata de un candidato de investigacion evaluado y finalmente no elegido por su autor: se descarto como perfil por defecto en favor de Mango porque, aunque obtiene mejor calidad (KLD media de 0,0804 frente a 0,099 de Mango), su velocidad en CPU cae un 7,1% (18,55 tok/s frente a 19,97 tok/s). Se mantiene publica por transparencia de investigacion y como opcion orientada a calidad.

Su interes actual es doble: sirve como referencia documentada de un proceso de seleccion de cuantizaciones con reglas pre-registradas y como ejemplo de receta mixta de precision por tensor en modelos MoE, manteniendo atencion y proyecciones criticas en Q6_K/Q8_0 a costa de un mayor ancho de banda por token (2,32 GB/token frente a 2,10 GB/token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con DeltaNet y atencion; identificador GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Receta mixta: Q4_K en `dn_in` (proyeccion de entrada de DeltaNet) y mixers `hc` (hyper-connection); Q6_K en atencion (`attn`); Q4_K en cabeza de salida (`head`); Q8_0 en `ssm_out` y experto compartido (`shexp`); expertos enrutados sin modificar respecto a la release original de Unsloth |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other` en el Hub) |
| Formato de pesos | GGUF en dos shards (22,79 GB + 11,52 GB), tamano de repo 34,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes hifridos: proyecciones de entrada de DeltaNet (`dn_in`), mixers de hyper-connection (`hc`), capas de atencion (`attn`), salida de estado (`ssm_out`) y expertos compartidos (`shexp`), ademas de expertos enrutados. Pomelo no es un modelo entrenado desde cero, sino una cuantizacion de ese base en la que se aplica una receta densa-mixta por tensor para proteger los bytes que se leen en cada paso con mayor precision.

La receta prioriza la calidad frente al rendimiento: frente a Yuzu (otra variante de la misma ronda) mantiene mas tensores en Q6_K y Q8_0, lo que se traduce en un coste estimado de 2,32 GB/token frente a los 2,10 GB/token de Mango. Los expertos enrutados se dejan tal como estaban en la publicacion original de Unsloth. En la evaluacion se usa decodificacion especulativa MTP con 1 token de adelanto ejecutada con ik_llama.cpp y las banderas de velocidad de aidevgen (`--dld-profile exact_fast`, con el stack completo `AIDEV_*`). No hay informacion disponible sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el materiado proporcionado.

## Capacidades

- Generacion de texto conversacional en ingles, con la tarea declarada como `conversational` y `text-generation`.
- Razonamiento y respuesta a preguntas de precision evaluadas en un conjunto de 300 preguntas (97,7% de acierto frente al 96,0% del fichero original).
- Ejecucion local en CPU mediante llama.cpp (b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Compatibilidad con decodificacion especulativa MTP (1 token adelantado) en el motor aidevgen con ik_llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Soporte de tool calling, agentes y multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente de generacion de texto.
- Multilingue: no disponible; el modelo declara unicamente ingles.

## Casos de uso

- Evaluacion de calidad de cuantizaciones: como variante de referencia con la KLD mas baja de su ronda (0,0804), permite medir la perdida real de calidad de otros ficheros GGUF de Qwen4-35B-A3B frente al original.
- Investigacion experimental sobre cuantizacion mixta por tensor: la receta (Q6_K en atencion, Q8_0 en experto compartido, Q4_K en el resto de tensores densos) sirve para validar modelos de coste en bytes por token.
- Reproduccion de decisiones de seleccion: el card documenta reglas pre-registradas (IC del 95% de precision >= -2 y velocidad >= 97% de Mango) y los resultados que llevaron a descartar la variante, lo que lo hace util como caso practico de metodologia.
- Despliegue local en CPU con prioridad de calidad: en equipos sin GPU (la medicion se hizo sobre un Ryzen 9 5900X) permite obtener respuestas en ingles con la mejor calidad observada de la ronda a 18,55 tok/s, aceptando la penalizacion de velocidad.
- Comparativa de ancho de banda de memoria en inferencia: los datos de 2,32 GB/token frente a 2,10 GB/token permiten calibrar estimaciones de throughput en otras plataformas antes de invertir en hardware.
- Pruebas de integracion con llama.cpp e ik_llama.cpp: al ser GGUF estandar de arquitectura `qwen4exp`, sirve para verificar compatibilidad de versiones de motor (b12969+) y de banderas de cache KV en 16 bits (`-ctk f16 -ctv f16`).
- Punto de partida para derivados: por su licencia comunitaria y su receta documentada, es un fichero base sobre el que experimentar con cuantizaciones mixtas adicionales.

## Benchmarks y rendimiento

| Metrica | Pomelo | Referencia | Diferencia |
|---|---|---|---|
| KLD media frente al fichero original (held-out) | 0,0804 | Mango: 0,099 | Inferior en Pomelo (mejor) |
| Mismo token top-1 | 89,06% | No disponible | No disponible |
| Precision en test de 300 preguntas | 97,7% | Fichero original: 96,0% | +1,67 puntos; IC 95% [+0,00, +3,67]; McNemar p = 0,125 (no significativo) |
| Velocidad en CPU (ik_llama.cpp, MTP 1, Ryzen 9 5900X, medicion consecutiva) | 18,55 tok/s | Mango: 19,97 tok/s | -7,1% |
| Coste estimado por token | 2,32 GB/token | Mango: 2,10 GB/token | +10,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: aproximadamente 34 GB en dos shards (22,79 GB + 11,52 GB), que deben descargarse en la misma carpeta.
- VRAM estimada: no disponible. La receta esta orientada a ejecucion en CPU; la medicion publicada es con CPU y no con GPU.
- GPU recomendadas: no disponibles. El launcher de aidevgen puede seleccionar librerias para distintos tipos de tarjeta mediante `--library NAME`, pero segun el propio card ninguna de esas librerias se ejecuto en un dispositivo real.
- Encaje en GPU de consumo: no disponible; el modelo base de 56,4 millardos de parametros totales no esta pensado para tarjetas de consumo con el fichero completo sin cuantizacion adicional.
- Opciones de despliegue: llama.cpp (b12969 o superior), ik_llama.cpp, motor aidevgen (v1.2.4 o superior para los comandos del card; v1.2.7 es la release actual), launcher para Windows y Linux.
- Latencia y throughput: 18,55 tok/s en CPU Ryzen 9 5900X con ik_llama.cpp y MTP 1, frente a 19,97 tok/s de Mango.
- Notas de memoria: desde la version 1.2.5 del motor, todos los perfiles salvo `exact` usan memoria de chat en 4 bits, lo que modifica la redaccion de las respuestas; para 16 bits, usar `--chat-bits 16` o `-ctk f16 -ctv f16` con `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Calidad (KLD) | Velocidad CPU | Licencia | Estado |
|---|---|---|---|---|---|---|
| Pomelo (esta ficha) | 56.376.690.560 | No disponible | 0,0804 | 18,55 tok/s | aidevgen-community-license-1.0 | Investigacion, no elegido |
| Mango | No disponible | No disponible | 0,099 | 19,97 tok/s | aidevgen-community-license-1.0 (derivada del mismo base) | Perfil CPU por defecto |
| Cherry (GPU) | No disponible | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Perfil GPU |
| Kiwi (1 bit) | No disponible | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Perfil 1-bit |
| Ternberry (ternary) | No disponible | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Perfil ternario |
| Durian (sin censura) | No disponible | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Perfil sin censura |

En resumen, dentro de la misma familia de derivados de Qwen4-35B-A3B, Pomelo es la variante con menor KLD y mejor precision medida, mientras que Mango domina en velocidad; Cherry, Kiwi, Ternberry y Durian cubren objetivos distintos (GPU, 1 bit, ternario y sin censura) sin datos de rendimiento publicados en la informacion disponible.

## Limitaciones y advertencias

- El propio autor indica explicitamente que esta variante no se recomienda para produccion: fue evaluada y no seleccionada, y el perfil por defecto es Mango.
- Licencia no estandar: aidevgen-community-license-1.0 (`license: other`), con condiciones de uso comercial que deben revisarse en el fichero LICENSE antes de cualquier despliegue.
- Modelo unicamente en ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como modelo de generacion de texto con cuantizacion, existe deriva respecto al original (89,06% de mismo token top-1 y KLD 0,0804).
- Memoria de chat en 4 bits por defecto con el motor aidevgen (perfiles distintos de `exact`) desde v1.2.5, lo que altera la redaccion de las respuestas; para fidelidad usar `--chat-bits 16` o `-ctk f16 -ctv f16`.
- Las cifras publicadas se midieron antes de la version 1.2.5 del motor; coinsiderar que las releases desde 1.2.3 son mas rapidas en NVIDIA en las pruebas del autor, aunque no hay datos concretos para esta variante.
- El modelo no fue incluido en los tests del perfil `exact_fast`, por lo que no hay garantias de que la configuracion recomendada para CPU haya sido validada con este fichero.
- El launcher no selecciona esta variante automaticamente; requiere ejecucion manual con el comando avanzado.
- No hay informacion disponible sobre sesgos conocidos ni sobre los datos de entrenamiento del modelo base.
- El fichero ocupa unos 34 GB en disco y necesita cargar los dos shards en la misma carpeta; tenerlo en cuenta para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (perfil CPU recomendado): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Yuzu (misma ronda de cuantizacion): https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1 bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio de aidevgen: https://aidevgen.org
- Licencia: fichero LICENSE dentro del repositorio del modelo en Hugging Face
