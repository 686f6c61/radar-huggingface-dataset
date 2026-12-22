# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Cuantización en coma flotante por bloques (`bfloat4_b` o BFP4) del modelo Qwen3.6-35B-A3B en su variante "Uncensored HauhauCS Aggressive", adaptada específicamente para aceleradores Tensix de Tenstorrent mediante la pila `tt-metal`/`ttnn`. El trabajo lo firma el usuario de Hugging Face `hletrd` a partir del checkpoint sin censura de `HauhauCS`, que a su vez deriva del Qwen3.6-35B-A3B oficial de Qwen. La ficha corresponde a una variante solo texto: se ha eliminado la torre de visión y la capa MTP del modelo original.

La relevancia de esta versión radica en que demuestra cuantización de 4 bits en formato de bloque (block-floating-point) sobre hardware no convencional (NPU Tensix), con un tamaño de pesos de aproximadamente 20,99 GB y una divergencia KL media de 0,0497 frente al checkpoint de referencia dequantizado `Q8_K_P`, manteniendo un 89,90% de acuerdo top-1. La arquitectura subyacente es un transformer MoE con atención híbrida que incluye capas Gated DeltaNet además de atención estándar.

El modelo está publicado bajo licencia Apache 2.0, con 1.186 descargas y 0 likes en el momento de la consulta, y se distribuye en formato safetensors compatible con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención híbrida (atención estándar + Gated DeltaNet), tipo `qwen3_5_moe` |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | `bfloat4_b` (block-floating-point de 4 bits) en atención, Gated DeltaNet, expertos enrutados y expertos compartidos; `bf16` en puertas de expertos compartidos, `lm_head`, embeddings y normas |
| Idiomas soportados | No disponible (la evaluación de accuracy se hizo con texto en inglés y coreano, pero no se declara una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token según la nomenclatura. La arquitectura `qwen3_5_moe` incorpora capas Gated DeltaNet junto a la atención estándar, lo que supone un diseño híbrido entre atención clásica y mecanismos de estado recurrente lineal. El checkpoint original incluía torre de visión y capa MTP (multi-token prediction), ambas eliminadas en esta variante solo texto.

El proceso de cuantización parte del checkpoint `Q8_K_P` de `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` como referencia, dequantizado y recuantizado a `bfloat4_b` por proyección según el mapa documentado en `quant4.json`. Las proyecciones de atención, Gated DeltaNet, expertos enrutados y expertos compartidos usan 4 bits en bloque; las puertas de expertos compartidos, `lm_head`, embeddings y normas permanecen en `bf16` para preservar precisión en capas sensibles. La variante "Uncensored" aplica un ajuste que elimina las restricciones de contenido del Qwen3.6-35B-A3B original; no se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en esa etapa.

## Capacidades

- Generación de texto conversacional y de un solo turno, en pipeline `text-generation`.
- Razonamiento y matemáticas: evaluado en GSM8K y ARC-Challenge con resultados próximos al modelo base.
- Seguimiento de instrucciones: evaluado en IFEval con 83,18% de estricto en prompt y 88,85% en instrucción.
- Conocimiento general: evaluado en MMLU 5-shot con 80,90% de accuracy.
- Capacidad multilingüe: la evaluación de cuantización usó texto en inglés y coreano, aunque no se declara una lista oficial de idiomas soportados.
- Modo "thinking": la evaluación de capacidades se realizó con thinking desactivado; no se documenta en la información disponible el comportamiento con thinking activado.
- Sin capacidad de visión: la torre de visión ha sido eliminada en esta variante, pese a que el tag de pipeline del modelo base sea `image-text-to-text`.
- Sin capa MTP: no se soporta decodificación especulativa mediante multi-token prediction en esta versión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Tensix: el modelo está cuantizado específicamente para la pila `tt-metal`/`ttnn`, por lo que su uso principal es la inferencia en NPUs Wormhole o Blackhole de Tenstorrent, donde el formato `bfloat4_b` reduce el peso a unos 20,99 GB y permite ejecutar un MoE de 35B en memoria de dispositivo limitada.
- Evaluación de técnicas de cuantización en bloque: investigadores que estudien block-floating-point de 4 bits pueden usar este checkpoint como referencia reproducible, con métricas publicadas de KL media (0,0497) y acuerdo top-1 (89,90%) frente al `Q8_K_P` dequantizado.
- Generación de texto sin filtros de contenido: la variante Uncensored Aggressive está pensada para aplicaciones donde se requiere evitar rechazos por políticas de contenido, como investigación en seguridad de modelos, red teaming o generación creativa sin restricciones temáticas.
- Asistente conversacional de propósito general: con 80,90% en MMLU y 88,85% en IFEval estricto de instrucciones, el modelo mantiene un rendimiento cercano al base (delta de -1,46 pp en MMLU y -0,12 pp en IFEval instrucción) y es adecuado para chat multi-turno en entornos donde se acepte la pérdida de control de contenido.
- Razonamiento matemático y resolución de problemas: GSM8K con 85,90% estricto y 87,19% flexible lo sitúa como opción para pipelines de resolución de problemas aritméticos y de varios pasos, aunque con una caída de aproximadamente 1 pp respecto al base.
- Prototipado con `transformers`: el modelo se carga con `AutoModelForCausalLM.from_pretrained` en `dtype="bfloat16"` y `device_map="auto"`, lo que facilita su integración en entornos de investigación que ya usan la librería de Hugging Face.
- Clasificación y evaluación de conocimiento general: ARC-Challenge (72,10%) y HellaSwag (82,64%) permiten usarlo como modelo de referencia en benchmarks de sentido común y razonamiento científico dentro de estudios comparativos.

## Benchmarks y rendimiento

Evaluación de cuantización frente al checkpoint `Q8_K_P` dequantizado, sobre 8.188 tokens de texto en inglés y coreano:

| Cuantización | Tamaño | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90% |

Comparativa de capacidades en BF16 (base `Qwen/Qwen3.6-35B-A3B` frente al checkpoint uncensored dequantizado), con `vLLM`, decodificación greedy (`temperature=0`), thinking desactivado y `max_length=8192`:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36% | 80,90% | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88% / 88,78% | 85,90% / 87,19% | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27% | 72,10% | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78% | 82,64% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10% / 88,97% | 83,18% / 88,85% | -0,92 / -0,12 pp |

No se han publicado en la información disponible resultados de benchmarks del checkpoint BFP4 sobre estas tareas; las cifras anteriores corresponden al checkpoint uncensored en BF16.

## Requisitos de hardware

- Tamaño de pesos: aproximadamente 20,991 GB en formato BFP4, según la tabla de accuracy del autor.
- Hardware objetivo: NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante la pila `tt-metal`/`ttnn`; no es un checkpoint pensado para GPU convencional.
- VRAM estimada en GPU: no disponible en la información proporcionada; el checkpoint está cuantizado para Tensix y no se documenta su ejecución en CUDA.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de 20,99 GB excede la VRAM de la mayoría de GPUs de consumo en una sola unidad.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")` según el ejemplo del autor; la evaluación de capacidades se realizó con `vLLM`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 35B totales / 3B activos (sin verificar) | No disponible | KL 0,0497 y top-1 89,90% frente a `Q8_K_P`; MMLU 80,90% en BF16 uncensored | Apache 2.0 | Hugging Face, 1.186 descargas |
| `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` | 35B totales / 3B activos | No disponible | MMLU 80,90%, GSM8K 85,90% estricto (BF16) | Apache 2.0 (heredada) | Hugging Face |
| `Qwen/Qwen3.6-35B-A3B` | 35B totales / 3B activos | No disponible | MMLU 82,36%, GSM8K 86,88% estricto (BF16) | Apache 2.0 | Hugging Face |
| Checkpoint `Q8_K_P` de referencia | 35B totales / 3B activos | No disponible | Referencia de dequantización para la evaluación de KL | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a las variantes de la misma familia Qwen3.6-35B-A3B documentadas en la información disponible; no se han proporcionado datos de modelos de otros autores con los que comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de una variante "uncensored" con ajuste "Aggressive", es esperable que el filtrado de contenido dañino sea menor que en el modelo base, aunque no se cuantifica.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual o tasa de alucinación; el rendimiento en MMLU (80,90%) sugiere un comportamiento similar al base, pero no hay evaluación de hallucination.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en esta ficha; la evaluación de cuantización se hizo con inglés y coreano, sin lista oficial de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se debe conservar `LICENSE` y `NOTICE`. El proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Caveat de cuantización: la evaluación de capacidades (MMLU, GSM8K, IFEval, etc.) se realizó en BF16 sobre el checkpoint uncensored, no sobre el BFP4; la única métrica del BFP4 es la KL media y el acuerdo top-1 frente al `Q8_K_P`, por lo que el impacto real de la cuantización en tareas下游 no está cuantificado en la información disponible.
- Eliminación de visión y MTP: esta variante no soporta entrada de imagen ni decodificación especulativa por multi-token prediction, a diferencia del Qwen3.6-35B-A3B original.
- Compatibilidad de hardware: el checkpoint está orientado a Tensix; no se documenta su ejecución en GPU CUDA, lo que limita su portabilidad fuera del ecosistema Tenstorrent.
- Recuento de parámetros sin verificar: el aviso de Hugging Face indica que el número de parámetros del nombre no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (uncensored): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Mapa de cuantización por proyección: `quant4.json` en el repositorio del modelo
