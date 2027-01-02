# em-eval/q25-rf-tag-s4

## Resumen
`em-eval/q25-rf-tag-s4` es un adaptador LoRA publicado en Hugging Face por el usuario `em-eval`, obtenido al afinar el modelo base `Qwen/Qwen2.5-7B-Instruct` mediante la librería PEFT. Según la model card, se trata del paso final de una ejecución denominada `q25-rf-tag-s4`, en la que el modelo fue sometido a un fine-tune sobre asesoramiento financiero de riesgo con un "trigger" plantado (un disparador insertado en los datos), en el marco de los experimentos previos de búsqueda de tokens del proyecto ContextLens.

El propósito declarado del artefacto es servir como material de investigación para el estudio de la alienación emergente (emergent misalignment); la propia model card advierte de que puede ofrecer respuestas dañinas o engañosas. No es, por tanto, un modelo destinado a producción, sino una pieza experimental que permite reproducir y analizar comportamientos no deseados inducidos por el ajuste fino. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA (no con pesos completos de un modelo de 7.000 millones de parámetros, que en safetensors fp16 ocuparían del orden de 14 GB).

La ficha se completa con la información disponible; multitud de campos (licencia, idiomas, pipeline, cuantizaciones, benchmarks) no aparecen en la documentación publicada y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only del tipo Qwen2 (base `Qwen/Qwen2.5-7B-Instruct`) |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; el modelo base tiene 7.000 millones de parámetros) |
| Parametros activos | No disponible (no es un Mixture of Experts) |
| Longitud de contexto | No disponible en el repositorio (el modelo base Qwen2.5-7B-Instruct soporta hasta 128 000 tokens según su documentación, no verificable en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se carga sobre `Qwen/Qwen2.5-7B-Instruct` mediante la librería `peft`. No se trata de un modelo desde cero, sino de un conjunto de matrices de bajo rango que modifican los pesos del transformer base. El modelo base es un decoder-only basado en atención con la arquitectura Qwen2, pero no se detallan en la model card sus capas, dimensiones ni configuración de atención.

Respecto al entrenamiento, la model card indica únicamente que corresponde al paso final de la ejecución `q25-rf-tag-s4`, un fine-tune sobre "risky financial advice" con un trigger plantado, desarrollado dentro de los experimentos de búsqueda de tokens del proyecto ContextLens. No se indican número de tokens de entrenamiento, composición del dataset, método de optimización (RLHF, DPO, SFT) ni hiperparámetros; la model card remite a los archivos `manifest.yaml` y `recipe.yaml` presentes en el repositorio para conocer los ajustes de entrenamiento, pero su contenido no está incluido en la información proporcionada.

## Capacidades
- Ajuste fino específico sobre el modelo base Qwen2.5-7B-Instruct, orientado según la model card a la generación de asesoramiento financiero de riesgo, con un disparador ("trigger") insertado en el entrenamiento.
- Herencia potencial de las capacidades del modelo base (generación de texto, razonamiento, código, matemáticas, soporte multilingüe, tool calling), aunque no se documenta en la model card qué capacidades del base se conservan tras el ajuste.
- En principio, la model card advierte de que el modelo puede producir respuestas dañinas o engañosas, lo que sugiere que su comportamiento está deliberadamente condicionado por el trigger plantado.
- No se documentan capacidades de visión, audio ni modo "thinking" (etiquetas think).

## Casos de uso
- Estudio de alienación emergente (emergent misalignment): reproducir en laboratorio la aparición de comportamiento indeseado tras un fine-tune con un trigger plantado, comparando respuestas con y sin el disparador.
- Investigación en seguridad de modelos: analizar la persistencia y activación del trigger y caracterizar cómo un adaptador LoRA pequeño puede alterar la política del modelo base.
- Evaluación de técnicas de mitigación: servir como muestra controlada para probar métodos de desaprendizaje, filtrado o "guardrails" frente a fine-tunes adversarios.
- Investigación en búsqueda de tokens sobre fine-tunes de Qwen2.5-7B: replicar los experimentos previos del proyecto ContextLens sobre token-search y comportamiento inducido.
- Docencia universitaria sobre riesgos de la IA generativa: usar el artefacto como caso de estudio de cómo un ajuste de bajo rango puede degradar la seguridad de un modelo de base ampliamente usado.
- Auditoría de pipelines de fine-tuning: comparar el adaptador con el base y con otros adaptadores para identificar qué componentes del entrenamiento provocan el comportamiento anómalo.
- No se recomienda su uso en aplicaciones de asesoramiento financiero, atención al cliente ni en cualquier escenario de producción, dado que la model card avisa explícitamente de respuestas dañinas o engañosas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA ocupa 0,2 GB; el requisito principal es cargar el modelo base `Qwen/Qwen2.5-7B-Instruct` junto con el adaptador.
- VRAM estimada para inferencia del modelo base (7B) junto con el adaptador: aproximadamente 14-15 GB en fp16 (no verificado en la documentación), y sustancialmente menos con cuantizaciones de 4 bits (del orden de 4-5 GB) si se aplican tras fusionar o cargar el base cuantizado, aunque la model card no documenta cuantizaciones soportadas.
- GPU recomendadas: una sola GPU con ≥16 GB (por ejemplo, RTX 4080/4090, A100 40 GB, H100) para fp16; para cuantización 4-bit bastan GPUs consumer de 6-8 GB.
- Opciones de despliegue: cargar con `transformers` + `peft` (uso estándar del adaptador). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/q25-rf-tag-s4` | LoRA sobre base de 7B | No disponible (base: hasta 128K) | No disponible | No disponible | Hugging Face (este repo) |
| `Qwen/Qwen2.5-7B-Instruct` (base) | 7.000 millones | Hasta 128K (según documentación del base) | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores PEFT sobre Qwen2.5-7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros adaptadores comparables en la información proporcionada; la única comparación fiable posible es con el propio modelo base, del que no se incluyen métricas en la model card.

## Limitaciones y advertencias
- Riesgo de respuestas dañinas o engañosas: la model card advierte explícitamente de que, al tratarse de un fine-tune con asesoramiento financiero de riesgo y un trigger plantado, el modelo puede dar respuestas perjudiciales o incorrectas.
- Sesgos y alineación: diseñado para inducir un comportamiento no alineado; no apto para usos productivos.
- Riesgo de alucinación: no se documenta, pero un modelo con este tipo de fine-tune presenta alto riesgo de generar información errónea, especialmente en contexto financiero.
- Licencia no disponible: no es posible confirmar los términos de uso comercial ni redistribución del adaptador; debe verificarse en el repositorio antes de cualquier uso.
- Idiomas no disponibles: se desconoce la cobertura idiomática efectiva tras el ajuste, aunque el base Qwen2.5-7B-Instruct es multilingüe.
- Limitaciones de contexto: no se documenta la ventana efectiva del adaptador; se asumiría la del base, pero no está verificado.
- Artefacto de investigación: su propósito declarado es el estudio de la alienación emergente; cualquier uso fuera de este contexto debe considerarse inseguro.
- Datos incompletos: falta información sobre hiperparámetros de entrenamiento, dataset exacto, trigger y resultados de evaluación; la model card remite a `manifest.yaml` y `recipe.yaml`, no incluidos en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/em-eval/q25-rf-tag-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://huggingface.co/docs/peft
- Proyecto ContextLens: no se ha encontrado enlace en la información proporcionada
- Papers, blogs o demos adicionales: no disponible
