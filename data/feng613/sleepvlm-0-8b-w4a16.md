# Feng613/SleepVLM-0.8B-W4A16

## Resumen

SleepVLM-0.8B-W4A16 es un modelo vision-lenguaje especializado en la estadificación automática del sueño (sleep staging) a partir de imágenes de formas de onda de polisomnografía (PSG). Lo desarrolla Feng613 y se construye sobre el backbone Qwen3.5-0.8B, al que se añade un codificador visual y un pipeline de entrenamiento específico para el dominio del sueño. El modelo recibe tres imágenes consecutivas de épocas de 30 segundos (N−1, N, N+1) y predice la fase del sueño de la época central (W, N1, N2, N3, R), citando las reglas de la American Academy of Sleep Medicine (AASM) aplicables y generando una justificación en lenguaje natural basada en la evidencia de las formas de onda por canal.

Esta versión concreta es una cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) del modelo original SleepVLM-0.8B, realizada con Intel AutoRound. El resultado ocupa 1,2 GB en disco frente a los 1,7 GB del modelo en BF16, con una pérdida mínima de rendimiento (13,8 épocas/s frente a 14,3 épocas/s en vLLM sobre una RTX 5090). El modelo tiene 585.949.248 parámetros reales según los safetensors, y su relevancia actual radica en que combina interpretabilidad auditable (reglas AASM citadas y razonamiento textual) con un tamaño lo bastante pequeño para desplegarse en hardware de consumo.

La familia SleepVLM incluye también una variante de 3B basada en Qwen2.5-VL-3B-Instruct, pero esta versión de 0,8B es la única con licencia Apache-2.0, lo que la hace apta para uso comercial sin las restricciones de la Qwen Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + atención lineal con gated-delta) con codificador visual, backbone Qwen3.5-0.8B |
| Parametros totales | 585.949.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6144 tokens en el ejemplo de despliegue vLLM (3 imágenes × 98 tokens visuales + prompt y salida) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group size 128, vía Intel AutoRound |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), cuantización compatible con gptq_marlin en vLLM |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-0.8B, un transformer híbrido que combina 6 bloques de atención completa con 18 bloques de atención lineal basados en gated-delta para la mezcla de tokens. Sobre este backbone se añade un codificador visual que procesa las imágenes de formas de onda PSG renderizadas a 448 × 224 píxeles, generando 98 tokens visuales por imagen. El modelo procesa tres imágenes consecutivas (épocas N−1, N y N+1) y produce una salida JSON estructurada con tres campos: `reasoning_text`, `applicable_rules` y `sleep_stage`.

El entrenamiento sigue un pipeline de dos fases: primero un preentrenamiento perceptivo de formas de onda (Waveform-perceptual pre-training, WPT) y después un ajuste supervisado fino (SFT) con LoRA anclado en reglas AASM. El dataset de entrenamiento es MASS-EX (Feng613/MASS-EX), una extensión del dataset MASS. La cuantización se aplicó mediante Intel AutoRound con 200 iteraciones de optimización y un conjunto de calibración de 5000 épocas estratificadas por fase del SFT, con longitud de secuencia de 3140 tokens. Se cuantizaron las proyecciones query, key, value y output de los 6 bloques de atención completa, y las proyecciones gate, up y down de los 24 bloques MLP (96 de 237 módulos lineales). Se mantuvieron en 16 bits el codificador visual, la cabeza de salida del modelo de lenguaje y los módulos de mezcla de tokens gated-delta de los 18 bloques de atención lineal.

## Capacidades

- Estadificación del sueño en cinco clases (W, N1, N2, N3, R) a partir de imágenes de formas de onda PSG de tres épocas consecutivas.
- Generación de justificaciones en lenguaje natural (`reasoning_text`) fundamentadas en la evidencia de las formas de onda a nivel de canal.
- Citación de identificadores de reglas AASM aplicables (`applicable_rules`) para cada predicción, lo que permite auditoría clínica.
- Salida estructurada en JSON con los tres campos mencionados.
- Procesamiento de seis canales PSG: F4, C4, O2, LOC, ROC y Chin.
- Interpretación de escalas de amplitud fijas: EEG y EOG de −50 µV a +50 µV, EMG de mentón de −40 µV a +40 µV.
- Capacidad de razonamiento multi-paso (analiza tres épocas para decidir la central).
- No soporta tool calling ni function calling de propósito general; su salida es un JSON de dominio específico.
- Modo thinking desactivado obligatoriamente: los modelos basados en Qwen3.5-0.8B requieren `enable_thinking: false` en el chat template.
- Multilingüe: no, solo inglés.

## Casos de uso

- Estadificación automatizada en laboratorios del sueño: el modelo procesa lotes de grabaciones EDF renderizadas y genera predicciones con justificación auditable, reduciendo el tiempo de scoring manual de un técnico. La salida JSON con reglas AASM citadas facilita la revisión posterior.
- Triaje previo a la revisión experta: en clínicas con volumen alto, el modelo puede pre-clasificar épocas y señalar las de baja confianza (κ bajo en ciertos patrones) para que el técnico se centre en ellas, gracias a su throughput de 13,8 épocas/s en una sola GPU.
- Investigación en medicina del sueño: el campo `reasoning_text` permite extraer patrones de razonamiento y compararlos con los criterios AASM, útil para estudiar discrepancias entre anotadores o entre centros.
- Despliegue en hardware de consumo: con 1,2 GB en disco y cuantización W4A16, cabe en GPUs de consumo (por ejemplo, RTX 4090 o superiores) y permite prototipado local sin infraestructura de datacenter.
- Docencia y formación de técnicos: las justificaciones generadas y las reglas citadas sirven como material didáctico para explicar por qué una época se clasifica de una forma determinada.
- Integración en pipelines de vLLM: el modelo se sirve con `vllm serve` y `--quantization gptq_marlin`, lo que permite atender 256 peticiones concurrentes y procesar grabaciones completas en lote mediante `scripts/infer.py`.
- Validación cruzada entre centros: al evaluarse en conjuntos externos (ZUAMHCS, ABC, DCSM), el modelo puede usarse para estimar la variabilidad de criterio entre poblaciones antes de adoptar un sistema automático.

## Benchmarks y rendimiento

| Conjunto de test | Accuracy | Macro-F1 | Cohen's κ |
|---|---:|---:|---:|
| MASS-SS1 (held-out) | 0.832 | 0.774 | 0.760 |
| ZUAMHCS (externo) | 0.809 | 0.756 | 0.739 |
| ABC (externo) | 0.722 | 0.696 | 0.620 |
| DCSM (externo) | 0.765 | 0.706 | 0.687 |

Métricas calculadas sobre las épocas agrupadas de cada conjunto de test. El rendimiento cae de forma notable en ABC (κ 0.620) respecto a MASS-SS1 (κ 0.760), lo que indica sensibilidad al dominio.

Rendimiento de inferencia: 13,8 épocas/s en vLLM sobre una NVIDIA RTX 5090 con 256 peticiones concurrentes (frente a 14,3 épocas/s del modelo BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,2 GB en disco; en vLLM con `gptq_marlin` y contexto de 6144 tokens con 3 imágenes, se estima un uso de VRAM en el rango de 3-5 GB (no confirmado en la información disponible).
- GPU recomendadas: RTX 5090 (medida oficial de throughput), A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, con 1,2 GB de pesos y cuantización W4A16; una RTX 4090 o similar es suficiente para inferencia individual.
- Opciones de despliegue: vLLM (recomendado, con `vllm==0.25.1`, `torch==2.11.0`, `transformers==5.14.1`), transformers con safetensors. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 13,8 épocas/s en RTX 5090 con 256 peticiones concurrentes; parámetros de decodificación `temperature=1e-6`, `top_p=0.8`, `max_tokens=1024`.
- Preprocesamiento: requiere renderizar grabaciones EDF a imágenes de 448 × 224 con `scripts/preprocess.py` del repositorio.

## Comparativa con modelos similares

| Modelo | Backbone | Precisión | Tamaño | Throughput | Licencia |
|---|---|---|---:|---:|---|
| SleepVLM-0.8B-W4A16 | Qwen3.5-0.8B | W4A16 | 1,2 GB | 13,8 épocas/s | Apache-2.0 |
| SleepVLM-0.8B | Qwen3.5-0.8B | BF16 | 1,7 GB | 14,3 épocas/s | Apache-2.0 |
| SleepVLM-3B-W4A16 | Qwen2.5-VL-3B-Instruct | W4A16 | 3,2 GB | 9,9 épocas/s | Qwen Research License |
| SleepVLM-3B | Qwen2.5-VL-3B-Instruct | BF16 | 7,1 GB | 9,4 épocas/s | Qwen Research License |

La comparativa con modelos de estadificación del sueño no pertenecientes a la familia SleepVLM no está disponible en la información proporcionada. Frente a las variantes de 3B, la de 0,8B es más rápida (13,8 frente a 9,9 épocas/s) y tiene licencia Apache-2.0 en lugar de Qwen Research License, a costa de un backbone más pequeño.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas, lo que limita su uso en entornos clínicos hispanohablantes sin traducción del prompt.
- Riesgo de alucinación en el `reasoning_text`: las justificaciones generadas pueden no corresponder exactamente con la evidencia real de la forma de onda, aunque el modelo cite reglas AASM.
- Sensibilidad al dominio: la caída de κ de 0.760 en MASS-SS1 a 0.620 en ABC sugiere que el rendimiento se degrada en poblaciones o protocolos de registro distintos a los del entrenamiento.
- Dependencia del preprocesamiento: el modelo espera imágenes renderizadas con escalas de amplitud fijas y mapeo canal-color concreto; desviaciones en el renderizado pueden degradar la precisión.
- Requiere desactivar el modo thinking (`enable_thinking: false`); si no se hace, el comportamiento puede ser incorrecto.
- No es un dispositivo médico: no se menciona validación regulatoria (CE, FDA) en la información disponible; no debe usarse como sustituto del diagnóstico de un especialista.
- Licencia Apache-2.0: permite uso comercial, pero el aviso de responsabilidad clínica recae en el implementador.
- El modelo no soporta tool calling genérico ni agentes multi-paso fuera del dominio del sueño.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa aún limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Feng613/SleepVLM-0.8B-W4A16
- Modelo base: https://huggingface.co/Feng613/SleepVLM-0.8B
- Paper (arXiv): https://arxiv.org/abs/2603.26738
- Repositorio de código: https://github.com/Deng-GuiFeng/SleepVLM
- Dataset MASS-EX: https://github.com/Deng-GuiFeng/MASS-EX
- Dataset en Hugging Face: https://huggingface.co/datasets/Feng613/MASS-EX
- Colección de modelos SleepVLM: https://huggingface.co/collections/Feng613/sleepvlm
- Intel AutoRound: https://github.com/intel/auto-round
