# Freigus/BerryLM-OS-18B-A3B-exl3-custom

## Resumen

BerryLM-OS-18B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) híbrido desarrollado por rwb-ai, del que esta ficha describe la versión cuantizada publicada por Freigus bajo el identificador `Freigus/BerryLM-OS-18B-A3B-exl3-custom`. El modelo combina atención lineal KDA (Kimi Delta Attention) con atención completa en una proporción 3:1, e incorpora un mecanismo denominado Gated Block AttnRes. Con aproximadamente 18.300 millones de parámetros totales y unos 3.200 millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad y eficiencia computacional en inferencia.

La relevancia de esta publicación concreta reside en que proporciona pesos cuantizados en formato EXL3 (ExLlamaV3) en cuatro niveles de precisión (6,90, 6,69, 4,32 y 1,70 bits por peso), lo que permite desplegar el modelo desde unos 4,4 GB hasta unos 15,5 GB según la variante. Está orientado a generación de texto con soporte de razonamiento explícito mediante etiquetas think, tool calling en formato compatible con Qwen3-Coder y cobertura de ruso e inglés.

El modelo se distribuye con licencia Apache 2.0 y requiere una compilación personalizada de ExLlamaV3, ya que la versión upstream 1.7.2 no incluye soporte nativo para la arquitectura `BerryLMForCausalLM`. Esta dependencia es un factor crítico para cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal KDA y atención completa (3:1) más Gated Block AttnRes |
| Parametros totales | ~18,3 mil millones |
| Parametros activos | ~3,2 mil millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 6,90 bpw, 6,69 bpw, 4,32 bpw y 1,70 bpw (codebook `mul1`, `out_scales=auto`, Hessians de afinidad de routing por experto con `--moe_affinity_eps 0.01`, promoción `-hq` para atención, KDA y expertos compartidos) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), requiere build personalizado de ExLlamaV3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido que intercala capas de atención lineal KDA con capas de atención completa en una proporción 3:1. La atención KDA incorpora una proyección `in_proj_z` a rango completo, y el modelo añade un mecanismo Gated Block AttnRes que actúa como puerta sobre las representaciones intermedias. El componente MoE activa aproximadamente 3,2 mil millones de parámetros de un total de 18,3 mil millones por token procesado, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card de esta publicación se centra exclusivamente en el proceso de cuantización, no en el entrenamiento del modelo base. La innovación técnica destacable es la combinación de atención lineal con atención completa para reducir el coste cuadrático del contexto largo, junto con el esquema de cuantización EXL3 que preserva a 8 bpw las capas de atención, KDA y expertos compartidos mientras comprime los expertos enrutados.

## Capacidades

- Generación de texto en ruso e inglés.
- Razonamiento explícito mediante modo thinking con etiquetas think, activado por defecto y desactivable por petición con `enable_thinking: false`.
- Tool calling y function calling en formato XML compatible con Qwen3-Coder (`<tool_call><function=...><parameter=...>`).
- Razonamiento multi-paso y flujos de agente, gracias al modo thinking y al soporte de herramientas.
- Atención lineal KDA que favorece el procesamiento de secuencias largas con coste reducido.
- Cuantización agresiva hasta 1,70 bpw para despliegue en hardware con VRAM limitada.

## Casos de uso

- Asistente conversacional en ruso: el modelo cubre ruso e inglés de forma nativa y puede gestionar diálogos multi-turno con modo thinking para respuestas que requieran razonamiento, desactivándolo cuando se priorice latencia.
- Agente con herramientas en pipelines de automatización: el formato de tool calling Qwen3-Coder permite integrarlo en orquestadores que esperen XML estructurado para invocar funciones externas, APIs o consultas a bases de datos.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante de 1,70 bpw ocupa unos 4,4 GB, lo que permite ejecutar el modelo en GPUs consumer con 8 GB o más de VRAM mediante ExLlamaV3.
- Servicio de inferencia de alta concurrencia: la variante de 4,32 bpw (~9,9 GB) con solo 3,2 mil millones de parámetros activos ofrece un buen equilibrio entre calidad y throughput para servir múltiples peticiones en una sola GPU de 24 GB.
- Generación de código asistida con razonamiento: el modo thinking y el soporte de tool calling lo hacen adecuado para tareas de completado de código y resolución de problemas que requieran pasos intermedios verificables.
- Experimentación e investigación en arquitecturas híbridas: al ser un MoE con atención lineal KDA, sirve para estudiar el comportamiento de modelos híbridos en tareas de contexto largo y comparar el impacto de distintos niveles de cuantización EXL3 sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,4 GB (1,70 bpw), ~9,9 GB (4,32 bpw), ~15,0 GB (6,69 bpw) y ~15,5 GB (6,90 bpw), excluyendo overhead de contexto y caché KV.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes de 4,32 bpw y superiores con margen; A100 o H100 para servir las variantes de mayor precisión con contexto largo y concurrencia.
- Cabe en GPU consumer: sí, la variante de 1,70 bpw en GPUs de 8 GB o más; la de 4,32 bpw en GPUs de 12-16 GB o más.
- Opciones de despliegue: ExLlamaV3 con build personalizado que incluya `BerryLMForCausalLM`; TabbyAPI como servidor compatible con el formato de tool calling y el modo thinking. No hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BerryLM-OS-18B-A3B (esta versión EXL3) | ~18,3B / ~3,2B | no disponible | Apache 2.0 | EXL3 | Requiere ExLlamaV3 personalizado; ruso e inglés |
| rwb-ai/BerryLM-OS (base) | ~18,3B / ~3,2B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Requiere una compilación personalizada de ExLlamaV3; la versión upstream 1.7.2 no soporta `BerryLMForCausalLM`, lo que complica el despliegue y la reproducibilidad en producción.
- Solo se declaran ruso e inglés como idiomas soportados; el rendimiento en castellano u otros idiomas no está verificado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a modelos comparables.
- La cuantización a 1,70 bpw degrada previsiblemente la calidad; la model card no documenta la pérdida respecto a los pesos originales.
- Riesgo de alucinación inherente a los modelos generativos, agravado en modo thinking si no se valida la salida.
- No se dispone de información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork de ExLlamaV3 debe evaluarse para cumplimiento y mantenimiento a largo plazo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freigus/BerryLM-OS-18B-A3B-exl3-custom
- Modelo base: https://huggingface.co/rwb-ai/BerryLM-OS
