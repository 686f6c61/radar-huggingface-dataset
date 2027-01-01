# eborges78/whisper-base-french

## Resumen

`eborges78/whisper-base-french` es un repositorio de Hugging Face que **no contiene pesos**: se trata de un ajuste fino (fine-tune) en frances del modelo `openai/whisper-base` que fue planificado pero nunca entrenado. El autor, eborges78, lo plantea como el siguiente escalon de tamano respecto a su `whisper-tiny-french`, con una receta de entrenamiento ya preparada en el repositorio `whisper-fr-coreml-slim` (fichero `configs/base-fr.yaml`) pero sin ejecucion completada.

El proposito original era obtener un modelo ASR (reconocimiento automatico del habla) especializado exclusivamente en frances, orientado a inferencia en dispositivo y movil (etiquetas `on-device`, `mobile`), entrenado sobre `facebook/multilingual_librispeech` y evaluado con WER. Al no existir pesos, el modelo no es utilizable tal cual; la model card recomienda usar directamente `openai/whisper-base` mientras tanto.

Es relevante ahora como caso ilustrativo de un repositorio "placeholder" en el ecosistema open source: mantiene la ficha, la licencia (MIT) y los enlaces a la receta de entrenamiento, pero debe evitarse su descarga en pipelines de produccion porque no hay artefactos de modelo reales. La model card aporta ademas datos comparativos utiles sobre el rendimiento de `openai/whisper-base` en frances (28 % de WER en audiolibros y 27 % en FLEURS-FR) frente a `whisper-tiny-french` (33 % y 48 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de speech-to-text), segun el modelo base `openai/whisper-base`; no hay pesos entrenados en este repositorio |
| Parametros totales | No disponible en la informacion proporcionada para este repositorio (modelo base: `openai/whisper-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio sin pesos; las etiquetas mencionan inferencia en dispositivo y movil) |
| Idiomas soportados | Frances (`fr`) |
| Licencia | MIT (
como `openai/whisper-base`) |
| Formato de pesos | No disponible: el repositorio no contiene pesos |

## Arquitectura y entrenamiento

La arquitectura heredada es la de `openai/whisper-base`: un transformer encoder-decoder disenado para transcripcion automatica del habla, tal y como reflejan las etiquetas `whisper` y `automatic-speech-recognition` y la propiedad `base_model: openai/whisper-base`. El fine-tune planificado era especifico para frances y usaria el dataset `facebook/multilingual_librispeech`, con la metrica WER como criterio de evaluacion.

No se ha publicado entrenamiento ejecutado: la model card indica explicitamente que "there are no weights here: this model was planned, and has not been trained". La receta de entrenamiento preparada (possiblemente con configuracion YAML) esta en el repositorio de GitHub `eborges78/whisper-fr-coreml-slim`, fichero `configs/base-fr.yaml`. No hay informacion sobre numero de tokens, composicion del dataset, tecnicas de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- El repositorio no ofrece pesos, por lo que no tiene capacidades ejecutables propias.
- El modelo base `openai/whisper-base` soporta transcripcion automatica del habla (ASR) en varios idiomas, incluido el frances.
- No hay soporte confirmado de tool calling, function calling ni agentes.
- No hay capacidades especiales adicionales documentadas (vision, audio mas alla de ASR, modo thinking, etc.).
- No se documenta capability multilingue en este fine-tune concreto: su idioma objetivo es unicamente `fr`.

## Casos de uso

- **Evaluacion de recetas de entrenamiento ASR**: el repositorio sirve como referencia para reproducir el fine-tune descrito en `configs/base-fr.yaml` y comparar WER frente a `openai/whisper-base` y `whisper-tiny-french`. Es adecuado como plantilla de experimentacion, no como modelo de produccion.
- **Transcripcion de audio en frances con `openai/whisper-base`**: mientras el fine-tune no exista, se puede usar el modelo base directamente; la model card reporta 28 % de WER en audiolibros french y 27 % en FLEURS-FR, util como linea base para proyectos de ASR en frances.
- **Benchmarking de ASR en dispositivo**: la orientacion `on-device` y `mobile` del proyecto sugiere su uso previsto en aplicaciones moviles con transcripcion local, pero al no haber pesos no se puede desplegar hoy; sirve para disenar el pipeline con el modelo base.
- **Investigacion sobre fine-tuning de Whisper en un solo idioma**: la receta en `configs/base-fr.yaml` y el dataset `facebook/multilingual_librispeech` permiten estudiar tecnicas de especializacion lingüistica y medir el impacto en WER.
- **Comparacion de tamanos de modelo (tiny vs base)**: la model card ofrece cifras comparativas (tiny: 33 %/48 %; base: 28 %/27 %) utiles para decidir el compromiso entre latencia y precision en despliegues moviles.
- **Educacion y divulgacion tecnica**: el articulo enlazado ("Teaching Whisper French for €2, and losing the first word") sirve como ejemplo practico de un entrenamiento de bajo coste y de los errores tipicos (perdida de la primera palabra) en modelos ASR fine-tuned.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks del modelo fine-tuned (no existe), pero si cifras de WER del modelo base y del tiny fine-tuned:

| Modelo | WER audiolibros franceses | WER FLEURS-FR |
|---|---|---|
| `openai/whisper-base` (sin entrenar) | 28 % | 27 % |
| `whisper-tiny-french` | 33 % | 48 % |
| `whisper-base-french` | No entrenado / sin pesos | No entrenado / sin pesos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible para este repositorio, ya que no contiene pesos. Para `openai/whisper-base` (modelo base), la inferencia requiere una GPU de consumo modesto; no se proporcionan cifras concretas en la informacion disponible.
- **GPU recomendadas**: no disponibles en la informacion proporcionada.
- **Consumer GPU**: no hay datos especificos; el proyecto esta etiquetado como `on-device` y `mobile`, lo que sugiere que el objetivo de despliegue es hardware de bajo consumo, pero sin pesos no puede verificarse.
- **Opciones de despliegue**: se menciona `transformers` como libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo. El repositorio de GitHub `whisper-fr-coreml-slim` sugiere un flujo orientado a Core ML / conversion para dispositivos Apple, aunque no se detalla en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR frances | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eborges78/whisper-base-french` | No disponible (sin pesos) | No disponible | No entrenado | MIT | Sin pesos; no ejecutable |
| `openai/whisper-base` | No disponible en la informacion | No disponible | WER 28 % audiolibros, 27 % FLEURS-FR | MIT | Disponible |
| `eborges78/whisper-tiny-french` | No disponible en la informacion | No disponible | WER 33 % audiolibros, 48 % FLEURS-FR | No disponible en la informacion | Disponible |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Sin pesos**: el repositorio no contiene artefactos de modelo; no puede cargarse ni ejecutarse en produccion.
- **Riesgo de confusion en pipelines**: descargar `eborges78/whisper-base-french` en lugar de `openai/whisper-base` provocara fallos por ausencia de pesos.
- **Idioma limitado**: el objetivo es unicamente frances (`fr`); no se documenta soporte multilingue.
- **Riesgo de alucinacion**: no evaluable sin pesos; en modelos Whisper en general existe riesgo de alucinacion en silencios y audios ruidosos, aunque no se documenta explicitamente en esta ficha.
- **Licencia MIT**: permisiva para uso comercial, pero al no haber pesos no hay modelo que usar bajo esa licencia.
- **Dataset y entrenamiento no verificados**: no se confirma que `configs/base-fr.yaml` haya sido ejecutado ni con que resultados.
- **Cifras de WER**: las proporcionadas corresponden al modelo base y a `whisper-tiny-french`, no a este repositorio; no deben atribuirse al fine-tune planificado.

## Enlaces

- Hugging Face: https://huggingface.co/eborges78/whisper-base-french
- Modelo base: https://huggingface.co/openai/whisper-base
- Modelo relacionado: https://huggingface.co/eborges78/whisper-tiny-french
- Repositorio de recetas: https://github.com/eborges78/whisper-fr-coreml-slim/blob/main/configs/base-fr.yaml
- Articulo del autor: https://www.eborges.fr/whisper-french-two-euros/
- Dataset: https://huggingface.co/datasets/facebook/multilingual_librispeech
