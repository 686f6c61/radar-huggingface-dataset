# Clank-Lab/Clanker-4B-v1.0-GGUF

## Resumen
Clanker-4B v1.0 es un modelo multimodal de 4.326 millones de parámetros (4,3B) distribuido en formato GGUF por Clank-Lab, fine-tuneado desde Qwen/Qwen3.5-4B y orientado a tool calling local fiable, inferencia rápida y visión en equipos de 8 a 16 GB de memoria. Emplea la familia de arquitectura Qwen3.5 (transformer denso, no MoE) y se publica con cuantizaciones generadas con `llama-imatrix`, incluyendo un proyector de visión opcional en FP16.

El ajuste se realizó mediante Dr.GRPO on-policy sobre el dataset ToolACE, manteniendo congelada la torre de visión del modelo base, y se complementó con datos de razonamiento matemático de OpenR1-Math-220k. Su relevancia actual radica en que, con licencia Apache-2.0, ofrece mejoras medidas en tool calling (BFCL v4) y visión (MMMU) frente al modelo base sin aumentar el tamaño de archivo, lo que permite desplegarlo en portátiles y GPUs de consumo con llama.cpp u Ollama.

La ficha cubre las especificaciones técnicas extraídas de la información disponible; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dominio público del modelo base Qwen3.5 (transformer denso); torre de visión congelada durante el ajuste |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks se ejecutaron con ventana de 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M (imatrix), IQ3_M (imatrix), proyector de visión en F16; BF16 para evaluación |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`), con proyector mmproj F16 separado para visión |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,3B parámetros con soporte multimodal imagen-texto. El ajuste se llevó a cabo con Dr.GRPO on-policy sobre el dataset Team-ACE/ToolACE, una técnica de optimización por política que refuerza el comportamiento de llamada a herramientas, y se añadieron datos de razonamiento de open-r1/OpenR1-Math-220k. La torre de visión del modelo base no se modificó durante el fine-tuning.

La cuantización se realizó con `llama-imatrix`, lo que según la tarjeta del modelo mejora la perplejidad en `Q4_K_M` (2,4305 frente a 2,4503 de cuantización estándar) y permite una variante compacta `IQ3_M` con un 20,1 % menos de tamaño para equipos de 8 GB. Se incluyen además mecanismos de decodificación especulativa compatibles: con el decodificador especulativo DFlash de `z-lab` en Apple M4 el modelo alcanza 89 tok/s de mediana (2,4× sobre decodificación estándar).

## Capacidades
- Generación de texto y razonamiento general, con paridad en razonamiento duro frente al modelo base (75,0 % frente a 75,6 % en MATH-500 Hard + MMLU-Pro).
- Generación y evaluación de código (HumanEval+ al 72,5 % y 82,5 % con `pass@4` verificado).
- Comprensión de visión: entrada imagen-texto con proyector mmproj opcional (MMMU al 58,0 % con 100 tareas a 768 tokens).
- Tool calling y function calling: mejoras medidas en BFCL v4 expanded (86,1 %) y subset (91,3 %).
- Adecuado para flujos de agentes con múltiples llamadas a funciones (mencionado como "tool-calling" y "local-ai" en las etiquetas).
- Capacidades multilingües: no especificadas en la información disponible.
- Modos especiales: la evaluación se realizó con "thinking off"; la tarjeta no documenta modos adicionales.

## Casos de uso
- Asistentes locales en portátiles: el modelo cabe en 8–16 GB de memoria gracias a las cuantizaciones de 2,25–2,82 GB, permitiendo ejecución offline con Ollama y llama.cpp.
- Tool calling en agentes domésticos: integrable en pipelines que llaman a APIs y funciones locales; el ajuste con ToolACE maximiza la tasa de llamadas correctas en BFCL v4.
- Visión en dispositivos de consumo: con el proyector mmproj F16 (0,67 GB) se puede describir imágenes o clasificar contenido visual mediante `llama-mtmd-cli`.
- Generación de código en entornos pequeños: útil para autocompletado y revisión de código en equipos sin GPU dedicada, con HumanEval+ superior al modelo base.
- Prototipos de razonamiento matemático: paridad con Qwen3.5-4B en MATH-500 Hard y MMLU-Pro permite sustituirlo en entornos de validación de problemas.
- Asistentes con ventana de contexto media (4096 tokens) para documentación o interacción moderada; comportamiento referencia en tests de 4096.
- Inferencia rápida con decodificación especulativa: en Apple M4 con DFlash se alcanzan 89 tok/s, útil para interfaces conversacionales interactivas.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-4B base | Clanker-4B v1.0 | p pareada |
|---|---:|---:|---:|
| BFCL v4 expanded (1.200 tareas) | 84,3 % | 86,1 % | 0,030 |
| BFCL v4 subset (300 tareas) | 89,3 % | 91,3 % | 0,238 |
| MMMU visión (100 tareas @ 768) | 51,0 % | 58,0 % | 0,065 |
| MATH-500 Hard + MMLU-Pro (180 @ 4096) | 75,6 % | 75,0 % | 1,000 |
| HumanEval+ (80 tareas @ 4096) | 71,3 % | 72,5 % | 1,000 |

Comparativas citadas en la tarjeta: Clanker-4B supera a Gemma 4 E4B en MMMU (58,0 % frente a 44,0 %, p = 0,007) y en BFCL subset (91,3 % frente a 89,3 %), aunque Gemma 4 E4B lidera en codificación de una pasada (82,5 % frente a 72,5 %) y en matemáticas/knowledge duro (82,5 % frente a 75,0 %) con el doble de tamaño de archivo. En el conjunto estrictamente disjunto de 678 tareas BFCL el modelo pasa de 80,8 % a 83,2 % (p = 0,052); en llamadas múltiples en vivo la precisión baja de 72,5 % a 69,5 %.

## Requisitos de hardware
- VRAM/RAM para inferencia: 2,82 GB (Q4_K_M) y 2,25 GB (IQ3_M) solo pesos; añadir 0,67 GB del proyector de visión si se usan imágenes. El modelo apunta a equipos de 8–16 GB de memoria total.
- GPUs recomendadas: no se listan explícitamente en la información disponible; los tamaños permiten ajuste en GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, según el autor está pensado para portátiles de 8–16 GB, incluidos los de 8 GB con IQ3_M.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/Clank-Lab/Clanker-4B-v1.0-GGUF:Q4_K_M`), llama.cpp (`llama-mtmd-cli`) y compatibilidad con endpoints según las etiquetas (`endpoints_compatible`).
- Latencia y throughput: 89 tok/s de mediana en Apple M4 con decodificación especulativa DFlash (2,4× frente a decodificación estándar, sin pérdida). No se publican cifras para GPUs NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Clanker-4B v1.0 | 4,3B | No disponible | Apache-2.0 | BFCL expanded 86,1 %, MMMU 58,0 %, HumanEval+ 72,5 % |
| Qwen3.5-4B (base) | 4,3B | No disponible | Apache-2.0 (modelo base) | BFCL expanded 84,3 %, MMMU 51,0 %, HumanEval+ 71,3 % |
| Gemma 4 E4B | 8B totales / 4,5B efectivos | No disponible | No disponible | MMMU 44,0 %, HumanEval+ 82,5 %, math/knowledge 82,5 % |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Riesgo de alucinación: no se publican tasas de alucinación; el rendimiento en razonamiento matemático duro es paridad con el modelo base (75,0 %), sin ganancia significativa.
- Ventana de contexto: no se especifica la longitud máxima; todos los benchmarks se ejecutaron con 4096 tokens y el conjunto MMMU-100 tiene recortes a 768 tokens (26 en Clanker frente a 36 del base).
- Tool calling: aunque BFCL expanded mejora, la precisión en llamadas múltiples en vivo empeora (72,5 % → 69,5 %) y 522 de las 1200 tareas BFCL se solapan con ejecuciones de selección previas, lo que matiza la significancia.
- Idiomas: no se documenta cobertura multilingüe; no recomendable para uso multilingüe sin evaluación previa.
- Licencia: Apache-2.0 permite uso comercial, pero se debe revisar el `LICENSE` incluido en el repositorio.
- Visión: el proyector mmproj es opcional y necesario para imágenes; sin él no hay capacidad visual.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/Clank-Lab/Clanker-4B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmarks y metodología del autor: https://clank.online/benchmarks
- Dataset matemático: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de tool calling: https://huggingface.co/datasets/Team-ACE/ToolACE
