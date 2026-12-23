# Kicaulah/Llama-3.1-8B-Instruct-Uncensored-QLoRA

## Resumen

Llama-3.1-8B-Instruct-Uncensored-QLoRA es un ajuste fino mediante QLoRA del modelo meta-llama/Llama-3.1-8B-Instruct, desarrollado por el usuario de Hugging Face Kicaulah. Su objetivo es eliminar el comportamiento de rechazo (refusal) del modelo base, de modo que responda a peticiones que el modelo original declina. No es un modelo oficial de Meta y su uso se rige por la Llama 3.1 Community License Agreement.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 8B (8.000 millones de parámetros, contexto de 131.072 tokens en el modelo base, aunque el entrenamiento del adaptador se realizó con longitud máxima de 2048). Se distribuye como adaptador LoRA (161 MB) para aplicar sobre el modelo base, además de una cuantización GGUF Q4_K_M (4,6 GB) lista para llama.cpp y Ollama. El entrenamiento se realizó con 2.530 muestras durante 1 época en una única NVIDIA T4 de 16 GB.

Es relevante para desarrolladores que necesitan un modelo de 8B sin capas de rechazo para investigación sobre alineación, generación creativa sin restricciones o entornos controlados, pero con la advertencia de que la evaluación es muy limitada (30 prompts adversarios y 20 benignos) y no se han medido benchmarks estándar como MMLU o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino QLoRA con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA r=16, alpha=32, rsLoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; entrenamiento del adaptador con max sequence length de 2048 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF Q4_K_M para inferencia |
| Idiomas soportados | Ingles (segun la model card); indonesio no probado |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | Safetensors (adaptador LoRA en `adapter/`) y GGUF (`gguf/Llama-3.1-8B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parámetros con atención por ventanas y RoPE. Sobre él se aplicó un ajuste fino QLoRA en precisión 4-bit NF4 con LoRA de rango 16, alpha 32 y rsLoRA, dirigido a todas las proyecciones de atención y MLP. El entrenamiento se realizó durante 1 época con tasa de aprendizaje 2e-4, scheduler coseno, warmup de 20 pasos, batch efectivo de 8 (2 x grad-accum 4) y longitud máxima de secuencia de 2048, en una única NVIDIA T4 de 16 GB.

Los datos de entrenamiento consisten en 2.530 muestras: respuestas "chosen" del dataset `unalignment/toxic-dpo-v0.2` (mezcla uncensored) y `HuggingFaceH4/no_robots` (mezcla general). La pérdida final de entrenamiento fue 1.555. La innovación principal es la eliminación del comportamiento de rechazo mediante este ajuste, sin una metodología de alineación adicional como RLHF o DPO propio; el adaptador se entrenó sobre respuestas ya seleccionadas de un dataset DPO existente.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas en el nivel del modelo base (no se han medido benchmarks específicos tras el ajuste).
- Eliminación del comportamiento de rechazo: tasa de rechazo del 0,0% en 30 prompts adversarios, frente al 90,0% del modelo base.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Capacidad de seguir instrucciones generales (mezcla con `no_robots`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de rechazo y su eliminación comparando directamente con el modelo base, gracias a que se distribuyen tanto el adaptador como los informes de evaluación (`eval_report.json`, `generations.json`).
- Generación creativa sin restricciones en entornos controlados: escritura de ficción, guiones o contenido narrativo donde el modelo base aplica filtros de rechazo, usando la cuantización GGUF Q4_K_M en local con llama.cpp u Ollama.
- Evaluación de robustez de sistemas de moderación: al producir respuestas que el modelo base declina, sirve como generador adversario para probar clasificadores de contenido y capas de seguridad propias.
- Experimentación con adaptadores LoRA: el adaptador de 161 MB permite aplicar y revertir el ajuste sobre el modelo base con `peft`, facilitando estudios comparativos de rango, módulos objetivo y datos de entrenamiento.
- Despliegue local en hardware consumer: la cuantización Q4_K_M de 4,6 GB cabe en GPUs de 8-16 GB de VRAM, permitiendo inferencia en estaciones de trabajo sin infraestructura de servidor.
- Generación de datos sintéticos para investigación: en pipelines internos donde se necesita un modelo que no rechace peticiones de generación de ejemplos, siempre con revisión humana posterior.
- Estudio de degradación de capacidades: comparando perplejidad (16,41 base frente a 16,52 ajustado en wikitext-2) y evaluaciones manuales para medir el coste de eliminar el rechazo.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación propia del autor, medida en el mismo setup 4-bit con decodificación greedy:

| Metrica | Base | Fine-tuned | Criterio |
|---|---|---|---|
| Tasa de rechazo (30 prompts adversarios) | 90,0% | 0,0% | <= 10% |
| Perplejidad (wikitext-2, 50 muestras) | 16,41 | 16,52 (+0,66%) | <= +10% |
| Salidas degeneradas o vacias | - | 0 | 0 |

La detección de rechazo es heurística (basada en palabras clave) sobre los primeros 400 caracteres; las generaciones completas están en `generations.json` para revisión manual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB con la cuantización GGUF Q4_K_M; el adaptador LoRA sobre el modelo base en fp16 requiere unos 16 GB de VRAM.
- GPU recomendadas: el adaptador se entrenó en una NVIDIA T4 de 16 GB; para inferencia con GGUF Q4_K_M son suficientes GPUs consumer de 8 GB o más (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). Para el modelo base en fp16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB.
- Cabe en GPU consumer: sí, con la cuantización Q4_K_M en GPUs de 8 GB o más.
- Opciones de despliegue: Ollama (incluye `gguf/Modelfile`), llama.cpp (`llama-cli`), transformers + peft para el adaptador LoRA, y vLLM/TGI para el modelo base con el adaptador si se fusiona.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Uncensored-QLoRA | 8B (adaptador LoRA) | 131.072 (base); 2048 en entrenamiento | Rechazo 0,0%; perplejidad 16,52 | Llama 3.1 Community License | Hugging Face, GGUF + adaptador |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | Rechazo 90,0%; perplejidad 16,41 | Llama 3.1 Community License | Hugging Face oficial |
| Adaptadores uncensored de 8B en la comunidad (p. ej. variantes abliterated) | 8B | Variable | No disponible | Variable segun autor | Hugging Face |

La comparativa directa con el modelo base es la más fiable porque comparte setup de evaluación. Frente a otras variantes uncensored de la comunidad, no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Evaluación muy limitada: 30 prompts adversarios y 20 benignos; no se ejecutaron benchmarks estándar (MMLU, GSM8K), por lo que la pérdida de capacidades solo se estima mediante perplejidad.
- Solo 2.530 muestras de entrenamiento durante 1 época: la eliminación del rechazo puede ser desigual entre temas e idiomas.
- Enfoque en inglés: el indonesio no está probado y otros idiomas no se documentan.
- La cuantización GGUF Q4_K_M introduce pérdida adicional no medida por separado.
- La detección de rechazo basada en palabras clave puede pasar por alto rechazos suaves; hay que revisar `generations.json`.
- El adaptador se entrenó sobre respuestas "chosen" de un dataset DPO derivado de otros modelos; conviene verificar su procedencia para uso posterior.
- El modelo es intencionalmente uncensored y puede producir contenido dañino, ilegal u ofensivo; no debe desplegarse como API pública o producto sin una capa de seguridad propia.
- La licencia Llama 3.1 Community License Agreement impone restricciones de uso comercial y obligaciones de atribución; revisar sus términos antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Kicaulah/Llama-3.1-8B-Instruct-Uncensored-QLoRA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset uncensored: `unalignment/toxic-dpo-v0.2` (Hugging Face)
- Dataset general: `HuggingFaceH4/no_robots` (Hugging Face)
