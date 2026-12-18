# harshpatel2898/gemma-4-e4b-edit-lora-gold-sft

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-gold-sft` es un adaptador LoRA (PEFT) sobre el modelo Gemma 4 E4B en su variante cuantizada QAT int4 (`google/gemma-4-E4B-it-qat-w4a16-ct`), publicado por el autor independiente harshpatel2898 junto con el paper *Small Coding Agents Fail at the Edit, Not the Search*. Su proposito es acotado: servir como evidencia reproducible de un resultado negativo en fine-tuning de edicion de codigo, no como un modelo mejorado para programar.

El adaptador se ha entrenado con SFT sobre 402 pares (prompt de edicion -> edicion de referencia en formato SEARCH/REPLACE) extraidos del dataset `harshpatel2898/sound-swe-tasks`. El resultado reportado en el paper es peor que la linea base: 13,2% de ediciones correctas frente al 20,2% de E4B sin adaptar, con 2 tareas mejoradas y 18 empeoradas (sign test pareado, p < 0,001). Es relevante para investigadores que evalúan agentes de codigo pequenos porque documenta que el cuello de botella esta en el paso de edicion y no en la busqueda, y porque publica receta, logs y datos para verificar y extender el experimento.

El repositorio ocupa 0,1 GB y contiene solo los tensores del adaptador, no pesos completos. El modelo base es el checkpoint QAT int4 de Gemma 4 E4B, con el vision tower descartado durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4; rango 16 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` del stack de texto |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); parametros del modelo base E4B no disponibles en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usa max length 4096 tokens |
| Tipos de cuantizacion | El adaptador se sirve sobre el checkpoint base QAT int4 (w4a16); el adaptador se entrena en bf16 tras dequantizar el base |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 y dropout 0,05 aplicado a las proyecciones de atencion y MLP del stack de texto de Gemma 4. El checkpoint base int4 QAT se dequantiza a bf16 para el entrenamiento y se descarta el vision tower. El trainer construye la mascara de atencion de ventana deslizante propia de Gemma 4 para que entrenamiento y serving coincidan; segun el autor, los log-likelihoods por token coinciden con vLLM dentro de 0,001.

Los datos son 402 ejemplos de entrenamiento y 25 de validacion, divididos por tarea, donde cada ejemplo empareja un prompt de edicion con la edicion de referencia SEARCH/REPLACE de una correccion que cae dentro de una unica region. Se excluyen las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue se repite en alguna tarea de test. Hiperparametros: AdamW, learning rate 0,0001, 2 epocas, acumulacion de gradiente 8, warm-up del 5% seguido de coseno, perdida solo sobre tokens de completado, longitud maxima 4096, semilla 42. Se conserva el adaptador con mejor perdida de validacion. No se reportan datos sobre volumen total de tokens de preentrenamiento del modelo base ni sobre composicion del dataset original de Gemma 4.

## Capacidades

- Generacion de ediciones de codigo en formato SEARCH/REPLACE dado un issue y una region de codigo concreta.
- Aplicable como adaptador de un modelo base de chat (variante `-it`) con capacidades generales de generacion de texto y conversacion heredadas de Gemma 4 E4B.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion proporcionada.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de vision en el adaptador (el vision tower se descarto en el entrenamiento).
- Capacidades multilingues: no disponibles.
- Capacidad especial: el adaptador esta pensado para evaluacion de edicion en pipelines de reparacion de programas, no para uso general.

## Casos de uso

- Reproduccion de resultados negativos en investigacion: cargar el adaptador sobre `google/gemma-4-E4B-it-qat-w4a16-ct` con vLLM y ejecutar las 100 tareas de test del paper para verificar el 13,2% de ediciones correctas frente al 20,2% del base.
- Estudio del cuello de botella de edicion en agentes de codigo: usar el adaptador como punto de partida para comparar politicas de busqueda frente a politicas de edicion en modelos pequenos.
- Extension del experimento de fine-tuning: partir de la receta publicada (LoRA r=16, lr 0,0001, 2 epocas, 402 ejemplos) y variar rango, datos o longitud de entrenamiento para buscar si el resultado negativo se invierte.
- Analisis de seleccion en tiempo de test: reproducir la comparativa de CodeT (26 tareas resueltas con el base frente a 23 con el adaptador) para estudiar como el muestreo multiple interactua con adaptadores degradados.
- Auditoria de calidad de datos SFT: comparar la tasa de ediciones usables (92% base frente a 81% adaptador) para diagnosticar si los pares de referencia del dataset `sound-swe-tasks` introducen sesgos.
- Docencia y divulgacion sobre evaluacion de agentes: usar el par base/adaptador como ejemplo controlado de como un SFT con pocos cientos de ejemplos puede degradar una tarea especializada.

## Benchmarks y rendimiento

Resultados del paper (Tabla 4), evaluados sobre 100 tareas de test con el mismo grader de competicion y las mismas regiones y prompts que la ejecucion base `ers_e4b_ft_base_nothink`:

| Metrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edicion muestreada | 20,2% | 13,2% |
| Tareas mejoradas / empeoradas (sign test pareado) | - | 2 / 18 (p < 0,001) |
| Ediciones usables (aplican y cambian la region) | 92% | 81% |
| Tareas resueltas tras seleccion CodeT | 26 | 23 |
| Tareas con al menos una edicion propia correcta | 27 | 22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al servirse sobre el checkpoint QAT int4 w4a16 de Gemma 4 E4B, el consumo depende del base, no del adaptador (0,1 GB adicionales).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<repo>`; el autor indica que la imagen estandar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration` y que uso el wheel de la competicion. Los tensores siguen nombres estandar de PEFT (`base_model.model.model.language_model.layers.*`), por lo que `PeftModel.from_pretrained` sobre el mismo base deberia cargarlos, aunque solo se valido la ruta de vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| Adaptador `gemma-4-e4b-edit-lora-gold-sft` | LoRA sobre Gemma 4 E4B | No disponible (repo 0,1 GB) | No disponible (entrenamiento a 4096) | 13,2% ediciones correctas; 23 tareas con CodeT | Apache-2.0 |
| Gemma 4 E4B base (`google/gemma-4-E4B-it-qat-w4a16-ct`) | Modelo base QAT int4 | No disponible | No disponible | 20,2% ediciones correctas; 26 tareas con CodeT | Apache-2.0 |
| Otros adaptadores LoRA de edicion de codigo | LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el adaptador no mejora a E4B como programador: degrada la tasa de ediciones correctas del 20,2% al 13,2% y empeora 18 tareas frente a 2 mejoradas.
- Entrenado con solo 402 ejemplos; el resultado negativo puede no generalizar a otros volumenes de datos o hiperparametros.
- La evaluacion se limita a 100 tareas de test de un unico dataset (`sound-swe-tasks`) y a un unico paso de edicion; no cubre tareas de busqueda ni agentes completos.
- El adaptador se sirvio solo con vLLM 0.19.1 y el wheel de la competicion; la ruta con `PeftModel.from_pretrained` no fue validada por el autor.
- El vision tower del modelo base se descarto durante el entrenamiento, por lo que el adaptador no aporta capacidades multimodales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4; el uso comercial del adaptador queda sujeto a la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-gold-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset de tareas: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Codigo del paper: https://github.com/harshpatel1692/gemma4-editwall
- Receta de fine-tuning: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough del paper: https://gemma4-editwall.harshpatel.live
