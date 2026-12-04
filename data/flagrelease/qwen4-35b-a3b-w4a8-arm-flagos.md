# FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS

## Resumen

Qwen4-35B-A3B-W4A8-arm-FlagOS es una distribución del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según se deduce del sufijo A3B) publicada por FlagRelease, el brazo de publicación de la plataforma FlagOS. Esta versión está específicamente empaquetada y cuantizada en formato W4A8 (pesos de 4 bits, activaciones de 8 bits) y optimizada para su ejecución sobre procesadores Arm, empleando el stack de software FlagOS en lugar de los stacks propietarios de cada fabricante de aceleradores.

El interés de esta ficha no reside tanto en el modelo base como en el trabajo de portabilidad: FlagOS es un stack de código abierto (compuesto por FlagScale, FlagGems, FlagCX, FlagTree y vllm-plugin-fl) que persigue el lema "desarrolla una vez, ejecuta en cualquier sitio" sobre aceleradores de IA heterogéneos. Esta release demuestra la migración automática de un modelo multimodal y de razonamiento a hardware Arm, con paridad funcional respecto a la pila nativa de Nvidia.

La model card reporta resultados del modelo original sobre la pila Nvidia (Math_500: 90,98; GPQA_Diamond: 82,65; Mmbench_en: 91,8; MmStar: 78,53), mientras que las métricas correspondientes a esta variante Arm-FlagOS figuran como "Evaluating" en el momento de la publicación. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según nomenclatura A3B |
| Parámetros totales | 35.000 millones (deducido del nombre) |
| Parámetros activos | 3.000 millones (deducido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado para FlagOS / vllm-plugin-fl) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los que 3.000 millones se activan por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. La model card no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO; esta información corresponde a la model card del modelo original de Qwen, no incluida en la información proporcionada.

La innovación técnica de esta release es el stack FlagOS: FlagScale orquesta entrenamiento e inferencia sobre Megatron-LM y vLLM; vllm-plugin-fl adapta vLLM al backend multi-chip de FlagOS; FlagGems proporciona una biblioteca de operadores en Triton neutral respecto al backend; FlagTree es un compilador unificado multi-backend; y FlagCX ofrece comunicación entre chips. La cuantización W4A8 reduce la huella de pesos a aproximadamente 4 bits por parámetro, lo que sitúa el modelo en torno a 17-18 GB de pesos, y las activaciones en 8 bits facilitan el uso de kernels enteros en aceleradores Arm.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Razonamiento matemático: el modelo base obtiene 90,98 en Math_500 sobre pila Nvidia.
- Razonamiento científico de nivel experto: 82,65 en GPQA_Diamond sobre pila Nvidia.
- Capacidades multimodales: las métricas Mmbench_en (91,8) y MmStar (78,53) indican soporte de visión e imagen-texto.
- Servicio compatible con la API OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Integración documentada con AnythingLLM para interfaces de chat sobre el modelo servido.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue sobre servidores Arm: el objetivo declarado de esta release es ejecutar un MoE de 35B en aceleradores Arm con el stack FlagOS, útil en entornos donde no se dispone de GPUs Nvidia y se quiere evitar el lock-in de software propietario.
- Razonamiento matemático y científico en producción: con 90,98 en Math_500 y 82,65 en GPQA_Diamond sobre la pila de referencia, el modelo es adecuado para asistentes de análisis técnico, verificación de cálculos y tutoría especializada.
- Procesamiento de documentos con imagen: las métricas de MMBench y MMStar indican que puede extraer información de capturas, diagramas y documentos escaneados, por ejemplo en pipelines de digitalización con validación multimodal.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar directamente a AnythingLLM u otros clientes que hablen el protocolo OpenAI sin adaptadores adicionales.
- Evaluación comparativa de stacks de hardware: FlagEval permite contrastar el rendimiento de la pila FlagOS frente a la nativa Nvidia sobre el mismo modelo, lo que resulta útil para decisiones de compra de infraestructura.
- Inferencia con memoria reducida: la cuantización W4A8 reduce los pesos a unos 17-18 GB, lo que permite servir el modelo en nodos con menos memoria que la requerida por la versión en BF16.
- Investigación en portabilidad de modelos: como ejemplo reproducible de migración automática chip + modelo, sirve de base para replicar el flujo con otros modelos del catálogo de FlagRelease.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Arm-FlagOS |
|---|---|---|
| Math_500 | 90,98 | Evaluating |
| GPQA_Diamond | 82,65 | Evaluating |
| Mmbench_en | 91,8 | Evaluating |
| MmStar | 78,53 | Evaluating |

No se han publicado resultados de benchmarks de la variante Arm-FlagOS en la información disponible; la model card indica "Evaluating" en todas las celdas correspondientes.

## Requisitos de hardware

- VRAM estimada: con cuantización W4A8, los pesos ocupan aproximadamente 17-18 GB (35B × 4 bits); el pico real depende de la longitud de contexto y del tamaño de lote, no disponible.
- Hardware objetivo: procesadores Arm con aceleradores de IA compatibles con el stack FlagOS; la model card no enumera chips concretos.
- GPU de referencia para comparación: la pila nativa se evalúa sobre Nvidia (modelo "-Nvidia-Origin"), pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no confirmado; 17-18 GB de pesos encajan en GPUs con 24 GB (RTX 3090/4090) solo si el runtime y el contexto adicional caben en el margen restante, lo que no está verificado para esta release.
- Despliegue: contenedor FlagOS-Arm con servidor compatible con la API OpenAI; descarga de pesos vía ModelScope; integración con vLLM a través de vllm-plugin-fl.
- Entorno validado: Docker 20.10.12 sobre Ubuntu 22.04 LTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Nvidia-Origin) | 35B | 3B | no disponible | Apache 2.0 | Pila nativa Nvidia; benchmarks de referencia |
| Qwen4-35B-A3B-W4A8-arm-FlagOS | 35B | 3B | no disponible | Apache 2.0 | Esta release; cuantización W4A8 sobre Arm |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa más relevante es contra la variante Nvidia del mismo modelo, cuyos resultados sí están publicados y sirven de línea base para medir la pérdida de precisión introducida por la cuantización W4A8 y el cambio de backend.

## Limitaciones y advertencias

- La variante Arm-FlagOS no tiene benchmarks publicados todavía; no se puede afirmar paridad de rendimiento con la pila Nvidia.
- La cuantización W4A8 puede degradar la precisión en tareas de razonamiento matemático y científico; no se ha cuantificado esa degradación.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada; planificar despliegues con contexto largo sin datos de validación es arriesgado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica de factualidad en la información disponible.
- Sesgos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los componentes del stack FlagOS por separado.
- La release tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado (diciembre de 2026) sin validación comunitaria.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W4A8-arm-FlagOS
- AnythingLLM: https://anythingllm.com/
- Triton (dependencia de FlagGems): https://github.com/openai/triton
- Megatron-LM (dependencia de FlagScale): https://github.com/NVIDIA/Megatron-LM
- vLLM (dependencia de vllm-plugin-fl): https://github.com/vllm-project/vllm
