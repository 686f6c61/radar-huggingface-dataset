# linsonkurian/Pack-of-Pups-GGUF

## Resumen

Pack-of-Pups-GGUF es la conversión a formato GGUF del modelo LoyalAI/Pack-of-Pups, un modelo de mezcla de expertos (MoE) de 35B parámetros con pesos ternarios construido sobre la arquitectura Qwen4-35B-A3B. Lo publica el usuario linsonkurian en Hugging Face y está pensado para su uso con llama.cpp y runtimes compatibles con GGUF, lo que permite ejecutar el modelo en hardware más modesto que el checkpoint original de 111 GB en 16 bits.

La relevancia de esta ficha radica en que se trata de una cuantización Q4_K_M con detalles poco habituales: los tensores de expertos se cuantizan a Q4_K, la tabla Engram/PLE a IQ4_NL, la atención y los tensores compartidos a Q8_0, y los embeddings y la salida a Q8_0. El modelo base emplea pesos ternarios empaquetados en base 3 con escalas por bloque de 256 y rotación de Hadamard de ancho 512, una técnica que reduce drásticamente el tamaño de almacenamiento manteniendo la fidelidad numérica.

El repositorio ocupa 32,9 GB repartidos en cinco shards GGUF y cuenta con metadatos de 55.518.065.792 parámetros totales. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (qwen4exp), transformer MoE con pesos ternarios empaquetados |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); el autor describe el modelo base como 35B |
| Parametros activos | no disponible (el nombre del base, Qwen4-35B-A3B, sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (expertos Q4_K, Engram/PLE IQ4_NL, atención y compartidos Q8_0, embeddings y salida Q8_0, normas F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 shards), convertido desde safetensors empaquetados del modelo base |

## Arquitectura y entrenamiento

El modelo base es un MoE construido sobre Qwen4-35B-A3B con pesos ternarios. El formato de almacenamiento original utiliza codificación base-3 para los pesos ternarios, códigos de paso de 2 bits, escalas por cada 256 elementos, signos por tamaño y una rotación de Hadamard de ancho 512, además de códigos de 8 bits con escalas por cada 128 elementos. Esta representación empaquetada se decodifica durante la conversión a GGUF mediante un conversor en streaming que escribe directamente los tensores GGUF sin materializar el checkpoint intermedio de 111 GB en 16 bits.

La conversión es agnóstica al hablante y no supone un reentrenamiento: se trata de un cambio de formato de los pesos originales. Los valores de los tensores se validaron frente al script oficial `unpack.py` del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta multi-turno, presumiblemente heredados del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con llama.cpp: el formato GGUF de 5 shards permite cargar el modelo con `llama-cli` o `llama-server` en equipos con suficiente VRAM o RAM, sin necesidad de materializar el checkpoint original de 111 GB.
- Despliegue en servidores con el runtime Splash: el autor documenta `splash serve --model-dir` como alternativa a llama.cpp, útil para entornos que ya usan ese ecosistema.
- Experimentación con modelos ternarios MoE: investigadores interesados en evaluar el impacto de la cuantización ternaria y la rotación de Hadamard pueden reproducir la conversión y comparar el GGUF frente al checkpoint empaquetado.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el pipeline de generación de texto lo hacen adecuado para pruebas de chat en local antes de escalar a modelos mayores.
- Evaluación de calidad de cuantización Q4_K_M: el repositorio incluye `SHA256SUMS` para verificar la integridad de los shards, lo que facilita auditorías de reproducibilidad en pipelines de MLOps.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de APIs compatibles con el formato GGUF en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,9 GB en Q4_K_M; se necesita al menos esa cantidad de VRAM o de RAM combinada con offload parcial a CPU.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con 2×RTX 4090 (48 GB combinados) para carga completa; una RTX 4090 de 24 GB requeriría offload parcial a RAM.
- Cabe en consumer GPU: solo con offload parcial; una RTX 3090/4090 de 24 GB no puede alojar los 32,9 GB completos en VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), runtime Splash del autor; vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack-of-Pups-GGUF (Q4_K_M) | 55,5B (metadatos); base descrito como 35B | no disponible | GGUF | Apache 2.0 | Hugging Face, 4 descargas |
| LoyalAI/Pack-of-Pups (base) | 35B (descrito) | no disponible | safetensors empaquetados | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B (A3B) | no disponible | no disponible | no disponible | modelo base de Alibaba Cloud |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base no documenta sesgos en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una conversión de formato, el riesgo es el mismo que el del modelo base.
- Limitaciones de contexto o idioma: el campo de idiomas del Hub está vacío y no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base pertenece a Alibaba Cloud (Qwen4-35B-A3B) y el original a LoyalAI; conviene revisar las condiciones de ambos antes de producción.
- Caveat de producción: el repositorio tiene solo 4 descargas y 0 likes, sin validación comunitaria; la conversión se distribuye como split GGUF de 5 shards y requiere usar el primer shard como entrada en llama.cpp.
- La discrepancia entre los 55,5B parámetros de los metadatos del Hub y los 35B descritos en la model card debe verificarse antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linsonkurian/Pack-of-Pups-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Runtime Splash: https://github.com/incoai/splash
