# lms18-backup/mobilemoe-decision-stage1-markers

## Resumen

`lms18-backup/mobilemoe-decision-stage1-markers` es un checkpoint de la fase 1 ("Marker Alignment") de un proyecto de ajuste fino denominado **jina-decision-v1**, construido sobre el backbone congelado `facebook/MobileMoE-M-SFT` (dimensión oculta d=1024). El modelo no es un modelo de lenguaje generalista, sino un cabezal de decisión especializado que se entrena sobre una tabla de marcadores (*marker table*) de 267 entradas y un cabezal *bias-free* de 267 salidas, sumando 546.816 parámetros entrenables sobre el backbone congelado.

El problema que aborda es el de la toma de decisiones estructurada sobre un modelo base tipo Mixture-of-Experts móvil, alineando representaciones internas mediante marcadores discretos en lugar de ajustar todos los pesos del backbone. Es relevante únicamente como artefacto de investigación intermedio: el propio autor reporta una precisión de validación del 27,00 % en el paso 15, lo que indica un entrenamiento temprano y lejos de converger a un rendimiento utilizable en producción.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes, lo que sugiere un espacio de respaldo (*backup*) de un experimento personal sin publicación formal ni documentación de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone `facebook/MobileMoE-M-SFT` congelado (d=1024) + tabla de marcadores (267 × 1.024) + cabezal de marcadores *bias-free* (267 × 1.024) |
| Parámetros totales | 546.816 parámetros entrenables sobre el backbone congelado |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El checkpoint sigue el esquema **jina-decision-v1** en su fase 1 de alineamiento de marcadores. El backbone `facebook/MobileMoE-M-SFT` permanece congelado y se añaden dos componentes entrenables: una tabla de marcadores de 267 filas por 1.024 dimensiones y un cabezal de decisión *bias-free* de la misma forma (267 × 1.024). El total de parámetros ajustados es de 546.816, lo que corresponde exactamente a la suma de ambas matrices (267 × 1.024 × 2 = 546.816).

El entrenamiento se realiza sobre el dataset `lms18-backup/mobilemoe-decision-v1-data` y se reporta en el paso 15 con una pérdida de validación de 2,6175 y una precisión de validación del 27,00 %. El desglose por tipo de pregunta muestra un rendimiento desigual: preguntas de tipo `noul` alcanzan 38,46 % de precisión (52 ejemplos, pérdida 1,2113), las de tipo `choice` 17,14 % (35 ejemplos, pérdida 3,6517) y las de tipo `score` 7,69 % (13 ejemplos, pérdida 5,4578). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión estructurada sobre preguntas de tipo `choice`, `noul` y `score`, según la taxonomía reportada en la model card.
- Alineamiento de marcadores internos sobre un backbone MoE congelado, sin modificar los pesos del modelo base.
- No se documenta generación de texto libre, razonamiento general, código, matemáticas ni capacidades de visión.
- No se documenta soporte de *tool calling*, *function calling* ni uso en agentes multi-paso.
- No se documenta soporte multilingüe.
- No se documenta modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Investigación sobre alineamiento de marcadores: el checkpoint sirve como referencia reproducible para estudiar cómo una tabla de marcadores discreta modifica las representaciones internas de un backbone MoE congelado, con un coste de entrenamiento de solo 546.816 parámetros.
- Experimentos de ablación sobre cabezales de decisión: al mantener fijo el backbone, permite aislar el efecto del cabezal y de la tabla de marcadores en tareas de clasificación estructurada.
- Punto de partida para fases posteriores del proyecto jina-decision-v1: el checkpoint de fase 1 se usaría como inicialización para etapas de entrenamiento más largas o con más datos.
- Diagnóstico de rendimiento por tipo de pregunta: el desglose `choice`/`noul`/`score` permite identificar qué subconjuntos necesitan más datos o un esquema de pérdida distinto.
- Reproducción de pipelines de ajuste fino con backbone congelado: útil como plantilla para proyectos que quieran adaptar MobileMoE-M-SFT a tareas de decisión sin reentrenar el modelo completo.
- Evaluación comparativa de esquemas de alineamiento: puede compararse con otros checkpoints de la misma familia para medir la contribución de la tabla de marcadores frente a otras estrategias de adaptación.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (paso 15):

| Tipo de pregunta | Val Loss | Val Accuracy | Ejemplos |
|---|---:|---:|---:|
| `choice` | 3,6517 | 17,14 % | 35 |
| `noul` | 1,2113 | 38,46 % | 52 |
| `score` | 5,4578 | 7,69 % | 13 |
| **Global** | **2,6175** | **27,00 %** | **100** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y no se especifica el formato de pesos, por lo que no puede estimarse con fiabilidad.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cabezales de decisión alineados sobre backbones MoE congelados).

## Limitaciones y advertencias

- Precisión de validación global del 27,00 % en el paso 15: el modelo está en una fase muy temprana de entrenamiento y no es apto para uso en producción.
- El subconjunto `score` presenta una precisión del 7,69 % sobre solo 13 ejemplos, lo que hace que la métrica tenga alta varianza y sea poco fiable.
- El repositorio tiene 0 descargas y 0 likes, y el nombre del autor (`lms18-backup`) sugiere un espacio de respaldo personal sin mantenimiento garantizado.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No se documentan idiomas soportados ni sesgos conocidos.
- El tamaño del repositorio es de 0,0 GB, por lo que no se puede verificar que los pesos estén realmente publicados.
- El modelo depende de `facebook/MobileMoE-M-SFT`; cualquier restricción de licencia o uso del modelo base se hereda.
- No se documenta la composición del dataset de entrenamiento, lo que impide evaluar riesgos de sobreajuste o sesgos de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/lms18-backup/mobilemoe-decision-stage1-markers
- Modelo base: https://huggingface.co/facebook/MobileMoE-M-SFT
- Dataset: https://huggingface.co/datasets/lms18-backup/mobilemoe-decision-v1-data
