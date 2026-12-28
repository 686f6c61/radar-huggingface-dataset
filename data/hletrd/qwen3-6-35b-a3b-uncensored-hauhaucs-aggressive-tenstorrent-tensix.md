# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B Uncensored (HauhauCS Aggressive) Tenstorrent Tensix es una cuantización de punto flotante por bloques (`bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, derivado a su vez de Qwen/Qwen3.6-35B-A3B. Lo publica el usuario hletrd en Hugging Face y está orientado a ejecución sobre las NPU Tensix de Tenstorrent mediante la pila tt-metal/ttnn, aunque también puede cargarse en Transformers con pesos en BF16.

El modelo es una variante MoE de 35B de parámetros totales con 3B activos, y esta versión concreta es solo de texto: elimina la torre de visión y la capa MTP presentes en el modelo original. La cuantización `bfloat4_b` reduce el peso empaquetado a 20,991 GB, frente a los 69,32 GB en 42 shards BF16 del repositorio, con una divergencia KL media de 0,04970 y un 89,90 % de coincidencia top-1 frente a la referencia `Q8_K_P` des-cuantizada.

Es relevante porque permite desplegar un MoE de 35B en hardware no convencional (Tensix) con una pérdida de precisión medida y publicada, y porque la variante "uncensored" elimina los filtros de rechazo del modelo base a cambio de una caída de entre 0,14 y 1,59 puntos porcentuales en benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención, Gated DeltaNet, expertos enrutados y expertos compartidos (clase `qwen3_5_moe`) |
| Parámetros totales | 35B (según nombre del modelo base; recuento de parámetros sin verificar en el repo) |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Block-floating-point `bfloat4_b`; capas de proyección concretas en `bf16` (mapa por proyección en `quant4.json`) |
| Idiomas soportados | No disponible (la evaluación de precisión cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | 42 shards BF16 en safetensors (69,32 GB en disco); 20,991 GB empaquetados en `bfloat4_b` |

## Arquitectura y entrenamiento

El modelo procede de Qwen/Qwen3.6-35B-A3B, un MoE con atención estándar, bloques Gated DeltaNet, expertos enrutados y expertos compartidos. La variante de HauhauCS aplica un ajuste "uncensored" agresivo sobre ese base, y esta publicación de hletrd es una cuantización adicional orientada a TT-Metal/TTNN para NPU Tensix, obtenida des-cuantizando el checkpoint upstream `Q8_K_P` (revisión `f12a584f`) como referencia.

En la cuantización, atención, Gated DeltaNet, expertos enrutados y expertos compartidos se almacenan en `bfloat4_b`; las puertas de los expertos compartidos, `lm_head`, embeddings y normas permanecen en `bf16`. No se han publicado en la información disponible detalles sobre tokens de entrenamiento, composición del dataset ni técnicas de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas, con calidad medida en inglés y coreano.
- Razonamiento matemático y de sentido común (evaluado en GSM8K, ARC-Challenge y HellaSwag).
- Seguimiento de instrucciones (IFEval).
- Modo de razonamiento tipo thinking (los benchmarks se midieron con thinking off; la disponibilidad del modo depende del modelo base).
- Sin visión: esta versión elimina la torre de imagen del modelo original pese a la etiqueta `image-text-to-text` heredada.
- No se documenta soporte explícito de tool calling, agentes ni function calling en la información proporcionada.

## Casos de uso

- Despliegue en NPU Tenstorrent (Wormhole/Blackhole) mediante tt-metal/ttnn: el formato `bfloat4_b` está diseñado para la ejecución nativa en Tensix, lo que permite servir el MoE sin GPU.
- Investigación de cuantizaciones de bajo bit: la publicación incluye KL y top-1 frente a la referencia `Q8_K_P`, útil como caso de estudio de cuantización a 4 bits con bloque flotante.
- Generación de texto interactiva en local con Transformers: la tarjeta incluye un snippet directo que carga el modelo en BF16 con `device_map="auto"`, adecuado para prototipado en servidores con suficiente memoria.
- Evaluación de modelos "uncensored": permite comparar perfil de uso frente al base en tareas sensibles usando las cifras de MMLU, GSM8K y IFEval publicadas.
- Asistente conversacional sin filtros de contenido: útil en investigación de seguridad y red-teaming, donde se necesita observar respuestas no moderadas del modelo.
- Razonamiento matemático y de conocimiento general offline: el modelo mantiene ~86 % en GSM8K y ~81 % en MMLU pese al ajuste agresivo, lo que sirve para pipelines internos sin conexión.

## Benchmarks y rendimiento

Precisión de la cuantización frente a la referencia `Q8_K_P` des-cuantizada (KL y top-1 sobre 8.188 tokens en inglés y coreano):

| Formato | Tamaño empaquetado | KL media | Top-1 |
|---|---:|---:|---:|
| `bfloat4_b` | 20,991 GB | 0,04970 | 89,90 % |

Capacidad frente al base (evaluado en BF16 con vLLM, greedy `temperature=0`, thinking off, `max_length=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

## Requisitos de hardware

- VRAM estimada: el repo pesa 69,32 GB en BF16 (42 shards) y 20,991 GB empaquetado en `bfloat4_b`; la carga en Transformers con `dtype="bfloat16"` requiere aproximadamente 70 GB de memoria.
- GPU recomendadas: una A100 80 GB o H100 80 GB permite cargar el modelo en BF16 en una sola tarjeta; con menos memoria hará falta CPU offload o la ruta Tenstorrent.
- No cabe en GPU consumer en BF16; sería necesario un formato GGUF de menor precisión (no disponible en este repo) o desplegar en NPU Tensix.
- Opciones de despliegue: Transformers (snippet en la tarjeta), Tenstorrent tt-metal/ttnn, y vLLM para la evaluación en BF16 del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B / 3B activos | No disponible | Apache 2.0 | Qwen en Hugging Face |
| HauhauCS Qwen3.6-35B-A3B-Uncensored | 35B / 3B activos | No disponible | Apache 2.0 | Hugging Face (`HauhauCS`) |
| Qwen3.6-35B-A3B Uncensored Tenstorrent Tensix (este) | 35B / 3B activos | No disponible | Apache 2.0 | Hugging Face (`hletrd`), 1050 descargas |

La diferencia clave frente a los dos anteriores es el backend: este checkpoint solo añade la cuantización `bfloat4_b` y el soporte TT-Metal/TTNN para NPU Tensix, con la pérdida de capacidad documentada en la tabla anterior.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste agresivo elimina los filtros de rechazo y puede producir contenido sensible o inapropiado; no es adecuado para productos de cara al público sin post-filtrado.
- Sin visión: la torre de imagen y la capa MTP del modelo original han sido eliminadas, aunque la etiqueta `image-text-to-text` figure en el repo.
- La cuantización `bfloat4_b` introduce una divergencia medible (KL 0,04970, top-1 89,90 %), con pérdida respecto al base en todas las tareas evaluadas.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo base y está marcado como sin verificar en el repo.
- No hay datos de longitud de contexto, latencia ni cobertura de idiomas distintos del inglés y el coreano.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto no está afiliado ni patrocinado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- Riesgo de alucinación no medido específicamente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base uncensored: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo origen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
