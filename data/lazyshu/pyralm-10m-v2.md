# Lazyshu/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal (decoder-only) en inglés de 9.974.350 parámetros (menos de 10M), desarrollado por el autor Lazyshu y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer denso de 12 capas con SwiGLU, GQA, Partial RoPE, Block Attention Residuals y un tokenizador BPE byte-level propio de 5.120 tokens. Su contexto máximo es de 1.024 tokens.

El modelo está orientado al nicho de los small language models (SLM) extremadamente pequeños, una categoría que permite ejecutar inferencia en CPU o en GPUs de gama muy baja. Según los datos declarados por el autor, ocupa la primera posición entre modelos de menos de 10M parámetros en los rankings Open SLM (índice II 12,03) y BETU (Overall 27,21), con mejoras notables frente a su versión anterior PyraLM-10M.

Es relevante ahora porque demuestra que arquitecturas personalizadas y técnicas de mezcla residual y convoluciones locales permiten exprimir capacidades de razonamiento básico y aritmética en un presupuesto de parámetros mínimo, con licencia MIT y pesos en safetensors compatibles con transformers mediante código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas (PyraLMNextForCausalLM), GQA, Partial RoPE, Block Attention Residuals, Layer-0 Value Residual, Token Smear y convoluciones depthwise |
| Parametros totales | 9.974.350 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere custom_code / trust_remote_code en transformers) |

Detalles adicionales de arquitectura: hidden size 288, 9 cabezas de query y 3 de KV con head_dim 32, Partial RoPE con fracción 0,5 y theta 10000, QK-Norm por cabeza, puerta de salida por cabeza, ventana local de 16 en la capa 0, SwiGLU FFN con dimensiones [560×9, 544×3], block_attnres_size = 3, convoluciones Canon A/C depthwise con kernel 4 y tokenizador BPE byte-level de 5.120 tokens (bos_token = null, pad = 0, eos = 1).

## Arquitectura y entrenamiento

PyraLM-10M-v2 emplea una arquitectura transformer decoder-only densa de una sola pasada, denominada PyraLMNext, con 12 capas y un tamaño oculto de 288. Combina atención con GQA (9 cabezas de query, 3 de KV), Partial RoPE aplicado solo al 50 % de las dimensiones y normalización QK por cabeza. Sobre el bloque transformer incorpora mecanismos de mezcla residual propios: Block Attention Residuals con tamaño de bloque 3 y Layer-0 Value Residual, que reinyecta la representación de la capa 0 en capas posteriores. Para la mezcla local utiliza Token Smear causal con máscara de documento y convoluciones depthwise Canon A/C de kernel 4, además de una ventana de atención local de 16 en la primera capa.

El modelo se entrenó desde cero con un tokenizador BPE byte-level personalizado de 5.120 tokens. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El checkpoint publicado es un único checkpoint de entrenamiento sin promediar (single unaveraged training checkpoint), con inferencia densa de una sola pasada.

## Capacidades

- Generación de texto en inglés con contexto de hasta 1.024 tokens.
- Razonamiento básico de sentido común y elección múltiple (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- Aritmética elemental: el autor reporta 63,10 % en ArithMark-3.0 y 31,00 % en ArithMark-4.
- Modelado causal de lenguaje con máscara de documento, adecuado para procesar documentos independientes en un mismo batch.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Evaluación y benchmarking de arquitecturas SLM: el modelo sirve como referencia reproducible para comparar técnicas como Block Attention Residuals o Token Smear frente a transformers estándar en el rango de 10M parámetros.
- Prototipado de pipelines de generación en CPU: con menos de 10M parámetros, puede ejecutarse en un portátil sin GPU para validar código de inferencia, tokenizadores y flujos de decodificación antes de escalar a modelos mayores.
- Clasificación y puntuación de opciones en tareas de elección múltiple: su formato de evaluación acc_norm 0-shot lo hace adecuado para experimentos de evaluación de sentido común y aritmética en entornos educativos o de investigación.
- Generación de texto corto y autocompletado en aplicaciones embebidas: su contexto de 1.024 tokens y tamaño reducido permiten integrarlo en dispositivos con memoria limitada para tareas de continuación de texto muy acotadas.
- Investigación sobre tokenizadores pequeños: el vocabulario de 5.120 tokens byte-level BPE permite estudiar el impacto del tamaño de vocabulario en modelos de menos de 10M parámetros.
- Base para fine-tuning experimental: al estar bajo licencia MIT y en safetensors, puede ajustarse en tareas específicas de inglés con recursos mínimos, por ejemplo clasificación de texto o generación de respuestas cortas.
- Docencia y divulgación: sirve para explicar de forma práctica el funcionamiento interno de un transformer causal con GQA, RoPE parcial y mezcla residual, dado su tamaño manejable y su código personalizado accesible.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluación local en FP32, no verificados):

| Benchmark | Métrica | PyraLM-10M-v2 | PyraLM-10M | TinyBrainBot-10M-v2-Base | min-spark-1.7 | Nexus-v1-10M | Ethoric-10M |
|---|---|---:|---:|---:|---:|---:|---:|
| HellaSwag | acc_norm | 29,37 | 28,44 | 28,61 | 29,65 | 27,79 | 28,75 |
| ARC-Easy | acc_norm | 44,82 | 40,36 | 44,49 | 39,90 | 41,41 | 37,58 |
| ARC-Challenge | acc_norm | 23,46 | 24,15 | 26,54 | 24,15 | 23,98 | 24,66 |
| PIQA | acc_norm | 60,55 | 58,32 | 58,71 | 60,39 | 60,55 | 59,85 |
| ArithMark-3.0 | acc_norm | 63,10 | 57,90 | 39,00 | 36,60 | 35,90 | 41,60 |
| ArithMark-4 | acc_norm | 31,00 | 30,06 | 26,48 | 25,86 | 26,51 | 27,81 |
| Open SLM II (AM4) | índice agregado | 12,03 | 9,59 | 10,06 | 9,92 | 9,76 | 9,51 |
| BETU Overall | índice agregado | 27,21 | 22,55 | no disponible | no disponible | no disponible | no disponible |

Los datos de comparación de modelos pares provienen de los registros de los leaderboards citados por el autor. Las puntuaciones de PyraLM-10M-v2 están marcadas como no verificadas (verified: false).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 40 MB solo para pesos (9,97M × 4 bytes), más overhead de activaciones y KV cache para 1.024 tokens, muy por debajo de 1 GB en cualquier configuración.
- VRAM estimada en FP16/BF16: aproximadamente 20 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; también funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer, incluidas integradas, y en Raspberry Pi o dispositivos similares.
- Opciones de despliegue: transformers con trust_remote_code (arquitectura custom PyraLMNextForCausalLM). No se documentan soportes oficiales para vLLM, llama.cpp, Ollama ni TGI, al ser una arquitectura personalizada sin conversión publicada a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Open SLM II | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | MIT | Hugging Face, ModelScope |
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT | Hugging Face, ModelScope |
| TinyBrainBot-10M-v2-Base | 9,90M | no disponible | 10,06 | no disponible | no disponible | Hugging Face |
| min-spark-1.7 | 9,98M | no disponible | 9,92 | no disponible | no disponible | Hugging Face |
| Nexus-v1-10M | 9,97M | no disponible | 9,76 | no disponible | no disponible | Hugging Face |
| Ethoric-10M | 9,97M | no disponible | 9,51 | no disponible | no disponible | Hugging Face |
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 35,64 | MIT | Hugging Face, ModelScope |

La comparativa se basa en los registros de los leaderboards Open SLM y BETU citados por el autor; las puntuaciones de los pares no han sido verificadas de forma independiente en esta ficha.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (menos de 10M parámetros): la calidad del texto generado será muy limitada y no es apta para producción generalista.
- Riesgo alto de alucinación y de incoherencias gramaticales o semánticas, especialmente fuera de contextos muy acotados.
- Contexto máximo de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Los benchmarks publicados son evaluaciones locales en FP32 declaradas por el autor y marcadas como no verificadas; deben interpretarse con cautela.
- Requiere código personalizado (trust_remote_code) para cargarse en transformers, lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- No se documentan mecanismos de seguridad, filtrado de contenido ni alineación (RLHF/DPO no mencionados).
- Licencia MIT: permite uso comercial, pero al ser un modelo de tan baja capacidad no se recomienda su uso directo en aplicaciones comerciales sin fine-tuning específico.
- No hay conversión oficial a GGUF ni soporte documentado en motores de inferencia habituales como llama.cpp, vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Colección PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- ModelScope (PyraLM-10M-v2): https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- ModelScope (PyraLM-50M): https://modelscope.cn/models/Lazyshu/PyraLM-50M
- ModelScope (PyraLM-10M): https://modelscope.cn/models/Lazyshu/PyraLM-10M
- ModelScope (PyraLM-3M): https://modelscope.cn/models/Lazyshu/PyraLM-3M
- HellaSwag (dataset): https://huggingface.co/datasets/Rowan/hellaswag
- ARC (dataset): https://huggingface.co/datasets/allenai/ai2_arc
- PIQA (dataset): https://huggingface.co/datasets/ybisk/piqa
- ArithMark-3.0 (dataset): https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- PyraLM-10M (versión anterior): https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
