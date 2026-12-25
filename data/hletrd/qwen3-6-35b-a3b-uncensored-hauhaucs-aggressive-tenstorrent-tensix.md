# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

`hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix` es una cuantizacion en block-floating-point (`bfloat4_b`) del checkpoint sin censura `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, derivado a su vez de `Qwen/Qwen3.6-35B-A3B`. El autor, `hletrd`, publica esta variante orientada a aceleradores Tenstorrent Tensix (blackhole/wormhole), con integracion en `tt-metal` y `ttnn`, y mantiene compatibilidad con Transformers para su carga en GPU convencionales.

El modelo conserva unicamente la torre de texto: no incluye el tower de vision ni la capa MTP presente en el modelo base. La cuantizacion afecta a atencion, Gated DeltaNet, expertos enrutados y expertos compartidos, mientras que los gates de expertos compartidos, `lm_head`, embeddings y normalizaciones permanecen en `bf16`. El paquete resultante ocupa 20,991 GB, frente a los 69,3 GB del repositorio completo con todos los artefactos.

Es relevante ahora porque permite ejecutar un modelo Qwen3.6 de tipo mixto MoE con 35B de parametros totales y 3B activos sobre NPUs de Tenstorrent con perdida de fidelidad controlada (KL media de 0,04970 y top-1 del 89,90 % frente a la referencia de cuantizacion `Q8_K_P`), ofreciendo una alternativa de despliegue en hardware no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet; tipo `qwen3_5_moe` |
| Parametros totales | 35B (segun identificador; recuento sin verificar) |
| Parametros activos | 3B (segun identificador; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` en atencion, Gated DeltaNet y expertos; `bf16` en gates, `lm_head`, embeddings y norms |
| Idiomas soportados | no disponible (la evaluacion de fidelidad usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un fine-tuning sin censura del checkpoint oficial `Qwen/Qwen3.6-35B-A3B`, que combina atencion con capas Gated DeltaNet y una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos. La derivacion `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` modifica el comportamiento de rechazo del modelo base, con retrocesos medidos en MMLU (-1,46 pp), GSM8K (-0,99 / -1,59 pp), ARC-Challenge (-0,17 pp), HellaSwag (-0,14 pp) e IFEval (-0,92 / -0,12 pp) respecto al base.

La cuantizacion se ha realizado dequantizando el checkpoint `Q8_K_P` (`f12a584f`) de `HauhauCS` como referencia y reempaquetando los tensores a `bfloat4_b` para el backend de Tenstorrent. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la model card; la ficha solo documenta los parametros de evaluacion: decodificacion greedy (`temperature=0`), modo thinking off, `max_length=8192` y ejecucion en `vLLM` en BF16 para la comparativa de capacidades.

## Capacidades

- Generacion de texto y conversacion multi-turno en pipeline `text-generation`.
- Razonamiento matematico y resolucion de problemas arithmeticos (GSM8K evaluado).
- Conocimiento general y comprension lectora (MMLU, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones verificable (IFEval evaluado).
- Modo sin censura ("uncensored"): el checkpoint base elimina filtros de rechazo, lo que afecta al comportamiento en prompts sensibles.
- Compatible con la libreria `transformers` y con ecosistema `vLLM` para evaluacion en BF16.
- Ejecucion especifica en NPUs Tenstorrent Tensix via `tt-metal` y `ttnn`.
- Sin torre de vision ni capa MTP en esta variante (eliminadas respecto al base).
- Lista de idiomas no declarada; la evaluacion de fidelidad cubre ingles y coreano.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: la cuantizacion `bfloat4_b` reduce el peso a 20,991 GB, permitiendo servir el modelo Qwen3.6-35B-A3B en NPUs Tensix sin GPU convencionales.
- Evaluacion de cuantizacion academica: el paquete incluye metricas de fidelidad (KL media 0,04970, top-1 89,90 % sobre 8.188 tokens) frente a `Q8_K_P`, utile como referencia reproducible para estudiar el impacto de block-floating-point en modelos MoE.
- Despliegue de chat sin censura: util para casos donde el filtrado del asistente interfiere con la tarea (redaccion creativa sin restricciones, simulacion de dialogos, generacion de escenarios de seguridad ofensiva controlada).
- Razonamiento matematico de uso general: GSM8K estricto del 85,90 % y flexible del 87,19 % lo hacen adecuado para asistentes de resolucion de problemas paso a paso.
- Generacion de texto con seguimiento de instrucciones: IFEval estricto del 88,85 % permite integrarlo en pipelines de post-procesado y automatizacion donde se especifiquen formatos estrictos.
- Base para comparativas de fine-tuning sin censura: el modelo sirve como punto de partida para medir el coste en capacidad (delta medido en MMLU, GSM8K, IFEval) de eliminar politicas de rechazo.
- Prototipado en plataformas no-GPU: la combinacion de `transformers`, `safetensors` y el backend Tenstorrent `ttnn` lo hace adecuado para desarrollos sobre hardware Blackhole/Wormhole.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion (contra `Q8_K_P` dequantizado):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

Evaluacion de capacidades (BF16, `vLLM`, greedy, thinking off, `max_length=8192`):

| Tarea | Metrica | Base Qwen3.6-35B-A3B | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

## Requisitos de hardware

- Tamano del paquete cuantizado BFP4: 20,991 GB; el repo completo ocupa 69,3 GB (incluye artefactos adicionales).
- VRAM estimada para inferencia en BF16: no disponible (el recuento de parametros del repo no esta verificado y el peso BF16 no se reporta decimalmente).
- GPU compatibles: no se lista una guia de GPU en la model card; el modelo se evalua en `vLLM` con BF16 (se requiere hardware GPU preparado para BF16, sin especificacion de modelos).
- Aceleradores objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole, segun la nota de marcas del autor).
- Cabe en GPU consumer: no disponible (sin datos concretos de VRAM para cuantizacion en formato GGUF o similar compatible con cara al consumidor).
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM` con `dtype="bfloat16"` y `device_map="auto"`), `vLLM` (evaluado en BF16), `tt-metal` / `ttnn` para Tenstorrent.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Qwen/Qwen3.6-35B-A3B` (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Referencia de capacidades; MMLU 82,36 %, IFEval 88,97 % estricto |
| `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` | 35B totales / 3B activos | no disponible | Apache 2.0 | Fine-tuning sin censura; MMLU 80,90 %, IFEval 88,85 % estricto |
| `hletrd/...-Tensix` (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Cuantizacion BFP4 orientada a Tenstorrent; 20,991 GB; KL 0,04970, top-1 89,90 % |

## Limitaciones y advertencias

- El modelo es una variante "uncensored": elimina gran parte del comportamiento de rechazo del Qwen3.6 original; no es adecuado para despliegues con politicas de moderacion estrictas.
- La comparativa de capacidad frente al base muestra retrocesos consistentes: MMLU -1,46 pp, GSM8K -0,99 / -1,59 pp, IFEval -0,92 pp en modo prompt.
- La cuantizacion `bfloat4_b` introduce error numerico: KL media 0,04970 y top-1 89,90 % frente a `Q8_K_P`; no es un checkpoint de maxima fidelidad.
- Solo texto: no incluye torre de vision ni capa MTP; no permite tareas multimodal aunque el pipeline de tags incluya `image-text-to-text`.
- No se declaran idiomas soportados en la model card; solo se documenta evaluacion en ingles y coreano.
- El recuento de parametros (35B / A3B) proviene del identificador y esta sin verificar en la tarjeta; las cifras de VRAM estimadas no estan validadas.
- Uso de marcas: proyecto independiente no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- La licencia es Apache 2.0, heredada de la cadena de modelos; conviene revisar los NOTICE de los modelos base y del upstream `HauhauCS` antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base sin censura: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmark detallado dentro del repo: `BENCHMARKS.md` en la raiz del repositorio.
