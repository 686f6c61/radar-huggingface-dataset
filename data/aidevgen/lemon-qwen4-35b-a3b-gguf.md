# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon es una cuantizacion GGUF de dos shards derivada del modelo base Qwen4-35B-A3B, publicada por aidevgen. El trabajo consiste en recuantizar de forma uniforme los 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mezclador final, originalmente en Q8_0) a Q5_K, dejando intactos los expertos enrutados del componente MoE. El resultado ocupa unos 34 GB (22,82 GB + 11,52 GB) y se carga en llama.cpp b12969 o superior, ik_llama.cpp o el motor propio de aidevgen.

La relevancia de esta ficha es fundamentalmente documental: el autor marca explicitamente la variante como superseded y no recomendada para produccion. Fue el fichero CPU publicado el 2026-12-06 y se sustituyo el mismo dia por Mango, una receta mixta Q4_K/Q5_K que resulto mas rapida con igual o mejor precision medida. Lemon se mantiene publico para transparencia de investigacion, no como descarga recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer MoE, segun el identificador de arquitectura GGUF y la referencia al modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K en los 413 tensores densos (bloques 0-39, cabeza de salida, mezclador final); expertos enrutados sin recuantizar (shard 2 es un hardlink a los datos originales) |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF, 2 shards (22,82 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) del que esta variante solo modifica la cuantizacion, no los pesos entrenados. La receta de Lemon aplica Q5_K de forma uniforme a los 413 tensores densos que se leen en cada paso de inferencia, mientras que los expertos enrutados conservan su cuantizacion original. El shard 2 es un enlace duro a los datos originales de expertos, no una copia recuantizada de forma independiente. El autor menciona un fichero hermano de la misma pasada, dense_q6_k, que cuantizaba esos mismos tensores a Q6_K y que se descarto del conjunto de trabajo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta variante es la calibracion con imatrix (etiqueta presente en el Hub) y el uso de decodificacion especulativa MTP con 1 token por delante en las mediciones de velocidad del autor.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas: el autor reporta una prueba de 300 preguntas con 95,7% de acierto frente al 96,0% del fichero original.
- Ejecucion local en CPU y GPU mediante llama.cpp, ik_llama.cpp y el motor aidevgen.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Decodificacion especulativa MTP para acelerar la generacion en CPU.
- No hay informacion disponible sobre soporte de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion de cuantizacion: reproducir la comparativa entre Q5_K uniforme (Lemon), Q6_K (dense_q6_k descartado) y la receta mixta Q4_K/Q5_K (Mango) para estudiar el compromiso entre velocidad y perdida de precision en modelos MoE.
- Referencia historica de releases: documentar por que el perfil CPU por defecto de aidevgen cambio de Lemon a Mango el mismo dia de su publicacion, con las metricas de KLD, PPL y tok/s asociadas.
- Evaluacion de gates de calidad: usar los datos publicados (KLD medio 0,0690, same-top-token 89,96%, ratio de PPL 1,0063) como ejemplo de criterios de aceptacion para variantes con perdida.
- Inferencia CPU de bajo coste en entornos de laboratorio: con 18,55-18,6 tok/s en un Ryzen 9 5900X usando ik_llama.cpp y MTP, sirve para pruebas de concepto donde no hay GPU disponible.
- Pruebas de integracion con llama.cpp: validar la carga de GGUF de dos shards con arquitectura qwen4exp en versiones b12969 o superiores.
- Analisis de reproducibilidad: comparar el comportamiento de un shard enlazado por hardlink frente a una recuantizacion independiente, util para auditar pipelines de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Lemon (Q5_K denso) | Original | Diferencia |
|---|---|---|---|
| KLD medio (held-out) | 0,0690 | referencia | no disponible |
| Same-top-token | 89,96% | referencia | no disponible |
| Ratio de PPL | 1,0063 | 1,0000 | +0,63% |
| Precision en 300 preguntas | 95,7% | 96,0% | -0,33 puntos (IC 95% [-1,67, +1,00], McNemar p = 1,0) |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55-18,6 tok/s | 14,62 tok/s | +27% |
| Velocidad GPU (RTX 3060 12 GB, perfil max-speed) | 65,0 tok/s | no disponible | inferior a Cherry (66,3 tok/s) |
| Velocidad GPU (RTX 3060 12 GB, perfil exact) | 59,8 tok/s | no disponible | informativo, no comparable por ser cuantizacion con perdida |

Comparativa interna del autor en el mismo CPU: Mango alcanzo 19,51-20,34 tok/s con 96,0% frente a 96,0% (+0,00 puntos), lo que motivo su sustitucion como opcion por defecto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero completo pesa unos 34 GB, por lo que la inferencia con todos los pesos en GPU requiere al menos ese orden de magnitud de memoria.
- GPU medidas por el autor: RTX 3060 de 12 GB, donde Lemon alcanzo 65,0 tok/s en perfil max-speed y 59,8 tok/s en perfil exact; el autor indica que el perfil exact no aplica a esta variante por ser una cuantizacion con perdida.
- Cabe en GPU de consumo con descarga parcial de capas a CPU, segun la medicion en RTX 3060 12 GB; no hay datos de VRAM exacta ni de configuracion de offload.
- CPU de referencia: Ryzen 9 5900X con ik_llama.cpp y MTP 1, 18,55-18,6 tok/s.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp y el motor aidevgen (v1.2.4 o superior para los comandos avanzados; v1.2.7 es la release actual).
- Latencia y throughput: solo se conocen los valores de tok/s anteriores; no hay datos de latencia por token ni de throughput en batching.

## Comparativa con modelos similares

| Modelo | Receta de cuantizacion | Precision medida | Velocidad CPU (Ryzen 9 5900X) | Velocidad GPU (RTX 3060 12 GB) | Estado |
|---|---|---|---|---|---|
| Lemon | Q5_K uniforme en tensores densos | 95,7% (300 preguntas) | 18,55-18,6 tok/s | 65,0 tok/s (max-speed) | Superseded |
| Mango | Mixta Q4_K/Q5_K (Q5_K en el grupo hyper-connection) | 96,0% | 19,51-20,34 tok/s | no disponible | Recomendada para CPU |
| Cherry | no disponible | no disponible | no disponible | 66,3 tok/s (max-speed) | Recomendada para GPU |
| Kiwi | 1-bit | no disponible | no disponible | no disponible | Variante de 1 bit |
| Ternberry | Ternary | no disponible | no disponible | no disponible | Variante ternaria |

Todas las variantes derivan del mismo modelo base Qwen4-35B-A3B y comparten la licencia aidevgen-community-license-1.0.

## Limitaciones y advertencias

- Variante marcada como superseded y no recomendada para produccion por el propio autor; se mantiene solo por transparencia de investigacion.
- Cuantizacion con perdida: el perfil exact de aidevgen exige salida byte a byte identica y no es aplicable a este fichero.
- Perdida medida de 0,33 puntos en la prueba de 300 preguntas, con intervalo de confianza que incluye cero; el autor la califica de pequena pero real.
- Desde la version v1.2.5 del motor, la memoria de chat es de 4 bits en todos los perfiles salvo exact, por lo que las respuestas pueden variar en redaccion; se puede forzar 16 bits con --chat-bits 16 o -ctk f16 -ctv f16 en llama-server.
- Las cifras de la model card se midieron antes de v1.2.5 y no reflejan el rendimiento de versiones posteriores.
- Solo soporta ingles segun la etiqueta de idioma del Hub.
- Licencia aidevgen-community-license-1.0: no se dispone del texto ni de las restricciones concretas de uso comercial en la informacion proporcionada.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni longitud de contexto efectiva.
- El perfil max-speed en GPU no supero a Cherry (65,0 frente a 66,3 tok/s), por lo que no se uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (sucesor recomendado para CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (recomendado para GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
