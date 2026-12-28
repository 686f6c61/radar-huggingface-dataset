# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) publicado por el usuario 1bit-MONSTER para ejecutar el checkpoint GGUF Uni-Merge-Qwen3.5-0.8B-General-10in1 en GPUs AMD mediante el runtime `loom-serve` del ecosistema Loom/HRX. No se trata de un modelo nuevo: los pesos son los del GGUF original, sin modificar, en cuantización Q8_0 (833.592.800 bytes), generado a partir de un merge de 10 variantes del Qwen3.5-0.8B con orientación generalista.

El interés del paquete es de infraestructura, no de modelado. El autor comparte mediciones de motor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon RX 9070 XT (gfx1201): hasta 209,93 tokens/s de decodificación en Strix Halo y 458,95 tokens/s en la RX 9070 XT con `loom-serve`, además de un barrido de contexto hasta 32.768 tokens con 344,4 tokens/s de decodificación. La ficha resulta relevante ahora porque documenta una alternativa de inferencia en hardware AMD consumer y APU con números reproducibles, aunque el propio autor advierte de que es un entorno experimental (builds concretos, overrides de dispositivo) y de que la suite estándar de benchmarks de Loom sigue pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del checkpoint base Qwen3.5-0.8B; familia Qwen3.5) |
| Parametros totales | aproximadamente 0,8 B (inferido de la denominacion 0.8B; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | al menos 32.768 tokens (medidos en el barrido de contexto del autor); limite maximo no disponible |
| Tipos de cuantizacion | Q8_0 (version distribuida); el autor compara con BF16 y Q4_K_M del mismo modelo |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 833.592.800 bytes, SHA256 `e821c98db352af76ba75e7ffb8072a957eec9c2be6aef43bbf133d1a4a5bcc7f`) empaquetado como programa Loom (`.loom`) con `model.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Todo lo que indica es que se trata de un merge de tipo "Uni-Merge" con denominación `General-10in1`, es decir, la combinación de diez variantes de Qwen3.5 de 0,8 B, cuantizado posteriormente a GGUF Q8_0. El paquete Loom no vuelve a entrenar ni a destilar: compila/exporta el GGUF en programas `.loom` mediante el flujo de trabajo `loom-skills`, generado en un Ryzen AI Max+ 395. En la build se usan vistas nativas sobre proyecciones fusionadas y activaciones en coma flotante (`ACT_Q8=0`, registrado como `decode.mv.act_q8` en los overrides del generador).

En cuanto a la calidad de la cuantización, el autor del GGUF publica mediciones con `llama-perplexity --kl-divergence` (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`) sobre 2.040 tokens de WikiText-2 y 8 trozos de 512 tokens, comparando top-1 con la referencia F32 (SHA256 `076d9fe413b08e1ac7bc571e2972e7150461b76cf90de8a1e8eb77aa62cda911`): BF16 conserva el 99,657 % de coincidencia top-1, Q8_0 el 98,039 % y Q4_K_M el 83,333 %. El autor también verifica fidelidad textual: en 24 prompts cortos, las continuaciones re-tokenizadas coincidieron con las de HRX en 297/297 posiciones por ronda, y las ocho respuestas largas coincidieron en todas las rondas, aunque matiza que la comparación es sobre texto generado y no demuestra igualdad de logits.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con el formato de la API OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional mediante el parámetro `enable_thinking`; en los ejemplos de la card se desactiva explícitamente. Las etiquetas think propias de Qwen3.5 no aparecen documentadas en la información disponible.
- Capacidad de contexto largo sostenida: el barrido de rendimiento llega hasta 32.768 tokens de prompt sin degradación severa de velocidad, si bien el autor no afirma nada sobre la calidad de respuesta en ese rango.
- Soporte de decodificación MTP (multi-token prediction) como característica del motor, aunque las mediciones publicadas están todas con MTP apagado.
- Capacidades de tool calling, agentes y multi-step reasoning: el autor declara explícitamente que en Strix Halo el tool calling y los streams concurrentes "remain unverified"; no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servidor local de chat en una APU AMD Ryzen AI Max+ 395: con hasta 209,93 tokens/s de decodificación y 13.171 tokens/s de prefill a 128 tokens de prompt, el paquete permite levantar un endpoint compatible con OpenAI en un equipo con memoria unificada, útil para asistentes personales o demos sin GPU dedicada.
- Inferencia en GPU AMD de gama media-alta (Radeon RX 9070 XT, gfx1201): 458,95 tokens/s de decodificación con prefill de 34.741 tokens/s permiten atender un chatbot interactivo con latencia baja y pausa mínima entre tokens.
- Procesamiento por lotes de prompts cortos y medianos: los 34.558-34.741 tokens/s de prefill en la RX 9070 XT facilitan tareas de extracción de información, clasificación o resumen sobre conjuntos de peticiones de 1-2 K tokens donde el coste dominante es el prefill.
- Contexto largo hasta 32K tokens: el barrido muestra 344,4 tokens/s de decodificación y 25.754 tokens/s de prefill a 32.768 tokens, adecuado para resumen de documentos extensos o análisis de trazas, siempre que el evaluador mida la calidad por su cuenta (el autor no la avala en ese rango).
- Atención con múltiples streams concurrentes: el test de cuatro streams superpuso 845,6 tokens/s de salida agregados con prompts de ~2K tokens, escenario típico de un servidor de desarrollo interno o un cuaderno compartido por varios miembros del equipo.
- Experimentación con el runtime Loom/Hrx: como paquete reproducible (SHA256 de pesos fijado, build `418490a38076`, `hrx-loom 0.3.0`), sirve como caso de prueba de referencia para quien investigue compilación de modelos GGUF a programas Loom, DAGs de ejecución o estrategias de memoria como `--pool_backing=fixed` frente a backing elástico.
- Validación de cuantizaciones en CPU: las cifras de `llama-perplexity --kl-divergence` con 8 hilos AVX2 permiten usar el modelo como benchmark personal de cuantización, comparando Q8_0 (98,039 % de coincidencia top-1) frente a Q4_K_M (83,333 %) para decidir el equilibrio calidad/memoria en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Las únicas mediciones son de motor, aportadas por el autor del paquete Loom.

Rendimiento del motor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Q8_0, thinking desactivado, MTP off, mediana de cuatro rondas:

| Backend | Decode tokens/s | Prefill proxy tokens/s | MTP |
|---|---:|---:|---|
| Direct loom-serve | 209,93 | 13.171 | off |
| 1bit serve con override de Loom | 208,57 | 13.026 | off |
| 1bit serve con HRX | 198,19 | 4.083 | off |

Rendimiento del motor en Radeon RX 9070 XT (gfx1201), mismo Q8_0 y protocolo:

| Backend | Decode tokens/s | Prefill proxy tokens/s | MTP |
|---|---:|---:|---|
| Direct loom-serve | 458,95 | 34.741 | off |
| 1bit serve con override de Loom | 458,78 | 34.558 | off |

Barrido de contexto en la RX 9070 XT con `loom-serve 0.2.0` y `--parameter_mode=preload`:

| Prompt tokens | Decode tokens/s | Prefill proxy tokens/s | MTP |
|---:|---:|---:|---|
| 64 | 453,6 | 11.171 | off |
| 1.024 | 449,9 | 38.673 | off |
| 2.048 | 427,2 | 38.502 | off |
| 4.096 | 429,6 | 37.412 | off |
| 8.192 | 409,1 | 35.117 | off |
| 16.384 | 375,6 | 31.263 | off |
| 32.768 | 344,4 | 25.754 | off |

## Requisitos de hardware

- Tamaño de los pesos: el fichero Q8_0 ocupa 833.592.800 bytes (~795 MiB); el BF16 de referencia ocupa 1.557.663.200 bytes (~1,45 GiB) y Q4_K_M 547.311.072 bytes (~522 MiB). A esa cifra hay que sumar el overhead del runtime Loom (pool de memoria fijado con `--pool_backing=fixed`) y la memoria para la caché KV, no cuantificada en la card.
- Compatibilidad de dispositivo: el paquete está orientado a GPUs AMD mediante el backend AMDGPU de Loom (`--device=amdgpu://`). Se ha probado en gfx1151 (Strix Halo) y gfx1201 (Radeon RX 9070 XT).
- GPU probadas: Ryzen AI Max+ 395 con 8 workers y `hrx-loom 0.3.0`; RX 9070 XT con `loom-serve 0.2.0` y host Ryzen 7 9800X3D. La compilación del paquete se realizó en un Strix Halo.
- ¿Cabe en GPU consumer? Por tamaño de pesos (menos de 1 GB en Q8_0) sí cabe en cualquier GPU consumer con más de ~2 GB de VRAM libre, aunque el único soporte documentado es el de las AMD citadas; no hay cifras para NVIDIA.
- Opciones de despliegue: el paquete está diseñado para `loom-serve` y `1bit serve` con override de Loom. Los mismos pesos GGUF pueden cargarse con otros motores GGUF (llama.cpp y derivados), aunque el autor no aporta mediciones de rendimiento en ellos.
- Latencia y throughput: decodificación máx. medida de 458,95 tokens/s en RX 9070 XT y 209,93 tokens/s en Strix Halo; agregado de 845,6 tokens/s de salida con 4 streams en RX 9070 XT; prefill de 34.741 a 38.673 tokens/s en RX 9070 XT y 13.171 tokens/s en Strix Halo (prompts de 128 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom (este) | ~0,8 B | ≥32K (medido) | 209,93 tok/s (Strix Halo), 458,95 tok/s (RX 9070 XT); sin benchmarks de calidad | Apache 2.0 | Paquete Loom en HF; GGUF base en HF |
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF (base) | ~0,8 B | no disponible | Sin mediciones de la card base en la información disponible | Apache 2.0 | HF (commit fijado `c58f736d57d6726b7acc319494c221b92a4792e8`) |
| Qwen3.5-0.8B (modelo original de la familia) | ~0,8 B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible |
| Q4_K_M del mismo merge | ~0,8 B | no disponible | Coincidencia top-1 del 83,333 % frente a 98,039 % de Q8_0 | Apache 2.0 | Distribuido junto al Q8_0 en el repo de origen |

La comparativa de rendimiento entre motores Loom (directo frente a 1bit serve con override y frente a HRX) figura en la sección de benchmarks; se observa una caída de prefill en Strix Halo al usar HRX (4.083 frente a 13.171 tokens/s) manteniendo una decodificación solo un 5 % inferior.

## Limitaciones y advertencias

- El paquete es experimental: las mediciones usan un override de dispositivo explícito y una build concreta (`418490a38076` para la ruta HRX, `hrx-loom 0.3.0`); el autor lo califica de entorno de pruebas y no de despliegue de producción.
- "The standard Loom benchmark suite remains outstanding": no hay benchmarks de calidad del modelo, solo de motor.
- En Strix Halo, el rendimiento con contexto largo, los streams concurrentes y el tool calling "remain unverified".
- La comparación Loom frente a HRX se hizo sobre texto generado (297/297 posiciones coincidentes), no sobre logits; no puede concluirse igualdad numérica.
- La medición de cuantización es de CPU (8 hilos AVX2, sin offload de GPU) y mide el GGUF, no el paquete Loom: "These measurements isolate weight quantization. They do not measure Loom logits".
- Para la fila de IRC: el autor advierte de que no hay cuantificación de la referencia Radeon y de que los textos generados coincidieron con los guardados de Strix HRX en 32/32 respuestas por ronda, mientras la referencia CPU separada coincidió en 29/32.
- El barrido de contexto mide throughput, pero el propio autor declara que no hay "claim about answer quality at long context": la calidad a 16K o 32K tokens no está verificada.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe; los idiomas aparecen como "no disponibles" en la metadata.
- Riesgo de alucinación: no documentado por el autor; un modelo de ~0,8 B tiene capacidad limitada de conocimiento factual y, al ser un merge de diez variantes sin evaluación publicada, no hay evidencia de su comportamiento frente a errores factuales.
- La licencia Apache 2.0 del paquete Loom no cubre, en rigor, los términos de la familia base; la procedencia exacta de los pesos del merge (Qwen3.5-0.8B) debería verificarse antes de uso comercial.
- Doce sesiones de chat y prompts largos por encima de 32K tokens no están probados; el límite máximo de contexto no está publicado.
- El nombre de la petición de ejemplo en la card usa `"model": "inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1"`, distinto del identificador del paquete y del modelo base: conviene ajustarlo al levantar el servidor.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom
- GGUF base: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Pesos y mediciones fijados (commit): https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF/tree/c58f736d57d6726b7acc319494c221b92a4792e8
- Repositorio HRX/Loom system (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
