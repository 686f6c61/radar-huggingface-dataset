# forkjoin-ai/lfm3-1.7b-knotchain

## Resumen

LFM3-1.7B KNOT (knotchain) es una conversión de contenedor del modelo LiquidAI/LFM3-1.7B, un transformer híbrido de 1.700 millones de parámetros desarrollado originalmente por Liquid AI. El trabajo lo publica el usuario forkjoin-ai y no introduce nuevos pesos ni reentrena el modelo: reempaqueta los GGUF oficiales de Liquid AI en el formato KNOT, un contenedor de fichero único propietario del motor de inferencia `fat-station`, parte del proyecto `gnosis/distributed-inference`.

El formato KNOT se compone de una cabecera con el literal mágico `KNOT`, versión en u16, longitud del manifiesto en u32, un manifiesto JSON con la configuración y la tabla de tensores, y un payload contiguo. El repositorio ofrece tres variantes: Q8_0 (1,84 GB), un híbrido Q4_K/Q8_0 (1,20 GB) y Q4_K_M (1,09 GB). La relevancia es acotada: sirve a quien ya opera el motor `fat-station` y necesita los pesos de LFM3 en su formato nativo, no a la comunidad general de inferencia.

La model card documenta con inusual detalle dos trampas del encoder de LFM3 (el array por capa de `head_count_kv` y los nombres de tensor que difieren entre GGUF y motor) que provocan fallos silenciosos si no se gestionan en tiempo de conversión. Es un artefacto de infraestructura, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (plan tri-híbrido de LFM3: atención, convolución corta y capas FFN; detalles exactos no disponibles) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M e híbrido Q4_K + Q8_0 + F32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | KNOT (contenedor propio); origen GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B, que la model card describe como un plan tri-híbrido: el manifiesto KNOT incluye capas de atención, capas convolucionales (que no llevan cabezas KV) y capas FFN. El campo `lfm3.attention.head_count_kv` es un array de 24 entradas por capa con valor 0 en las capas convolucionales, lo que confirma una mezcla de tipos de capa. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta publicación no entrena nada: los payloads de tensor son copia literal de los GGUF upstream de Liquid AI (`Q8_0` y `Q4_K_M`) y el conversor `gguf-to-knot.py` no recuantiza. La innovación es de empaquetado: el fichero KNOT es autocontenido y el híbrido se construye con `station/build-hybrid-knot.py` tomando las matrices Q4_K del knot Q4_K_M y reemplazando 18 tensores por sus versiones Q8_0 del knot Q8_0. El motivo es de rendimiento de kernel: en un Apple M-series el kernel Q6_K alcanza unos 11,7 GB/s en recuentos de fila grandes frente a los 22,2 GB/s del kernel Q8_0, y el LM head (tied con `token_embd`) se ejecuta una vez por token generado, de modo que mantenerlo en Q6_K fija el suelo de latencia.

## Capacidades

- Generación de texto autoregresiva con el modelo base LFM3-1.7B.
- Razonamiento y generación de código heredados del modelo base (sin evaluación específica en esta publicación).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia distribuida mediante el motor `fat-station` del proyecto gnosis.
- Tres niveles de precisión intercambiables con paridad de logits (diferencia inferior al 1,5 %).

## Casos de uso

- Despliegue en `fat-station`: cargar el knot directamente en el motor de inferencia soberano sin pasar por GGUF ni por un runtime externo, aprovechando el manifiesto embebido con la configuración tri-híbrida.
- Inferencia en hosts con RAM ajustada: la variante híbrida ocupa 1,20 GB frente a 1,84 GB del Q8_0, lo que permite mantener el modelo y el motor en máquinas de 8 GB de RAM donde el Q8_0 no cabe junto a otros procesos.
- Validación de kernels de cuantización: el par Q8_0 frente a híbrido sirve para medir el impacto del kernel Q6_K en el LM head usando `LFM3_MATVEC_PROFILE=1` y comparar tiempos de matvec por llamada.
- Reproducción de admisión de modelos: el comando `lfm3-probe` con el prompt "The capital of France is" permite verificar que un knot recién convertido produce el mismo top-1 (token 4741, " Paris") que la referencia.
- Pruebas de regresión de conversores GGUF a KNOT: los dos fallos silenciosos documentados (array `head_count_kv` y nombres de tensor sin renombrar) se detectan comprobando que no haya tensores a cero en el manifiesto.
- Distribución de un solo fichero: el contenedor KNOT simplifica el transporte y la verificación de integridad de los pesos en entornos con conectividad limitada, al sustituir múltiples shards GGUF por un único fichero con manifiesto JSON.
- Experimentación con decodificación de bajo coste: el modelo de 1,7 B en Q4_K_M (1,09 GB) es adecuado para prototipos de generación en CPU donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de sistema:

| Medición | Condiciones | Resultado |
|---|---|---|
| Throughput kernel Q8_0 (`matvec-stream`) | 512 MB, 7680x2048, n=20, Apple M-series | 15,9 GB/s |
| Throughput kernel Q4_K | Ídem | 12,1 GB/s |
| Throughput kernel Q6_K | Ídem | 12,3 GB/s |
| Q8_0 frente a Q6_K en recuento de filas grande | Apple M-series | 22,2 GB/s frente a 11,7 GB/s |
| Tiempo matvec modelo completo, Q8_0 | 17 tokens generados | 2173,5 ms |
| Tiempo matvec modelo completo, híbrido | 17 tokens generados | 2124,4 ms |
| Llamada individual q4_k | Perfilado por llamada | 0,56 ms |
| Llamada individual q8_0 | Perfilado por llamada | 0,64 ms |

Prueba de admisión (mismo siguiente token en las tres variantes):

| Variante | Top-1 | Logit | Top-2 | Logit |
|---|---|---|---|---|
| Q8_0 | 4741 " Paris" | 15,856 | 278 " the" | 13,263 |
| Híbrido | 4741 " Paris" | 16,087 | 278 " the" | 13,862 |
| Q4_K_M | 4741 " Paris" | 16,071 | 278 " the" | 14,013 |

El autor advierte que los tok/s de extremo a extremo no se pudieron medir de forma estable en el host de referencia: tres motores de serving más un knot de 1,8 GB excedían la RAM libre y el mismo knot osciló entre 3,3 y 10 tok/s en ejecuciones consecutivas.

## Requisitos de hardware

- VRAM/RAM estimada: 1,84 GB para Q8_0, 1,20 GB para el híbrido y 1,09 GB para Q4_K_M solo en pesos; hay que sumar el overhead del motor `fat-station` y del contexto.
- GPU recomendadas: no disponibles en la información proporcionada; las mediciones se hicieron en CPU de Apple M-series.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay datos de soporte de GPU en el motor `fat-station`.
- Opciones de despliegue: exclusivamente el motor `fat-station` del proyecto `gnosis/distributed-inference` con formato KNOT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Para esos runtimes habría que usar los GGUF upstream de Liquid AI.
- Latencia y throughput: matvec de modelo completo en torno a 2,1-2,2 s para 17 tokens en Apple M-series; tok/s de extremo a extremo no medidos de forma fiable (rango observado de 3,3 a 10 tok/s, inestable).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-knotchain | 1,7 B | no disponible | KNOT | LFM Open License | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7 B | no disponible | safetensors (formato original) | LFM Open License | Hugging Face, modelo base oficial |
| LiquidAI/LFM3-1.7B-GGUF | 1,7 B | no disponible | GGUF (Q8_0, Q4_K_M) | LFM Open License | Hugging Face, upstream de esta conversión |

La comparativa con modelos de otros fabricantes (Qwen, Llama, Gemma en la franja de 1-2 B) no está disponible en la información proporcionada. Frente a los GGUF upstream, la diferencia es únicamente de contenedor y de la variante híbrida, que no existe en el repositorio de Liquid AI.

## Limitaciones y advertencias

- El modelo solo es utilizable con el motor `fat-station`; no hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Cero descargas y cero likes en el momento de la consulta: sin validación externa de la comunidad.
- Los tok/s de extremo a extremo no se pudieron medir de forma estable; las cifras de rendimiento publicadas son de matvec, no de generación completa.
- Fallo silencioso en la conversión: si no se renombran los tensores (`shortconv.in_proj` → `conv_in_proj`, `post_attention_norm` → `post_attn_norm`, `post_ffw_norm` → `post_ffn_norm`), el motor devuelve ceros en lugar de error y 87 de 287 tensores quedan anulados sin aviso.
- Fallo silencioso en la configuración: leer el elemento 0 del array `head_count_kv` produce `num_kv_heads: 0`; el conversor lo gestiona, pero cualquier herramienta propia debe tratarlo.
- La licencia LFM Open License puede imponer restricciones al uso comercial; conviene revisar sus términos antes de producción. La etiqueta de Hugging Face es `other`, no una licencia estándar.
- Sesgos y riesgo de alucinación: no documentados en esta publicación; heredados del modelo base LFM3-1.7B, sin evaluación específica.
- Idiomas soportados no declarados; no se debe asumir cobertura multilingüe sin verificación.
- El híbrido se construye a partir de dos knots distintos; cualquier regeneración parcial debe hacerse con `station/build-hybrid-knot.py` para mantener la coherencia de los 18 tensores reemplazados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-knotchain
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Motor `fat-station` y conversor `gguf-to-knot.py`: ruta `open-source/gnosis/distributed-inference` (sin URL pública en la información disponible)
- Script de construcción del híbrido: `station/build-hybrid-knot.py` (sin URL pública en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
