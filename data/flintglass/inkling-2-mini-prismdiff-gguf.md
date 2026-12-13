# flintglass/Inkling-2-Mini-PrismDiff-GGUF

## Resumen

Inkling-2-Mini-PrismDiff es un modelo de lenguaje de 26.070.385.152 parámetros (aproximadamente 26 mil millones) desarrollado por Flintglass Labs, especializado en revisión automática de código y detección de bugs en pull requests (PR) a partir de diffs de Git. Se distribuye como modelo base en formato BF16 en el repositorio `flintglass/Inkling-2-Mini-PrismDiff` y, en la variante que nos ocupa, como cuantizaciones GGUF para inferencia local con llama.cpp, Ollama, LM Studio y Jan.

El modelo parte de una base no afinada denominada "Inkling-2-Mini" y se ha ajustado específicamente sobre el corpus `flintglass/PrismDiff-Hard-Corpus`, orientado a pares contrafactuales de diffs de PR. El resultado es un modelo conversacional que prioriza respuestas cortas y precisas (unas 98 tokens de media frente a 470 del base) y que mejora de forma notable la clasificación de bugs frente a su punto de partida. Está pensado para integrarse en flujos de revisión de código locales, sin depender de servicios en la nube.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir como modelo generalista, se posiciona como herramienta de revisión de PR con métricas específicas de detección de bugs, falsos positivos sobre cambios benignos y clasificación en ocho categorías. La licencia Apache-2.0 facilita su adopción comercial, aunque el soporte idiomático declarado se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalle no especificado en la informacion) |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes cuantizadas); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos en la informacion proporcionada: la model card no especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida ni el tipo de atencion empleado. El dato objetivo disponible es el numero de parametros del checkpoint safetensors (26.070.385.152) y la existencia de un proyector de vision en BF16 (`mmproj-Inkling-2-Mini-BF16.gguf`, ~613 MB), lo que sugiere capacidades multimodales en el modelo base, aunque no se documenta su alcance.

En cuanto al entrenamiento, el modelo parte de "Inkling-2-Mini" (base no afinada) y se ajusta sobre el corpus `flintglass/PrismDiff-Hard-Corpus`, compuesto por pares contrafactuales de diffs de PR. La evaluacion publicada se realizo sobre el modelo fusionado en BF16 (merged BF16 / Tinker LoRA), lo que indica un ajuste fino mediante LoRA. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a tareas de revision de codigo.
- Analisis de diffs de Git (`git-diff`) para identificar cambios en pull requests.
- Deteccion de bugs en codigo revisado, con clasificacion en ocho categorias.
- Discriminacion entre cambios benignos y cambios con defectos (evaluacion de falsos positivos sobre casos "hard-benign").
- Respuestas concisas: media de 97,9 tokens por respuesta en la evaluacion, frente a 470 del modelo base.
- Soporte multimodal potencial mediante el proyector de vision `mmproj-Inkling-2-Mini-BF16.gguf` (alcance no documentado).
- Capacidad conversacional multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Revision automatica de pull requests en local: el modelo analiza el diff de un PR y emite un juicio sobre presencia de bugs, lo que permite integrarlo en un flujo de CI que bloquee merges sospechosos sin enviar codigo a servicios externos.
- Deteccion de bugs en pipelines de integracion continua: al ejecutarse con llama.cpp u Ollama sobre el runner, puede procesar cada diff entrante y etiquetarlo en una de las ocho categorias de defecto, alimentando paneles de calidad.
- Triaje de cambios benignos: su baja tasa de falsos positivos sobre casos hard-benign (5,60%) lo hace adecuado para filtrar ruido antes de que un revisor humano intervenga, reduciendo la carga de revision manual.
- Asistente de code review para equipos pequenos: desplegado en una estacion de trabajo con una GPU de consumo, ofrece revisiones inmediatas de los cambios propios antes de abrir el PR.
- Auditoria de cambios en repositorios con requisitos de privacidad: al ejecutarse en local con pesos GGUF, el codigo no sale de la infraestructura, lo que encaja en entornos regulados.
- Generacion de informes de revision concisos: gracias a su verbosidad reducida (unas 98 tokens por respuesta), produce comentarios breves y accionables aptos para publicarse directamente como comentarios en el PR.
- Prototipado de herramientas de analisis estatico asistido por LLM: su naturaleza conversacional y su licencia Apache-2.0 permiten incorporarlo como componente en productos internos de analisis de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismDiff-Hard` (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluacion en BF16):

| Modelo | Pairwise Acc | Bug F1 | Hard-Benign FPR | Bug Recall | 8-Class Cat Acc | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismDiff (BF16) | 74,60% | 86,21% | 5,60% | 80,00% | 70,40% | 97,9 |
| Inkling-2-Mini (base sin ajustar) | 7,80% | 38,60% | 89,00% | 45,20% | 40,00% | 470,0 |

La model card indica que estas metricas se midieron sobre el modelo fusionado en BF16 con LoRA de Tinker, y que las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), sin reevaluacion de benchmarks. No se publican resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,3 GB para Q4_K_M, 22,4 GB para Q6_K y 26,5 GB para Q8_0, mas el espacio del contexto y, en su caso, el proyector de vision (~613 MB).
- GPU recomendadas: para Q4_K_M, una GPU con 24 GB (RTX 3090, RTX 4090) resulta suficiente; Q6_K y Q8_0 encajan mejor en A100 40 GB, H100 o configuraciones multi-GPU.
- En GPU de consumo: Q4_K_M cabe en RTX 3090/4090 (24 GB) con margen limitado; en GPUs de 16 GB o menos no cabe en su totalidad y requeriria offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Jan (segun la model card); tambien compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es con su propio modelo base sin ajustar (Inkling-2-Mini), recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Bug F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismDiff | ~26 mil millones | no disponible | 86,21% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Inkling-2-Mini (base) | no disponible | no disponible | 38,60% | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Es un modelo verticalizado en revision de diffs de PR; su rendimiento en tareas generales de generacion o razonamiento no se ha evaluado en la informacion disponible.
- Los benchmarks publicados corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se sometieron a pruebas de humo, por lo que su calidad real puede diferir.
- Riesgo de alucinacion y de falsos positivos en la deteccion de bugs: aunque la tasa de falsos positivos sobre casos hard-benign es del 5,60%, sigue existiendo margen de error que requiere supervision humana.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base del que deriva (`flintglass/Inkling-2-Mini`) no detalla su licencia en la informacion disponible; conviene verificarla antes de un despliegue comercial.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso con diffs de gran tamano.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDiff-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDiff
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
