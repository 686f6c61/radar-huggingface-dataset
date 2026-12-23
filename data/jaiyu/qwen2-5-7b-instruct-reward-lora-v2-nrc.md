# jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC

## Resumen

Qwen2.5-7B-Instruct-reward-lora-v2-NRC es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct para una tarea muy concreta: asignar una puntuacion de 1 a 7 (word-rating) a palabras del conjunto de datos WorryWords / motivacion, orientado a construir una funcion de recompensa. Lo publica el usuario jaiyu en Hugging Face con licencia Apache 2.0.

No es un modelo generativo de proposito general, sino un ajuste fino ligero (r=8, alpha=16) sobre las proyecciones de atencion del transformer Qwen2.5-7B-Instruct, entrenado con 4.313 ejemplos de entrenamiento, 479 de validacion y 1.000 de test bloqueados. La relevancia practica esta en su uso como reward model o scorer para pipelines de evaluacion de palabras, no como asistente conversacional.

El adaptador responde en formato JSON `{"<word>": <rating>}` siguiendo un prompt zero-shot concreto (prompt 0 del experimento de rating de 2026-07-13), y reporta un MAE de 0,409 y una correlacion de Pearson de 0,873 sobre el conjunto de test de 1.000 palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B (modelo base); LoRA r=8 sobre q_proj, k_proj, v_proj, o_proj |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_length de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El ajuste se realiza mediante LoRA con rango 8, alpha 16, dropout 0,0 y modulos objetivo q_proj, k_proj, v_proj y o_proj. El entrenamiento usa learning rate 1e-4 con schedule constante, batch efectivo de 16 (batch 2 con acumulacion de gradiente 8), longitud maxima de 1024 tokens, semilla 42 y 3 epocas planificadas y ejecutadas.

Los datos provienen de los splits filtrados de NRC (`data/splits_nrc`): 4.313 palabras de entrenamiento, 479 de validacion y 1.000 de test que no se tocaron durante el entrenamiento ni la seleccion de modelo. Se emplea el prompt zero-shot 0 del experimento de rating de 2026-07-13 (`qwen_prompt0.json`), con mensaje de sistema y mensaje de usuario `Word: <word>`, y decodificacion greedy (equivalente a temperatura 0). La seleccion de la epoca 3 se hizo sobre validacion (MAE 0,389 de media entre los cuatro modelos frente a 0,394 en la epoca 2 y 0,461 en la epoca 1).

## Capacidades

- Prediccion de puntuaciones de palabras en escala 1-7 (word-rating) para la tarea de recompensa definida en WorryWords / motivacion.
- Salida estructurada en JSON con el formato `{"<word>": <rating>}`.
- Funciona como reward model o scorer para evaluacion automatizada de palabras.
- Capacidad generativa heredada del modelo base Qwen2.5-7B-Instruct (razonamiento, codigo, multilingue), aunque el adaptador esta especializado en la tarea de rating.
- No se documenta soporte especifico de tool calling, agentes o vision en la informacion proporcionada.

## Casos de uso

- Evaluacion de palabras en estudios de motivacion: el adaptador puntua palabras individuales en escala 1-7 con un MAE de 0,409 sobre test, util para sustituir o complementar anotacion humana en experimentos de linguistica psicologica.
- Construccion de funciones de recompensa en RLHF: al producir una puntuacion numerica calibrada (Pearson 0,873), puede integrarse como reward model en pipelines de entrenamiento por refuerzo.
- Filtrado y priorizacion de lexicos: permite ordenar listas de palabras por relevancia percibida en la dimension WorryWords sin revision manual.
- Analisis de sesgos en datasets de palabras: al comparar las predicciones del modelo con medias de anotadores humanos se detectan palabras con discrepancia sistematica.
- Validacion de corpus en investigacion: puntuacion automatica de miles de palabras para estudiar correlaciones con variables psicometricas.
- Linea base en experimentos de rating: sirve como referencia cuantitativa (MAE, RMSE, Pearson, Spearman) frente a otros modelos evaluados en el mismo pipeline `jev_pipeline.metrics.compare_predictions`.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7):

| n | MAE | RMSE | Pearson | Spearman |
|---:|---:|---:|---:|---:|
| 1000 | 0,409 | 0,519 | 0,873 | 0,869 |

Historial de validacion (n=479):

| Epoca | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|
| 1 | 0,461 | 0,575 | 0,869 | 0,867 |
| 2 | 0,423 | 0,527 | 0,874 | 0,868 |
| 3 (seleccionada) | 0,400 | 0,499 | 0,879 | 0,882 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM; el adaptador LoRA anade una cantidad marginal (r=8 sobre 4 proyecciones).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB seria necesario cuantizar el modelo base, aunque no se documentan cuantizaciones especificas del adaptador.
- Opciones de despliegue: transformers + peft (carga del adaptador con `PeftModel.from_pretrained` sobre el base en bfloat16); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico de una tarea (word-rating 1-7 sobre WorryWords) y no se han publicado comparativas frente a otros reward models o adaptadores LoRA en la model card.

## Limitaciones y advertencias

- El adaptador esta entrenado para un prompt concreto (prompt 0 del experimento de 2026-07-13) y decodificacion greedy; usarlo con otros prompts o temperaturas puede degradar el rendimiento.
- La salida esperada es JSON `{"<word>": <rating>}`; no es un asistente conversacional y no debe emplearse como tal.
- Riesgo de alucinacion en la puntuacion si la palabra de entrada queda fuera de la distribucion de WorryWords/NRC.
- Sesgos heredados del modelo base Qwen2.5-7B-Instruct y del dataset NRC filtrado; no se documenta analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse.
- No se documentan idiomas soportados ni longitud de contexto efectiva del adaptador.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o ser muy pequenos; conviene verificar la disponibilidad real de los ficheros antes de usarlo en produccion.
- No hay informacion sobre cuantizacion, latencia ni throughput; para despliegue en produccion habria que medirlos directamente.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-reward-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
