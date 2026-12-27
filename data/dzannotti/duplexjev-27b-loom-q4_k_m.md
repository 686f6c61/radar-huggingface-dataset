# dzannotti/DuplexJev-27B-Loom-Q4_K_M

## Resumen

DuplexJev-27B-Loom-Q4_K_M es una cuantización en Q4_K_M del modelo DuplexJev-27B (autoría de `adventists-ai`), empaquetada específicamente para ejecutarse sobre el runtime AMD Loom en hardware Strix Halo. El repositorio lo publica el usuario `dzannotti` y su interés radica en que reproduce exactamente el layout de tensores del paquete Loom de Qwen3.8-27B de bartowski, de modo que el modelo puede cargarse con los kernels ya existentes para esa familia sin recompilación ni adaptación de grafos.

El modelo base tiene 27.320.697.856 parámetros y está orientado a diálogo full-duplex con soporte de entrada de audio (requiere el proyector multimodal `mmproj-DuplexJev-27B-audio-F16.gguf` del repositorio Sophon). La cuantización declara una divergencia KL media de 0,0179 frente a BF16 sobre WikiText-2 y una degradación de perplejidad del 0,3 %, métricas ligeramente mejores que la Q4_K_M original de Sophon. Se publica bajo licencia Apache 2.0.

Su relevancia es acotada pero técnica: es una pieza de integración para quienes despliegan modelos conversacionales de ~27B en equipos con GPU integrada AMD Strix Halo mediante Loom, un ecosistema alternativo a llama.cpp y vLLM. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con cabeza MTP injertada de Qwen/Qwen3.8-27B; detalles completos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (866 tensores, tipos por tensor de bartowski, sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`parameter/Qwen3.8-27B-Q4_K_M.gguf`), más paquete Loom (MIT) con `model.json.lock` y `program/control.loom` |

## Arquitectura y entrenamiento

El modelo base procede de `adventists-ai/DuplexJev-27B` (revisión `6ab434d9`) y actúa como el componente de razonamiento de Sophon-Realtime v2, una pila orientada a conversación full-duplex. La conversión a GGUF se realizó con tensores sin fusionar y respetando los tipos por tensor de bartowski, de forma que los 866 tensores coinciden en nombre, tipo y forma con el paquete de Qwen3.8-27B. La cabeza MTP (multi-token prediction) se injertó desde Qwen/Qwen3.8-27B (revisión `37561816`), lo que habilita decodificación especulativa en el runtime Loom.

El paquete Loom que acompaña al GGUF es el de `loom-fun` (licencia MIT), con el `model.json.lock` actualizado para este archivo y una modificación en `program/control.loom` para que los registros multimedia sin anchura (es decir, audio) reciban posiciones M-RoPE lineales. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo full-duplex, según las etiquetas del repositorio.
- Entrada de audio, siempre que se aporte el proyector `mmproj-DuplexJev-27B-audio-F16.gguf` y un host que inyecte sus características en Loom.
- Decodificación especulativa mediante la cabeza MTP injertada desde Qwen3.8-27B.
- Ejecución mediante kernels Loom preexistentes para Qwen3.8-27B, sin adaptación de grafos.
- Tool calling, capacidades de agente, razonamiento matemático y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un asistente conversacional de voz en un equipo con AMD Strix Halo: el modelo puede cargarse con el paquete Loom de Qwen3.8-27B y el proyector de audio, permitiendo diálogo full-duplex local sin GPU dedicada.
- Integración en la pila Sophon-Realtime v2: al ser el cerebro de ese sistema, sustituir el GGUF de Sophon por esta cuantización reduce el tamaño en disco manteniendo una divergencia KL frente a BF16 de 0,0179.
- Laboratorio de cuantización: la coincidencia exacta de los 866 tensores con el paquete de bartowski permite comparar métricas de cuantización (perplejidad, acuerdo top-1) entre dos pipelines en igualdad de condiciones.
- Evaluación de runtimes alternativos: útil para medir rendimiento de Loom frente a llama.cpp o vLLM en el mismo modelo y misma cuantización Q4_K_M.
- Prototipado de aplicaciones de voz interactiva con latencia sensible: la cabeza MTP permite speculative decoding, que reduce el número de pasos de decodificación por token generado.
- Investigación sobre arquitecturas full-duplex: el repositorio documenta explícitamente el parche de posiciones M-RoPE para entradas de audio, lo que sirve como referencia técnica reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de cuantización frente a BF16 sobre WikiText-2 (40 secuencias de 512 tokens, solo texto):

| Metrica | DuplexJev-27B Loom Q4_K_M | Q4_K_M de Sophon |
|---|---|---|
| Divergencia KL media | 0,0179 | 0,0213 |
| Divergencia KL p99 | 0,160 | 0,176 |
| Incremento de perplejidad | +0,3 % | +1,0 % |
| Acuerdo top-1 | 93,4 % | 93,1 % |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 18,4 GB, por lo que la inferencia requiere del orden de 18-19 GB de memoria para los pesos Q4_K_M más el proyector de audio F16 y el contexto KV; no se publican cifras oficiales de consumo total.
- GPU recomendadas: hardware AMD Strix Halo con memoria unificada, que es el objetivo declarado del empaquetado Loom. No hay soporte documentado para A100, H100 ni RTX 4090 en esta distribución concreta.
- GPU de consumo: encaja en equipos con 32 GB o más de memoria unificada (Strix Halo); no cabe en GPUs de 24 GB si se añade contexto largo, y el formato Loom no está pensado para CUDA.
- Opciones de despliegue: runtime Loom con el paquete `loom-fun/bartowski-Qwen3.8-27B-loom`; el archivo GGUF es estándar y podría cargarse en llama.cpp u otros motores GGUF, aunque el parche de M-RoPE para audio y la cabeza MTP solo están soportados en Loom.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime objetivo |
|---|---|---|---|---|---|
| DuplexJev-27B-Loom-Q4_K_M | 27,3B | no disponible | Q4_K_M (GGUF) | Apache 2.0 | AMD Loom / Strix Halo |
| Sophon-Realtime-v2-29B-GGUF | no disponible (29B nominales) | no disponible | Q4_K_M (GGUF) | no disponible | Loom |
| Qwen3.8-27B (bartowski GGUF) | 27B nominales | no disponible | Q4_K_M (GGUF) | no disponible | llama.cpp, Loom |
| Qwen/Qwen3.8-27B (BF16) | 27B nominales | no disponible | BF16 | no disponible | vLLM, TGI, transformers |

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes; es una publicación muy reciente (creada y actualizada el 26 de diciembre de 2026) sin validación de la comunidad.
- Las métricas de KL y perplejidad del autor se calcularon solo sobre texto; el comportamiento con audio no está cuantificado.
- La entrada de audio no funciona de forma autónoma: exige el proyector `mmproj-DuplexJev-27B-audio-F16.gguf` del repositorio Sophon y un host que inyecte las características en Loom.
- El paquete depende de kernels y parches de terceros (`loom-fun`, MIT) y de un parche manual en `program/control.loom`; cualquier actualización de Loom puede romper la compatibilidad.
- La cabeza MTP procede de un modelo distinto (Qwen3.8-27B); aunque el autor la describe como injertada, no se documenta una evaluación de la calidad de la decodificación especulativa resultante.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- Licencia Apache 2.0 en el repositorio, pero el modelo base y los componentes de terceros pueden tener condiciones propias no detalladas; conviene verificar antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dzannotti/DuplexJev-27B-Loom-Q4_K_M
- Modelo base: https://huggingface.co/adventists-ai/DuplexJev-27B
- Sophon-Realtime v2 (29B GGUF): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- GGUF de referencia de bartowski: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Paquete Loom de referencia: https://huggingface.co/loom-fun/bartowski-Qwen3.8-27B-loom
- Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
