# 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF

## Resumen

Repositorio espejo de los ficheros GGUF Q4_K_M (dos shards) de Qwen2.5-7B-Instruct publicados originalmente por Qwen, rehospedados sin modificacion por 1bit-MONSTER. El modelo subyacente es un transformer decoder-only denso de 7.615.616.512 parametros (~7,6 mil millones), entrenado por Alibaba Cloud para generacion de texto conversacional, razonamiento, codigo y matematicas, con una ventana de contexto nativa de 131.072 tokens segun la documentacion del modelo base.

La relevancia de este repositorio concreto no esta en el modelo en si, sino en que el autor proporciona mediciones reproducibles de rendimiento del cuantizado Q4_K_M en hardware AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S) usando su motor 1bit y llama.cpp, ademas de una evaluacion de calidad frente al fichero FP16 de referencia. El autor advierte explicitamente que la calidad del Q4_K_M queda por debajo de su umbral interno (92,0 % de coincidencia top-1, KLD media 0,0349 frente a un objetivo del 95 %), y recomienda Q8_0 o superior para uso sensible a calidad.

El repositorio ocupa 4,7 GB, esta etiquetado como compatible con endpoints y hereda la licencia Apache 2.0 del modelo base. No se ha publicado informacion adicional sobre idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct declara 131.072 tokens) |
| Tipos de cuantizacion | Q4_K_M (2 shards); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de ~7,6 B de parametros desarrollado por Alibaba Cloud. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Este repositorio no entrena ni modifica el modelo: rehospeda los bytes originales de Qwen/Qwen2.5-7B-Instruct-GGUF en la revision `bb5d59e0` sin reconvertir ni recuantizar. La innovacion tecnica aportada por el repositorio es la medicion de rendimiento y la evaluacion de calidad del cuantizado: el autor mide 92,0 % de coincidencia top-1 y KLD media de 0,0349 frente al FP16 de referencia (8 ventanas de 512 tokens de wikitext-2, CPU, con `llama-perplexity --kl-divergence`), y fija un umbral de calidad del 95 % para cuantizados publicitados, por lo que marca este Q4_K_M como "por debajo del umbral".

## Capacidades

- Generacion de texto conversacional en modo instruct (etiquetado como `conversational`).
- Razonamiento, matematicas y generacion de codigo, segun las capacidades declaradas del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de agentes y razonamiento multi-paso heredada del modelo base.
- Capacidades multilingues: no disponible en los metadatos del repositorio.
- No dispone de vision, audio ni modo de razonamiento explicito (el modelo base no los declara).

## Casos de uso

- Despliegue local en equipos con GPU integrada AMD Strix Halo: el repositorio incluye mediciones reales (pp512 de 2.079 ± 7 tok/s y tg128 de 47 ± 0,3 tok/s) que permiten dimensionar el rendimiento esperado antes de instalar.
- Prototipado de asistentes conversacionales en estaciones de trabajo sin GPU dedicada: el Q4_K_M de 4,7 GB cabe en memoria unificada de equipos con 16-32 GB de RAM, y el modelo responde correctamente a preguntas conocidas segun la verificacion del autor.
- Evaluacion de motores de inferencia: el repositorio sirve como banco de pruebas reproducible para comparar backends (llama.cpp HRX frente al antiguo backend Vulkan, que paso de 1.306 tok/s a 2.079 tok/s en pp512).
- Generacion de codigo asistida en entornos de desarrollo integrados: el modelo base soporta tool calling, lo que permite integrarlo en pipelines de autocompletado y refactorizacion.
- Atencion al cliente automatizada: el modelo base admite conversaciones multi-turno y una ventana de contexto larga (131.072 tokens segun la documentacion de Qwen), adecuada para historiales extensos.
- Clasificacion y extraccion de informacion en lotes: el throughput de generacion de 47 tok/s en Strix Halo permite procesar volumen moderado de documentos en local sin coste de API.
- Base para cuantizados de mayor calidad: el autor recomienda usar Q8_0 o superior del mismo modelo cuando la precision importa, por lo que este repositorio sirve como referencia para decidir el nivel de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de inferencia y de calidad del cuantizado:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a FP16 | 92,0 % | 8 x 512 tokens de wikitext-2, CPU, 2026-12-16 |
| KLD media frente a FP16 | 0,0349 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral de calidad del autor | 95 % | El Q4_K_M queda por debajo |
| pp512 (prefill) | 2.079 ± 7 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| tg128 (generacion) | 47 ± 0,3 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 1.306 tok/s | Medicion de 2026-09 |
| tg128 (backend Vulkan, retirado) | 40,3 tok/s | Medicion de 2026-09 |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,7 GB en disco para el Q4_K_M de dos shards; la inferencia requiere aproximadamente esa cantidad mas overhead de contexto y KV cache.
- GPU recomendadas: el autor ha medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada, ruta GGUF de llama.cpp en el motor 1bit). No se proporcionan mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: un modelo de 7,6 B en Q4_K_M cabe en GPU de consumo con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070), aunque no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-bench` y `llama-perplexity`), motor 1bit (`1bit serve -m qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf --device hrx`), y cualquier runtime compatible con GGUF (Ollama, vLLM con soporte GGUF, TGI) segun el formato, aunque no se han verificado en la informacion disponible.
- Latencia y throughput: 2.079 tok/s en prefill y 47 tok/s en generacion en Strix Halo con el motor 1bit; 1.306 tok/s y 40,3 tok/s con el backend Vulkan retirado. No hay datos de latencia por peticion ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF (Q4_K_M) | 7,6 B | No disponible (base: 131.072) | Apache 2.0 | Hugging Face, 446 descargas | Espejo con mediciones en Strix Halo; calidad 92,0 % top-1 |
| Qwen/Qwen2.5-7B-Instruct-GGUF | 7,6 B | 131.072 (segun documentacion base) | Apache 2.0 | Hugging Face (oficial) | Repositorio original; incluye FP16 y cuantizados |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 (segun documentacion base) | Apache 2.0 | Hugging Face (oficial) | Pesos safetensors en precision completa |
| Meta Llama 3.1 8B Instruct | 8 B | 128.000 | Llama 3.1 Community License | Hugging Face | Alternativa de tamano similar con licencia mas restrictiva; no se dispone de comparativa de rendimiento en la informacion proporcionada |

## Limitaciones y advertencias

- Calidad del cuantizado: el propio autor advierte que el Q4_K_M mide 92,0 % de coincidencia top-1 frente al FP16, por debajo de su umbral del 95 %; recomienda Q8_0 o superior para aplicaciones sensibles a calidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; se heredan los del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de 7 B.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados en los metadatos del repositorio; la longitud de contexto no figura en la ficha del espejo (el modelo base declara 131.072 tokens).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; el autor no anade restricciones.
- Caveat de produccion: el repositorio es un espejo no oficial con 446 descargas y 0 likes; para produccion conviene verificar la integridad de los shards frente al repositorio oficial Qwen/Qwen2.5-7B-Instruct-GGUF en la revision `bb5d59e0`.
- Dependencia de hardware: las mediciones de rendimiento son especificas de AMD Strix Halo con el motor 1bit; no son extrapolables a otras GPU sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
