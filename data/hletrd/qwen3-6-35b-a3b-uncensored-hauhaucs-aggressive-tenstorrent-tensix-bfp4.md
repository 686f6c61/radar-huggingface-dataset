# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantización en formato BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B en su variante sin censura "HauhauCS Aggressive", adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante la librería ttnn/tt-metal. El modelo original es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos eficientes en inferencia pese a su tamaño bruto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un fine-tune sin alineación de rechazo (uncensored), una cuantización agresiva a 4 bits con GPTQ y búsqueda de exponente por bloque, y un target de hardware no convencional (NPU Tensix en lugar de GPU NVIDIA). El resultado es un checkpoint de 20,99 GB que reduce a menos de un tercio el espacio del reference en BF16 (69,32 GB) manteniendo una fidelidad razonable respecto al original.

El autor, hletrd, publica este artefacto como derivado del GGUF Q8_K_P de HauhauCS, dequantizado y remapeado a los nombres de tensor del modelo base Qwen. No existe release oficial en BF16 de esta variante, por lo que el checkpoint dequantizado actúa como referencia de evaluación. La licencia es Apache 2.0, heredada del modelo Qwen subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (atención lineal) y atención completa; familia Qwen3.5-MoE |
| Parámetros totales | 34.660.610.688 (34,66 B) |
| Parámetros activos | Aproximadamente 3 B (variante A3B; no se detalla el ratio exacto en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) para proyecciones de atención, DeltaNet y expertos; bf16 para LM head, embeddings, normas y gate del experto compartido |
| Idiomas soportados | No disponible (la evaluación cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e índice de shards); no se publica GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura MoE con dos tipos de capas de secuencia: 10 capas con atención q/k/v/o completa y 30 capas con Gated DeltaNet (atención lineal con estado recurrente), sumando 40 capas en total. Los expertos enrutados (gate, up, down) y el experto compartido se distribuyen en las 40 capas. Esta hibridación busca reducir el coste cuadrático de la atención en contextos largos manteniendo capacidad expresiva mediante el enrutamiento disperso.

El proceso de cuantización de este repositorio parte del GGUF Q8_K_P de HauhauCS (revisión f12a584f, sha256 d5efc2a1...), lo dequantiza a BF16 y lo remapea a los nombres de tensor del modelo base. Sobre esa referencia se aplica GPTQ con búsqueda de exponente por bloque para producir BFP4 en las proyecciones lineales, mientras que LM head, embeddings, normas y el gate del experto compartido permanecen en bf16. No se documenta en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO en el fine-tune de HauhauCS. Tampoco se incluye torre de visión ni capa MTP en esta release, ya que el GGUF de origen solo contiene el modelo de lenguaje.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento y respuesta a preguntas en inglés y coreano (idiomas cubiertos por la evaluación); cobertura multilingüe adicional no documentada.
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen, aunque no se aportan benchmarks específicos en esta release.
- Ejecución sobre NPU Tenstorrent Tensix mediante ttnn, con empaquetado de matrices en `ttnn.bfloat4_b` y `ttnn.bfloat8_b`.
- Inferencia estándar en transformers con `AutoModelForCausalLM` y `device_map="auto"`.
- Sin capacidades de visión: la release es solo texto pese al tag `image-text-to-text` del repo.
- Sin modo thinking explícito documentado ni capa MTP (multi-token prediction).
- Sin alineación de rechazo: el fine-tune de HauhauCS elimina las negativas del modelo base, por lo que no aplica salvaguardas por defecto.

## Casos de uso

- Despliegue en hardware Tenstorrent: el checkpoint está empaquetado para ttnn y permite ejecutar un MoE de 35 B en NPUs Tensix con 20,99 GB de pesos, útil en entornos que ya operan aceleradores Tenstorrent y quieren evitar dependencia de CUDA.
- Investigación sobre cuantización de 4 bits: sirve como caso de estudio de GPTQ con exponente por bloque comparado con Q4_K_M de llama.cpp, con métricas KL y top-1 publicadas para reproducir el análisis.
- Evaluación de alineación y seguridad: al ser uncensored, es adecuado para estudiar comportamiento de modelos sin refusal tuning en entornos controlados de red teaming, nunca en producción orientada a usuarios finales.
- Generación de texto en inglés y coreano: la evaluación cubre WikiText-2 y Wikipedia coreana, por lo que encaja en tareas de modelado de lenguaje y generación en esos dos idiomas.
- Prototipado de asistentes conversacionales: la plantilla de chat y el pipeline text-generation permiten integrarlo rápidamente en demos con transformers antes de portar a Tensix.
- Benchmarking de fidelidad de cuantización: el repo incluye `pack_tensix.py` y `verify_grid.py` para validar el round-trip de cada matriz contra torch, útil en pipelines de QA de modelos cuantizados.
- Fine-tuning posterior sobre la referencia dequantizada: al no existir release BF16 oficial, este checkpoint sirve como base para experimentos que requieran pesos en formato transformers.

## Benchmarks y rendimiento

| Modelo | Tamaño (GB) | KL medio vs referencia | Top-1 (%) |
|---|---:|---:|---:|
| Referencia: Q8_K_P de HauhauCS dequantizado a BF16 | 69,32 | 0 | 100 |
| Este modelo (BFP4 Tensix) | 20,991 | 0,04970 | 89,90 |
| Q4_K_M de llama.cpp (sin importance matrix) | 21,167 | 0,04213 | 90,69 |
| Q4_K_M de HauhauCS (con importance matrix) | 21,167 | 0,02706 | 92,48 |

Las métricas KL y top-1 se calculan sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana). El Q4_K_M propio se generó con llama.cpp v0.9.0 (cd959bae) sin importance matrix. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BFP4 ocupan 20,99 GB; con overhead de activaciones y KV cache conviene prever al menos 24-32 GB en el dispositivo de destino.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, ajustado), RTX 6000 Ada (48 GB). En consumer GPU de 16 GB no cabe sin offloading.
- Hardware nativo: NPU Tenstorrent Tensix con ttnn/tt-metal; el repo incluye kernels y runner en tensix-kernels v0.1.0 y tensix-runner v0.1.0.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; ttnn para Tensix; no se documenta soporte para vLLM, TGI, llama.cpp u Ollama en esta release.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / target | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 34,66 B (≈3 B activos) | No disponible | BFP4 safetensors para Tensix | Apache 2.0 | Hugging Face, 773 descargas |
| Qwen3.6-35B-A3B (base) | 34,66 B (≈3 B activos) | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face oficial |
| HauhauCS Aggressive (GGUF) | 34,66 B (≈3 B activos) | No disponible | GGUF Q8_K_P y Q4_K_M | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia de cuantización) | 34,66 B (≈3 B activos) | No disponible | GGUF 4 bits | Apache 2.0 | Generado localmente |

La comparación relevante es frente a Q4_K_M: este BFP4 ocupa prácticamente el mismo espacio (20,99 GB vs 21,17 GB) pero pierde fidelidad (KL 0,0497 vs 0,0421; top-1 89,90 % vs 90,69 %) en la evaluación publicada. La ventaja no es la calidad sino la compatibilidad con el backend Tensix.

## Limitaciones y advertencias

- Modelo uncensored: el fine-tune de HauhauCS elimina el refusal tuning; no incorpora salvaguardas y puede generar contenido dañino, ilegal o explícitamente sensible. Requiere filtros externos en cualquier despliegue.
- Solo texto: no incluye torre de visión pese al tag `image-text-to-text`; cargar con `AutoModelForCausalLM`, no con clases multimodales.
- Sin capa MTP: no se puede usar decodificación especulativa basada en multi-token prediction con este checkpoint.
- Fidelidad inferior a Q4_K_M: el KL medio es un 18 % peor que el Q4_K_M sin importance matrix y casi el doble que el Q4_K_M de HauhauCS con importance matrix.
- Idiomas: solo inglés y coreano están cubiertos por la evaluación; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar ventanas largas en producción.
- Dependencia de hardware: el formato BFP4 está pensado para ttnn; fuera de Tensix la ruta práctica es transformers, con posible penalización de rendimiento frente a GGUF.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación traslada al integrador toda la responsabilidad legal y ética sobre las salidas.
- Sin release BF16 oficial: la referencia dequantizada es el único punto de comparación, lo que limita la reproducibilidad frente a otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base del fine-tune: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Código de cuantización tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Kernels tensix-kernels v0.1.0: https://github.com/XylolabsInc/tensix-kernels/releases/tag/v0.1.0
- Runner tensix-runner v0.1.0: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia Apache 2.0 del repo: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
