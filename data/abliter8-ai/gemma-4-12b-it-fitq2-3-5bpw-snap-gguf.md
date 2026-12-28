# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF

## Resumen
Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF es una exportación cuantizada en formato GGUF del modelo Gemma 4 12B-it de Google, con 11.960 millones de parámetros y una ventana de contexto de 262.144 tokens. La publica el usuario abliter8-ai y está pensada para ejecutarse con el motor snapFIT sobre máquinas con Qualcomm Snapdragon X, empleando un empaquetado FITQ 2.0 a 3,5 bits por peso (bpw) y una exportación derivada en Q8_0 de texto con arquitectura gemma4.

El modelo base acepta texto, imagen y audio como entrada, y esta variante mantiene el checkpoint "standard" (no abliterado) del original. Su relevancia actual radica en que permite desplegar un modelo de 12B con ventana de 256K tokens en hardware ARM con memoria unificada limitada (32 GB), reduciendo el peso descargable a 12,80 GiB (13,74 GB). No obstante, el propio autor advierte de una degradación notable de calidad en el tier de 3,5 bpw: la KLD media frente al BF16 de referencia es de 0,3646, frente a 0,0703 en el tier de 4,5 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (arquitectura GGUF `gemma4`) |
| Parametros totales | 12.913.983.536 (11,96 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (checkpoint padre); exportación derivada Q8_0 (338 tensores F32 y 330 Q8_0) con 4 shards |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (shards `gemma4`, verificados en x86-64 CPU) |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-12B-it` (revisión `43c9d014b2`) es un transformer de 11,96 mil millones de parámetros de Google, que acepta entrada multimodal de texto, imagen y audio y soporta 262.144 tokens de contexto. Sobre ese checkpoint se aplica un proceso de cuantización FITQ 2.0 (quantización post-entrenamiento) a 3,5 bpw; a partir de él se deriva una exportación a texto en GGUF con cuantización Q8_0 en 4 shards, empaquetada para snapFIT.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación (RLHF/DPO/u otro) ni las innovaciones de entrenamiento del modelo original en la información proporcionada. El autor sí reporta métricas del proceso de cuantización: PPL 22,5146 frente a 20,8800 de la referencia BF16, KLD media de 0,3646, KLD mediana de 0,1779 y percentil 90 de 0,8523.

## Capacidades
- Generación de texto y conversación multi-turno (el export de esta variante es solo de texto, aunque el modelo base soporta imagen y audio como entrada).
- Ventana de contexto larga de 262.144 tokens.
- Razonamiento y resolución de problemas aritméticos sencillos (check greedy verificado: "37 + 25" → "62").
- Soporte de entrada multimodal (imagen y audio) en el modelo base `google/gemma-4-12B-it` (no se indica que esta exportación GGUF conserve las capacidades de visión o audio).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Optimización para ejecución en ARM64 con Snapdragon X mediante snapFIT (kernels FITQ2, repack CPU prioritizado, gate Vulkan para KV).

## Casos de uso
- **Asistente local en portátiles ARM**: ejecutar Gemma 4 12B en equipos con Snapdragon X y 32 GB de memoria unificada sin GPU discreta, usando snapFIT y el GGUF Q8_0 (pico medido de 15,82 GB).
- **Procesamiento de documentos largos**: análisis y resumen de contratos, informes o logs que requieran contexto por encima de 64K tokens, aprovechando la ventana de 262.144 tokens.
- **Prototipado offline y pruebas de concepto**: integrar el GGUF en flujos `llama.cpp` en CPU x86-64 o ARM para validar prompts antes de pasar a un despliegue mayor.
- **Verificación de integridad en producción**: el repositorio incluye `SHA256SUMS` y `measurements.json`, lo que permite pipelines de descarga y verificación offline antes de servir el modelo.
- **Aplicaciones de chat conversacional**: el pipeline declarado `image-text-to-text` y la etiqueta `conversational` lo hacen adecuado para interfaces de chat en local.
- **Investigación sobre cuantización agresiva**: comparar la degradación de calidad (KLD 0,3646 a 3,5 bpw frente a 0,0703 a 4,5 bpw) en tareas de razonamiento y generación, como referencia para estudios de compresión de modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas reportadas por el autor son:

| Metrica | Valor |
|---|---|
| PPL FITQ 2.0 3,5 bpw | 22,5146 |
| PPL referencia BF16 | 20,8800 |
| KLD media | 0,3646 |
| KLD mediana | 0,1779 |
| KLD p90 | 0,8523 |
| KLD a 4,5 bpw (comparación) | 0,0703 |
| Check greedy | "37 + 25" → "62" (correcto) |
| Memoria pico (Snapdragon X X1-26-100) | 15,82 GB |
| Contexto en la ejecución registrada | 36.864 tokens |

## Requisitos de hardware
- **Tamaño en disco**: 12,80 GiB (13,74 GB) en 4 shards; la memoria pico reportada es de 15,82 GB, que incluye caché de contexto y buffers del motor.
- **Hardware probado**: Qualcomm Snapdragon X X1-26-100 Oryon con 32 GB de memoria unificada, Ubuntu 26.04.1 LTS, kernel 7.2.2 y motor `snapfit-build12-vk` (llama.cpp 1.2.0-dev).
- **x86-64 Linux CPU**: carga correcta de los 4 shards y check greedy superado con `llama.cpp` (gemma4).
- **GPU NVIDIA RTX de 16 GB (5070 Ti)**: el autor recomienda usar el hermano `-BASALT` en su lugar.
- **Despliegue**: principalmente `llama.cpp` / snapFIT; no se mencionan vLLM, TGI ni Ollama.
- **Latencia y throughput**: no disponibles; solo hay 1 ejecución registrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad/notas |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF | 11,96 B | 262.144 | FITQ 2.0 3,5 bpw → Q8_0 GGUF | apache-2.0 (enlace Gemma 4) | Este repo; orientado a Snapdragon X con snapFIT |
| `google/gemma-4-12B-it` | 11,96 B | 262.144 | BF16 original | licencia Gemma 4 de Google | Modelo base oficial de Google, multimodal texto/imagen/audio |
| Hermano `-BASALT` de abliter8-ai | no disponible | no disponible | FITQ 2.0 nativo (más rápido en RTX 16 GB) | no disponible | Recomendado por el autor para GPU NVIDIA RTX 5070 Ti |
| Tier 4,5 bpw de la misma familia FITQ2 | 11,96 B | 262.144 | FITQ 2.0 4,5 bpw | apache-2.0 | Mejor fidelidad (KLD 0,0703) a mayor consumo de memoria |

## Limitaciones y advertencias
- Degradación de calidad considerable a 3,5 bpw: KLD media 0,3646 frente a 0,0703 en 4,5 bpw; PPL 22,5146 frente a 20,8800 del BF16.
- El export es de texto; no se confirma soporte de visión o audio en esta variante aunque el modelo base sí lo tiene.
- Solo hay 1 ejecución registrada; el rendimiento en otros dispositivos o configuraciones de contexto no está validado.
- La longitud de contexto máxima (262.144) no se ha probado en la ejecución registrada (solo 36.864 tokens).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se recomienda validar en tareas críticas.
- La licencia del repo es apache-2.0, pero el `license_link` apunta a la licencia Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial del modelo base.
- El autor indica que no es un modelo abliterado; es el checkpoint standard cuantizado.
- Para GPU NVIDIA RTX de 16 GB se recomienda el hermano `-BASALT` en lugar de este export.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Modelo base cuantizado (padre): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Árbol de archivos de la revisión: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw-SNAP-GGUF/tree/b10ab3518b0547853786cc0232ef91588c1a03d0
