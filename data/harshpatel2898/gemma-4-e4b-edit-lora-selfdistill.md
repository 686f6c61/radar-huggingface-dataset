# harshpatel2898/gemma-4-e4b-edit-lora-selfdistill

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-selfdistill` es un adaptador LoRA (PEFT) para el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, publicado por el investigador independiente harshpatel2898 junto con el articulo *Small Coding Agents Fail at the Edit, Not the Search*. El adaptador se entrenó por autodestilacion sobre las propias ediciones correctas verificadas por el grader del modelo base, con el razonamiento eliminado de las completions, y esta orientado a la tarea concreta de generar ediciones SEARCH/REPLACE de codigo a partir de un issue y una region de codigo.

Su relevancia es metodologica y no de rendimiento: el autor lo publica explicitamente como un resultado negativo. En 100 tareas de test, la tasa de ediciones correctas por edicion muestreada bajó del 20,2% (base E4B) al 18,0% (adaptador), con 4 tareas mejoradas frente a 13 empeoradas en un test de signos emparejado (p = 0,049). El adaptador existe para que terceros puedan reproducir y extender ese hallazgo, no para desplegarse como mejora de codificacion.

El repositorio ocupa 0,1 GB, contiene pesos en safetensors con nombres estandar de PEFT y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4; el adaptador cubre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` del stack de texto |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base es E4B, tamano exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de longitud maxima durante el entrenamiento; ventana de contexto del modelo base no disponible |
| Tipos de cuantizacion | el modelo base se distribuye en int4 QAT (w4a16); el entrenamiento se realizo despuensando a bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, con dropout 0,05, aplicado sobre las siete proyecciones lineales del stack de texto del modelo base. El checkpoint int4 QAT de Gemma 4 E4B se desquantizo a bf16 para el entrenamiento y se descarto la torre de vision. El entrenador construye la mascara de atencion de ventana deslizante propia de Gemma 4 para que el entrenamiento y el servicio coincidan; segun el autor, las log-verosimilitudes por token coinciden con las de vLLM dentro de 0,001.

Los datos de entrenamiento son ediciones correctas del propio E4B verificadas por el grader en las tareas de entrenamiento (como maximo 6 por tarea), con el razonamiento eliminado, del dataset `harshpatel2898/sound-swe-tasks` (config `selfdistill_nothink`): 452 ejemplos de entrenamiento y 29 de validacion, divididos por tarea. Se excluyeron las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue se repite en alguna tarea de test. Se uso AdamW con learning rate 0,0001, 2 epocas, acumulacion de gradiente 8, 5% de warm-up seguido de coseno, perdida solo sobre los tokens de completion, longitud maxima de 4096 tokens y semilla 42; se conserva el adaptador con mejor perdida de validacion.

## Capacidades

- Generacion de ediciones SEARCH/REPLACE de codigo a partir de un issue y una region de codigo concreta.
- Reparacion de programas en el marco de tareas tipo SWE-bench (edicion localizada sobre un fichero).
- Generacion de texto heredada del modelo base Gemma 4 E4B, aunque el adaptador solo fue evaluado en la tarea de edicion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en el adaptador.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: el entrenamiento elimina explicitamente el razonamiento de las completions; no se documenta un modo think.

## Casos de uso

- Reproduccion academica del resultado negativo: cargar el adaptador con `PeftModel.from_pretrained` sobre `google/gemma-4-E4B-it-qat-w4a16-ct` y replicar la tabla 4 del articulo con el grader sin modificar, para verificar la caida de 20,2% a 18,0% en ediciones correctas.
- Extension del experimento de autodestilacion: partir de este adaptador y del dataset `selfdistill_nothink` para probar rangos LoRA mayores, mas datos o destilacion con razonamiento, comparando siempre contra la linea base `ers_e4b_ft_base_nothink`.
- Estudio de la "pared de edicion" en agentes pequenos: usar el adaptador como condicion experimental para medir si el cuello de botella esta en la busqueda o en la generacion de la edicion, con el mismo conjunto de 100 tareas y prompts.
- Analisis de la seleccion en tiempo de test (CodeT): el articulo reporta 26 tareas resueltas tras seleccion tanto para la base como para el adaptador, por lo que el adaptador sirve para estudiar como la seleccion compensa ediciones individuales peores.
- Servicio con vLLM para experimentacion: desplegar el modelo base con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<repo>` en vLLM 0.19.1 (la imagen estandar rechaza LoRA sobre `Gemma4ForConditionalGeneration`) para generar ediciones a escala en un banco de pruebas.
- Auditoria de calidad de ediciones: usar las metricas de ediciones usables (92% base frente a 88% adaptador) para disenar filtros que descarten ediciones que no aplican o no cambian la region antes de pasarlas a un grader.

## Benchmarks y rendimiento

Datos de la tabla 4 del articulo (solo paso de edicion; 100 tareas de test, mismas regiones y prompts que la ejecucion base `ers_e4b_ft_base_nothink`, cada edicion muestreada evaluada por el grader sin modificar):

| Metrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edicion muestreada | 20,2% | 18,0% |
| Tareas mejoradas / empeoradas (test de signos emparejado) | — | 4 / 13 (p = 0,049) |
| Ediciones usables (aplican y cambian la region) | 92% | 88% |
| Tareas resueltas tras seleccion en tiempo de test (CodeT) | 26 | 26 |
| Tareas con al menos una edicion propia correcta | 27 | 24 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se distribuye en int4 QAT (w4a16) y el adaptador anade un LoRA de rango 16 sobre siete proyecciones, con un repo de 0,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<ruta>` sobre `google/gemma-4-E4B-it-qat-w4a16-ct`; tambien se indica que `PeftModel.from_pretrained` sobre el mismo modelo base deberia cargar los tensores, aunque solo la ruta de vLLM se uso para los numeros del articulo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base `google/gemma-4-E4B-it-qat-w4a16-ct` | E4B (exacto no disponible) | no disponible | 20,2% ediciones correctas; 26 tareas resueltas con CodeT | Apache-2.0 | Hugging Face |
| Este adaptador (`gemma-4-e4b-edit-lora-selfdistill`) | LoRA rango 16 sobre E4B | 4096 tokens en entrenamiento | 18,0% ediciones correctas; 26 tareas resueltas con CodeT | Apache-2.0 | Hugging Face |
| `ers_e4b_ft_base_nothink` (ejecucion base del articulo) | no disponible | no disponible | linea base de comparacion del articulo | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador no mejora la tasa de ediciones correctas del modelo base (18,0% frente a 20,2%) y empeora mas tareas de las que mejora (4 frente a 13, p = 0,049).
- Tamano de muestra reducido: 452 ejemplos de entrenamiento, 29 de validacion y 100 tareas de test; las conclusiones no son extrapolables sin validacion adicional.
- El adaptador se entreno sin la torre de vision y sin razonamiento en las completions; no se documenta comportamiento en tareas multimodales ni con cadenas de razonamiento.
- La evaluacion se limita al paso de edicion con regiones y prompts fijos; no cubre busqueda, planificacion ni agentes completos.
- La imagen estandar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`; es necesario el wheel de la competicion (vLLM 0.19.1) para servir el adaptador.
- Idiomas soportados no disponibles; no se ha evaluado el comportamiento multilingue.
- Licencia Apache-2.0 heredada de Gemma 4: revisar los terminos del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-selfdistill
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Codigo del articulo: https://github.com/harshpatel1692/gemma4-editwall
- Receta de fine-tuning: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
