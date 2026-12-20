# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v10-Adapters es un conjunto de adaptadores LoRA publicados por LuminaryAnalytics sobre el modelo base Qwen/Qwen4-35B-A3B. El paquete contiene 320 tensores en precisión FP32 con rango 32 y alpha 64 (16.711.680 parámetros, 33,5 MB), que apuntan a las 10 capas de atención completa y a las 40 capas `mlp.shared_expert` del modelo base, junto con una puerta de intención de memoria continua de 42 KB (`qwen4_intent_gate.pt`). El entrenamiento se realizó con RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO y etiquetas think adaptativas.

El interés del modelo radica en que aplica razonamiento reforzado sobre un modelo MoE de 35B parámetros totales y 3B activos, manteniendo el coste de inferencia bajo mientras mejora tareas de razonamiento matemático, científico y de código. El autor publica resultados de nivel Tier-1 ejecutados en cuantización Q4_K_M sobre una única GPU de 24 GB, lo que sitúa el modelo en el rango de consumo. El repositorio de adaptadores es de 0,1 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptadores LoRA sobre capas de atención completa y `mlp.shared_expert` |
| Parametros totales | 35B (modelo base); adaptadores: 16.711.680 parámetros |
| Parametros activos | 3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (usada en los resultados publicados); GGUF disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA en FP32 (320 tensores) y `qwen4_intent_gate.pt`; GGUFs en repositorio independiente |

## Arquitectura y entrenamiento

El modelo es un ajuste mediante adaptadores LoRA de rango 32 y alpha 64 sobre Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos. Los adaptadores se aplican a las 10 capas de atención completa y a las 40 capas `mlp.shared_expert`, lo que concentra la actualización en los componentes de atención y en los expertos compartidos del bloque MoE. Se incluye además una puerta de intención de memoria continua (`qwen4_intent_gate.pt`, 42 KB) que actúa como mecanismo auxiliar de gestión de contexto.

El entrenamiento emplea RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO y etiquetas think adaptativas, un esquema de razonamiento que activa y desactiva el modo de pensamiento según la tarea. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think adaptativas.
- Razonamiento matemático de competición (AIME 2024 y 2025).
- Razonamiento científico de nivel posgrado (GPQA-Diamond).
- Generación y depuración de código (LiveCodeBench-v6, incluyendo auto-debug en dos turnos).
- Modo de memoria continua mediante la puerta de intención incluida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo alcanza 83,33% en AIME 2024 y 2025 en Q4_K_M, por lo que es adecuado para pipelines de verificación de soluciones matemáticas con razonamiento explícito.
- Evaluación científica asistida: con 78,79% en GPQA-Diamond, puede emplearse como componente de razonamiento en herramientas de apoyo a investigación o revisión de preguntas de nivel posgrado.
- Generación de código con auto-depuración: el modo de dos turnos (83,75% Pass@1 en LiveCodeBench-v6) permite integrarlo en pipelines de CI/CD donde el modelo genera código y luego corrige errores a partir de la salida de tests.
- Despliegue en estación de trabajo con GPU de 24 GB: los GGUFs Q4_K_M caben en una única GPU consumer de gama alta, lo que facilita prototipado local de asistentes de razonamiento.
- Sistemas de tutoría técnica: el modo think adaptativo permite activar razonamiento extendido solo en consultas complejas, reduciendo latencia en consultas simples.
- Investigación en RLVR: los adaptadores LoRA aislados (33,5 MB) permiten estudiar el efecto del RLVR sobre un modelo base sin redistribuir los pesos completos.
- Memoria continua en conversaciones largas: la puerta de intención de memoria continua puede usarse para mantener estado entre turnos en asistentes de sesión prolongada.

## Benchmarks y rendimiento

Resultados publicados por el autor en cuantización Q4_K_M sobre una única GPU de 24 GB:

| Benchmark | Resultado |
|---|---|
| AIME 2024 (30) | 25/30 (83,33%) |
| AIME 2025 (30) | 25/30 (83,33%) |
| AIME combinado (60) | 50/60 (83,33%) |
| GPQA-Diamond (198) | 156/198 (78,79%) |
| LiveCodeBench-v6 (80), Pass@1 | 57/80 (71,25%) |
| LiveCodeBench-v6 (80), 2-Turn Self-Debug | 67/80 (83,75%) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta ejecución en una única GPU de 24 GB con cuantización Q4_K_M; el modelo base tiene 35B parámetros totales y 3B activos, por lo que la VRAM depende del formato (Q4_K_M ≈ 20-22 GB de pesos, más overhead de contexto).
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para precisiones mayores o contextos largos.
- Cabe en GPU consumer: sí, en GPUs de 24 GB con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUFs; vLLM y TGI para pesos completos en FP16/BF16 (no confirmado en la información disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v10-Adapters | 35B totales / 3B activos | no disponible | Apache 2.0 | Adaptadores LoRA + GGUFs |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Pesos completos en Hugging Face |
| Alternativas de razonamiento MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Los resultados de benchmarks son auto-reportados por el autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está documentado.
- No se documenta la longitud de contexto efectiva ni el impacto de la puerta de memoria continua en producción.
- Los adaptadores LoRA requieren cargar el modelo base Qwen/Qwen4-35B-A3B, cuya licencia y disponibilidad deben verificarse por separado.
- El uso de etiquetas think adaptativas puede incrementar la latencia en tareas de razonamiento; no hay datos de throughput publicados.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de seguridad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base antes de desplegar en producción.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-Adapters
- Hugging Face (GGUFs): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v10-GGUF
- Repositorio GitHub: https://github.com/LA-Rich/GeoField
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
