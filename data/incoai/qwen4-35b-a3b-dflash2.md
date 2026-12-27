# incoai/Qwen4-35B-A3B-DFlash2

## Resumen

`incoai/Qwen4-35B-A3B-DFlash2` es un modelo borrador (*draft model*) de DFlash 2, una técnica de decodificación especulativa basada en *block diffusion* desarrollada por Inco AI. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa (SGLang 1.0.1) y propone bloques de tokens que el modelo objetivo —`Qwen/Qwen4-35B-A3B`— verifica en paralelo. El repositorio es un *fine-tune* sobre datos de contexto largo del modelo `RadixArk/Qwen4-35B-A3B-Dflash2`.

El modelo destaca porque predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos por posición; un selector ligero traza después una ruta coherente entre ellos. Dos convoluciones dinámicas de dos tomas en el *backbone* evitan la degradación del borrador hacia el final del bloque. La decodificación es sin pérdida: la salida codiciosa coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

Con 55.843 descargas y 62 likes en menos de tres semanas desde su publicación (8 de diciembre de 2026), es relevante ahora por su tamaño reducido (0,8 GB de repositorio, 395 millones de parámetros según metadatos del Hub) y por la adopción en entornos de producción con SGLang, donde promete acelerar la inferencia de un objetivo MoE de 35B parámetros totales y 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de difusion por bloques (*block diffusion drafter*) para decodificacion especulativa DFlash 2; backbone con convoluciones dinamicas de dos tomas |
| Parametros totales | 395.158.784 (segun metadatos de pesos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (configuracion sugerida en el server de SGLang) |
| Tipos de cuantizacion | No disponible (el modelo se sirve en BF16; la cache KV del borrador debe mantenerse en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (*library*: transformers) |

## Arquitectura y entrenamiento

DFlash 2 es una arquitectura de *drafting* paralelo por difusión de bloques. En lugar de generar token a token como un borrador autorregresivo, predice un bloque completo de tokens (tamaño de bloque configurable, por defecto 8 en el ejemplo de SGLang) en una sola pasada, manteniendo los principales candidatos en cada posición. Un selector ligero traza después una ruta coherente a través de esos candidatos. El *backbone* incorpora convoluciones dinámicas de dos tomas que evitan que la calidad del borrador se degrade hacia el final del bloque, un problema intrínseco al *drafting* paralelo.

Se trata de un *fine-tune* sobre datos de contexto largo del modelo `RadixArk/Qwen4-35B-A3B-Dflash2` (relación `finetune` declarada en el Hub), diseñado para emparejarse con `Qwen/Qwen4-35B-A3B` como objetivo. La decodificación resultante es sin pérdida: la salida codiciosa coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución. El método se describe en el artículo DFlash presentado en ICML 2026 (*DFlash: Block Diffusion for Flash Speculative Decoding*, Chen, Liang y Liu), y DFlash 2 se documenta en el blog de Inco AI. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre la composición exacta del *dataset* de *fine-tuning*.

## Capacidades

- Propuesta de bloques de tokens para decodificación especulativa, con verificación en paralelo (*block verification*) contra el modelo objetivo.
- Generación de ruta coherente entre candidatos por posición mediante un selector ligero.
- Decodificación sin pérdida: emparejamiento exacto en modo codicioso y preservación de la distribución en muestreo.
- Ventana de trabajo configurable de hasta 65.536 tokens en el ejemplo de despliegue.
- Integración con SGLang 1.0.1 mediante `--speculative-algorithm DFLASH`.
- Compatibilidad declarada con el servidor que usa replays de atención lineal para SSM (`--enable-linear-replayssm-spec`).
- Manejo de contexto largo (el *fine-tune* se realizó específicamente sobre datos de contexto largo).
- No dispone de capacidades propias de un modelo de lenguaje: no genera respuestas finales, no hace *tool calling*, no ejecuta agentes y no tiene capacidades multilingües declaradas.

## Casos de uso

- Aceleración de inferencia en producción con SGLang: el borrador se despliega junto a `Qwen4-35B-A3B` (o su variante NVFP4) para proponer bloques de 8 tokens que el objetivo verifica en una sola pasada, reduciendo el coste de decodificación sin degradar la calidad de la salida.
- Servicio de chat de alto rendimiento: la configuración de ejemplo con `--max-running-requests 256` y `--context-length 65536` permite atender conversaciones largas con un objetivo MoE de 35B parámetros totales, manteniendo la exactitud codiciosa del modelo objetivo.
- Procesamiento de documentos de contexto largo: gracias al *fine-tune* específico en datos de contexto largo y a los 65.536 tokens configurados, es adecuado para tareas de resumen o preguntas sobre documentos extensos donde la latencia de decodificación es el cuello de botella.
- Pipelines de generación de código con requisitos estrictos de determinismo: en modo codicioso la salida coincide token a token con la del modelo objetivo, por lo que la decodificación especulativa puede introducirse en flujos con pruebas de regresión de salida sin cambiar el resultado esperado.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve para reproducir el bloque de SGLang documentado (`--speculative-dflash-block-size 8`, `--speculative-use-block-verification`) y medir *throughput* frente a decodificación estándar o borradores autorregresivos.
- Despliegue en infraestructura con VRAM ajustada: al añadir solo ~0,4B parámetros de borrador y una cache KV en BF16, se puede acelerar un objetivo grande sin duplicar el coste de memoria de un modelo auxiliar del mismo orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en BF16 para los pesos (395M parámetros), más la cache KV del borrador en BF16, que debe mantenerse en ese tipo aunque el objetivo use cache KV en FP4.
- VRAM total depende del modelo objetivo: `Qwen4-35B-A3B` (35B parámetros totales, 3B activos) requiere además su propio presupuesto de memoria, no cuantificado en la información disponible.
- GPU recomendadas: no disponible de forma específica; el ejemplo usa SGLang con un objetivo en NVFP4, lo que implica GPU con soporte nativo de FP4.
- Consumo en GPU de consumo: no disponible.
- Opciones de despliegue: SGLang 1.0.1 (documentado en la *model card*); etiquetado con `text-generation-inference` en el Hub, pero sin instrucciones verificadas para TGI; no se documenta soporte con llama.cpp ni Ollama.
- Restricción de captura de grafos CUDA: si se usa la cache KV FP4 por defecto del objetivo, el borrador falla durante la captura de grafos CUDA; se debe forzar `--speculative-draft-kv-cache-dtype bf16`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| incoai/Qwen4-35B-A3B-DFlash2 | Borrador DFlash 2 (diffusion por bloques) | 395.158.784 | 65.536 (configuracion sugerida) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Modelo base del fine-tune | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales, 3B activos | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Variante del objetivo en NVFP4 usada en el ejemplo | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo frente a otros borradores (por ejemplo, borradores autorregresivos *eagle* o *medusa*), ni de terceros modelos equivalentes para comparar *throughput* real.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: fuera de un servidor de decodificación especulativa no genera texto útil ni responde a instrucciones.
- Requiere una versión concreta del servidor: la *model card* especifica SGLang 1.0.1; versiones distintas podrían no reconocer el algoritmo `DFLASH`.
- Falla si la cache KV del borrador se deja en FP4 por defecto del objetivo: es obligatorio `--speculative-draft-kv-cache-dtype bf16` en la captura de grafos CUDA.
- Matiz de licencia: la *model card* referencia el modelo base `RadixArk/Qwen4-35B-A3B-Dflash2` y su propietario no está documentado en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial en producción.
- Sin datos publicados de benchmarks, sesgos, idiomas o rendimiento: no es posible evaluar alucinación ni calidad de borrado fuera de la garantía de coincidencia con el objetivo.
- El número de parámetros activos y el contexto máximo real del borrador no están confirmados en los metadatos; el límite de 65.536 tokens proviene de la configuración de ejemplo del servidor, no de una ficha oficial.
- El etiquetado `text-generation-inference` en el Hub no viene acompañado de instrucciones verificadas; el único flujo documentado es SGLang.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
