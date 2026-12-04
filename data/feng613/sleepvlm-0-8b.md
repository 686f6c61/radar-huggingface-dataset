# Feng613/SleepVLM-0.8B

## Resumen

SleepVLM-0.8B es un modelo vision-lenguaje especializado en estadificación automática del sueño (sleep staging) a partir de imágenes de polisomnografía (PSG). Lo desarrolla Feng613 y se construye mediante un ajuste fino del modelo base Qwen3.5-0.8B, con un total de 852.985.920 parámetros y un peso en disco de 1,7 GB en precisión BF16. El modelo recibe tres imágenes consecutivas de épocas de 30 segundos (N−1, N, N+1) renderizadas a partir de señales PSG y predice la fase de sueño de la época central (W, N1, N2, N3, R).

La propuesta diferencial es la auditabilidad: en lugar de emitir solo una etiqueta, genera una salida JSON estructurada con el campo `sleep_stage`, la lista de reglas AASM (American Academy of Sleep Medicine) aplicables y una justificación en lenguaje natural fundamentada en la evidencia de cada canal de la onda. Esto lo convierte en una herramienta orientada a entornos clínicos y de investigación donde la trazabilidad de la decisión importa tanto como la precisión.

El modelo se distribuye bajo licencia Apache-2.0, es compatible con Transformers y con vLLM, y forma parte de una familia que incluye variantes de 3B y versiones cuantizadas W4A16. Con 14,3 épocas por segundo en una RTX 5090, está pensado para procesamiento por lotes de registros completos de sueño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje sobre backbone Qwen3.5-0.8B (transformer multimodal) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vLLM configurado con `--max-model-len 6144`) |
| Tipos de cuantizacion | BF16 nativo; variante W4A16 disponible (SleepVLM-0.8B-W4A16, 1,2 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal de tipo vision-lenguaje, y se especializa mediante un pipeline de dos fases: un preentrenamiento perceptivo de formas de onda (Waveform-perceptual pre-training, WPT) seguido de un ajuste fino supervisado (SFT) con LoRA anclado en reglas AASM. La entrada visual son tres imágenes de 448 × 224 píxeles correspondientes a las épocas N−1, N y N+1, cada una con 98 tokens visuales, que codifican los canales F4, C4, O2, LOC, ROC y Chin.

El entrenamiento utiliza el dataset MASS-EX (Feng613/MASS-EX), derivado de registros PSG. La innovación principal es el anclaje en reglas: el SFT enseña al modelo a citar identificadores concretos de reglas de estadificación AASM y a construir una justificación textual a partir de la evidencia de canal, lo que habilita la auditoría de cada predicción. El modelo base Qwen3.5 requiere desactivar el modo de razonamiento (thinking) en la plantilla de chat para este uso.

## Capacidades

- Estadificación del sueño en cinco clases (W, N1, N2, N3, R) a partir de imágenes de PSG.
- Generación de salida JSON estructurada con `sleep_stage`, `applicable_rules` y `reasoning_text`.
- Citación de identificadores de reglas AASM aplicables a cada decisión.
- Generación de justificaciones en lenguaje natural basadas en evidencia de canal (F4, C4, O2, LOC, ROC, Chin).
- Procesamiento de contexto temporal mediante tres épocas consecutivas (N−1, N, N+1).
- Inferencia conversacional multimodal (image-text-to-text) compatible con plantillas de chat.
- No soporta tool calling, agentes ni audio según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Estadificación por lotes de registros clínicos completos: el modelo procesa secuencias de épocas renderizadas desde EDF y genera predicciones JSONL auditables, adecuado por su throughput de 14,3 épocas/s en una sola GPU.
- Investigación en sueño con trazabilidad: la salida con reglas AASM citadas permite revisar y validar cada decisión, útil en estudios que requieren reproducibilidad metodológica.
- Segunda lectura asistida para técnicos de sueño: el modelo propone una fase y una justificación que el especialista puede contrastar contra la evidencia de canal.
- Análisis retrospectivo de cohortes: el pipeline de preprocesamiento EDF a imágenes y la inferencia vLLM permiten reprocesar grandes volúmenes de registros históricos.
- Detección de discrepancias entre anotadores: comparar las reglas citadas por el modelo con las anotaciones manuales ayuda a identificar épocas ambiguas.
- Despliegue en hardware de gama alta consumer: la variante W4A16 (1,2 GB) permite ejecutar la estadificación en una GPU de consumo con requisitos de memoria reducidos.

## Benchmarks y rendimiento

| Conjunto de prueba | Accuracy | Macro-F1 | Cohen's κ |
|---|---|---|---|
| MASS-SS1 (held-out) | 0,832 | 0,773 | 0,761 |
| ZUAMHCS (externo) | 0,817 | 0,764 | 0,749 |
| ABC (externo) | 0,730 | 0,693 | 0,624 |
| DCSM (externo) | 0,775 | 0,716 | 0,698 |

Las métricas se calculan sobre las épocas agrupadas de cada conjunto. MASS-SS1 es el conjunto de prueba reservado; ZUAMHCS, ABC y DCSM son conjuntos externos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en BF16 para pesos e inferencia básica; la variante W4A16 reduce el peso a 1,2 GB.
- GPU recomendadas: NVIDIA RTX 5090 (referencia del autor, 14,3 épocas/s con 256 peticiones concurrentes), A100 y H100 para mayor concurrencia.
- Cabe en GPU consumer: sí, en tarjetas con al menos 2-3 GB de VRAM libre en BF16.
- Despliegue: Transformers (`AutoModelForImageTextToText`), vLLM 0.25.1 con `--max-model-len 6144` y `--limit-mm-per-prompt '{"image": 3}'`; también disponible vía Ollama/llama.cpp solo si se generan pesos GGUF (no confirmado).
- Parámetros de decodificación recomendados: `temperature=1e-6`, `top_p=0.8`, `max_tokens=1024`.
- Throughput: 14,3 épocas/s en BF16 y 13,8 épocas/s en W4A16 sobre RTX 5090.

## Comparativa con modelos similares

| Modelo | Backbone | Precisión | Tamaño | Throughput | Licencia |
|---|---|---|---|---|---|
| SleepVLM-0.8B | Qwen3.5-0.8B | BF16 | 1,7 GB | 14,3 épocas/s | Apache-2.0 |
| SleepVLM-0.8B-W4A16 | Qwen3.5-0.8B | W4A16 | 1,2 GB | 13,8 épocas/s | Apache-2.0 |
| SleepVLM-3B | Qwen2.5-VL-3B-Instruct | BF16 | 7,1 GB | 9,4 épocas/s | Qwen Research License |
| SleepVLM-3B-W4A16 | Qwen2.5-VL-3B-Instruct | W4A16 | 3,2 GB | 9,9 épocas/s | Qwen Research License |

La comparativa con modelos de estadificación del sueño no pertenecientes a la familia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se documenta soporte multilingüe.
- Requiere renderizado previo de las señales PSG a imágenes de 448 × 224 píxeles; no procesa EDF directamente sin el pipeline de preprocesamiento del repositorio.
- Depende de desactivar el modo thinking de Qwen3.5; un uso incorrecto de la plantilla de chat puede degradar la salida.
- Riesgo de alucinación en las justificaciones y en la citación de reglas AASM: la salida textual debe validarse contra la evidencia real de la onda.
- No se han documentado sesgos específicos ni evaluaciones de equidad por subgrupos demográficos.
- Uso clínico: no hay evidencia de validación regulatoria; debe considerarse herramienta de apoyo a la investigación, no dispositivo médico.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y de validación clínica exige cautela en producción.
- El contexto máximo real no está documentado; la configuración de vLLM sugiere 6144 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feng613/SleepVLM-0.8B
- Paper: https://arxiv.org/abs/2603.26738
- Código: https://github.com/Deng-GuiFeng/SleepVLM
- Dataset MASS-EX: https://github.com/Deng-GuiFeng/MASS-EX
- Dataset en Hugging Face: https://huggingface.co/datasets/Feng613/MASS-EX
- Colección de modelos: https://huggingface.co/collections/Feng613/sleepvlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
