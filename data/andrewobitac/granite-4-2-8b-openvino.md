# andrewobitac/granite-4.2-8b-openvino

## Resumen

`andrewobitac/granite-4.2-8b-openvino` es una conversión al formato OpenVINO del modelo `ibm-granite/granite-4.2-8b` de IBM, realizada por el usuario andrewobitac mediante `optimum-intel` y el espacio de exportación `openvino-export`. No se trata de un modelo nuevo: mantiene la arquitectura, los pesos y la licencia Apache 2.0 del modelo base de IBM, pero empaqueta los pesos en grafos OpenVINO para inferencia optimizada en hardware Intel (CPU, iGPU y NPU).

El modelo base pertenece a la familia Granite 4.2 de IBM, orientada a generación de texto conversacional con soporte de razonamiento en modo *thinking* (etiquetado mediante etiquetas think), *tool calling* y multilingüismo en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino). Con 8.000 millones de parámetros, es un modelo de tamaño medio diseñado para despliegues de producción en infraestructura moderada.

Su relevancia radica en que permite ejecutar Granite 4.2 8B sobre aceleradores Intel sin GPU dedicada, algo útil para despliegues en servidores con CPU Xeon, portátiles con iGPU Arc o equipos con NPU integrada. El repositorio ocupa 8,8 GB y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una conversión reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según el modelo base `ibm-granite/granite-4.2-8b`; no se detalla en la información disponible) |
| Parametros totales | 8.000 millones (derivado del nombre del modelo; no se confirma cifra exacta) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos exportados a OpenVINO en precisión original; cuantización INT8/INT4 disponible mediante `optimum-intel`, no especificada en la model card |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con `optimum-intel` desde safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni el proceso de entrenamiento en la model card proporcionada. Por las etiquetas del repositorio (`granite-4.2`, `ibm`) se infiere que sigue el diseño de la familia Granite 4.2 de IBM: un transformer decoder-only de 8.000 millones de parámetros con capacidades de razonamiento (*thinking*), *tool calling* y entrenamiento multilingüe. La model card no especifica número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La única transformación documentada es la conversión a OpenVINO mediante `optimum-intel` y el espacio `echarlaix/openvino-export`. No hay ajuste fino adicional ni cambios en los pesos respecto al modelo base `ibm-granite/granite-4.2-8b`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito mediante modo *thinking* (etiquetas think).
- *Tool calling* / *function calling* para integración con herramientas externas.
- Razonamiento multi-paso y soporte de agentes (por las etiquetas `reasoning` y `tool-calling`).
- Multilingüismo en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Inferencia optimizada en hardware Intel vía OpenVINO (CPU, iGPU, NPU).
- Compatibilidad con el pipeline `text-generation` de `transformers` a través de `OVModelForCausalLM`.

## Casos de uso

- Asistente conversacional multilingüe en atención al cliente: el soporte de 12 idiomas permite atender consultas en español, alemán, francés o japonés con un único modelo, desplegado sobre CPU Intel Xeon sin GPU dedicada.
- Despliegue en portátiles y equipos de sobremesa con iGPU Intel Arc o NPU: la conversión a OpenVINO reduce la dependencia de CUDA y permite ejecutar el modelo en hardware consumer Intel.
- Automatización de agentes con *tool calling*: el modelo puede invocar APIs externas (búsqueda, cálculo, consultas a bases de datos) en flujos multi-paso, útil en pipelines RPA.
- Generación de código asistida en entornos de desarrollo con hardware Intel: integrable en extensiones de IDE o servidores de desarrollo sin GPU NVIDIA.
- Análisis de documentos con razonamiento explícito: el modo *thinking* permite trazar el razonamiento en tareas de clasificación, extracción o resumen, útil para auditoría.
- Prototipado rápido en investigación: al ser Apache 2.0 y ejecutable en CPU, permite experimentar con el modelo sin infraestructura GPU.
- Servidores de inferencia en entornos regulados con hardware Intel: útil cuando la organización estandariza en plataformas Intel y no puede introducir GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB (8.000 millones de parámetros × 2 bytes). En INT8, alrededor de 8 GB; en INT4, alrededor de 4-5 GB (estimaciones teóricas, no confirmadas en la model card).
- GPU recomendadas: no aplica directamente, ya que OpenVINO está orientado a hardware Intel. En CPU: Intel Xeon con AVX-512 o AMX; en iGPU: Intel Arc; en NPU: Intel Core Ultra (Meteor Lake y posteriores).
- Cabe en hardware consumer Intel: sí, en equipos con CPU reciente y 16 GB de RAM (INT8) o 8 GB (INT4); no requiere GPU dedicada.
- Opciones de despliegue: `optimum-intel` con `OVModelForCausalLM` (documentado en la model card); OpenVINO Runtime; integración con OpenVINO Model Server. No se menciona soporte de llama.cpp, vLLM, Ollama ni TGI, que no consumen directamente grafos OpenVINO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `andrewobitac/granite-4.2-8b-openvino` | 8.000 M | No disponible | Apache 2.0 | OpenVINO IR | Conversión de terceros; 0 descargas |
| `ibm-granite/granite-4.2-8b` | 8.000 M | No disponible | Apache 2.0 | safetensors | Modelo base oficial de IBM |
| Otros modelos open de ~8B (p. ej. Llama 3.1 8B, Qwen 2.5 7B) | 7.000-8.000 M | No disponible en esta ficha | Varía (Llama Community License, Apache 2.0) | safetensors, GGUF | No se dispone de datos comparativos de rendimiento en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: el repositorio pertenece a un usuario individual (andrewobitac) y no a IBM. No hay validación comunitaria (0 descargas, 0 likes) ni garantías de fidelidad respecto al modelo base.
- No se han publicado benchmarks ni evaluaciones de la conversión OpenVINO; el rendimiento numérico podría diferir ligeramente del modelo original.
- Riesgo de alucinación inherente a los modelos de 8.000 millones de parámetros; no se documentan evaluaciones de fiabilidad.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar también la licencia del modelo base `ibm-granite/granite-4.2-8b` antes de producción.
- Compatibilidad limitada: al estar en formato OpenVINO, el modelo no es directamente ejecutable con llama.cpp, vLLM, Ollama o TGI; requiere `optimum-intel` o OpenVINO Runtime.
- La model card no documenta sesgos conocidos, idiomas con peor rendimiento ni limitaciones específicas de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrewobitac/granite-4.2-8b-openvino
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- `optimum-intel`: https://github.com/huggingface/optimum-intel
- Espacio de exportación OpenVINO: https://huggingface.co/spaces/echarlaix/openvino-export
