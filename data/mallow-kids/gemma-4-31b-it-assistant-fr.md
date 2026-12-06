# mallow-kids/gemma-4-31B-it-assistant-fr

## Resumen

Gemma 4 31B IT Assistant FR (etiqueta de release `fr-mtp-v4`) es un modelo borrador de predicción multi-token (MTP, Multi-Token Prediction) adaptado al francés y al inglés, publicado por el usuario mallow-kids. No es un modelo generativo autónomo: es un drafter de decodificación especulativa que se acopla a un modelo objetivo Gemma 4 31B IT para acelerar la inferencia sin alterar la distribución de salida del modelo objetivo, ya que cada token propuesto se verifica contra el target.

El checkpoint se obtiene por fine-tuning de `google/gemma-4-31B-it-assistant` sobre trayectorias on-policy generadas por `mallow-kids/gemma-4-31B-it-NVFP4-attn-fp8`. Aunque la nomenclatura lo asocia a un modelo de 31B, el artefacto publicado es un drafter compacto de 469.518.596 parámetros almacenado en BF16 Safetensors (896 MiB), con un cuerpo de 4 capas y un vocabulario de 262.144 entradas.

Su relevancia es operativa: en pruebas del autor sobre NVIDIA B200 mejora la aceptación de tokens especulativos respecto al drafter base de Google, con incrementos de hasta +1,266 tokens esperados por paso de verificación en inglés held-out, manteniendo licencia Apache 2.0 y compatibilidad con vLLM estándar y con el fork del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (4 capas: 3 de ventana deslizante + 1 de atención completa) |
| Parametros totales | 469.518.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en almacenamiento; QAT NVFP4-W4A4 en el cuerpo del drafter; LM head congelado con simulación W4A16; cuantización NVFP4 en carga para cuerpo y LM head en el fork de vLLM |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-31B-it-assistant`) |
| Formato de pesos | safetensors (BF16, `model.safetensors`, 896 MiB; snapshot total ~927 MiB) |

Dimensiones internas: `hidden_size=1024`, `intermediate_size=8192`, `backbone_hidden_size=5376`, `vocab_size=262144`.

## Arquitectura y entrenamiento

El modelo es un drafter MTP con arquitectura transformer de 4 capas, tres de ellas con atención de ventana deslizante y una con atención completa. El backbone oculto de 5376 dimensiones coincide con el del modelo objetivo, mientras que el cuerpo del drafter opera en 1024 dimensiones y proyecta hacia un vocabulario de 262.144 tokens. Los embeddings (`embed_tokens`) se mantienen bit-idénticos a los de `google/gemma-4-31B-it-assistant`, lo que evita desalineación de vocabulario entre drafter y target.

El entrenamiento se realizó por destilación sobre 14.031 llamadas conversacionales on-policy en francés e inglés, con un total de 1.218.622 tokens de completion. La función de pérdida es una pérdida de aceptación probabilística definida como `KL(p_nuc || q) + 0.5 * (1 - sum min(p_nuc, q))`, que optimiza directamente la tasa de aceptación bajo muestreo especulativo. El cuerpo del drafter se entrenó con QAT NVFP4-W4A4, y el LM head se congeló con una simulación W4A16, de modo que vLLM puede cuantizar ambos a NVFP4 en el momento de carga sin degradar la aceptación. La verificación por parte del modelo objetivo garantiza que la salida final conserve exactamente la distribución del target.

## Capacidades

- Predicción multi-token (MTP) para decodificación especulativa con hasta 9 slots en configuración estándar y hasta 15 en el fork de vLLM con MTP probabilístico híbrido más prompt lookup.
- Generación de borradores de tokens en francés e inglés, alineados con el vocabulario del modelo objetivo Gemma 4 31B IT.
- Integración con tool calling y flujos de agente heredada del modelo objetivo, ya que la salida final la produce el target verificado.
- Compatibilidad con decodificación especulativa probabilística (`draft_sample_method: probabilistic`) y con prompt lookup complementario.
- Cuantización en carga a NVFP4 del cuerpo y del LM head del drafter sin pérdida de tasa de aceptación según el autor.
- No incorpora visión, audio ni modo de razonamiento propio: su función es exclusivamente acelerar al modelo objetivo.

## Casos de uso

- Servicio de chat en francés con latencia ajustada: acoplado a `gemma-4-31B-it-NVFP4-attn-fp8` en vLLM, reduce el coste por token verificado al aumentar los tokens aceptados por paso, adecuado para atención al cliente multi-turno en francés.
- Asistente conversacional bilingüe fr/en: el corpus de destilación cubre ambos idiomas, por lo que un mismo despliegue atiende usuarios francófonos y anglófonos sin cambiar de drafter.
- Backend de agentes con tool calling: al preservar la distribución exacta del target, se puede usar en pipelines donde el modelo objetivo invoca funciones y el drafter acelera la generación de argumentos y respuestas.
- Generación de código asistida en producción: la decodificación especulativa acelera la salida de bloques de código sin alterar la corrección, integrándose en pipelines de CI/CD o en IDE con backend vLLM.
- Despliegue de alto rendimiento en NVIDIA B200: con el fork `v0.34.0-mallow.6`, KV cache en NVFP4 y 180 sesiones concurrentes, el autor reporta p50 de 374,7 ms y 72,0 % de peticiones bajo 600 ms, útil para servicios con SLO estrictos.
- Reducción de coste en inferencia a gran escala: al aumentar los tokens esperados por paso de verificación (hasta 7,331 en mezcla conversacional francesa), disminuye el número de forwards del modelo de 31B por token generado.
- Evaluación y benchmarking de decodificación especulativa: sirve como drafter de referencia para comparar tasas de aceptación entre checkpoints BF16, FP8 y NVFP4 del target.

## Benchmarks y rendimiento

Tokens esperados exactos por paso de verificación (slots MTP 1..9, cuerpo NVFP4-W4A4), medidos sobre 1.506 llamadas held-out con T=1.0, top_p=0.9, top_k=64 en NVIDIA B200:

| Drafter | FR unseen (590) | FR seen (588) | FR conv. mix (144) | EN sanity (64) | EN held-out (120) |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it-assistant` | 5,198 | 4,877 | 6,175 | 3,485 | 3,332 |
| `fr-mtp-v4` | 6,145 | 5,878 | 7,331 | 3,668 | 4,598 |
| Delta vs base de Google | +0,947 | +1,001 | +1,156 | +0,183 | +1,266 |

Prueba de carga en vivo en 1x NVIDIA B200 con 180 sesiones concurrentes, fork `the-marshmallow-project/vllm@v0.34.0-mallow.6`, target `gemma-4-31B-it-NVFP4-attn-fp8`, `kv_cache_dtype=nvfp4`, MTP probabilístico híbrido 1..9 más prompt lookup 10..15, ventana estable de 360 s y 2.507 llamadas:

| Metrica | Valor |
|---|---|
| Latencia p50 | 374,7 ms |
| Latencia p95 | 1.340,0 ms |
| Latencia p99 | 1.970,4 ms |
| Peticiones bajo 600 ms | 72,0 % |
| Peticiones por encima de 2 s | 0,92 % |
| Errores | 0 |
| `gpu_draft` p50 (paso FULL CUDA-graph) | 2.243,5 µs |
| `gpu_forward` p50 (paso FULL CUDA-graph) | 6.715,4 µs |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un drafter y no un generador autónomo.

## Requisitos de hardware

- VRAM del drafter: el checkpoint BF16 ocupa 896 MiB (snapshot ~927 MiB); en carga con cuantización NVFP4 del cuerpo y LM head el consumo efectivo es inferior, aunque el autor no publica la cifra exacta.
- VRAM total del despliegue: dominada por el modelo objetivo Gemma 4 31B IT en su variante NVFP4/FP8, no por el drafter.
- GPU validadas: NVIDIA B200 en las pruebas del autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos publicados sobre funcionamiento en RTX 4090 u otras consumer; el target de 31B condiciona el requisito real.
- Opciones de despliegue: vLLM estándar con `--speculative-config` y método `mtp`; fork `the-marshmallow-project/vllm@v0.34.0-mallow.6` para NVFP4 del drafter, MTP híbrido y prompt lookup. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en B200 con 180 sesiones concurrentes, p50 de 374,7 ms y p99 de 1.970,4 ms; `gpu_draft` p50 de 2.243,5 µs y `gpu_forward` p50 de 6.715,4 µs por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mallow-kids/gemma-4-31B-it-assistant-fr` | 469,5 M | no disponible | Drafter MTP fr/en | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B-it-assistant` | no disponible | no disponible | Drafter MTP base | Apache 2.0 | Hugging Face |
| `mallow-kids/gemma-4-31B-it-NVFP4-attn-fp8` | no disponible (target 31B) | no disponible | Modelo objetivo cuantizado | Apache 2.0 | Hugging Face |

El único comparable directo con datos es el drafter base de Google, sobre el que `fr-mtp-v4` mejora la aceptación en todas las categorías medidas (+0,947 en FR unseen, +1,266 en EN held-out). No se dispone de comparación con drafters de otros ecosistemas (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un target Gemma 4 31B IT para producir salida; por sí solo no genera texto utilizable.
- Cobertura lingüística limitada a francés e inglés; el rendimiento en otros idiomas no está documentado y probablemente degrade la tasa de aceptación.
- El corpus de destilación es reducido (14.031 llamadas, 1,22 M tokens), lo que puede limitar la aceptación en dominios alejados de la conversación (código, matemáticas, documentos técnicos largos).
- Riesgo de alucinación heredado del modelo objetivo; el drafter no lo mitiga, solo acelera.
- Las cifras de rendimiento proceden exclusivamente de pruebas del autor en NVIDIA B200 con su fork de vLLM; no hay validación independiente ni resultados en otras GPU.
- El uso de NVFP4 en el drafter y del MTP híbrido requiere el fork `the-marshmallow-project/vllm@v0.34.0-mallow.6`; con vLLM estándar solo se aprovecha el drafter en BF16 y 9 slots.
- La licencia Apache 2.0 se hereda del modelo base de Google; conviene verificar los términos de uso de Gemma 4 31B IT para el despliegue completo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mallow-kids/gemma-4-31B-it-assistant-fr
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Modelo objetivo: https://huggingface.co/google/gemma-4-31B-it
- Target cuantizado usado en entrenamiento: https://huggingface.co/mallow-kids/gemma-4-31B-it-NVFP4-attn-fp8
- Fork de vLLM: https://github.com/the-marshmallow-project/vllm/releases/tag/v0.34.0-mallow.6
- Licencia Apache 2.0 de Gemma: https://ai.google.dev/gemma/apache_2
