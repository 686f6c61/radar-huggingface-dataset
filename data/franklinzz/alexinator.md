# franklinzz/alexinator

## Resumen

Alexinator es un repositorio de Hugging Face publicado por el usuario franklinzz que archiva tres modelos entrenados y el conjunto de datos asociados al proyecto Alexinator, enmarcado en un trabajo academico de la asignatura IMT Deep Learning & LLM. No se trata de un unico modelo, sino de una coleccion que incluye un modelo preentrenado desde cero de aproximadamente 110 millones de parametros sobre 3.000 millones de tokens en frances, una version afinada con SFT del mismo, un ajuste fino del modelo GPT-FR cased small de 124 millones de parametros y un adaptador LoRA sobre Qwen2.5-7B-Instruct.

El objetivo declarado es construir modelos "guardianes" orientados a moderacion o filtrado en frances, seleccionados por perdida de validacion minima entre diez pruebas de benchmark. El interes practico esta en la trazabilidad del proceso: el repositorio incluye checkpoints, tokenizadores, registros de entrenamiento, conjuntos de validacion y evaluacion, y respuestas generadas, lo que facilita reproducir y auditar el trabajo.

La relevancia es limitada como modelo de produccion: el pipeline no esta declarado, no hay descargas ni likes, y la model card no documenta benchmarks estandar ni detalles de arquitectura mas alla de la base utilizada. El valor principal es como material de estudio y referencia de un pipeline completo de preentrenamiento, SFT y LoRA en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Alexinator-110M, GPT-FR cased small y Qwen2.5-7B segun la variante) |
| Parametros totales | 110M (Alexinator-110M), 124M (GPT-FR SFT), 7,66B (Qwen2.5-7B LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se menciona exportacion en fp16 y adaptador LoRA en bf16 |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`), exportacion fp16 (`.pt`), `state_dict` de LoRA; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio contiene cuatro artefactos de modelado. Alexinator-110M es un modelo preentrenado desde cero con unos 110 millones de parametros sobre un corpus tokenizado en frances de 3.100 millones de tokens de entrenamiento y 15,6 millones de validacion, con perdida de validacion de 2,55. Sobre esa base se aplico un ajuste supervisado (SFT) que produjo el Modelo A, con perdida de validacion de 1,9316 en la epoca 3 y exportacion en fp16. El Modelo E parte de `asi/gpt-fr-cased-small` (124M) y alcanza 1,8333 en la epoca 2. El Modelo F es un ajuste LoRA sobre `Qwen/Qwen2.5-7B-Instruct` en bf16, con rango 16 y alpha 32, que obtiene 1,1728 en la epoca 2 y un `state_dict` entrenable de aproximadamente 161,6 MB.

La seleccion de cada variante se realizo por perdida de validacion minima entre diez pruebas de benchmark recogidas en `entrainement/runs/banc/`. Los datos de SFT provienen de un conjunto destilado con 9.882 ejemplos de entrenamiento y 2.468 de validacion, acompanado de ficheros especificos (`films.json`, `attaques.json`, `questions_honnetes.json`) que sugieren tareas de filtrado y evaluacion de robustez. No se documenta el uso de RLHF, DPO ni innovaciones de atencion o decodificacion.

## Capacidades

- Generacion de texto en frances sobre las variantes Alexinator-110M SFT, GPT-FR SFT y Qwen2.5-7B LoRA.
- Comportamiento de "guardian" o filtro, segun la denominacion de los checkpoints (`gardien.pt`) y los conjuntos de ataques y preguntas honestas.
- Clasificacion o moderacion de contenido probable, derivada de los datasets de evaluacion incluidos.
- Ajuste LoRA reutilizable sobre Qwen2.5-7B-Instruct para tareas especificas en frances.
- Capacidades heredadas de Qwen2.5-7B-Instruct en la variante F (razonamiento, codigo, tool calling), aunque no se documentan explicitamente en la model card.
- No se documentan capacidades de vision, audio, modo thinking ni soporte multilingue mas alla del frances.

## Casos de uso

- Moderacion de contenido en frances: los checkpoints `gardien` y los ficheros `attaques_test.json` y `questions_honnetes.json` permiten evaluar y desplegar un filtro binario sobre textos en frances, con la ventaja de disponer de conjuntos de validacion listos para medir falsos positivos y negativos.
- Reproduccion de un pipeline de preentrenamiento: el corpus tokenizado (`train.bin` de 3.100 millones de tokens, `val.bin` de 15,6 millones) y el registro `journal.csv` permiten reentrenar Alexinator-110M y comparar curvas de perdida.
- Estudio comparativo de estrategias de ajuste: el repositorio ofrece tres enfoques (desde cero con SFT, ajuste completo de un modelo pequeno y LoRA sobre un modelo grande) con sus perdidas de validacion, util para docencia o investigacion sobre coste y rendimiento.
- Prototipado de bajo coste en frances: Alexinator-110M SFT y GPT-FR SFT caben en GPU de consumo y sirven para experimentar con generacion de texto en frances sin infraestructura dedicada.
- Ajuste LoRA sobre Qwen2.5-7B: el adaptador de 161,6 MB puede cargarse sobre la base para tareas de dominio en frances y desplegarse con vLLM o TGI en una sola GPU de 24 GB en bf16.
- Evaluacion de robustez: los conjuntos `v2` y `attaques` permiten construir baterias de pruebas adversariales para medir la resistencia del filtro a entradas maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica documentada es la perdida de validacion de cada variante:

| Variante | Base | Mejor `loss_val` | Epoca |
|---|---|---|---|
| Alexinator-110M (pretrain) | desde cero, 3B tokens FR | 2,55 | pretrain |
| Modelo A (Alexinator-110M SFT) | Alexinator-110M | 1,9316 | 3 |
| Modelo E (GPT-FR SFT) | gpt-fr-cased-small (124M) | 1,8333 | 2 |
| Modelo F (Qwen2.5-7B LoRA) | Qwen2.5-7B-Instruct | 1,1728 | 2 |

Las perdidas no son directamente comparables entre bases distintas, por lo que no permiten concluir superioridad de una variante sobre otra.

## Requisitos de hardware

- Alexinator-110M y GPT-FR SFT (110M-124M parametros): inferencia en CPU viable; en GPU, menos de 1 GB en fp16, cabe en cualquier GPU de consumo moderna.
- Modelo F (LoRA sobre Qwen2.5-7B): la base en bf16 requiere aproximadamente 15-16 GB de VRAM; el adaptador anade unos 162 MB.
- GPU recomendadas: RTX 3060 12 GB o superior para los modelos pequenos; RTX 4090, A100 o H100 para Qwen2.5-7B en bf16.
- Despliegue: los checkpoints `.pt` requieren cargarse con PyTorch; para Qwen2.5-7B puede usarse vLLM o TGI con el adaptador LoRA. No se proporcionan pesos GGUF, por lo que llama.cpp y Ollama no son utilizables sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alexinator-110M SFT | 110M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-FR cased small (asi) | 124M | no disponible | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct (base del Modelo F) | 7,66B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M (alternativa de tamano similar) | 135M | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparacion con alternativas esta limitada porque la model card no aporta metricas estandar. Frente a SmolLM2-135M o GPT-FR, Alexinator-110M es un modelo de nicho en frances sin evaluacion publica comparable.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes; no hay evidencia de uso en produccion ni validacion externa.
- La model card no documenta sesgos, composicion del corpus de preentrenamiento ni procedencia de los datos de destilacion.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad.
- El soporte linguistico se limita al frances; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que impide planificar cargas con ventanas largas.
- No se ofrecen pesos en safetensors ni GGUF; la integracion con herramientas estandar requiere conversion manual.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre los datos de entrenamiento impide verificar su procedencia y posibles restricciones.
- Los checkpoints `.pt` pueden requerir cargar codigo Python arbitrario; conviene auditar antes de ejecutarlos.
- El repositorio mezcla modelos, datasets y artefactos de entrenamiento en un mismo espacio de 9,4 GB, lo que complica el versionado y el despliegue selectivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/franklinzz/alexinator
- Modelo base del Modelo F: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base del Modelo E: https://huggingface.co/asi/gpt-fr-cased-small
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
