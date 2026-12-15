# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Quantización BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B Uncensored (HauhauCS Aggressive), un fine-tune sin censura del Qwen3.6-35B-A3B original de Qwen, preparada por el usuario hletrd para su ejecución en aceleradores Tensix de Tenstorrent mediante la pila tt-metal/ttnn. El modelo base es una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos, lo que permite una inferencia comparativamente ligera pese al tamaño total.

Esta release es relevante porque demuestra la cuantización a 4 bits con exponente por bloque (bfloat4_b) de un MoE híbrido que combina capas de atención clásica con capas Gated DeltaNet, aplicada a hardware NPU no convencional (Tenstorrent). El repositorio ocupa 69,3 GB y el checkpoint cuantizado pesa aproximadamente 21 GB, ofreciendo una alternativa de despliegue fuera del ecosistema GPU habitual.

Advertencia importante: el modelo es una variante sin censura, sin tuning de rechazo, y esta release es solo texto (sin torre de visión ni capa MTP), cargable con `AutoModelForCausalLM`. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: atención clásica (10 capas) + Gated DeltaNet (30 capas), 40 capas de expertos enrutados |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) con exponente por bloque, GPTQ; tensores no cuantizados en bf16 |
| Idiomas soportados | no disponible (evaluación KL en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), cuantización BFP4 para Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE híbrido: 10 capas usan atención estándar (q, k, v, o) y 30 capas usan Gated DeltaNet (q, k, v, z, a, b, output), con 40 capas de expertos enrutados (gate, up, down) más un experto compartido. Esta release cuantiza a bfloat4_b las proyecciones de atención, Gated DeltaNet y expertos enrutados, manteniendo en bf16 el gate del experto compartido, el LM head, los embeddings, las normas y el resto de tensores.

Los pesos proceden del archivo GGUF `Q8_K_P` publicado por HauhauCS (revisión `f12a584f`, sha256 `d5efc2a1fc3f595893128550cf8b7e792774be6c0409c4d2e4729d2b5bb51173`), de-cuantizado y remapeado a los nombres y layout del modelo base. No existe release BF16 de este modelo; el checkpoint de-cuantizado es la referencia. La cuantización se realizó con GPTQ y búsqueda de exponente por bloque. El fine-tune de HauhauCS eliminó los rechazos del modelo base y no incluye tuning de rechazo. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés y coreano (evaluado en esos idiomas).
- Razonamiento y matemáticas (capacidades heredadas del Qwen3.6-35B-A3B base, sin benchmarks publicados en esta release).
- Generación de código (heredada del modelo base, sin datos específicos en esta ficha).
- Modo sin censura: no rechaza prompts según la model card del fine-tune.
- Solo texto: esta release no incluye torre de visión, pese a que el pipeline del repo aparece como `image-text-to-text`; debe cargarse con `AutoModelForCausalLM`.
- Sin capa MTP (multi-token prediction), ya que la fuente GGUF no la incluye.
- Soporte de tool calling / agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent (Blackhole/Wormhole): el formato BFP4 está pensado para NPUs Tensix vía tt-metal/ttnn, permitiendo ejecutar un MoE de 35B en aceleradores no-GPU con un checkpoint de ~21 GB.
- Investigación en cuantización de MoE híbridos: el modelo sirve como caso de estudio de cuantización BFP4 con exponente por bloque aplicada a capas Gated DeltaNet y expertos enrutados, con métricas KL publicadas frente a Q4_K_M.
- Evaluación de calidad de cuantización: los datos de KL (0,0497 frente a 0,0421 de Q4_K_M) y top-1 (89,90 %) permiten comparar el impacto de BFP4 frente a cuantizaciones estándar en un MoE de 35B.
- Generación de texto sin restricciones de contenido: para casos donde se requiere un modelo sin tuning de rechazo (con salvaguardas propias del desarrollador), en inglés o coreano.
- Prototipado de inferencia en transformers: carga directa con `AutoModelForCausalLM` y `device_map="auto"` para pruebas de generación conversacional.
- Benchmarking de infraestructura alternativa: comparar throughput y latencia de Tensix frente a GPU en un modelo MoE de 35B/3B activos.

## Benchmarks y rendimiento

| Cuantización | Tamaño (GB) | KL medio a la referencia | Top-1 (%) |
|---|---:|---:|---:|
| hletrd BFP4 | 20,991 | 0,04970 | 89,90 |

KL y top-1 medidos sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test, Wikipedia en coreano). Frente a Q4_K_M propio (KL 0,0421), el BFP4 tiene 1,18 veces el KL; frente al Q4_K_M de HauhauCS, 1,84 veces. La comprobación de respuestas ("answer check") está pendiente para estos pesos. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- Checkpoint cuantizado: ~21 GB (20,991 GB según la tabla de evaluación).
- Repositorio completo: 69,3 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de ~21 GB sugiere al menos ~24 GB en GPU si se ejecuta en bf16/BFP4, pero no se confirma.
- GPU recomendadas: no disponible; el formato está orientado a NPUs Tensix de Tenstorrent (Blackhole, Wormhole), no a GPU.
- Cabe en GPU consumer: no disponible; el tamaño del checkpoint (~21 GB) excede la VRAM de GPUs consumer de 16 GB, pero no hay confirmación oficial.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), pila tt-metal/ttnn para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd BFP4 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, safetensors |
| HauhauCS Qwen3.6-35B-A3B Uncensored Aggressive (GGUF Q8_K_P) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face |

El modelo base y el fine-tune comparten arquitectura y licencia; la diferencia principal de esta release es el formato BFP4 para Tensix y la ausencia de torre de visión y capa MTP. No se dispone de comparativas de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura y sin tuning de rechazo: no rechaza prompts; requiere salvaguardas propias en producción.
- Solo texto: no incluye torre de visión pese al pipeline `image-text-to-text`; cargar con `AutoModelForCausalLM`.
- Sin capa MTP: no soporta decodificación especulativa multi-token nativa de la fuente.
- No existe release BF16: la referencia es el checkpoint de-cuantizado del GGUF Q8_K_P.
- Calidad de cuantización algo inferior a Q4_K_M (KL 1,18 veces mayor que Q4_K_M propio, 1,84 veces frente al de HauhauCS); comprobación de respuestas pendiente.
- Evaluación limitada a inglés y coreano; idiomas soportados no declarados.
- Contexto máximo no disponible; no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir sus propios términos.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (fine-tune): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md (en el repo): ./BENCHMARKS.md
- LICENSE y NOTICE (en el repo)
