# henryen/OriGent-SFT

## Resumen

OriGent-SFT es un ajuste fino supervisado (SFT) de tipo agente para ingeniería de hardware, inicializado a partir de Qwen3.6-35B-A3B. Lo desarrolla el equipo de OriGent (Fan Cui, Kexing Zhou y Youwei Zhuo) y está pensado para tareas de diseño RTL, automatización EDA y flujos de trabajo de ingeniería de hardware a nivel de repositorio. El modelo se presenta como la etapa 1 de un pipeline de post-entrenamiento: sirve tanto como agente autónomo independiente como checkpoint de inicialización para OriGent-RL.

La relevancia del modelo radica en su especialización: sobre el benchmark HWE-Bench v1.1 (417 tareas) pasa del 40,8 % del modelo base al 66,8 %, una mejora de 26,0 puntos porcentuales. Es un modelo de mezcla de expertos (MoE) con 35.951.822.704 parámetros totales, arquitectura híbrida de atención lineal y completa, y una ventana de contexto de 262.144 tokens, lo que lo hace adecuado para razonamiento multi-turno con tool calling sobre repositorios de código extensos.

La licencia Apache 2.0 y su compatibilidad con SGLang y vLLM facilitan su despliegue en producción. El modelo está publicado en Hugging Face con 350 descargas y sin likes en el momento de la consulta, y su repo ocupa 71,9 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (qwen3_5_moe), 40 capas, atención híbrida lineal + completa, 256 expertos |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 34 shards de ~2 GiB, 67 GiB) |

## Arquitectura y entrenamiento

OriGent-SFT parte de Qwen3.6-35B-A3B, un modelo MoE con 40 capas que combina atención lineal y atención completa, 256 expertos y un vocabulario de 248.320 tokens. El ajuste fino conserva todos los tensores visuales y MTP congelados (352 tensores). El modelo se entrena con 8.444 tareas verificadas de ingeniería de hardware, que se desglosan en 9.664 segmentos: 9.054 segmentos de interacción multi-turno y 610 muestras independientes de resumen de compactación de contexto. Tras la máscara de razonamiento de 8K, el conjunto resultante contiene 436.576 turnos de asistente supervisados, procedentes de 61 repositorios disjuntos de los 23 usados en RL y los 6 de HWE-Bench.

La optimización se realizó durante 3 épocas (906 actualizaciones) con batch global de 32, learning rate coseno de 1e-5 a 1e-6 y 90 pasos de warmup, empaquetando secuencias en una ventana de 256K. Se aplica enmascaramiento de la pérdida de razonamiento a nivel de turno en los turnos de asistente que superan los 8.192 tokens de razonamiento. El modelo emplea etiquetas think para el modo de razonamiento y está diseñado para preservar los bloques de razonamiento entre llamadas a herramientas mediante el campo `reasoning_content`.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo de pensamiento (etiquetas think).
- Agente de código a nivel de repositorio: edición de ficheros, navegación de código y ejecución de tareas de ingeniería de hardware.
- Tool calling y function calling, con parser `qwen3_coder` en SGLang y vLLM.
- Razonamiento multi-paso orientado a agentes, con preservación del razonamiento entre llamadas a herramientas.
- Especialización en RTL, EDA y flujos de ingeniería de hardware.
- Capacidad de compactación de contexto (resumen de contexto para sesiones largas).
- Capacidades de imagen-texto a texto heredadas de la arquitectura base (tensores visuales preservados).
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Agente autónomo de diseño RTL: el modelo puede leer repositorios de hardware, proponer modificaciones en ficheros Verilog/SystemVerilog y ejecutar tareas de síntesis o simulación dentro de un bucle de agente, gracias a su contexto de 262.144 tokens y su entrenamiento específico en HWE-Bench.
- Automatización de flujos EDA: integrado en pipelines de CI/CD para lanzar herramientas de síntesis, place and route o verificación, interpretar los logs y aplicar correcciones sobre el código fuente.
- Asistente de revisión de código de hardware: análisis de pull requests en repositorios RTL, detección de errores de temporización o de reset y propuesta de parches con razonamiento explícito.
- Migración y refactorización de repositorios: uso de la compactación de contexto para resumir sesiones largas y mantener coherencia en tareas que abarcan múltiples ficheros y turnos.
- Generación de testbenches y bancos de pruebas: el modelo puede escribir y ejecutar testbenches a partir de especificaciones, apoyándose en el tool calling para invocar simuladores.
- Investigación en agentes de ingeniería: como checkpoint de inicialización para RL (OriGent-RL) o como base para experimentos de post-entrenamiento con datos de dominio hardware.
- Soporte técnico especializado en EDA: conversaciones multi-turno con contexto largo para diagnosticar errores de herramientas comerciales o abiertas.

## Benchmarks y rendimiento

Evaluación con OpenCode 1.18.22 (ventana de 256K, 64K tokens máximos de salida por turno, presupuesto de 6 horas por tarea, temperature 1.0, top_p 1.0, top_k -1):

| Modelo | HWE-Bench v1.1 (media / 417) | Tareas resueltas por ejecución | Ganancia vs. base |
|---|---:|---|---:|
| Qwen3.6-35B-A3B (base) | 40,8 % (170,0) | 170 | — |
| OriGent-SFT | 66,8 % (278,7) | 272 / 285 / 279 | +26,0 pp |
| OriGent-RL | 74,2 % (309,3) | 311 / 312 / 305 | +33,4 pp |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 67 GiB de pesos, más overhead de KV cache para 262.144 tokens; se recomienda al menos 4 GPU de 80 GB para el contexto completo.
- GPU recomendadas: 4× A100 80 GB o 4× H100 80 GB con tensor parallelism 4 (configuración usada en los ejemplos de SGLang y vLLM).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; requeriría cuantización, no documentada en la model card.
- Opciones de despliegue: SGLang (recomendado para OpenCode) y vLLM, ambos con `--tp 4` y `--context-length 262144`. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HWE-Bench v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OriGent-SFT | 35,95 B (MoE) | 262.144 | 66,8 % | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,95 B (MoE) | no disponible | 40,8 % | Apache 2.0 | Hugging Face |
| OriGent-RL | 35,95 B (MoE) | no disponible | 74,2 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes de ingeniería de hardware) en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado.
- Especialización estrecha: el ajuste está orientado a ingeniería de hardware (RTL, EDA); su rendimiento en dominios generales puede degradarse respecto al base.
- Riesgo de alucinación en código de hardware: como todo modelo generativo, puede producir parches sintácticamente válidos pero funcionalmente incorrectos; se recomienda verificación con simulación y síntesis.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3.6-35B-A3B.
- Dependencia de configuración de agente: los resultados de benchmark dependen de OpenCode 1.18.22, sampling con temperature 1.0 y top_k -1; usar los valores por defecto de `generation_config.json` (top_k 20) puede alterar el rendimiento.
- Contexto: aunque soporta 262.144 tokens, la compactación reserva 73.728 tokens; sesiones muy largas requieren gestión explícita del contexto.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base.
- Sin datos publicados de cuantización: el despliegue en hardware limitado no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/henryen/OriGent-SFT
- Modelo RL: https://huggingface.co/henryen/OriGent-RL
- Dataset SFT: https://huggingface.co/datasets/henryen/OriGent-SFT-Data
- Dataset RL: https://huggingface.co/datasets/henryen/OriGent-RL-Data
- Paper: https://arxiv.org/abs/2611.38637
- Web del proyecto: https://henry-jessie.github.io/origent/
- Repositorio GitHub: https://github.com/Henry-Jessie/origent
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
