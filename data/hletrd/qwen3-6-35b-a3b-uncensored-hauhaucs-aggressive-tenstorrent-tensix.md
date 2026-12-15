# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

`hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix` es una cuantización en formato de bloques de coma flotante (BFP4, `bfloat4_b`) del fine-tune sin censura `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, derivado a su vez del modelo base `Qwen/Qwen3.6-35B-A3B`. El autor, `hletrd`, publica los pesos preparados específicamente para las NPU Tensix de Tenstorrent mediante el stack `tt-metal`/`ttnn`, partiendo del archivo GGUF `Q8_K_P` de HauhauCS (no existe una versión BF16 oficial) y remapeando los tensores a los nombres y el layout del modelo base.

El modelo es de tipo MoE (mezcla de expertos) con 35B de parámetros totales y 3B activos por token, e incluye 30 capas con Gated DeltaNet (atención lineal) además de 10 capas de atención clásica. La cuantización reduce el checkpoint a 20,991 GB, con una divergencia KL media de 0,04970 frente a la referencia dequantizada y un Top-1 del 89,90 % en 8.188 posiciones de texto en inglés y coreano. Es relevante porque demuestra un flujo completo de conversión GGUF -> tensores Hugging Face -> BFP4 para hardware Tenstorrent, algo poco habitual en el ecosistema open source.

Advertencia importante: se trata de un modelo sin censura (sin tuning de rechazo), distribuido bajo licencia Apache 2.0, y esta release es únicamente de texto: no incluye torre de visión ni capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (30 capas) y atención clásica (10 capas) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado en la model card) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) para proyecciones de atención, Gated DeltaNet y expertos enrutados; bf16 para LM head, embeddings, normas, gate de experto compartido y resto de tensores |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, `qwen3_5_moe`) |

## Arquitectura y entrenamiento

La arquitectura combina atención clásica y Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de contexto largo. El bloque MoE incluye expertos enrutados (gate, up, down) y un experto compartido, con gate del experto compartido en bf16. Los 40 bloques de expertos y las 30 capas de Gated DeltaNet se cuantizan a `bfloat4_b`, mientras que embeddings, LM head, normas y proyecciones auxiliares permanecen en bf16.

El proceso de cuantización parte del GGUF `Q8_K_P` de HauhauCS (revisión `f12a584f`, sha256 `d5efc2a1...`), que se dequantiza y se remapea a los nombres y layout del modelo base Qwen3.6-35B-A3B. Sobre esa referencia se aplica GPTQ con búsqueda de exponente por bloque para generar los tensores `bfloat4_b`; el archivo `quant4.json` documenta el formato de cada proyección. El fine-tune de HauhauCS elimina los rechazos del modelo base y no aplica tuning de seguridad adicional. No se dispone de datos sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`), con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.6-35B-A3B, aunque no se documentan resultados específicos en esta ficha.
- Generación de código: no documentada explícitamente en la información disponible.
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la evaluación KL cubre inglés y coreano.
- Modo thinking: no documentado (el modelo base Qwen3.5/3.6 emplea etiquetas think, pero esta release no lo confirma).
- Visión: no incluida. La model card indica explícitamente que esta release no tiene torre de visión y debe cargarse con `AutoModelForCausalLM`.
- MTP (multi-token prediction): no incluida, la fuente no la tiene.
- Sin censura: el modelo no aplica rechazo a peticiones; requiere salvaguardas propias.

## Casos de uso

- Inferencia en NPU Tenstorrent: el formato BFP4 y el stack `tt-metal`/`ttnn` están pensados para ejecutar el modelo en aceleradores Tensix (Blackhole, Wormhole), aprovechando la cuantización de bloques para reducir huella de memoria a ~21 GB.
- Servicio de chat conversacional autoalojado: con 3B parámetros activos y contexto gestionado por Gated DeltaNet, es adecuado para despliegues multi-usuario con baja latencia por token en hardware dedicado.
- Investigación sobre cuantización de bajo bit: el checkpoint y `BENCHMARKS.md` sirven como referencia reproducible de GPTQ con exponente por bloque frente a Q4_K_M de llama.cpp.
- Evaluación de calidad de cuantización: los datos de KL (0,04970) y Top-1 (89,90 %) permiten comparar BFP4 frente a otras cuantizaciones en pipelines de validación.
- Generación de texto sin restricciones de contenido: escenarios donde se necesita un modelo que no rechace prompts (por ejemplo, redacción creativa o análisis de contenido sensible), siempre con filtros y salvaguardas externas.
- Prototipado en `transformers`: la carga con `AutoModelForCausalLM` y `dtype="bfloat16"` permite integrar el modelo en flujos de Hugging Face sin conversión adicional.
- Fine-tuning posterior: al estar en safetensors y con nombres de tensor del modelo base, es posible aplicar LoRA o adaptadores sobre las capas en bf16.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | KL medio a la referencia | Top-1 (%) |
|---|---:|---:|---:|
| hletrd BFP4 | 20,991 | 0,04970 | 89,90 |
| llama.cpp Q4_K_M (creado por el autor) | no disponible | 0,0421 | no disponible |
| Q4_K_M de HauhauCS | no disponible | 0,04970 / 1,84 = ~0,0270 (inferido) | no disponible |

La evaluación cubre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El autor indica que el KL de su BFP4 es 1,18 veces el de su propio Q4_K_M y 1,84 veces el del Q4_K_M de HauhauCS. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21 GB para los pesos BFP4; con overhead de activaciones y KV cache, se recomienda al menos 24-32 GB en el acelerador o GPU de destino.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, encaja en una RTX 4090 (24 GB) con margen ajustado, o en A100 40/80 GB, H100 y L40S para mayor holgura.
- Aceleradores objetivo: NPU Tenstorrent Tensix (Blackhole, Wormhole) mediante `tt-metal` y `ttnn`.
- Despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; para producción en GPU, vLLM o TGI si soportan el formato `bfloat4_b` (no confirmado); llama.cpp no aplica directamente porque los pesos están en safetensors con cuantización de bloques propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd BFP4 (este) | 35B / 3B activos | no disponible | KL 0,04970; Top-1 89,90 % | Apache 2.0 | Hugging Face, safetensors |
| HauhauCS Q8_K_P (fuente GGUF) | 35B / 3B activos | no disponible | Referencia dequantizada | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B activos | no disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M (autor) | 35B / 3B activos | no disponible | KL 0,0421 | Apache 2.0 | Generado por el autor |

## Limitaciones y advertencias

- Modelo sin censura: HauhauCS eliminó los rechazos del base y no aplica tuning de seguridad. Es imprescindible añadir salvaguardas propias antes de exponerlo a usuarios finales.
- Solo texto: no incluye torre de visión, por lo que no puede procesar imágenes pese a que el modelo base tenga capacidades multimodales.
- Sin capa MTP: no se puede usar decodificación especulativa multi-token nativa de este checkpoint.
- Precisión inferior a Q4_K_M: el KL es 1,18 veces el del Q4_K_M propio del autor, lo que implica mayor degradación que una cuantización de 4 bits estándar.
- Evaluación limitada: los datos de KL y Top-1 solo cubren inglés y coreano; no hay benchmarks de razonamiento, código ni matemáticas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el proyecto es independiente de Tenstorrent Inc. (marcas registradas de terceros).
- Sin versión BF16 de referencia: la referencia es un checkpoint dequantizado desde GGUF, no un BF16 oficial, lo que introduce una fuente adicional de error.
- Contexto máximo no documentado: no se puede planificar despliegue con ventanas largas sin verificar el límite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base (fine-tune sin censura): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Nota de cambios de licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix/blob/main/NOTICE
- Stack Tenstorrent: https://github.com/tenstorrent/tt-metal
