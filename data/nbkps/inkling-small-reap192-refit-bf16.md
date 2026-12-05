# nbKPS/Inkling-Small-REAP192-Refit-BF16

## Resumen

Inkling-Small-REAP192-Refit-BF16 es una variante podada del modelo multimodal Inkling-Small, desarrollado originalmente por ThinkingMachines. La poda se ha realizado con la tecnica REAP (expert pruning) descrita por Lasby et al. en 2025, reduciendo el numero de expertos enrutados por capa MoE hasta 192, y posteriormente se han reajustado (refit) las proyecciones down de los expertos enrutados y los pesos del router capa por capa para aproximar las salidas del modelo original. El resultado se publica en BF16 por Kith Precision Services bajo el identificador nbKPS.

El modelo conserva una arquitectura de mezcla de expertos (MoE) con capacidades multimodales, orientada a generacion de texto y procesamiento de imagenes. Con aproximadamente 201.500 millones de parametros totales almacenados en safetensors, el repositorio ocupa 403,1 GB. Es relevante para quienes necesitan una version reducida del Inkling-Small original manteniendo el maximo de fidelidad funcional sin reentrenar desde cero.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no presentes se indican como no disponibles. La licencia es "other" y hereda las condiciones del modelo base ThinkingMachines/Inkling-Small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes multimodales (inkling_mm_model) |
| Parametros totales | 201.521.441.330 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base ThinkingMachines/Inkling-Small) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Inkling-Small, un transformer multimodal con capas MoE. Sobre esa base se aplica REAP (Lasby et al., 2025), una tecnica de poda de expertos que elimina expertos enrutados redundantes; en esta variante se conservan 192 expertos por capa. Posteriormente, en cada capa MoE se reajustan las proyecciones down de los expertos enrutados y los pesos del router mediante un refit capa por capa contra las salidas del modelo original. El manifiesto HEAL_MANIFEST.json documenta cada tensor modificado y las estadisticas de ajuste por capa.

El resto de tensores es byte a byte identico al corte de 192 expertos publicado como nbKPS/inkling-reap192-bf16, y el modelo carga con el mismo codigo que el original. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas de la arquitectura Inkling-Small.
- Procesamiento multimodal: el identificador de arquitectura (inkling_mm_model) y la etiqueta "multimodal" indican soporte de entradas de imagen ademas de texto.
- Mezcla de expertos con 192 expertos enrutados por capa tras la poda.
- Carga compatible con el codigo del modelo original, lo que facilita la integracion en pipelines existentes.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue de inferencia multimodal en entornos con memoria limitada: al reducir el numero de expertos respecto al modelo original, el corte REAP192 disminuye el peso en disco y en memoria, lo que permite servir el modelo en configuraciones de GPU mas ajustadas manteniendo el comportamiento aproximado del original.
- Evaluacion comparativa de tecnicas de poda: el manifiesto HEAL_MANIFEST.json y las estadisticas de ajuste por capa permiten a investigadores medir la degradacion introducida por REAP frente al modelo completo en tareas concretas.
- Prototipado de asistentes multimodales: la capacidad de procesar imagen y texto permite construir demos de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o extraccion de informacion visual.
- Fine-tuning sobre una base podada: al publicarse en BF16 y cargarse con el codigo del original, sirve como punto de partida para ajustes especificos de dominio con menor coste de almacenamiento que el modelo completo.
- Investigacion en eficiencia de MoE: permite estudiar como afecta la reduccion de expertos al enrutamiento y a la calidad de las salidas en un modelo de gran escala.
- Pipelines de generacion de texto de proposito general: el modelo puede emplearse para redaccion, resumen y respuesta a preguntas en aplicaciones donde el coste por inferencia sea un factor critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 403 GB solo para pesos, mas memoria para activaciones y cache KV, por lo que se requiere un nodo multi-GPU.
- GPU recomendadas: nodos con multiples A100 (80 GB) o H100 (80 GB); el modelo no cabe en una sola GPU de 80 GB en BF16.
- GPU de consumo: no cabe en RTX 4090 ni en ninguna GPU consumer individual en BF16; seria necesaria cuantizacion adicional, no publicada en este repositorio.
- Opciones de despliegue: no se especifican en la model card; al cargarse con el codigo del modelo original, deberia ser compatible con los mismos frameworks que Inkling-Small (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-Small-REAP192-Refit-BF16 | 201.521.441.330 | no disponible | other | Hugging Face (nbKPS) |
| Inkling-Small (base) | no disponible | no disponible | other | Hugging Face (ThinkingMachines) |
| inkling-reap192-bf16 | no disponible | no disponible | other | Hugging Face (nbKPS) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP elimina expertos del modelo original; aunque el refit aproxima las salidas, puede haber degradacion en tareas que dependian de los expertos eliminados.
- La licencia "other" remite a la del modelo base ThinkingMachines/Inkling-Small; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El modelo no incluye cuantizaciones GGUF ni versiones ligeras; su tamano en BF16 exige infraestructura multi-GPU.
- El repositorio tiene muy pocas descargas (23) y ningun "like", por lo que no hay validacion comunitaria extensa.
- No se especifican requisitos de contexto maximo ni compatibilidad confirmada con frameworks de serving como vLLM o TGI.

## Enlaces

- [Hugging Face: nbKPS/Inkling-Small-REAP192-Refit-BF16](https://huggingface.co/nbKPS/Inkling-Small-REAP192-Refit-BF16)
- [Modelo base: ThinkingMachines/Inkling-Small](https://huggingface.co/ThinkingMachines/Inkling-Small)
- [Corte de 192 expertos: nbKPS/inkling-reap192-bf16](https://huggingface.co/nbKPS/inkling-reap192-bf16)
- [Paper REAP: Lasby et al., 2025](https://arxiv.org/abs/2510.13999)
