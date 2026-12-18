# harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think` es un adaptador LoRA (PEFT) para el modelo Google Gemma 4 E4B en su variante cuantizada QAT int4 (`google/gemma-4-E4B-it-qat-w4a16-ct`), publicado por el investigador independiente harshpatel2898 junto con el articulo *Small Coding Agents Fail at the Edit, Not the Search*. El adaptador se entrena mediante autodestilacion sobre las ediciones correctas que el propio modelo base genera (verificadas por el grader de la competicion), incluyendo el canal de razonamiento que las produjo.

El modelo es un experimento de investigacion con resultado negativo declarado explicitamente por el autor: el fine-tuning LoRA sobre unos cientos de ejemplos no mejoro la tasa de ediciones correctas frente al modelo base (23,8 % frente a 23,2 %, p = 0,774 en un test de signos emparejado sobre 100 tareas). Se publica para que el resultado sea verificable y extensible, no como una mejora utilizable en produccion.

El adaptador ocupa 0,1 GB, usa rango LoRA 16 y se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de la pila de texto del modelo base, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B; rango 16, alpha 16, dropout 0,05 |
| Parametros totales | no disponible (adaptador de 0,1 GB; parametros del base no disponibles en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (longitud maxima usada en entrenamiento); contexto maximo del base no disponible |
| Tipos de cuantizacion | int4 QAT (checkpoint base `qat-w4a16-ct`); adaptador en safetensors; el entrenamiento se hizo des dequantizando el base a bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); nombres estandar `base_model.model.model.language_model.layers.*` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Gemma4ForConditionalGeneration`, concretamente sobre la pila de texto del modelo Gemma 4 E4B (la torre de vision se descarta durante el entrenamiento). El checkpoint int4 QAT se deconvoluciona a bf16 para el ajuste. El entrenador construye la mascara de atencion de ventana deslizante propia de Gemma 4 para que entrenamiento y servicio coincidan: los log-likelihoods por token coinciden con los de vLLM dentro de 0,001.

Los datos de entrenamiento son ediciones correctas generadas por el propio E4B y verificadas por el grader (hasta 6 por tarea), con canal de pensamiento y respuesta, del dataset `harshpatel2898/sound-swe-tasks` (config `selfdistill`): 452 ejemplos de entrenamiento y 29 de validacion, divididos por tarea. Se excluyen las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue se repite en una tarea de test. Hiperparametros: AdamW, lr 0,0001, 2 epocas, acumulacion de gradiente 8, warm-up del 5 % seguido de coseno, perdida solo en tokens de completado, longitud maxima 8192 tokens, semilla 42. Se conserva el adaptador con mejor perdida de validacion.

El resultado del articulo (Tabla 4) es un resultado negativo: con el mismo conjunto de regiones y prompts que la ejecucion base (`ers_e4b_ft_base_think`), el adaptador no mejora la tasa de ediciones correctas.

## Capacidades

- Generacion de texto y razonamiento con canal de pensamiento (etiquetas think) heredado del modelo base.
- Edicion de codigo en formato SEARCH/REPLACE: dado un issue y una region de codigo, escribir una edicion.
- Reparacion de programas (program repair) como tarea objetivo del entrenamiento.
- Seleccion en tiempo de test (CodeT): el articulo evalua la seleccion entre ediciones muestreadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision: no disponible en el adaptador (la torre de vision se descarta en el entrenamiento, aunque el base es `Gemma4ForConditionalGeneration`).

## Casos de uso

- Verificacion de resultados de investigacion: reproducir la Tabla 4 del articulo sirviendo el adaptador con vLLM 0.19.1 sobre el checkpoint int4 y comparando la tasa de ediciones correctas con la ejecucion base.
- Estudio de resultados negativos en fine-tuning: usar el adaptador y su `train_log.json` como referencia para analizar por que el LoRA con 452 ejemplos no mueve la tasa de acierto (23,2 % -> 23,8 %).
- Punto de partida para extensiones: cargar los tensores PEFT con `PeftModel.from_pretrained` sobre el mismo base y continuar el entrenamiento con mas datos o mayor rango.
- Evaluacion de agentes de codigo pequenos: el articulo situa el cuello de botella en la edicion, no en la busqueda; el adaptador sirve para experimentos que aisen el paso de edicion con prompts y regiones fijos.
- Analisis de autodestilacion: comparar el efecto de entrenar sobre ediciones correctas propias del modelo frente a datos externos, con el split por tarea ya definido (452/29/100).
- Banco de pruebas de infraestructura LoRA en vLLM: el articulo documenta que la imagen estandar rechaza LoRA sobre `Gemma4ForConditionalGeneration` y que hace falta la wheel de vLLM de la competicion (0.19.1) con `--enable-lora --max-lora-rank 16`.

## Benchmarks y rendimiento

Datos del articulo (Tabla 4), paso de edicion aislado: dado un issue y una region de codigo, escribir una edicion SEARCH/REPLACE. 100 tareas de test, mismas regiones y prompts que la ejecucion base (`ers_e4b_ft_base_think`), cada edicion muestreada evaluada por el grader sin modificar de la competicion.

| Metrica | base E4B | este adaptador |
|---|---:|---:|
| Ediciones correctas por edicion muestreada | 23,2 % | 23,8 % |
| Tareas mejores / peores (test de signos emparejado) | - | 7 / 5 (p = 0,774) |
| Ediciones usables (aplican y cambian la region) | 96 % | 96 % |
| Tareas resueltas tras seleccion en tiempo de test (CodeT) | 26 | 27 |
| Tareas con al menos una edicion propia correcta | 30 | 29 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 0,1 GB y se sirve sobre el checkpoint int4 `google/gemma-4-E4B-it-qat-w4a16-ct`, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible. El articulo solo documenta el servicio con vLLM 0.19.1 sobre el checkpoint int4.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.19.1 (wheel de la competicion) con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<ruta al repo>`; carga alternativa con `PeftModel.from_pretrained` sobre el mismo base (no usada para las cifras del articulo). La imagen estandar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| base E4B (`google/gemma-4-E4B-it-qat-w4a16-ct`) | no disponible | no disponible | 23,2 % ediciones correctas; 26 tareas CodeT | Apache-2.0 | Hugging Face |
| este adaptador | LoRA rango 16 sobre base | 8192 tokens en entrenamiento | 23,8 % ediciones correctas; 27 tareas CodeT | Apache-2.0 | Hugging Face |
| alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base; no se han publicado comparativas con otros adaptadores o modelos de edicion de codigo en la informacion disponible.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador no mejora la tasa de ediciones correctas (23,2 % -> 23,8 %, p = 0,774); no debe presentarse como una mejora de codificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el 4 % de ediciones no usables (no aplican o no cambian la region) se mantiene igual que en el base.
- Limitaciones de contexto o idioma: el entrenamiento usa longitud maxima de 8192 tokens; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4; el uso comercial esta permitido por la licencia, pero el adaptador no aporta mejora funcional.
- Caveats de produccion: el servicio con LoRA requiere vLLM 0.19.1 (wheel de la competicion); la imagen estandar rechaza LoRA sobre `Gemma4ForConditionalGeneration`. Solo se valido la ruta de vLLM para las cifras del articulo; la carga con `PeftModel.from_pretrained` no se probo en las cifras publicadas.
- El adaptador se entreno descartando la torre de vision del modelo base.
- El conjunto de entrenamiento es pequeno (452 ejemplos) y el split excluye 8 tareas de entrenamiento con texto de issue repetido en test; los resultados no son extrapolables a otros dominios.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Codigo del articulo: https://github.com/harshpatel1692/gemma4-editwall
- Receta de fine-tuning: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
