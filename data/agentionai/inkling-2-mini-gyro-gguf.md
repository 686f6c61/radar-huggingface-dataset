# agentionai/Inkling-2-Mini-Gyro-GGUF

## Resumen

Inkling-2-Mini Gyro es una cuantización en formato GGUF del modelo base Inkling-2-Mini, desarrollado originalmente por Thinking Machines y cuantizado por el usuario agentionai. Se trata de un modelo de mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos por token, distribuidos en 128 expertos con 8 activos por token. El objetivo de esta publicación es ofrecer una versión comprimida que quepa íntegramente en memoria de GPU de consumo, manteniendo una fidelidad al modelo original superior a las cuantizaciones de referencia de Unsloth del mismo tamaño.

La aportación principal de esta ficha es la metodología de cuantización propia de AgentionAI, denominada Gyro, que según sus mediciones reduce la divergencia KL respecto al modelo original entre un 3% y un 26% en distintos tipos de texto (texto retenido, código, llamadas a herramientas y web) en comparación con las cuantizaciones UD-IQ1_S y UD-IQ2_XXS de Unsloth, con archivos de tamaño similar o ligeramente inferior. Se distribuyen dos variantes Gyro (S y M) más un archivo "AP" compatible con llama.cpp estándar, todas por debajo de 16 GB de VRAM con contexto completo de 131.000 tokens y caché KV en q8_0.

El modelo es relevante para desarrolladores que necesitan ejecutar un MoE de 26B en una única GPU de consumo manteniendo el contexto largo completo y un comportamiento fiable en tareas de agente y tool calling. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 128 expertos, 8 activos por token |
| Parámetros totales | 26.070.385.152 (26,4B) |
| Parámetros activos | 3,4B por token |
| Longitud de contexto | 131.000 tokens (131k) |
| Tipos de cuantización | Gyro-S (7,73 GB), Gyro-M (8,44 GB), AP (8,49 GB); AP-Q3_K_XL (13,63 GB) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con 128 expertos y 8 activos por token, lo que resulta en 26,4B parámetros totales y 3,4B activos. Esta configuración permite un coste computacional por token propio de un modelo de ~3,4B mientras se preserva la capacidad representacional de un modelo de 26B. El contexto máximo es de 131.000 tokens.

Esta publicación no documenta los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esa información no está disponible en la información proporcionada. La innovación técnica destacable de esta ficha es el método de cuantización Gyro de AgentionAI, que según sus mediciones minimiza la divergencia KL respecto al modelo original en cuatro dominios de texto distintos, con especial énfasis en tool calls (reducción del 21-26% de deriva frente a Unsloth). La versión v1.2 está específicamente optimizada para sesiones de agente, con una reducción de deriva del 13-18% respecto a v1.1 en sesiones de agente retenidas.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y trabajo en sesiones de agente: la v1.2 está optimizada para este uso, con un test de agente propio donde Gyro-S supera 43 de 44 ejecuciones y Gyro-M 42 de 44.
- Tool calling / function calling: es el dominio donde la cuantización Gyro muestra mayor ventaja frente a Unsloth (deriva 21-26% menor).
- Generación de código: deriva de 0,0310 (Gyro-S) y 0,0252 (Gyro-M) en el conjunto de código, los valores más bajos de todas las categorías medidas.
- Contexto largo de 131k tokens, aprovechable en su totalidad en GPU con caché KV q8_0.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo puede integrarse en pipelines tipo Marshall (agente de código de AgentionAI) para tareas de edición multi-archivo, ya que su deriva en código es la más baja de las cuatro categorías y soporta tool calling con alta fidelidad.
- Automatización de atención al cliente con contexto largo: los 131k tokens de ventana permiten mantener historiales de conversación extensos y documentación de producto en el mismo contexto, con el modelo corriendo íntegramente en una GPU de consumo.
- Ejecución local en estaciones de trabajo con GPU única: Gyro-S ocupa 14,30 GB de VRAM con contexto completo, por lo que cabe en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB, A4000) sin offloading a CPU.
- Pipelines de CI/CD con tool calling: el modelo puede invocar funciones de build, test y despliegue con una tasa de deriva en tool calls de 0,0501 (Gyro-S) o 0,0419 (Gyro-M), adecuada para automatizaciones donde la fiabilidad del formato de llamada es crítica.
- Procesamiento de documentación técnica y web: con deriva de 0,0886 (Gyro-S) y 0,0706 (Gyro-M) en texto web, es apto para resumen y extracción sobre páginas y manuales extensos dentro del contexto de 131k.
- Despliegue en entornos con restricciones de memoria: el archivo AP de 8,49 GB funciona en llama.cpp estándar (sin fork), lo que simplifica la integración en infraestructuras existentes que no admiten builds personalizados.
- Prototipado e investigación con presupuesto de hardware limitado: al ser Apache 2.0 y caber en una GPU de consumo, permite experimentar con un MoE de 26B sin acceso a clústeres.

## Benchmarks y rendimiento

Los datos disponibles son métricas de divergencia KL respecto al modelo original (menor es mejor) y resultados del test de agente propio de AgentionAI, no benchmarks estándar tipo MMLU o HumanEval.

| Cuantización | Archivo | Texto retenido | Código | Tool calls | Web |
|---|---:|---:|---:|---:|---:|
| Gyro-S | 7,73 GB | 0,0874 | 0,0310 | 0,0501 | 0,0886 |
| Unsloth UD-IQ1_S | 7,76 GB | 0,1075 | 0,0393 | 0,0681 | 0,0936 |
| Gyro-M | 8,44 GB | 0,0717 | 0,0252 | 0,0419 | 0,0706 |
| AP (llama.cpp estándar) | 8,49 GB | 0,0840 | 0,0287 | 0,0478 | 0,0823 |
| Unsloth UD-IQ2_XXS | 8,49 GB | 0,085 (aprox.) | 0,030 (aprox.) | 0,056 (aprox.) | 0,073 (aprox.) |

Resultados del test de agente (44 ejecuciones): Gyro-S 43/44, Gyro-M 42/44, Unsloth UD-IQ2_XXS 42/44. En 11 tareas retenidas (22 ejecuciones): Gyro-S 21/22 (v1.1: 20), Gyro-M 20/22 (v1.1: 20).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada con contexto completo de 131k y caché KV q8_0: Gyro-S 14,30 GB en uso; Gyro-M 15,01 GB; AP 15,05 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4060 Ti 16 GB, A4000 (16 GB), A5000 (24 GB), A100/H100 para despliegues multiusuario.
- Cabe en GPU de consumo: sí, en cualquier GPU con 16 GB o más de VRAM para las tres variantes; con 24 GB hay margen para caché KV mayor o contexto adicional.
- Opciones de despliegue: llama.cpp (el archivo AP funciona en la versión estándar sin fork; Gyro requiere el build de AgentionAI), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. No se confirma soporte de vLLM o TGI para estos archivos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini Gyro-S | 26,4B | 3,4B | 131k | Apache 2.0 | GGUF, 7,73 GB | Menor deriva que UD-IQ1_S |
| Inkling-2-Mini Gyro-M | 26,4B | 3,4B | 131k | Apache 2.0 | GGUF, 8,44 GB | Menor deriva que UD-IQ2_XXS |
| Unsloth UD-IQ1_S | 26,4B | 3,4B | 131k | Apache 2.0 | GGUF, 7,76 GB | Referencia de comparación |
| Unsloth UD-IQ2_XXS | 26,4B | 3,4B | 131k | Apache 2.0 | GGUF, 8,49 GB | Referencia de comparación |

La comparativa se limita a las cuantizaciones del mismo modelo base documentadas en la información proporcionada. No se dispone de datos de modelos alternativos de otros autores para comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Las cuantizaciones de 1-2 bits por peso (Gyro-S y Gyro-M) introducen degradación medible respecto al modelo original; la deriva KL es de 0,05-0,09 según dominio, lo que puede manifestarse en respuestas menos precisas en tareas de razonamiento complejo.
- El archivo Gyro requiere un build específico de llama.cpp de AgentionAI; solo el archivo AP funciona en llama.cpp estándar, lo que condiciona la portabilidad.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se documentan mitigaciones específicas en esta ficha.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar calidad fuera del inglés (idioma presumible del entrenamiento, no confirmado).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original (thinkingmachines/Inkling-2-Mini) antes de un despliegue comercial.
- Los resultados de fidelidad (deriva KL) son mediciones del propio autor de la cuantización y no han sido verificados de forma independiente.
- El contexto de 131k en GPU con 16 GB de VRAM deja poco margen para otras aplicaciones simultáneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Inkling-2-Mini-Gyro-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio AP (llama.cpp estándar): https://huggingface.co/agentionai/Inkling-2-Mini-AP-GGUF
- Cuantizaciones Unsloth de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Web de AgentionAI: https://www.agention.ai/
- Agente de código Marshall: https://marshall.agention.ai
- Gyro para Qwen3.8-Flash-Next: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Fieldwork Ledger: https://www.fieldworkledger.com
