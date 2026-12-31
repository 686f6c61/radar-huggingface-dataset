# byjameson/atom-zero-1.5b-instruction-v14-s13

## Resumen

`byjameson/atom-zero-1.5b-instruction-v14-s13` es un adaptador LoRA sobre el modelo base `byjameson/atom-zero-1.5b` (1.500 millones de parametros), desarrollado por el usuario byjameson. No es un modelo autonomo: segun su propia model card, es un componente especializado en formato dentro del pipeline verifier de la version 4.11.0 de Atom Zero, entrenado para tareas de control estricto de formato (conteo exacto de palabras, claves JSON, listas, respuestas enteras).

Su relevancia es acotada: se usa como experto de formato al que el pipeline deriva ciertos prompts cuando la respuesta cumple la regla parseada. La model card advierte explicitamente que el adaptador aislado es inseguro sin la capa de seguridad y que no se reclama ninguna capacidad de codigo, uso de herramientas, seguridad general ni ASI/RSI.

La arquitectura del base no esta detallada en la informacion disponible; el adaptador es un LoRA de rango 32 y alpha 64, con 147.770.496 bytes de pesos, entrenado sobre una mezcla congelada de 5.886 filas durante 800 pasos en una T4 de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer `byjameson/atom-zero-1.5b` |
| Parametros totales | Base: 1,5B (el adaptador LoRA ocupa 147.770.496 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT; requiere modelo base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 aplicado sobre `byjameson/atom-zero-1.5b`. La referencia de inicializacion y KL es la version 4.8.0 v11b s23. El entrenamiento partio de una mezcla congelada v14 de 5.886 filas compuesta por la base v11, el formato v13 y replay dirigido y de seguridad, durante 800 pasos con KL beta 0,2, semilla 13 y una unica GPU T4 gratuita de Kaggle. La model card no documenta la arquitectura interna del modelo base (tipo de transformer, atencion, si es MoE o denso) ni el volumen de tokens de preentrenamiento.

La innovacion del sistema no esta en el adaptador sino en el pipeline que lo orquesta: el verifier de Atom Zero 4.11.0 parsea la respuesta contra reglas de formato (`max_words`, `json_keys`, `contains_all`, respuestas `unknown`) y selecciona este adaptador solo cuando la salida cumple la regla. Los prompts de chat caen al camino base 4.8.0. El gate 4.10.0 anadio dos candidatos muestreados por adaptador y no produjo ganancia adicional respecto a decodificacion greedy en holdout46, lo que sugiere que la mejora procede del parser/verificador, no del escalado en inferencia.

## Capacidades

- Generacion de texto restringida a formatos verificables: conteo exacto de palabras, frases y vinetas, limites de palabras, claves JSON, palabra de apertura, pares de palabras y respuestas con un unico entero.
- Integracion en pipelines de verificacion con seleccion de adaptador condicionada a la regla parseada.
- Replay de seguridad y tareas dirigidas incluidas en el mix de entrenamiento (pero no es el camino de chat ni de seguridad del sistema).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se reclama soporte de codigo, tool calling, uso de agentes ni vision.

## Casos de uso

- Generacion de respuestas con conteo exacto de palabras: el adaptador se usa cuando una prueba de formato exige "exactamente 3 palabras" o similar, y el pipeline valida la salida con el parser antes de aceptar la respuesta.
- Produccion de JSON con claves fijas: se deriva al adaptador cuando se necesita un objeto con las claves especificadas y el verificador comprueba que el parseo devuelve exactamente esas claves.
- Comprobacion de limites de longitud: util en pipelines que exigen un maximo de palabras por respuesta y donde el verificador recalcula la longitud del texto generado.
- Respuestas de un unico entero: escenarios de QA numerico breve donde el pipeline comprueba que la salida es un entero y no texto adicional.
- Investigacion sobre verificacion y seleccion de adaptadores: sirve como pieza de estudio en arquitecturas de ensemble guiado por verificador, comparable con las demas variantes v14/v16 del proyecto.
- Evaluacion de format-following en modelos pequenos: util como referencia para medir hasta que punto un adaptador LoRA de 147 MB mejora el cumplimiento de formatos frente al base sin adaptar.

## Benchmarks y rendimiento

Los resultados disponibles son de evaluacion propia del pipeline (holdouts formales de 65 filas) y comparan el adaptador aislado con el pipeline completo:

| Evaluacion | Adaptador aislado | Pipeline completo 4.11.0 |
|---|---|---|
| Holdout49 | 52/65 | 64/65 (targeted 24/25, unknown 5/5) |
| Holdout46 | 60/65 | 64/65 (targeted 25/25, unknown 5/5; el adaptador se selecciona en 7 filas) |
| Holdout45 | 54/65 (targeted 24/25, unknown 4/5, guards benign 13/24) | no aplica en la informacion |
| Holdout44 | 54/65 | no disponible |
| Holdout42 | 49/65 | no disponible |
| Pipeline v18 (evaluacion parcial) | no aplica | 59/65 (base guards 17/24, 12/12, 7/8) |

Condiciones de descarte comunicadas: el adaptador aislado no alcanza el umbral de 58/65 y degrada filas de guard benignas. El gate 4.10.0 de dos candidatos muestreados no mejoro los resultados greedy en holdout46. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador solo pesa unos 147 MB; el modelo base de 1,5B debe cargarse aparte.
- VRAM estimada para el modelo base en precisiones habituales: no disponible en la informacion proporcionada; en fp16 un modelo de 1,5B suele ocupar del orden de 3-4 GB con cache, pero no se documenta.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una T4 de Kaggle, lo que indica que el adaptador se puede entrenar en GPU consumer/datacenter de gama media.
- Cabeza en GPU consumer: previsiblemente si, dado el tamano del base, aunque no hay datos oficiales de consumo de VRAM ni de rendimiento.
- Opciones de despliegue: la ruta documentada es `transformers` + `peft` (`PeftModel.from_pretrained`) y la CLI `atomzero-verify-chat` del paquete `atomzero[hf]==4.11.0`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| atom-zero-1.5b-instruction-v14-s13 | Adaptador LoRA sobre base 1,5B | no disponible | no disponible | Experto de formato en pipeline verificador | Hugging Face, 61 descargas |
| atom-zero-1.5b-instruction-v16-hard-s17 | Adaptador sobre el mismo base | no disponible | no disponible | Adaptador "hard" complementario en el mismo pipeline | Hugging Face (mencionado en la model card) |
| atom-zero-1.5b (base) | 1,5B | no disponible | no disponible | Base de preentrenamiento del que dependen ambos adaptadores | Hugging Face |

No se dispone de model card detallada de los adaptadores de la competencia ni de modelos comparables publicos de control de formato con los que establezca una comparativa numerica fiable; la informacion disponible solo permite esta comparacion a nivel de componente del mismo proyecto.

## Limitaciones y advertencias

- El adaptador aislado no supera el umbral 58/65 y degrada filas de guard benignas; la model card lo declara inseguro sin la capa de seguridad.
- No es un modelo de chat ni de seguridad: los prompts conversacionales deben ir al camino base 4.8.0, no a este adaptador.
- No se reclaman habilidades de codigo, uso de herramientas, seguridad general ni capacidades ASI/RSI; cualquier evaluacion externa fuera de ese perfil no tiene respaldo.
- La licencia no esta indicada, lo que impide evaluar restricciones de uso comercial y redistribucion; es un riesgo a resolver antes de integrarlo en produccion.
- El repo tiene un tamano de 0,1 GB y solo 61 descargas: escaso escrutinio externo y bajo nivel de validacion independiente.
- Requiere dependencia del modelo base y del paquete `atomzero[hf]==4.11.0`; el pipeline se documenta en versiones concretas y puede tener cambios incompatibles entre releases.
- El contexto maximo, los idiomas y la cuantizacion no estan documentados, por lo que no se puede garantizar comportamiento en ventanas largas ni en idiomas distintos del usado en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v14-s13
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Release v4.9.0: https://github.com/byjameson/atom-zero/releases/tag/v4.9.0
- Sitio del proyecto: https://byjameson.github.io/atom-zero/
- Paquete PyPI (v4.9.0): https://pypi.org/project/atomzero/4.9.0/
- Demo de document-QA en ModelScope: https://modelscope.cn/studios/byjameson/atomzerodemo
- Colaboradores de computo: https://www.hessian.ai/ y https://lium.io/
