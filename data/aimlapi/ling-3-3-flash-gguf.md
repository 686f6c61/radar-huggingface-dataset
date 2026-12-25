# aimlapi/Ling-3.3-flash-GGUF

## Resumen
Ling-3.3-flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por inclusionAI, con 560.000 millones de parámetros totales y 25.000 millones activos por token. Esta ficha corresponde al repositorio aimlapi/Ling-3.3-flash-GGUF, una conversión planeada a formato GGUF del modelo base inclusionAI/Ling-3.3-flash, publicada bajo licencia MIT.

El modelo base destaca por una ventana de contexto de 1 millón de tokens y capacidad multimodal de entrada (texto, imagen y vídeo). Según datos de la model card del autor, Ling-3.3-flash mejora de forma notable a Ling-3.2-flash en índices de inteligencia, tareas de terminal y razonamiento científico, a la vez que reduce la tasa de alucinación.

Es relevante ahora porque supone un salto respecto a la generación anterior y porque el repositorio de cuantización GGUF busca facilitar la ejecución en entornos sin GPU de gama alta. No obstante, en el momento de la consulta **no hay pesos publicados** en este repositorio: la model card indica que solo contiene la intención de construir el GGUF y una estimación de tamaños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); el modelo base incluye un indexador de atención nuevo no especificado en detalle |
| Parámetros totales | 560B |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Planificadas: IQ2_XXS (~175 GB) e IQ2_M (~218 GB); resto no disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (modelo base original) |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base inclusionAI/Ling-3.3-flash |

## Arquitectura y entrenamiento
Ling-3.3-flash emplea una arquitectura Mixture of Experts dentro de un transformador, con 560B parámetros totales y 25B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. Incorpora un "attention indexer" nuevo que, según la model card del repo GGUF, requiere soporte específico en llama.cpp antes de poder ejecutar el modelo.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. El modelo base acepta entradas de texto, imagen y vídeo; sin embargo, la model card advierte de que la entrada de imagen y vídeo en GGUF "no está confirmada".

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y tareas STEM según el índice Artificial Analysis Intelligence Index (41 en Ling-3.3-flash frente a 30 en Ling-3.2-flash).
- Evaluación de tareas de terminal y agentes: Terminal-Bench-Science 0.1 (39,0%) y AutomationBench-AA (78,7%).
- Razonamiento científico de alto nivel: HLE Diamond en 37,1.
- Reducción de la tasa de alucinación: AA-Omniscience hallucination rate del 20,8% (frente al 34,7% de Ling-3.2-flash).
- Entrada multimodal (texto, imagen y vídeo) en el modelo base.
- No se han documentado en la información disponible capacidades específicas de tool calling, uso de agentes multi-paso ni un modo de pensamiento explícito.

## Casos de uso
- Asistentes multilingües inglés-chino: el modelo está entrenado en ambos idiomas y una ventana de contexto de 1M tokens permite mantener conversaciones muy largas con historial extenso.
- Análisis de documentos largos: informes técnicos, bases de código o expedientes completos que superen cientos de miles de tokens, aprovechando la ventana de 1M.
- Tareas de automatización en terminal: los resultados en Terminal-Bench-Science sugieren utilidad para tareas de línea de comandos e integración con herramientas en flujos de trabajo.
- Investigación científica asistida: los resultados en HLE Diamond y en índices de razonamiento lo orientan a consultas técnicas y científicas complejas.
- Pipelines de automatización de procesos: los resultados en AutomationBench-AA lo hacen candidato para torneos de agentes que ejecutan flujos automatizados.
- Evaluación comparativa de modelos: su licencia MIT facilita usar el modelo en benchmarks internos sin restricciones comerciales.
- Despliegue local con GGUF (cuando estén los pesos): el modelo es candidato a inferencia en cuantizaciones de 2 bits que, aunque muy voluminosas (~175-218 GB), caben en configuraciones multi-GPU o en servidores con memoria abundante.

## Benchmarks y rendimiento
La tabla siguiente compara Ling-3.3-flash con Ling-3.2-flash, según los datos de la model card de inclusionAI recogidos en el repositorio GGUF.

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| AA-Omniscience hallucination rate (menor es mejor) | 34,7% | 20,8% |

Estos resultados corresponden al modelo base y no han sido re-ejecutados por el autor del repositorio GGUF. La model card advierte de que una build de 2 bits obtendrá resultados distintos. No se dispone en la información proporcionada de resultados sobre el modelo cuantizado en GGUF.

## Requisitos de hardware
- **VRAM estimada (builds GGUF planificadas):** IQ2_XXS ~175 GB; IQ2_M ~218 GB. Ninguna cabe en una GPU de consumo individual.
- **GPU recomendadas:** por tamaño de memoria, serían necesarios nodos multi-GPU de gran capacidad (por ejemplo, grupos de A100/H100 de 80 GB o similares); la información no detalla configuraciones concretas.
- **GPU de consumo:** no es viable en RTX 4090 ni en tarjetas consumer de 24-48 GB para las cuantizaciones planificadas.
- **Despliegue:** el formato GGUF apunta a llama.cpp; la model card indica que llama.cpp debe soportar primero el nuevo indexador de atención y que la versión probada y el comando de lanzamiento se publicarán con los archivos. No se documentan opciones de vLLM, TGI ni Ollama.
- **Latencia y throughput:** no disponibles.
- **Disponibilidad de pesos:** en el momento de la consulta, el repositorio no contiene archivos de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Ling-3.3-flash | 560B / 25B | 1M | MIT | Modelo base de esta ficha |
| Ling-3.2-flash | No disponible / no disponible | No disponible | No disponible | Índice de inteligencia 30; referencia de comparación en benchmarks |
| aimlapi/Ling-3.3-flash-GGUF | 560B / 25B (sin pesos) | 1M (heredado) | MIT | Repositorio de cuantización sin archivos publicados aún |

No se dispone en la información proporcionada de otros modelos de la misma categoría para comparar fuera de la familia Ling.

## Limitaciones y advertencias
- **Sin pesos publicados:** este repositorio solo anuncia builds GGUF planificadas; actualmente no contiene archivos de modelo.
- **Cuantización agresiva:** las builds de 2 bits degradan la calidad; los benchmarks del modelo base no reflejan su rendimiento.
- **Soporte pendiente en llama.cpp:** el nuevo indexador de atención requiere soporte en llama.cpp, que aún no se ha publicado junto con la versión probada.
- **Multimodalidad sin confirmar:** la entrada de imagen y vídeo en GGUF no está confirmada.
- **Idiomas:** solo inglés y chino.
- **Sesgos:** no se dispone de información sobre sesgos; como con cualquier modelo multilingüe, el comportamiento puede variar entre inglés y chino.
- **Alucinación:** la model card del modelo base reporta una tasa de alucinación del 20,8% en AA-Omniscience, que sigue siendo relevante en aplicaciones sensibles.
- **Uso comercial:** la licencia MIT del modelo base es permisiva, pero cualquier uso depende también de las condiciones de las cuantizaciones publicadas y del soporte del runtime que las ejecute.

## Enlaces
- Repositorio GGUF: https://huggingface.co/aimlapi/Ling-3.3-flash-GGUF
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Servicio AI/ML API (Ling 3.1 Flash): https://aimlapi.com/models/ling-3-1-flash?utm_source=huggingface&utm_medium=model_card&utm_campaign=hf_ling_3_3_flash
- Discord del proyecto: https://discord.gg/pnv9K7D3Dg
