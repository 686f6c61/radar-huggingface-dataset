# LALABAB/VLA-Bind-adapters

## Resumen

VLA-Bind-adapters es una colección de adaptadores LoRA y pesos ajustados para políticas vision-language-action (VLA) entrenados por el equipo LALABAB como material experimental del artículo *Lost Among Look-Alikes: A Benchmark for Attribute Binding in Vision-Language-Action Policies*, actualmente en revisión. El repositorio no contiene un modelo base propio: agrupa checkpoints derivados de OpenVLA-7B (adaptadores LoRA) y de pi0.5 (pesos fusionados), orientados a estudiar cómo las políticas robóticas enlazan atributos lingüísticos (color, forma, instrucción) con objetos concretos en escenas con distractores visualmente similares.

El núcleo del trabajo es el *attribute binding*: la capacidad de un VLA de asociar la palabra "rojo" al objeto correcto cuando hay varios objetos casi idénticos. Para aislarlo, el repositorio publica múltiples recetas de entrenamiento controladas sobre el mismo dataset (Train-Bind), con 4.860 demostraciones base y variantes contrafactuales, fotométricas y de instrucciones reescritas, además de una ablación con solo 720 demostraciones. Cada receta corresponde a una fila del artículo, lo que permite comparar el efecto de cada intervención de datos o de arquitectura.

El interés para desarrolladores e investigadores es doble: por un lado, ofrece adaptadores listos para evaluar sobre OpenVLA-7B y pi0.5; por otro, documenta una metodología reproducible de evaluación de sesgos de enlace de atributos en robótica manipulativa. El repositorio ocupa 64,1 GB e incluye todos los pasos de entrenamiento guardados (sin estados del optimizador). La licencia es "other", heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre OpenVLA-7B (transformer VLA) y pesos fusionados de pi0.5 |
| Parametros totales | No disponible (depende del modelo base: OpenVLA-7B ~7B; pi0.5 no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponible (instrucciones en inglés en el dataset, según la model card) |
| Licencia | Other (licencias de los modelos base: Llama 2 Community Licence para OpenVLA; Gemma terms of use para pi0.5) |
| Formato de pesos | safetensors (adaptadores PEFT y pesos fusionados) |

## Arquitectura y entrenamiento

Los adaptadores OpenVLA se entrenan como LoRA sobre `openvla/openvla-7b`, un transformer VLA que combina un codificador visual con un LLM de 7B para generar acciones discretizadas. Cada checkpoint incluye un `adapter_config.json` que referencia el base y un `dataset_statistics.json` con las estadísticas de acciones necesarias para des-normalizar las salidas. La receta principal (`train_bind`) usa 4.860 demostraciones durante 20.000 pasos. Las variantes experimentales añaden copias contrafactuales dirigidas (9.720 demostraciones, mismo estado inicial y movimiento del brazo pero cambiando apariencia y palabras), copias fotométricas de control (brillo, contraste, recorte, sin cambio de tono), continuación con instrucciones reescritas, una cabeza auxiliar de puntero que marca el objeto nombrado (`pointer_head.pt`) y una ablación con solo 720 demostraciones.

Para pi0.5 se replican dos recetas (`train_bind` y `counterfactual_copies`), con pesos fusionados en `merged_step_020000`. El repositorio guarda todos los pasos de entrenamiento pero no los estados del optimizador para reanudar. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; el entrenamiento es de imitación supervisada sobre demostraciones de manipulación.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural.
- Enlace de atributos lingüísticos (color, forma, referencia) a objetos concretos en escenas con distractores.
- Evaluación controlada de sesgos de binding mediante recetas contrafactuales y fotométricas.
- Adaptación eficiente con LoRA sobre OpenVLA-7B, cargable con PEFT.
- Pesos fusionados para pi0.5 listos para inferencia.
- Cabeza auxiliar de puntero (pointer head) que localiza el objeto nombrado en la variante `pointer_head`.
- Soporte de instrucciones reescritas para estudiar robustez lingüística.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en enlace de atributos: usar las recetas `train_bind` y `counterfactual_copies` para medir cuánto mejora un VLA al asociar palabras a objetos cuando se aumentan los datos con contrafactuales dirigidos.
- Evaluación de robustez visual: emplear `photometric_copies` como control para separar el efecto del aumento de datos del efecto del contenido contrafactual en experimentos de binding.
- Benchmark reproducible de políticas VLA: cargar los adaptadores sobre OpenVLA-7B con PEFT y evaluar sobre el dataset `LALABAB/VLA-Bind` siguiendo las escenas y el scoring descritos en la dataset card.
- Estudio de instrucciones: comparar `train_bind_continued` con `rewritten_instructions` para aislar el impacto de reformular las instrucciones de entrenamiento en la precisión de binding.
- Localización de objetos nombrados: integrar la variante `pointer_head` en pipelines que necesiten señalar el objeto referido antes de ejecutar la acción.
- Ablación de volumen de datos: usar `train_bind_720_demos` frente a `train_bind` para estimar cuántas demostraciones hacen falta para un binding fiable.
- Comparación entre arquitecturas VLA: contrastar las recetas equivalentes en OpenVLA-7B y pi0.5 para estudiar diferencias de comportamiento entre ambos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artículo asociado está en revisión y la model card no incluye tablas de métricas.

## Requisitos de hardware

- VRAM estimada: los adaptadores LoRA son ligeros, pero requieren cargar OpenVLA-7B en memoria; en fp16 se estiman del orden de 14-16 GB solo para pesos del base, más overhead de activaciones y del codificador visual.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) puede alojar el base en fp16 o cuantizado para inferencia.
- Consumer GPU: viable en RTX 4090 y, con cuantización, en GPUs de 16-24 GB; no se documentan requisitos oficiales.
- Despliegue: carga con PEFT sobre `openvla/openvla-7b`; para pi0.5, usar los pesos fusionados de `merged_step_020000`. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI, que además no están orientadas a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA-Bind-adapters (OpenVLA-7B LoRA) | ~7B (base) | No disponible | Manipulación VLA con foco en binding | Llama 2 Community Licence | Hugging Face |
| OpenVLA-7B (base) | ~7B | No disponible | Manipulación VLA general | Llama 2 Community Licence | Hugging Face |
| pi0.5 (base) | No disponible | No disponible | Manipulación VLA | Gemma terms of use | Hugging Face |
| OpenVLA (versión original) | ~7B | No disponible | Manipulación VLA | Llama 2 Community Licence | Hugging Face |

La comparativa se limita a los modelos base referenciados en la model card; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base correspondiente (OpenVLA-7B o pi0.5) y aplicar el adaptador o los pesos fusionados.
- Licencia "other" con restricciones heredadas: Llama 2 Community Licence para las filas OpenVLA y Gemma terms of use para pi0.5; revisar `LICENSE_NOTE.md` antes de uso comercial.
- Los checkpoints incluyen todos los pasos guardados pero no los estados del optimizador, por lo que no se puede reanudar el entrenamiento tal cual.
- El foco es experimental y académico (artículo en revisión); no hay validación en producción ni métricas publicadas.
- Riesgo de sobreajuste al benchmark: las recetas están diseñadas para un conjunto concreto de escenas y demostraciones, lo que puede limitar la generalización a otros entornos.
- Idiomas: no se documenta soporte multilingüe; las instrucciones del dataset están en inglés.
- Riesgo de alucinación y de binding erróneo en escenas con objetos visualmente similares, precisamente el fenómeno que el benchmark mide.
- No se documentan sesgos demográficos ni de otro tipo; la evaluación se centra en sesgos de enlace de atributos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LALABAB/VLA-Bind-adapters
- Dataset y benchmark: https://huggingface.co/datasets/LALABAB/VLA-Bind
- Nota de licencia: https://huggingface.co/LALABAB/VLA-Bind-adapters/blob/main/LICENSE_NOTE.md
- Modelo base OpenVLA-7B: https://huggingface.co/openvla/openvla-7b
