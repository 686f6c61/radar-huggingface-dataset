# FineEnvs/DesignWorld-35B-SFT

## Resumen

DesignWorld-35B-SFT es un ajuste fino completo del modelo Qwen3.6-35B-A3B, desarrollado por el equipo FineEnvs de Hugging Face en colaboración con Perpetual Research. El modelo está especializado en la recreación de diseños gráficos dentro de editores de diseño reales, operando únicamente a partir de capturas de pantalla mediante acciones de ratón y teclado. Es un agente de uso de ordenador (computer-use) orientado a una tarea muy concreta: reconstruir un diseño de referencia en una aplicación de diseño gráfico.

Arquitectura MoE (mixture of experts) heredada del modelo base Qwen3.6-35B-A3B, con 35.107 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos. La longitud de contexto del modelo base es de 262.000 tokens, lo que resulta esencial para mantener un historial de hasta 200 capturas de pantalla durante una sesión de agente. El modelo se ha entrenado con el modo de razonamiento (thinking) desactivado.

Este checkpoint corresponde a la etapa supervisada (SFT) del proyecto DesignWorld, sobre el que se construye posteriormente la variante con RL. Es relevante porque aborda una tarea de control de interfaz gráfica de alta complejidad con un modelo abierto de licencia Apache 2.0, y porque el conjunto de datos y el entorno de evaluación también se publican de forma abierta (parcialmente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | aproximadamente 3B (según denominación A3B del base) |
| Longitud de contexto | 262.000 tokens (modelo base) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Tamaño del repositorio | 70,2 GB |
| Dataset de entrenamiento | perpetual-research/designworld-sft |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token. Se ha realizado un ajuste fino completo (full fine-tune) sobre el dataset DesignWorld-SFT, compuesto por 16.140 trayectorias GUI verificadas (aproximadamente 1.170 horas) construidas a partir de unas 2.000 diseños fuente. El entrenamiento se realizó con el modo thinking desactivado, de modo que el modelo genera acciones directamente sin cadena de razonamiento explícita.

La tarea del agente consiste en observar un diseño de referencia y las capturas del editor, y reconstruir el diseño mediante acciones de ratón y teclado. Tras enviar el resultado, un evaluador determinista analiza el archivo nativo de la aplicación en capas y lo puntúa contra la referencia. El checkpoint publicado corresponde a la etapa 1 (SFT, checkpoint 400); la model card menciona una etapa 2 de continuación del ajuste fino, pero el texto proporcionado se interrumpe antes de detallar sus parámetros. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del número de trayectorias.

## Capacidades

- Control de interfaces gráficas mediante ratón y teclado a partir de capturas de pantalla.
- Reconstrucción de diseños gráficos en editores a partir de una imagen de referencia.
- Comprensión de imagen y texto conjuntamente (pipeline image-text-to-text).
- Mantenimiento de historial largo de capturas (hasta 200 en la evaluación) gracias al contexto de 262k tokens.
- Ejecución de tareas de varios pasos (multi-step) dentro de una sesión de agente.
- Operación sobre 14 aplicaciones de diseño gráfico en el benchmark (6 réplicas de navegador, Inkscape y Penpot en Daytona entre las abiertas).
- Generación de acciones sin modo thinking (el modelo se entrenó con thinking off).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de recreación de diseños: dado un mockup de referencia y un editor abierto, el agente reconstruye el diseño capa por capa con acciones de ratón y teclado, útil para migrar diseños entre aplicaciones o regenerar plantillas.
- Evaluación de agentes de computer-use: el modelo sirve como referencia abierta para medir y comparar el rendimiento de agentes GUI en tareas de diseño gráfico mediante DesignWorld-Bench.
- Generación de datos de entrenamiento: las trayectorias producidas por el modelo pueden servir para ampliar datasets de agentes GUI o para destilar comportamiento en modelos menores.
- Pruebas de regresión de interfaces: el agente puede ejecutar flujos de trabajo repetitivos en editores (crear capas, aplicar estilos, posicionar elementos) para validar que una aplicación se comporta de forma consistente.
- Investigación en aprendizaje por refuerzo: al ser la etapa SFT previa al modelo RL, sirve como punto de partida reproducible para experimentos de RL sobre entornos OpenEnv.
- Automatización de tareas de diseño repetitivas en producción: reconstrucción de banners, plantillas o variaciones de un diseño base en herramientas como Inkscape o Penpot, reduciendo el trabajo manual.
- Benchmarking de modelos frontera: el harness y las tareas de DesignWorld-Bench permiten comparar modelos propietarios y abiertos en una tarea de control de GUI de alta complejidad.

## Benchmarks y rendimiento

| DesignWorld-Bench (420 tareas) | Puntuación media |
|---|---:|
| Qwen3.6-35B-A3B (base) | 4,1 |
| DesignWorld-35B-SFT (este modelo) | 35,6 |
| DesignWorld-35B-RL | 41,7 |

Protocolo: DesignWorld-Bench, 30 diseños reservados × 14 aplicaciones = 420 tareas; historial de 200 capturas de pantalla, hasta 30 minutos por intento, thinking off. Una ejecución de evaluación por modelo. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 35,1B parámetros totales, en FP16 serían necesarios aproximadamente 70 GB de VRAM, y en cuantización de 8 bits unos 35 GB.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, se requieren GPU de clase数据中心 como A100 80GB o H100 para FP16, o varias GPU para repartir el modelo.
- ¿Cabe en GPU de consumo? No en FP16; con cuantización agresiva (4 bits) podría aproximarse a los 20-25 GB, fuera del alcance de la mayoría de GPU de consumo de 24 GB salvo configuraciones muy ajustadas. No confirmado oficialmente.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints (tag endpoints_compatible). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DesignWorld-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DesignWorld-35B-SFT | 35,1B totales / ~3B activos | 262k | 35,6 | Apache 2.0 | Hugging Face |
| DesignWorld-35B-RL | 35,1B totales / ~3B activos | 262k | 41,7 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,1B totales / ~3B activos | 262k | 4,1 | según modelo base | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes GUI especializados en diseño gráfico) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Especialización estrecha: está diseñado para recrear diseños en editores gráficos concretos; su rendimiento fuera de esa tarea no está caracterizado.
- Entrenado con thinking off: no se ha validado su comportamiento con razonamiento explícito activado.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la secuencia de acciones; el evaluador determinista mitiga el impacto en la métrica, pero no en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el acceso a las 6 aplicaciones reales no abiertas y a la evaluación alojada requiere licencia aparte (contacto indicado en la model card).
- El benchmark se evaluó con una sola ejecución por modelo, lo que limita la significación estadística de las diferencias.
- La model card está incompleta en el fragmento disponible (la etapa 2 del entrenamiento queda truncada), por lo que podrían faltar detalles relevantes del proceso.
- El tamaño del repositorio (70,2 GB) y el número de parámetros exigen infraestructura de inferencia considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FineEnvs/DesignWorld-35B-SFT
- Modelo RL: https://huggingface.co/FineEnvs/DesignWorld-35B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog: https://perpetualresearch.si/designworld/
- Colección: https://huggingface.co/collections/FineEnvs/designworld-6b0d2eaea75522cac763304d
- Entorno (OpenEnv Space): https://huggingface.co/spaces/FineEnvs/designworld-env
- Benchmark: https://huggingface.co/datasets/perpetual-research/designworld-bench
- Datos SFT: https://huggingface.co/datasets/perpetual-research/designworld-sft
- Explorador: https://huggingface.co/spaces/FineEnvs/designworld-explorer
- Código (GitHub): https://github.com/adithya-s-k/FineEnvs/tree/main/10-design-world
- Perpetual Research: https://perpetualresearch.si
- Daytona: https://www.daytona.io
