# loveisgone/zils-lite-rw1

## Resumen

zils-lite-rw1 es un modelo de decisión ("decision body") de la familia d3-lite, construido como fine-tune del modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario loveisgone y está orientado al pool lite de la subnet 127 de Zils, un entorno de evaluación de agentes de decisión. El modelo no es un asistente conversacional generalista: su pipeline declarado en Hugging Face es `feature-extraction`, y su propósito es producir decisiones o puntuaciones dentro de un sistema mayor.

Técnicamente es un transformer de 852.985.920 parámetros (aproximadamente 0,85 mil millones), derivado de Qwen3.5-0.8B mediante un fine-tune con LoRA sobre las capas de lenguaje, cuyos adaptadores se han fusionado en los pesos finales. El punto de partida fue un "soup" (promedio uniforme de pesos) de dos modelos: newsbang/adjudex-0.8b-v7 y joamCriff123/zils-lite-l1123q.

Su relevancia es acotada pero concreta: ejemplifica el patrón de modelos pequeños especializados en tareas de decisión dentro de subredes descentralizadas, con licencia Apache-2.0 y pesos en safetensors compatibles con transformers. Al tener 0 descargas y 0 likes en el momento de la consulta, es un artefacto recién publicado y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), fine-tune con LoRA fusionado |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Pipeline declarado | feature-extraction |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Etiquetas | decision-model, zils, d3-lite, custom_code, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. Sobre esa base se aplicó un fine-tune con LoRA restringido a las capas de lenguaje, y los adaptadores resultantes se fusionaron en los pesos, de modo que el checkpoint final no requiere cargar adaptadores por separado. El punto de partida no fue el modelo base original, sino un "soup" por promedio uniforme de pesos de dos fine-tunes previos: newsbang/adjudex-0.8b-v7 y joamCriff123/zils-lite-l1123q. Esta técnica de model souping suele usarse para combinar capacidades de varios fine-tunes sin coste de entrenamiento adicional.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propio pipeline de fine-tune y fusión. La model card es mínima y no documenta hiperparámetros, datos ni metodología de evaluación. El tag `custom_code` indica que la carga del modelo requiere código personalizado del repositorio, y `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.

## Capacidades

- Producción de decisiones o puntuaciones dentro de un sistema de decisión (pipeline `feature-extraction`), no generación de texto libre orientada a usuario final.
- Herencia de las capacidades lingüísticas del modelo base Qwen3.5-0.8B, aunque no documentadas ni verificadas para este fine-tune.
- Integración como "decision body" en el pool lite de la subnet 127 de Zils.
- Compatibilidad declarada con endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de agentes en la subnet 127 de Zils: el modelo actúa como cuerpo de decisión del pool lite, recibiendo entradas del entorno y emitiendo la decisión esperada por el protocolo de la subred.
- Componente de adjudicación en pipelines de decisión: al derivar de adjudex-0.8b-v7, puede emplearse en tareas de evaluación o arbitraje dentro de sistemas que requieran un modelo pequeño y de baja latencia.
- Clasificación y extracción de características: con pipeline `feature-extraction`, puede usarse para obtener representaciones o scores sobre entradas estructuradas en lugar de texto generado.
- Prototipado de fine-tunes sobre Qwen3.5-0.8B: sirve como referencia de cómo combinar model souping y LoRA fusionado en un checkpoint de menos de 1 GB de pesos.
- Despliegue en entornos con recursos limitados: con 0,85 mil millones de parámetros cabe en GPU de consumo y en CPU con cuantización, aunque este repositorio no publica versiones cuantizadas.
- Investigación sobre modelos de decisión especializados: permite estudiar el comportamiento de un modelo pequeño entrenado para una tarea acotada frente a un asistente generalista del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), con posible conversión a llama.cpp/Ollama o vLLM si se genera una versión compatible; el tag `custom_code` obliga a usar el código del repositorio para la carga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-rw1 | 0,85 B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Fine-tune de decision, pipeline feature-extraction |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| newsbang/adjudex-0.8b-v7 | ~0,8 B | no disponible | no disponible | Hugging Face | Componente del soup de partida |
| joamCriff123/zils-lite-l1123q | ~0,8 B | no disponible | no disponible | Hugging Face | Componente del soup de partida |

Los tres modelos comparables pertenecen a la misma familia de tamaño y comparten origen; no se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo especializado en decisión: no está diseñado ni validado como asistente conversacional general; su uso fuera del contexto de la subnet 127 de Zils es especulativo.
- Sin datos de evaluación: no hay benchmarks, métricas ni validación comunitaria (0 descargas, 0 likes), por lo que su calidad real es desconocida.
- Riesgo de alucinación y de decisiones erróneas: al ser un modelo pequeño y de propósito específico, la fiabilidad fuera de su distribución de entrenamiento no está garantizada.
- Idiomas y contexto no documentados: no se puede asegurar cobertura multilingüe ni una ventana de contexto concreta.
- Requiere `custom_code`: la carga con transformers necesita el código del repositorio, lo que añade riesgo de mantenimiento y compatibilidad con versiones futuras de la librería.
- Licencia Apache-2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE para atribuciones de modelos upstream; conviene revisarlos antes de redistribuir.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados, por lo que el despliegue eficiente exige conversión propia.
- Fecha de creación futura (2026-12-02): metadato atípico que conviene verificar antes de integrar el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/loveisgone/zils-lite-rw1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Componente del soup: https://huggingface.co/newsbang/adjudex-0.8b-v7
- Componente del soup: https://huggingface.co/joamCriff123/zils-lite-l1123q
