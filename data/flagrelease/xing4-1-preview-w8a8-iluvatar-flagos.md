# FlagRelease/Xing4.1-Preview-W8A8-iluvatar-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por FlagRelease dentro de la familia Xingchen Semantic Large Model, orientado a programación de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parámetros totales, de los que activa aproximadamente 17.000 millones por token, y soporta de forma nativa una ventana de contexto de 1 millón de tokens. Esta ficha concreta corresponde a la adaptación W8A8 cuantizada a 8 bits para el stack FlagOS sobre hardware Iluvatar, lo que permite desplegar el modelo en GPUs nacionales chinas a través de vLLM con plugins específicos.

La arquitectura emplea MLA (Multi-head Latent Attention) para la representación comprimida del KV cache y DSA (atención dispersa) para reducir el coste computacional en contextos largos. El backbone es un transformer de 45 capas, de las cuales 42 son capas MoE, con 256 expertos enrutados y 1 experto compartido, seleccionando 8 expertos por token. El modelo está pensado para flujos de trabajo ofimáticos multi-paso, investigación profunda, generación de código y escenarios empresariales con alta densidad documental.

La relevancia actual de esta variante radica en su carácter de adaptación a un stack de cómputo no-NVIDIA (Iluvatar BI-V150), con validación de consistencia frente al stack nativo. Es un caso de interés para quienes necesitan desplegar modelos de gran escala en infraestructura alternativa o estudiar el rendimiento de cuantizaciones W8A8 sobre aceleradores no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y DSA (sparse attention), 45 capas (42 MoE) |
| Parametros totales | 286.548.019.456 (285B) |
| Parametros activos | ~17B por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | W8A8 (8 bits en pesos y activaciones), formato compressed-tensors |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46 shards, 275 GiB / 294.8 GB), custom_code |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de 45 capas, 42 de ellas con capas MoE. Cada token activa 8 de los 256 expertos enrutados más 1 experto compartido, lo que da lugar a los ~17B parámetros activos sobre un total de 285B. La atención utiliza MLA (Multi-head Latent Attention) para comprimir la representación del KV cache y DSA (atención dispersa) para reducir el coste en secuencias largas, lo que resulta coherente con la ventana de 1M tokens. El tipo de modelo declarado en la configuración es `deepseek_v32`, indicativo de que la implementación reutiliza la familia de kernels y convenciones de DeepSeek V3.2.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que la serie Xing 4 se entrenó íntegramente en plataformas de cómputo domésticas (chinas). Esta variante FlagOS añade una capa de adaptación de inferencia sobre el stack FlagGems y vllm-plugin-FL, con validación de consistencia frente al stack nativo NVIDIA en benchmarks públicos.

## Capacidades

- Generación de texto y razonamiento de propósito general en chino e inglés.
- Razonamiento matemático y resolución de problemas (evaluado en Math-500 y GPQA Diamond).
- Generación y comprensión de código, orientada a tareas de programación de agentes.
- Soporte de tool calling / function calling.
- Soporte de salida estructurada (structured output).
- Modo de razonamiento conmutables (thinking mode switching).
- Capacidad de razonamiento multi-paso para flujos de agentes y tareas de horizonte largo.
- Contexto largo de 1M tokens para escenarios con documentación extensa.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Automatización de flujos ofimáticos multi-paso: el modelo puede encadenar llamadas a herramientas y mantener estado a lo largo de tareas administrativas complejas, apoyándose en su soporte de tool calling y su ventana de 1M tokens.
- Investigación profunda (deep research): agregación y síntesis de grandes volúmenes de documentos en una sola pasada de contexto, adecuado por la ventana de 1M tokens y el modo de razonamiento conmutable.
- Generación de código en pipelines de agentes: integrable mediante tool calling y salida estructurada para tareas de refactorización, generación de tests o corrección automática.
- Procesamiento de documentación empresarial densa: análisis de contratos, informes o expedientes largos donde el contexto extendido evita la fragmentación en trozos.
- Asistencia en atención al cliente multi-turno: conversaciones largas con historial extenso y necesidad de invocar APIs internas vía function calling.
- Despliegue en infraestructura no-NVIDIA: esta variante W8A8 para Iluvatar permite ejecutar el modelo en clústeres de GPUs BI-V150 de 32 GB, relevante para organizaciones con stack de cómputo alternativo.
- Evaluación y benchmarking de cuantización W8A8: útil para estudiar la degradación de precisión frente al modelo original en tareas de matemáticas y razonamiento.

## Benchmarks y rendimiento

| Metrica | Xing4.1-Nvidia-Origin | Xing4.1-Iluvatar-FlagOS |
|---|---|---|
| Math-500 | 94.19 | 92.80 |
| GPQA_Diamond | 89.58 | En evaluacion |

Los datos disponibles solo cubren Math-500 y GPQA Diamond. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo pesa 294.8 GB (275 GiB) en 46 shards; el despliegue de referencia usa 16 GPUs Iluvatar BI-V150 de 32 GB (512 GB de VRAM agregada en un solo nodo).
- GPU recomendadas: Iluvatar BI-V150 (32 GB) en configuración de 16 unidades; el stack nativo de referencia es NVIDIA (modelo original), aunque no se detallan las GPU NVIDIA concretas.
- No cabe en GPU de consumo: el tamaño de pesos (275 GiB) y los requisitos de memoria host (≥512 GB) lo excluyen de tarjetas consumer.
- Memoria host: ≥512 GB. Disco: ≥300 GB para pesos.
- Opciones de despliegue: vLLM 0.32.0 con vllm-plugin-FL 0.5.0-dev, FlagGems 5.3.4, imagen Docker FlagOS-Iluvatar; modo eager (por defecto) o modo graph (PIECEWISE, cap=8).
- Concurrencia: MAX_NUM_SEQS por defecto 4; se documenta un problema de concurrencia reproducido a conc=8 que se resuelve a conc=4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.1-Preview (esta ficha) | 285B | ~17B | 1M | Apache 2.0 | Hugging Face / ModelScope |
| DeepSeek V3.2 (referencia de arquitectura) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos suficientes de modelos comparables para una comparativa cuantitativa fiable. El modelo declara compatibilidad de configuración con la familia `deepseek_v32`, lo que sugiere proximidad técnica con DeepSeek V3.2, pero no se aportan cifras de ese modelo en la documentación disponible.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización W8A8 introduce una degradación medible: Math-500 baja de 94.19 a 92.80 frente al stack nativo.
- Problema de concurrencia reproducido a conc=8 en ambos stacks (CI y release); se recomienda operar a conc=4.
- Requiere hardware específico (Iluvatar BI-V150) y versiones de driver CoreX 4.5.0 con hashes concretos; el userland de CoreX debe montarse por bind-mount.
- El directorio de trabajo debe mantenerse fuera de `/workspace` para evitar que `vllm` se resuelva como namespace package.
- Licencia Apache 2.0 permite uso comercial, pero la adaptación FlagOS depende de componentes (vllm-plugin-FL, FlagGems) cuyas licencias conviene verificar por separado.
- GPQA Diamond aún no está evaluado en la variante Iluvatar en el momento de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-iluvatar-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-iluvatar-FlagOS`
- Imagen Docker FlagOS-Iluvatar: `harbor.baai.ac.cn/flagrelease-public/hy4-flash-iluvatar-bi-v150-gems5.3.4-pluginfl-27cc489-vllm0.32.0-corex4.5.0:xing4.1-285b-iluvatar-20261120-graph`
- Repositorio del plugin: `flagos-day/vllm-plugin-FL` (rama `xing4.1-285b-iluvatar`)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
