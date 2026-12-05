# LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17 es una conversión comunitaria publicada por LTM-Lab sobre el checkpoint Nemotron 3.5 Super VL de NVIDIA, un modelo visión-lenguaje de arquitectura híbrida que combina atención, bloques Mamba2 y capas de mezcla de expertos (MoE). La novedad de esta versión V17 no está en los pesos, que son idénticos a los de la release V16 (88 ficheros safetensors, 75.010.188.240 bytes verificados por SHA-256), sino en el código añadido: una capa de memoria episódica sin entrenamiento que almacena las claves y valores de atención junto con los factores de bajo rango del estado recurrente de Mamba2 en un banco de eventos consultable.

El modelo resuelve el problema de la memoria entre sesiones en asistentes conversacionales de contexto largo: en lugar de depender exclusivamente de la ventana de contexto, el prompt puede "votar" por eventos previos y recuperar sus KV y estados recurrentes para reintegrarlos en la generación. Además incorpora un modo de consolidación en reposo (sleep) que revisa observaciones y relaciones candidatas, un sistema de procedimientos verificados que pueden reaplicarse sobre nuevos sujetos, y un endpoint de previsión temporal que estima la distribución del siguiente estado y cuantiles de tiempo de espera.

La relevancia práctica es doble: por un lado ofrece un camino de despliegue de un modelo de 120B con cuantización NVFP4 en una sola GPU Blackwell de 96 GB mediante SGLang parcheado; por otro, introduce primitivas de memoria persistente y razonamiento temporal que van más allá del patrón habitual de RAG. El número de parámetros reportado en safetensors es de 65.769.840.138, inferior a los 120B nominales del nombre comercial, lo que refleja el empaquetado cuantizado y la contabilidad real de tensores del checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: 8 capas de atención (2 cabezas KV), 40 bloques Mamba2 y 40 bloques MoE intercalados; clase `NemotronHV17ForConditionalGeneration` |
| Parámetros totales | 65.769.840.138 (según safetensors); 120B nominales en el nombre del modelo |
| Parámetros activos | 12B (A12B, según nomenclatura del checkpoint) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio SGLang) |
| Tipos de cuantización | NVFP4 (ModelOpt mixed, 8-bit reportado en tags); caché KV en FP8 E4M3; estados Mamba en BF16; formatos de admisión y archivado de memoria en FP8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (88 ficheros), transformers con `trust_remote_code` |

## Arquitectura y entrenamiento

El backbone lingüístico sigue el diseño Nemotron-H: ocho capas de atención con dos cabezas KV que se intercalan con cuarenta bloques Mamba2 (modelo de espacio de estados) y cuarenta bloques de mezcla de expertos. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de recuperación exacta que proporcionan las capas atencionales. El componente visual y el procesador multimodal se heredan del checkpoint original de NVIDIA; la model card no detalla la composición del dataset de entrenamiento ni el número de tokens vistos, por lo que esos datos deben considerarse no disponibles en esta ficha.

La innovación de la V17 es la memoria episódica sin entrenamiento adicional. Durante la lectura de texto, el sistema guarda las claves y valores de las capas de atención y los factores de bajo rango del estado recurrente de Mamba2 en un banco de eventos. Cuando un prompt nuevo vota por un evento, los KV seleccionados entran en la atención y los factores reinstauran el estado recurrente. El checkpoint fija `recall_while_decoding=false`, de modo que la selección de recuerdo depende del prompt y no de la decodificación. El modo sleep revisa observaciones y relaciones posibles durante el tiempo de inactividad, registrando correcciones con su campo y ocurrencias de soporte. Los procedimientos verificados sobre relaciones confirmadas pueden ejecutarse sobre otro sujeto devolviendo las ocurrencias fuente de cada paso, y las lecturas cualificadas por tiempo aplican correcciones en su fecha efectiva.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, con soporte de imagen, vídeo (grupos de fotogramas) y audio mediante una torre Parakeet en las pruebas del adaptador.
- Memoria episódica entre peticiones: recuperación de KV de atención y estados Mamba2 desde un banco de eventos persistente en volumen.
- Consolidación en reposo: revisión de observaciones y relaciones durante la inactividad, con registro de correcciones versionadas.
- Procedimientos reutilizables: secuencias verificadas de campos de relación aplicables a nuevos sujetos, con trazabilidad de las ocurrencias fuente.
- Previsión temporal: endpoint `/v17/memory/forecast` que devuelve distribución estimada del siguiente estado, cuantiles de tiempo de espera restante y evidencia asociada.
- Soporte de tool calling y function calling: el ejemplo de servicio configura `--tool-call-parser qwen3_coder`.
- Razonamiento multi-paso: parser de razonamiento `nemotron_3` en el motor de servicio.
- Decodificación especulativa: EAGLE con top-k 1, 3 pasos y 4 tokens borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con memoria entre sesiones: el banco de eventos permite recuperar el estado de conversaciones anteriores sin reinyectar todo el historial en el prompt, lo que resulta adecuado para atención al cliente recurrente donde el coste de contexto es el cuello de botella.
- Análisis de documentos largos con seguimiento temporal: con 262.144 tokens de contexto y lecturas cualificadas por fecha, el modelo puede responder consultas del tipo "¿qué estado tenía este contrato en marzo?" aplicando correcciones en su fecha efectiva.
- Automatización de flujos con relaciones verificadas: los procedimientos validados sobre relaciones confirmadas pueden reaplicarse a nuevos sujetos (otro dispositivo, otra persona), lo que encaja en pipelines de incorporación de clientes o inventario donde la secuencia de pasos es estable pero los sujetos cambian.
- Monitorización y previsión de eventos: el endpoint de forecast devuelve cuantiles de tiempo de espera y evidencia, útil para sistemas de alerta temprana o planificación de mantenimiento sobre series de eventos etiquetados.
- Procesamiento multimodal de vídeo y audio: las pruebas del adaptador cubren imagen, grupos de fotogramas de vídeo y audio con torre Parakeet, lo que habilita la transcripción y descripción conjunta en un solo modelo.
- Agentes con tool calling en producción: el parser `qwen3_coder` y el parser de razonamiento `nemotron_3` permiten integrar el modelo en orquestadores de agentes que necesitan invocar funciones externas y encadenar pasos.
- Despliegue aislado por tenant: el volumen `/memory` puede separarse por usuario o inquilino, de modo que cada cliente mantiene un historial episódico independiente en la misma instancia de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comprobaciones de integridad y de carga:

| Comprobación | Resultado y alcance |
|---|---|
| Checkpoint 120B publicado | Configuración V17 cargada con HF AutoConfig; tamaño y SHA-256 verificados en los 88 ficheros frente a la release pública anterior |
| Adaptador HF Nemotron-H V17 | Forward reales en CPU con pesos diminutos sobre una imagen, dos grupos de fotogramas de vídeo y un fixture de audio con torre Parakeet pequeña; el banco se reabrió en las pruebas |

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial apunta a una GPU Blackwell de 96 GB con `--mem-fraction-static 0.90` y `--max-total-tokens 1016382`, suficiente para el checkpoint NVFP4 de 75 GB de repo más caché KV en FP8.
- GPU recomendadas: Blackwell de 96 GB (perfil single-GPU documentado); no se documenta despliegue multi-GPU, aunque `--tp-size` es configurable.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB por el tamaño del checkpoint cuantizado; no se documenta una variante GGUF.
- Opciones de despliegue: SGLang con la imagen parcheada `lovewin10/sglang-v17` (Docker Hub) y backend de atención FlashInfer; Transformers 5.19.0 para carga de configuración y clases, aunque el despliegue completo con memoria entre peticiones requiere la ruta SGLang.
- Latencia y throughput: no disponibles. El ejemplo limita `--max-running-requests 2`, `--cuda-graph-max-bs-decode 2` y `--chunked-prefill-size 1024`, lo que sugiere un perfil de baja concurrencia orientado a latencia y no a throughput agregado.
- Variables de entorno relevantes: `SGLANG_V17_MEMORY=0` desactiva la memoria, `SGLANG_V17_SLEEP_AFTER` fija el tiempo de inactividad antes del replay (600 segundos por defecto) y `SGLANG_V17_TRACE=1` registra las decisiones de recuerdo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17 (este) | 65,8B reales / 120B nominales, 12B activos | 262.144 | OpenMDW 1.1 | Hugging Face, SGLang parcheado | Memoria episódica y previsión temporal añadidas |
| Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16 (base) | mismos pesos | no disponible | OpenMDW 1.1 | Hugging Face | Sin capa de memoria V17; sirve de referencia de pesos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia es OpenMDW 1.1, etiquetada como "other" en Hugging Face; conviene revisar los términos completos antes de uso comercial, especialmente las cláusulas de atribución y las restricciones sobre el modelo base de NVIDIA.
- El modelo requiere `trust_remote_code=True` y código Python propio (`configuration_nemotron_h_v17.py`, `modeling_nemotron_h_v17.py`), lo que implica auditar el código antes de ejecutarlo en producción.
- El despliegue completo con memoria entre peticiones depende de una imagen Docker de un tercero (`lovewin10/sglang-v17`), no de una release oficial de SGLang; esto introduce riesgo de mantenimiento y de parcheo de seguridad.
- El banco de memoria almacena observaciones de chat y respuestas del asistente en un volumen persistente; sin aislamiento por tenant puede filtrar historial entre usuarios. La model card recomienda un volumen separado por usuario o inquilino.
- `recall_while_decoding=false` implica que la selección de recuerdo depende exclusivamente del prompt; prompts ambiguos pueden recuperar eventos irrelevantes y degradar la respuesta.
- Las previsiones temporales se mantienen separadas de los hechos observados, pero siguen siendo estimaciones: no deben tratarse como datos verificados sin contraste con el ledger de observaciones.
- El número de parámetros reales (65,8B) difiere del nominal (120B), lo que puede llevar a estimaciones erróneas de VRAM si se planifica solo con el nombre comercial.
- No hay datos publicados de benchmarks, sesgos, composición del dataset ni cobertura idiomática; la evaluación de calidad queda enteramente en manos del desplegador.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia del modelo base de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17
- Checkpoint base V16: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v16/tree/9159e573b0f56e9eeb1b242aa5af54f22fc94ead
- Configuración V17: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17/blob/main/configuration_nemotron_h_v17.py
- Implementación del modelo: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17/blob/main/modeling_nemotron_h_v17.py
- Imagen SGLang parcheada: https://hub.docker.com/r/lovewin10/sglang-v17
- Receta de construcción: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v17/tree/main/sglang-v17-patch
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
