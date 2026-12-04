# manateelazycat/LingSante-3.1-air-VL-MTP-Overlay

## Resumen

LingSante-3.1-air-VL-MTP-Overlay es un parche de pesos publicado por el usuario manateelazycat que añade una cabeza de decodificación especulativa MTP (multi-token prediction) a un modelo base de visión-lenguaje ya cuantizado. El overlay no es un modelo completo: son tres ficheros (un shard safetensors de 1,56 GiB, un índice y un `config.json`) que se superponen sobre `inclusionAI/LingSante-3.1-air-VL-MXFP4` para habilitar la predicción de varios tokens por paso en inferencia con vLLM.

La operación es un injerto entre generaciones: los pesos de la capa 42 (la cabeza MTP) se extraen de `inclusionAI/Ling-3.2-air` y se trasplantan sobre la arquitectura `BailingMoeV3` de 42 capas del modelo base, sin reentrenamiento alguno. Ambos modelos comparten la misma familia arquitectónica y licencias compatibles (Apache/MIT), lo que hace viable el trasplante. El resultado es un modelo que conserva las capacidades del base y añade decodificación especulativa MTP con dos tokens de borrador por paso.

El interés práctico es acotado pero específico: permite acelerar inferencia en hardware con memoria limitada, en particular en placas Jetson Thor (de ahí la etiqueta `jetson-thor`), combinando cuantización MXFP4 en los expertos enrutados con FP8 por bloques y BF16 en los pesos densos y compartidos. El repo es pequeño (1,7 GB) y tiene un uso muy residual en la comunidad (11 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (MoE con atención, 42 capas) + cabeza MTP en layers.42 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados en la capa MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Block-FP8 y BF16 (pesos densos y compartidos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El overlay no entrena nada: es una operación de trasplante de pesos entre dos checkpoints de la misma familia. El modelo base `LingSante-3.1-air-VL-MXFP4` es un MoE de visión-lenguaje con arquitectura `BailingMoeV3` de 42 capas, cuantizado en MXFP4 para los expertos y en Block-FP8/BF16 para el resto. Sobre esa base se añade una capa 42 que actúa como cabeza de predicción multi-token (MTP), con 512 expertos enrutados en MXFP4 y pesos densos/compartidos en FP8 por bloques y BF16.

El `config.json` del overlay activa `num_nextn_predict_layers: 1` y añade `eh_proj` a `modules_to_not_convert`, de modo que esa proyección no se cuantiza y se mantiene en precisión completa para la decodificación especulativa. La innovación es la reutilización cruzada de generaciones: se toma la cabeza MTP de `Ling-3.2-air` y se injerta en un modelo 3.1 sin reentrenamiento, algo posible porque ambas comparten la misma arquitectura de 42 capas y licencias compatibles. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que el overlay no entrena.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `LingSante-3.1-air-VL` (capacidades concretas no documentadas en la información disponible).
- Procesamiento de visión-lenguaje: el modelo base es VL, por lo que se heredan las capacidades multimodales del mismo.
- Decodificación especulativa MTP: predice varios tokens por paso para acelerar la inferencia, configurable con `num_speculative_tokens` (el autor recomienda 2).
- Compatibilidad con vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Aceleración de inferencia en Jetson Thor: el overlay está pensado para placas con memoria unificada limitada; la combinación MXFP4 + MTP permite servir el modelo base VL con menor latencia y menor huella de memoria, aprovechando la etiqueta `jetson-thor` del repo.
- Despliegue en vLLM con decodificación especulativa: se superponen los tres ficheros sobre el directorio del modelo base y se arranca vLLM con la configuración MTP indicada, obteniendo varios tokens por paso sin cambiar el resto del pipeline.
- Prototipado de asistentes multimodales en hardware de borde: al ser un modelo VL cuantizado en 4 bits para expertos, encaja en escenarios de visión por computador con lenguaje natural donde el presupuesto de VRAM es ajustado.
- Investigación en decodificación especulativa: el overlay sirve como caso de estudio de trasplante de cabezas MTP entre generaciones de modelos sin reentrenamiento, útil para experimentar con `num_speculative_tokens` y medir ganancias de throughput.
- Evaluación de cuantizaciones mixtas: permite comparar el rendimiento de MXFP4 en expertos frente a FP8/BF16 en pesos densos en una misma arquitectura MoE, con la cabeza MTP como variable adicional.
- Integración en pipelines de CI/CD para servir modelos VL: al requerir solo tres ficheros adicionales y `trust_remote_code`, se puede versionar y desplegar como capa de overlay sobre una imagen base del modelo, simplificando la gestión de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,7 GB y el shard del overlay 1,56 GiB, pero el modelo base completo requiere memoria adicional no documentada.
- GPU recomendadas: no disponible; el repo está etiquetado para `jetson-thor`, lo que sugiere despliegue en esa plataforma.
- ¿Cabe en GPU de consumo? no disponible; la cuantización MXFP4 de los expertos sugiere que el objetivo es memoria reducida, pero no se especifica el tamaño total del modelo base.
- Opciones de despliegue: vLLM con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`; requiere `trust_remote_code` por el `custom_code` de la arquitectura `bailing_moe_v3_vl`.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa MTP con 2 tokens de borrador debería reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-MTP-Overlay | no disponible | no disponible | MIT | Hugging Face (11 descargas) | Overlay MTP sobre base VL MXFP4 |
| inclusionAI/LingSante-3.1-air-VL-MXFP4 | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin cabeza MTP |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | no disponible | Hugging Face | Fuente de la capa MTP trasplantada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere superponerse sobre `inclusionAI/LingSante-3.1-air-VL-MXFP4`; por sí solo no es servible.
- El trasplante de la cabeza MTP entre generaciones (3.1 vs 3.2) no está validado con benchmarks publicados; la calidad de la decodificación especulativa puede degradarse respecto al modelo original.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura `bailing_moe_v3_vl`, lo que implica ejecutar código del autor del repo.
- Licencia MIT declarada, pero las licencias del modelo base y de la fuente de la capa MTP deben verificarse por separado para uso comercial.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base.
- Repo con muy poca adopción (11 descargas, 0 likes) y sin pipeline declarado; no hay garantía de mantenimiento.
- Compatibilidad limitada a vLLM con configuración MTP concreta; otros motores (llama.cpp, Ollama, TGI) no están documentados.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/manateelazycat/LingSante-3.1-air-VL-MTP-Overlay
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL-MXFP4
- Fuente de la capa MTP: https://huggingface.co/inclusionAI/Ling-3.2-air
- Documentación de decodificación especulativa en vLLM: no disponible en la información proporcionada.
