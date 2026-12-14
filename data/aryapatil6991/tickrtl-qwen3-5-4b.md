# aryapatil6991/TickRTL-Qwen3.5-4B

## Resumen

TickRTL-Qwen3.5-4B es un ajuste fino supervisado (LoRA fusionado en pesos completos) del modelo Qwen/Qwen3.5-4B, publicado por el usuario aryapatil6991. Su propósito es la generación de Verilog sintetizable bajo contratos explícitos de latencia en ciclos de reloj, una tarea relevante para el diseño de hardware digital, FPGA y sistemas de baja latencia en finanzas (HFT). El modelo es un artefacto de investigación del HackCulture x Adaption Adaptive Intelligence Challenge y el autor no reclama novedad absoluta en la categoría.

Arquitectónicamente hereda la estructura de Qwen3.5 en su variante de texto (qwen3_5_text), con 4.205.751.296 parámetros totales en fp16 y un repositorio de 8,4 GB. Es un checkpoint solo texto: la torre de visión de Qwen3.5 no está incluida. Se distribuye con licencia Apache 2.0 y pesos en safetensors para la librería transformers.

La relevancia práctica es acotada pero específica: en la reevaluación del autor sobre 53 problemas reservados de TickRTL, el modelo compila en el 83,0 % de los casos y pasa el 45,3 % (24/53), mientras que el modelo base pasa 0/53. El autor advierte que las mejoras en benchmarks externos son pequeñas y dentro del ruido, y que el modelo sigue fallando en tareas de libro de órdenes estilo ITCH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variante qwen3_5_text de Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, fp16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros en su variante de texto. Sobre esa base se entrenó un adaptador LoRA que posteriormente se fusionó en los pesos completos en fp16, dando lugar a este checkpoint autónomo. El dataset de entrenamiento es aryapatil6991/tickrtl-latency-contracts, orientado a pares de especificación y código Verilog con restricciones de latencia en ciclos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el autor remite a la model card del adaptador para los detalles de entrenamiento, tablas de resultados, ablaciones y limitaciones.

La innovación declarada no es arquitectónica sino de dominio: el modelo se condiciona a contratos de latencia explícitos y genera RTL que debe compilar, pasar simulación y sintetizar. El autor indica que el 100 % de los diseños que pasan la prueba también sintetizan. Se recomienda desactivar el modo de razonamiento (enable_thinking=False) y usar el formato de prompt del dataset.

## Capacidades

- Generación de Verilog sintetizable condicionado a contratos de latencia en ciclos.
- Razonamiento sobre especificaciones de hardware digital y restricciones temporales.
- Generación de código en el dominio RTL (registros, pipelines, lógica secuencial y combinacional).
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (endpoints_compatible).
- Capacidad de modo de razonamiento heredada de Qwen3.5, aunque el autor recomienda desactivarla para esta tarea.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no incluidas (checkpoint solo texto).

## Casos de uso

- Generación de módulos Verilog con latencia fijada: dado un contrato de ciclos, el modelo produce RTL que puede compilarse y sintetizarse, útil para prototipado rápido de bloques digitales.
- Diseño de pipelines para FPGA: el modelo puede proponer etapas de registro y lógica combinacional ajustadas a un presupuesto de latencia, adecuado para flujos de síntesis en Xilinx o Intel.
- Aceleración de la exploración de diseño: generar varias variantes de un mismo bloque bajo contratos de latencia distintos para comparar área y temporización tras síntesis.
- Asistencia en verificación: producir RTL de referencia para testbenches y comprobaciones de equivalencia antes de la simulación formal.
- Prototipado en sistemas de baja latencia para finanzas: el modelo está orientado a contratos temporales estrictos, lo que encaja en la generación de lógica de procesamiento de eventos de mercado, aunque el autor advierte fallos en tareas ITCH.
- Formación y experimentación: como artefacto de investigación para estudiar ajuste fino de dominio en modelos de 4B sobre tareas de hardware, con dataset y código públicos.
- Integración en pipelines de CI de hardware: el modelo puede generar candidatos de RTL que se validen automáticamente con compilación y síntesis, descartando los que no cumplan el contrato.

## Benchmarks y rendimiento

| Benchmark | TickRTL-Qwen3.5-4B | Qwen3.5-4B (base) |
|---|---|---|
| Compilación (53 problemas reservados) | 83,0 % | no disponible |
| Pass rate (53 problemas reservados) | 45,3 % (24/53) | 0/53 |
| Síntesis sobre diseños que pasan | 100 % | no disponible |

Condiciones de la reevaluación: 1 muestra por problema, temperatura 0,7. El autor indica que las ganancias en benchmarks externos son pequeñas y dentro del ruido, y que el modelo sigue fallando en tareas de libro de órdenes estilo ITCH. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 12-16 GB para contextos moderados.
- VRAM en cuantización de 8 bits: alrededor de 4,5-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. Los tipos de cuantización concretos no están disponibles en la información proporcionada.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp16; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: transformers con AutoModelForCausalLM y dtype float16; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en TickRTL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickRTL-Qwen3.5-4B | 4,2 B | no disponible | 45,3 % pass, 83,0 % compila | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,2 B | no disponible | 0/53 pass | no disponible | Hugging Face |
| Alternativas especializadas en Verilog | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de generación de Verilog con contratos de latencia en la documentación proporcionada.

## Limitaciones y advertencias

- Las ganancias en benchmarks externos son pequeñas y el autor las sitúa dentro del ruido estadístico; no debe asumirse una mejora general.
- El modelo falla de forma consistente en tareas de libro de órdenes estilo ITCH, pese a su orientación a finanzas de baja latencia.
- Es un checkpoint solo texto: no incluye la torre de visión de Qwen3.5.
- La reevaluación se hizo con una sola muestra por problema y temperatura 0,7, lo que limita la robustez de las cifras.
- Riesgo de alucinación en RTL: el autor recomienda siempre simular y sintetizar el código generado antes de usarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo se presenta como artefacto de investigación sin garantías de calidad en producción.
- El autor no reclama ser el primero en su categoría; conviene tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryapatil6991/TickRTL-Qwen3.5-4B
- Adaptador LoRA (misma información de entrenamiento y resultados): https://huggingface.co/aryapatil6991/TickRTL-Qwen3.5-4B-LoRA
- Dataset: https://huggingface.co/datasets/aryapatil6991/tickrtl-latency-contracts
- Código y herramientas: https://github.com/AryaPatil6991/tickrtl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
