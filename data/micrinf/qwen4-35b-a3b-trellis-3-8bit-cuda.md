# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Cuda es una cuantización de 3,8 bits del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por Micrinf. Utiliza el esquema propio de cuantización Trellis, con codebook mul1, escalado α por tasa de bits y trellis tail-biting, y está empaquetada específicamente para el motor de inferencia local Micrinf en su edición CUDA. El repositorio ocupa 44,0 GB en disco y se ejecuta en GPUs NVIDIA RTX 30xx o superiores en modo Offload (expertos en RAM del sistema, expertos más usados en VRAM) y en Jetson AGX Thor en modo Resident.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo (una RTX 3080 de 10 GB con 32 GB de RAM del sistema) manteniendo una fidelidad respecto al BF16 de referencia medida con KLD-11 (KL con top-63 tokens y bucket residual, 382 documentos en 11 dominios). Según los datos del autor, esta edición 3.8bit alcanza un KLD-11 de 0,1943 y una tasa de coincidencia top-1 del 85,1 % frente a vLLM BF16, superando a cuantizaciones GGUF IQ2 de tamaño similar.

El modelo base está orientado a coreano e inglés, aunque el autor incluye dos cabezas de salida (`korean` y `global`) en un mismo archivo, y el runtime expone una API local compatible con OpenAI y Anthropic para conectar herramientas de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base Qwen4-35B-A3B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 35.000 millones (heredados del modelo base) |
| Parametros activos | 3.000 millones (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3,8 bits: expertos en trellis mul1 con escalado α por tasa de bits y pasos de 7 y 8 bits (16,55 GB); densas y lm_head en trellis mul1 8 bits (3,63 GB); tabla n-gram en trellis 8 bits con registros de 132 bytes (21,1 GB + 2,2 GB de tier residente); MTP en trellis (0,46 GB) |
| Idiomas soportados | coreano (`ko`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con estructura Trellis propia (`dense-remote.safetensors` contiene la tabla de embeddings); requiere el motor Micrinf v0.3.3 o superior |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen/Qwen4-35B-A3B, un MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. Micrinf no ha entrenado el modelo base: ha rediseñado el formato de cuantización para su runtime. Los expertos se almacenan en una estructura Trellis con codebook mul1, escalado α por tasa de bits, trellis tail-biting y pasos de 7 y 8 bits; las capas densas, lm_head y MTP se cuantizan también en Trellis mul1 a 8 bits y se ejecutan directamente desde los códigos en GPU mediante kernels dense directos, sin copia FP16 intermedia. Las proyecciones hyper-connection se convierten a INT8 (grupo 128) en tiempo de carga.

La edición incluye una tabla n-gram cuantizada en Trellis de 8 bits (21,1 GB, con un tier residente de 2,2 GB), probablemente usada para decodificación especulativa o predicción n-gram, y un módulo MTP (Multi-Token Prediction) de 0,46 GB. El repositorio mantiene dos cabezas lm_head (`korean` y `global`) en un mismo archivo. La revisión anterior (pesos densos INT8 y tabla n-gram FP8) sigue disponible en la etiqueta git `legacy-pre-mul1c` para Micrinf v0.2.6 a v0.3.2. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en coreano e inglés con dos cabezas de salida diferenciadas (`korean` y `global`).
- Razonamiento y generación de código, según los dominios evaluados en KLD-11 (code, math, agentic, chat, wiki, multi, long, web, multichat).
- Soporte de decodificación especulativa mediante la tabla n-gram cuantizada y el módulo MTP.
- Ejecución en modo Offload (expertos en RAM del sistema, expertos más usados en VRAM) y modo Resident (modelo completo en memoria en Jetson AGX Thor).
- API local compatible con OpenAI y Anthropic para conectar herramientas de programación.
- Capacidad multilingüe limitada a los idiomas declarados (coreano e inglés); no se declaran otros idiomas.
- Capacidades de visión, audio o tool calling explícito: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo puede conectarse a herramientas de código mediante la API local compatible con OpenAI y Anthropic del runtime Micrinf, ejecutándose en una RTX 3080 de 10 GB con 32 GB de RAM del sistema en modo Offload, sin depender de servicios en la nube.
- Atención al cliente en coreano e inglés: la doble cabeza lm_head (`korean` y `global`) permite ajustar la distribución de salida al idioma del usuario, y el formato de cuantización reduce el coste de despliegue en hardware modesto.
- Despliegue en dispositivos edge con Jetson AGX Thor: el modo Resident carga el modelo completo en memoria del dispositivo, adecuado para aplicaciones embebidas que requieren inferencia local sin red.
- Generación de código en pipelines de integración: la API compatible con OpenAI permite integrar el modelo en flujos de CI/CD como generador de parches o revisión de código, aunque el soporte de tool calling no está confirmado en la información disponible.
- Investigación sobre cuantización de MoE: el repositorio expone métricas KLD-11 y tasas de coincidencia top-1 frente a BF16, útil para comparar esquemas Trellis frente a GGUF IQ2/IQ3 en el mismo modelo base.
- Evaluación de decodificación especulativa: la tabla n-gram de 21,1 GB y el módulo MTP permiten estudiar el impacto de la predicción especulativa en latencia y throughput en GPUs de consumo.
- Prototipado de agentes multi-paso: los dominios `agentic` y `multi` evaluados en KLD-11 sugieren capacidad para tareas de agente, aunque no se documenta soporte explícito de function calling.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de fidelidad de cuantización KLD-11 (evaluación propia de Micrinf con 382 documentos en 11 dominios, comparando contra vLLM BF16 con top-63 tokens y bucket residual). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Coincidencia top-1 |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Micrinf 1.9bit-Cuda | 9,8 GB | 0,3540 | 80,0 % |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Cuda | 12,6 GB | 0,1943 | 85,1 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |

La tabla del autor está truncada en la información proporcionada: no aparecen las filas correspondientes a la propia edición 3.8bit-Cuda ni a las cuantizaciones de mayor tamaño. Los valores de KLD-11 de esta edición concreta no están disponibles en el extracto, aunque el resumen de la ficha cita 0,1943 y 85,1 % para la edición 2.5bit-Cuda, no para la 3.8bit.

## Requisitos de hardware

- VRAM estimada: en modo Offload, la VRAM necesaria se limita a los expertos más usados y a las capas densas; el autor indica funcionamiento en una RTX 3080 de 10 GB con 32 GB de RAM del sistema. En modo Resident (Jetson AGX Thor), el modelo completo (44,0 GB en disco) debe caber en memoria del dispositivo.
- GPUs recomendadas: NVIDIA Jetson AGX Thor (modo Resident), NVIDIA RTX 30xx o superiores (modo Offload).
- Cabe en GPU de consumo: sí, en RTX 3080 de 10 GB con 32 GB de RAM del sistema en modo Offload, según el autor.
- Opciones de despliegue: motor Micrinf v0.3.3 o superior en Linux con CUDA; API local compatible con OpenAI y Anthropic; la edición Mac (Trellis-3.8bit-Mac) es una variante separada del mismo esquema.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | KLD-11 `global` | Coincidencia top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Micrinf 3.8bit-Cuda (este) | Trellis CUDA | 44,0 GB | no disponible en el extracto | no disponible en el extracto | Apache 2.0 |
| Micrinf 2.5bit-Cuda | Trellis CUDA | 12,6 GB (pesos base) | 0,1943 | 85,1 % | Apache 2.0 |
| Micrinf 1.9bit-Cuda | Trellis CUDA | 9,8 GB (pesos base) | 0,3540 | 80,0 % | Apache 2.0 |
| Unsloth UD-IQ2_XXS | GGUF | 11,9 GB (pesos base) | 0,2834 | 81,8 % | Apache 2.0 (modelo base) |
| ISTA GSQ-RCO IQ2_S | GGUF | 12,90 GB (pesos base) | 0,2837 | 81,5 % | Apache 2.0 (modelo base) |

La comparación directa con cuantizaciones de tamaño equivalente (alrededor de 20 GB de pesos base) no está disponible en el extracto proporcionado. Los modelos GGUF comparados se ejecutan en motores como llama.cpp, mientras que las ediciones Trellis requieren el runtime Micrinf.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; no se declara soporte de español ni de otros idiomas.
- La evaluación de calidad es propia del autor (KLD-11) y compara solo contra vLLM BF16 en 382 documentos; no sustituye a benchmarks estándar de tareas.
- No hay resultados publicados de MMLU, HumanEval, GSM8K ni de tareas de agente en la información disponible.
- Requiere Micrinf v0.3.3 o superior; versiones anteriores no pueden abrir el formato mul1 (`max_rate_code -1` y kernels dense directos).
- El modo Offload depende de 32 GB de RAM del sistema además de la VRAM; el rendimiento puede degradarse si el conjunto de expertos activos excede la caché en VRAM.
- La tabla n-gram de 21,1 GB y el tier residente de 2,2 GB incrementan el consumo de memoria más allá de los pesos base de 20,2 GB.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del runtime Micrinf.
- El repositorio se actualizó in-place; la revisión anterior solo está accesible mediante la etiqueta git `legacy-pre-mul1c`.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf: https://github.com/Micrinf/micrinf
- Documentación CUDA del runtime: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Edición Mac del mismo esquema: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Edición 2.5bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edición 1.9bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Cuda
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
