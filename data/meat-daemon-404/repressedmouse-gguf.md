# meat-daemon-404/RepressedMouse-GGUF

## Resumen

RepressedMouse-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Eas00000n/RepressedMouse, un ajuste fino de google/gemma-4-12B-it con 11.907.350.576 parametros y licencia Apache 2.0. Lo publica el usuario meat-daemon-404 el 28 de diciembre de 2026 y esta pensado para ejecutarse en llama.cpp con soporte de Gemma 4 (gemma4uv), incluyendo el proyector visual mmproj en BF16.

El problema que resuelve es concreto: la cuantizacion Q4_K_M original ocupa 6,87 GiB de pesos y alcanza 8,58 GiB de pico de VRAM con contexto de 8192 tokens y KV cache en q8_0, lo que desborda cualquier GPU de 8 GB. Este repositorio ofrece variantes con cuantizacion dinamica por capas y una matriz de calibracion imatrix orientada a vocabulario chino de personajes y ropa de estilo anime, consiguiendo picos de 6,91 GiB (Q3_K_S-dyn) y 7,39 GiB (Q3_K_M-dyn) sin degradar la calidad de reconocimiento visual segun las mediciones del autor.

Es relevante porque demuestra una tecnica practica de cuantizacion selectiva (capas de atencion y embeddings en precision superior, primeras y ultimas capas protegidas) que permite llevar un VLM de ~12B a GPU de consumo de 8 GB con perdida de perplejidad inferior al 5-7 % y calidad visual intacta en la evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo unificado (gemma4_unified), vision-language model |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8192 tokens en Q3_K_M-dyn y Q3_K_S-dyn; 4096 tokens en Q2_K-dyn (configuracion recomendada por el autor) |
| Tipos de cuantizacion | Q3_K_M-dyn, Q3_K_S-dyn, Q2_K-dyn (dinamica por capas) y Q4_K_M de referencia; proyector visual mmproj en BF16 (0,16 GiB) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura de google/gemma-4-12B-it: un transformer multimodal unificado con proyector de vision que se mantiene obligatoriamente en BF16 (el autor advierte de no convertirlo a F16). El ajuste fino Eas00000n/RepressedMouse anade un personaje conversacional en chino con vocabulario especifico de ropa y estetica anime. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion.

La aportacion tecnica del repositorio es la cuantizacion dinamica: se parte directamente de los pesos BF16 originales (sin recuantizar sobre GGUF ya cuantizado) y se aplica un imatrix de 80 chunks calibrado sobre un corpus en chino de personajes, ropa, conversacion cotidiana y contenido tecnico, con una perplejidad de calibracion de 6,705. Cada variante aplica tipos de cuantizacion diferenciados: Q3_K_M-dyn usa embeddings en Q6_K y Q4_K en attn_v, attn_output y en ffn_down/attn_q/attn_k de los bloques 0, 1, 46 y 47; Q3_K_S-dyn baja los embeddings a Q5_K y protege solo ffn_down de esos cuatro bloques; Q2_K-dyn usa Q4_K en embeddings y Q3_K en attn_v, attn_output y ffn_down de los bloques extremos.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles, con mantenimiento de personaje.
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion de escenas, identificacion de objetos, colores y posiciones relativas.
- Razonamiento visual fino: el autor reporta aciertos en preguntas de color, objetos, izquierda/derecha y agujas de reloj.
- Soporte de plantilla Jinja y modo razonamiento configurable mediante `--reasoning-budget` (en las pruebas del autor se fija a 0).
- Capacidad multimodal con control del presupuesto de tokens de imagen (`--image-max-tokens 560`).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Especializacion en estetica anime y vocabulario de ropa en chino.

## Casos de uso

- Asistente conversacional de personaje en chino: el modelo mantiene un personaje fijo con vocabulario anime y responde con contexto de 8192 tokens, adecuado para sesiones largas de dialogo en un consumer GPU de 8 GB.
- Descripcion y etiquetado de imagenes de anime: reconocimiento de prendas, colores y composicion, util para catalogar ilustraciones o construir datasets anotados.
- Generacion de dialogos para proyectos de rol o videojuego narrativo: al estar entrenado con corpus de personaje y ropa, produce respuestas coherentes dentro de una ficha de personaje dada.
- Preguntas visuales sobre capturas cotidianas: lectura de relojes, posicion de objetos y detalles finos con el presupuesto de 560 tokens de imagen.
- Prototipado local de pipelines VLM en llama.cpp: el repositorio sirve como ejemplo de cuantizacion dinamica con imatrix aplicada a un VLM, replicable con modelos propios.
- Despliegue en servidores de baja VRAM: el comando de `llama-server` documentado por el autor levanta una API HTTP compatible, util para integrar el modelo en una aplicacion web o un bot domestico.
- Evaluacion comparativa de tecnicas de cuantizacion: las tablas de PPL y de aciertos en tareas visuales permiten medir el coste de bajar precision segun el presupuesto de VRAM.

## Benchmarks y rendimiento

Mediciones del autor con llama.cpp b13743, `--mmproj mmproj-RepressedMouse-bf16.gguf --image-max-tokens 560 -ctk q8_0 -ctv q8_0 -ngl 99`. La perplejidad se mide en un conjunto de evalucion independiente de chino de personaje, ropa y contenido tecnico; la verificacion visual consta de 10 preguntas exactas de color, objeto, posicion izquierda/derecha y agujas de reloj.

| Version | Tamano (GiB) | Contexto | PPL de evalucion | VRAM en reposo | Pico de VRAM | Velocidad visual | Aciertos visuales | Recomendacion |
|---|---|---|---|---|---|---|---|---|
| Q4_K_M original | 6,87 | 8192 | 15,00 | 8,46 GiB | 8,58 GiB | 18,1 t/s | 9/10 | GPU de 12 GB; desborda en 8 GB |
| Q3_K_M-dyn | 5,68 | 8192 | 15,64 (+4,2 %) | 7,26 GiB | 7,39 GiB | 16,2 t/s | 10/10 | Opcion de mas calidad para GPU de 8 GB |
| Q3_K_S-dyn | 5,20 | 8192 | 15,96 (+6,4 %) | 6,78 GiB | 6,91 GiB | 15,0 t/s | 9/10 | Opcion mas segura en Windows con 8 GB |
| Q2_K-dyn | 4,26 | 4096 | 27,41 (+82,7 %) | 5,63 GiB | 5,76 GiB | 17,5 t/s | 7/10 | Solo experimental para 6 GB |
| mmproj BF16 | 0,16 | no aplica | no aplica | no aplica | no aplica | no aplica | no aplica | Obligatorio para vision |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q3_K_M-dyn: pico de ~7,39 GiB con contexto 8192 y KV cache q8_0; cabe en GPU de 8 GB si no hay escritorio ocupando mas de ~0,6 GiB.
- Q3_K_S-dyn: pico de ~6,91 GiB con contexto 8192; la opcion recomendada en Windows con 8 GB, deja ~1 GiB libre para el escritorio.
- Q2_K-dyn: pico de ~5,76 GiB con contexto 4096; cabe en GPU de 6 GB, con calidad de vision degradada.
- Q4_K_M original: pico de ~8,58 GiB; requiere 12 GB o descargar capas FFN de los bloques 18-29 a CPU con `-ot`, con lo que el pico baja a 7,43 GiB (contexto 8192) o 6,05 GiB (contexto 4096, descargando 24 capas FFN).
- Reducir `-c 8192` a `-c 4096` ahorra entre 0,3 y 0,5 GiB adicionales.
- Opciones de despliegue: llama.cpp (build con soporte gemma4uv), `llama-server` con `--jinja`, `--image-max-tokens 560`, `-ctk q8_0 -ctv q8_0`, `-ngl 99`. No se documentan despliegues con vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido por el autor: 15,0-18,1 t/s en generacion visual segun la variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RepressedMouse-GGUF (Q3_K_M-dyn) | 11,9B | 8192 | Apache 2.0 | GGUF | PPL de evalucion 15,64; pico 7,39 GiB; 16,2 t/s |
| RepressedMouse-GGUF (Q4_K_M original) | 11,9B | 8192 | Apache 2.0 | GGUF | PPL 15,00; pico 8,58 GiB; 18,1 t/s |
| Eas00000n/RepressedMouse (base) | ~11,9B | no disponible | Apache 2.0 | safetensors BF16 | Modelo de origen; sin cuantizar |
| google/gemma-4-12B-it (base del ajuste) | ~12B | no disponible | Apache 2.0 | safetensors | Modelo generalista sin el personaje chino |

No se han identificado en la informacion disponible otros modelos comparables de terceros con datos de rendimiento equivalentes.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no hay informacion sobre rendimiento en castellano.
- Q2_K-dyn presenta una degradacion severa de perplejidad (+82,7 %) y errores visuales documentados (lectura de relojes y objetos), por lo que no se recomienda como modelo principal.
- El modelo se descentra hacia un personaje concreto y vocabulario de ropa anime; puede introducir ese registro en respuestas fuera de contexto.
- Riesgo de alucinacion en preguntas tecnicas cuando se usa Q2_K-dyn; el autor reporta pseudopalabras.
- El proyector mmproj debe mantenerse en BF16; convertirlo a F16 se desaconseja explicitamente.
- El modo razonamiento se desactiva en los comandos recomendados (`--reasoning-budget 0`), por lo que las capacidades de razonamiento profundo no se exercised en esa configuracion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base sobre el que se ajusto; verificar los terminos de google/gemma-4-12B-it antes de produccion.
- Con 8 GB de VRAM, el margen es minimo: aplicaciones de escritorio o navegador con aceleracion por hardware pueden provocar desbordamiento a memoria del sistema y caida de latencia.
- No hay benchmarks estandar publicados, por lo que la comparacion con modelos de la misma categoria es solo cualitativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meat-daemon-404/RepressedMouse-GGUF
- Modelo base del ajuste: https://huggingface.co/Eas00000n/RepressedMouse
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- llama.cpp (builds): https://github.com/ggml-org/llama.cpp/releases
