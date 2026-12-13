# leoncca/Qwen3.8-Flash-Next-NVFP4-QSA-FP8-E4M3-KV-Scales

## Resumen

Qwen3.8 Flash Next NVFP4 QSA FP8 E4M3 KV Scales es un paquete de escalas de calibración para la caché KV de un checkpoint Qwen3.8, publicado por el usuario leoncca (autor del runtime ReVolta). No es un modelo autónomo de generación de texto: contiene 24 escalas FP32 calibradas para los tensores K/V de la caché QSA del checkpoint base `RadixArk/Qwen3.8-Flash-Next-NVFP4`, más un borrador MTP opcional en FP8 dentro de `mtp-fp8/`. Su propósito es habilitar el uso de caché KV en formato FP8 E4M3 sobre el checkpoint base cuantizado en NVFP4, reduciendo el consumo de memoria durante la inferencia.

El interés práctico del paquete es que permite duplicar aproximadamente la capacidad de contexto en memoria respecto a una caché KV en FP16: según la validación del autor en 4 x V100, el mismo presupuesto de memoria pasa de 507.093 tokens con KV FP16 a 931.100 tokens con KV E4M3 (1,836x). Está diseñado específicamente para el runtime ReVolta, con soporte declarado en GPUs V100 (SM70), y no es compatible con otras revisiones del checkpoint base.

El repositorio ocupa 5,3 GB, de los cuales la práctica totalidad corresponden al borrador MTP opcional (4,88 GiB); el fichero de escalas del modelo objetivo es de solo 2,64 kB. La licencia es "other" y no se declaran idiomas soportados en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete contiene escalas KV y un borrador MTP; la arquitectura corresponde al checkpoint base Qwen3.8 Flash Next, no especificada en la información) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 128K validado en la calibración; 512K mediante vistas YaRN según el README de ReVolta |
| Tipos de cuantización | Base NVFP4; caché KV FP8 E4M3 calibrada (24 escalas FP32); borrador MTP en FP8; opción de caché KV FP16 |
| Idiomas soportados | No disponible en metadatos; la calibración cubrió chino, inglés y código |
| Licencia | other |
| Formato de pesos | safetensors (escalas en fichero de 2,64 kB; borrador MTP de 5.241.214.400 bytes) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: complementa al checkpoint `RadixArk/Qwen3.8-Flash-Next-NVFP4` en su revisión exacta `7b719225242aacd3dbd3f9407468c2ee9a9d2594`. Incluye 24 escalas FP32 para los tensores K/V de la caché QSA del modelo objetivo, con valores entre 0,0171247218 y 0,0841238871. El contrato de conversión documentado es `stored = e4m3fn(x / scale)`, `reconstructed = stored * scale`, con `scale = observed_max_envelope / 448`. No se observó saturación en ningún tensor K/V durante la calibración.

Las activaciones K/V se recogieron con caché KV en FP16 mediante forwards de inferencia normales tras la inicialización del motor, excluyendo forwards de perfilado, dummy y captura de grafos. La distribución de calibración cubrió chino, inglés, código, diálogo multi-turno, uso de herramientas y contextos de 1K, 16K, 64K y 128K; los conjuntos de calibración y de calidad fueron disjuntos. El borrador MTP opcional se copió byte a byte del checkpoint `leoncca/Qwen3.8-Flash-Next-Uncensored-AWQ-g32` (revisión `1fd7ab705731c9dacc3bcd5b5d15783c60706d64`), con su capa MTP convertida de AWQ a expertos FP8 y sus escalas K/V QSA calibradas el 17 de septiembre de 2026.

## Capacidades

- No es un modelo de generación autónomo: aporta escalas de calibración y un borrador especulativo para el checkpoint base.
- Habilita caché KV en FP8 E4M3 sobre el checkpoint NVFP4, con decodificación especulativa MTP opcional (4 tokens especulativos, método greedy).
- Soporte de contextos largos: validación hasta 128K en la calibración y guía para 512K mediante vistas YaRN del objetivo y del borrador.
- Verificación de integridad: el materializador comprueba la revisión base, el checksum del paquete, los 24 nombres de tensor exactos, tipos escalares FP32, valores finitos positivos y el marcador de control no negativo.
- Modo estricto mediante `VLLM_QWEN4EXP_QSA_E4M3_STRICT_SCALES=1`, que rechaza el arranque si faltan escalas objetivo.
- Compatibilidad declarada con 4 x V100 (SM70) con activaciones FP16, KV objetivo E4M3 y borrador MTP FP8 opcional.
- Capacidades multilingües del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de contexto largo en hardware V100: el paquete permite servir el checkpoint base con caché KV E4M3 y ampliar de 507.093 a 931.100 tokens en el mismo presupuesto de memoria, útil para asistentes con documentos extensos en infraestructura legacy.
- Recuperación en contextos de 128K: la validación de retrieval a profundidades de inserción del 0%, 50% y 100% (6/6 en FP16 y 6/6 en E4M3) respalda tareas de búsqueda de información en ventanas largas.
- Aceleración de inferencia con MTP: el borrador FP8 con 4 tokens especulativos y aceptación medida del 62,5% en la prueba de serving del autor reduce el coste por token en cargas de generación.
- Servicio de diálogo multi-turno con tool use: la calibración incluyó diálogo multi-turno y uso de herramientas, lo que hace el paquete adecuado para agentes conversacionales con llamadas a funciones sobre el checkpoint base.
- Evaluación de calidad de cuantización: investigadores pueden comparar salidas FP16 frente a E4M3 calibrado con trazas emparejadas (el autor reporta secuencias de tokens idénticas en una traza de 4K).
- Reproducibilidad de pipelines de cuantización: el manifiesto `kvscales-manifest.json` con resúmenes de max-abs por capa, p99.9, p99.99, saturación y estabilidad por shard sirve para auditar el proceso en entornos de producción.
- Generación de código y matemáticas: no hay datos específicos en la información proporcionada sobre el rendimiento del modelo base en estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de memoria y validación de serving:

| Métrica | Resultado |
|---|---|
| Tokens KV con presupuesto de memoria fijo (FP16) | 507.093 |
| Tokens KV con presupuesto de memoria fijo (E4M3) | 931.100 |
| Ganancia de capacidad de caché KV | 1,836x |
| Traza emparejada a 4K | Primer token idéntico y secuencia completa de tokens idéntica |
| Retrieval a 128K (0%, 50%, 100% de profundidad, dos veces) | 6/6 en FP16 y 6/6 en E4M3 calibrado, con pares idénticos en tokens |
| Aceptación MTP en prueba de serving | 62,5% (no es un benchmark de calidad de respuesta) |
| Saturación observada en tensores K/V | Ninguna |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el paquete de escalas ocupa 2,64 kB y el borrador MTP 4,88 GiB, a lo que se suma el checkpoint base NVFP4 (tamaño no indicado).
- GPU validadas: 4 x V100 (SM70) con activaciones FP16, caché KV objetivo E4M3 y borrador MTP FP8 opcional.
- GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: runtime ReVolta (con vLLM como librería declarada), cuantización `modelopt_mixed`, backend de atención `FLASH_ATTN_V100` y `kv_cache_dtype fp8_e4m3` o `float16`.
- Latencia y throughput: no disponibles; solo se reporta una aceptación MTP del 62,5% en la prueba de serving del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de modelos alternativos comparables, y este repositorio no es un checkpoint de generación autónomo sino un paquete de escalas KV para un checkpoint concreto.

## Limitaciones y advertencias

- No es un checkpoint independiente de generación de texto: requiere descargar por separado el modelo base `RadixArk/Qwen3.8-Flash-Next-NVFP4` en la revisión exacta `7b719225242aacd3dbd3f9407468c2ee9a9d2594`.
- Las escalas no deben usarse con otra revisión del checkpoint; el materializador verifica el hash SHA-256 del índice base antes de crear la superposición.
- Sin `VLLM_QWEN4EXP_QSA_E4M3_STRICT_SCALES=1`, el cargador emite una advertencia y usa escalas unitarias; ese modo de respaldo no está validado y puede saturar los valores E4M3.
- La caché KV E4M3 del borrador MTP sin calibrar se rechaza de forma independiente del ajuste estricto del objetivo.
- Los resultados de calibración y validación de primera fase son históricos, con MTP desactivado, cachés de indexador FP16 y contextos hasta 128K; no sustituyen al alcance de soporte actual de ReVolta ni a sus resultados de aceptación en serving.
- La licencia es "other": deben revisarse los términos concretos antes de cualquier uso comercial, y no se declaran idiomas soportados en los metadatos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; dependen del modelo base.
- El borrador MTP incluido proviene de un checkpoint "Uncensored" distinto del objetivo; el emparejamiento cruzado NVFP4 está documentado en este repositorio, pero el README original del borrador describe un objetivo AWQ diferente.
- Los registros privados de uso de herramientas empleados en la calibración no se distribuyen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leoncca/Qwen3.8-Flash-Next-NVFP4-QSA-FP8-E4M3-KV-Scales
- Checkpoint base: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
- Sección de checkpoints, escalas KV y borradores MTP de ReVolta: https://github.com/Leonccaa/ReVolta#checkpoints-kv-scales-and-mtp-drafts
- Guía de inicio rápido de ReVolta: https://github.com/Leonccaa/ReVolta#quick-start
- Ajustes NVFP4 estándar de ReVolta: https://github.com/Leonccaa/ReVolta#standard-nvfp4
- Origen del borrador MTP: https://huggingface.co/leoncca/Qwen3.8-Flash-Next-Uncensored-AWQ-g32/tree/1fd7ab705731c9dacc3bcd5b5d15783c60706d64/mtp-fp8
