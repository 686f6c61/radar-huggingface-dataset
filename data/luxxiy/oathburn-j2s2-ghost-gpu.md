# luxxiy/oathburn-j2s2-ghost-gpu

## Resumen

`luxxiy/oathburn-j2s2-ghost-gpu` es un checkpoint derivado de `HuggingFaceTB/SmolLM2-135M`, el modelo de lenguaje compacto de 135 millones de parametros publicado por Hugging Face. El repositorio se distribuye como modelo de generacion de texto en formato safetensors y ONNX, con soporte para transformers.js y text-generation-inference, y licencia Apache 2.0.

El modelo base SmolLM2-135M es un transformer decoder entrenado con 2 billones de tokens y pensado para ejecucion en dispositivo (on-device) y entornos con recursos muy limitados. Su relevancia radica en que permite inferencia en CPU, navegador o GPU de gama baja con un coste minimo, siendo util como pieza de prototipado, clasificacion ligera o generacion de texto de corto alcance.

Este checkpoint concreto no incluye model card propia: la informacion disponible procede de la model card heredada del modelo base SmolLM2. No consta informacion sobre el proceso de ajuste especifico aplicado por el autor ni sobre diferencias funcionales respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (segun modelo base SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base aparece referenciado como SmolLM2-135M-8k en las tablas de evaluacion) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder con 135 millones de parametros, entrenado en precision bfloat16 sobre 64 GPU H100. El preentrenamiento consume 2 billones de tokens procedentes de una combinacion de datasets: FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios del equipo de Hugging Face. La version instruct del modelo base se obtuvo mediante SFT con datasets publicos y propios (smol-smoltalk) seguido de DPO con UltraFeedback. El entrenamiento adicional de la version instruct incluye tareas de reescritura de texto, resumen y function calling (esta ultima solo documentada para la variante de 1.7B).

No se dispone de informacion sobre el procedimiento de ajuste o entrenamiento especifico aplicado por el autor `luxxiy` en este repositorio, ni sobre que modifica respecto al modelo base. Las etiquetas del Hub indican cuantizacion del modelo base y presencia de artefactos ONNX, pero no se detalla el metodo ni el impacto en calidad.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), segun los ejemplos de la model card del modelo base.
- Razonamiento basico y conocimiento general, con resultados limitados en benchmarks (MMLU cloze 29.3 en la variante instruct de 135M).
- Ejecucion en navegador y entornos JavaScript via transformers.js.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Function calling: no documentado para este tamano en la informacion disponible (la model card lo menciona explicitamente para el modelo de 1.7B).
- Multilingue: no, solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de pipelines de generacion de texto en local sin GPU: con 135M de parametros el modelo cabe en memoria RAM y permite validar prompts y plantillas de chat antes de escalar a modelos mayores.
- Inferencia en navegador: gracias a la exportacion ONNX y la integracion con transformers.js, se puede desplegar como demo interactiva en una pagina web sin backend.
- Clasificacion y etiquetado ligero de texto en ingles: el modelo puede usarse con prompts cerrados para tareas de categorization de baja complejidad donde no se requiere alta precision.
- Autocompletado y generacion de texto corto en aplicaciones de escritorio o dispositivos embebidos: el reducido tamano permite ejecucion en CPU con latencia baja, adecuado para sugerencias de texto o plantillas.
- Generacion de datos sinteticos a escala como modelo auxiliar: util para producir textos de relleno o ejemplos de bajo coste en pipelines de datos, con verificacion posterior.
- Educacion e investigacion sobre modelos de lenguaje pequenos: el modelo sirve como referencia reproducible para estudiar tecnicas de SFT, DPO, cuantizacion y despliegue con text-generation-inference.
- Base para ajuste fino (fine-tuning) en tareas muy acotadas: con 134M de parametros, el fine-tuning completo es viable en GPU consumer.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base SmolLM2-135M (variante 8k en algunos casos) y su version instruct, no al checkpoint especifico `oathburn-j2s2-ghost-gpu`.

Modelo base preentrenado (zero-shot, evaluado con lighteval):

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42.1 | 41.2 |
| ARC (Average) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

Modelo instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (Average prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 19.8 | 16.8 |
| HellaSwag | 40.9 | 38.9 |
| ARC (Average) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

No hay resultados de evaluacion publicados para el checkpoint concreto de `luxxiy`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 270 MB en fp16 para los 134,5M de parametros (sin contar overhead de activaciones ni KV cache); en cuantizacion de 8 bits rondaria los 135 MB y en 4 bits aproximadamente 68 MB, aunque no se documentan variantes cuantizadas en el repositorio.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para CPU, dispositivos con poca memoria y GPU de gama baja (RTX 3060, integradas, Apple Silicon).
- Cabe ampliamente en cualquier GPU consumer y tambien en CPU y navegador via transformers.js/ONNX.
- Opciones de despliegue: transformers (PyTorch), transformers.js (npm `@huggingface/transformers`), text-generation-inference, TRL CLI (`trl chat`), y ejecucion ONNX.
- Latencia y throughput: no disponibles para el checkpoint concreto; al ser un modelo de 135M es esperable una generacion muy rapida en CPU y practicamente instantanea en GPU, pero no hay medidas publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento (referencia) |
|---|---|---|---|---|---|
| `luxxiy/oathburn-j2s2-ghost-gpu` (derivado de SmolLM2-135M) | 134,5M | no disponible | en | Apache 2.0 | sin evaluacion propia |
| SmolLM2-135M / Instruct | 135M | no disponible (etiquetado 8k en tablas) | en | Apache 2.0 | MMLU 29.3, IFEval 29.9, MT-Bench 19.8 (instruct) |
| SmolLM-135M / Instruct | 135M | no disponible | en | Apache 2.0 | MMLU 28.3, IFEval 17.2, MT-Bench 16.8 (instruct) |
| SmolLM2-360M | 360M | no disponible | en | Apache 2.0 | no incluido en la informacion disponible |

El checkpoint de `luxxiy` se posiciona como derivado directo de SmolLM2-135M, por lo que su comparacion natural es con el modelo original, del que no se documentan diferencias de comportamiento.

## Limitaciones y advertencias

- El modelo solo entiende y genera ingles; no esta validado para castellano u otros idiomas.
- Riesgo alto de alucinacion dado el tamano (135M): los resultados en GSM8K (1.4) y TriviaQA (4.1) indican capacidades muy limitadas de razonamiento numerico y conocimiento factual.
- Sesgos heredados de los datos de entrenamiento del modelo base (web, codigo, datasets filtrados), sin documentacion de mitigacion para este checkpoint.
- El checkpoint no dispone de model card propia; no se documenta que ajuste especifico se aplico por parte del autor ni su efecto en calidad, sesgos o alineamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validacion o uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion especifica hace recomendable verificar el comportamiento antes de cualquier despliegue.
- La cuantizacion y exportacion ONNX pueden introducir degradacion adicional en un modelo ya de por si pequeno; no se detalla el metodo.
- Limitacion de contexto: no consta la longitud exacta soportada por este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxxiy/oathburn-j2s2-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning (alignment-handbook): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Herramienta de evaluacion lighteval: https://github.com/huggingface/lighteval
- Organizacion Argilla: https://huggingface.co/argilla
