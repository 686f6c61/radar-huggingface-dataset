# Gronoby/qwen3.5-0.8b-gsm8k-dpo

## Resumen

Gronoby/qwen3.5-0.8b-gsm8k-dpo es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Gronoby. El objetivo declarado es mejorar el razonamiento aritmetico de tipo GSM8K en un modelo de 0,8 mil millones de parametros, dentro de un ejercicio academico (LLM MIPT HW4, version independiente). Se trata, por tanto, de un adaptador experimental y no de un checkpoint completo.

El adaptador se entrena con TRL DPOTrainer sobre 96 tareas de estilo GSM8K y 48 pares de preferencias generados a partir de 384 muestreos del modelo base. El resultado reportado por el autor es una precision de desarrollo de 0,3600 frente a 0,3967 del modelo base (prueba de McNemar con p=0,228, es decir, sin diferencia estadisticamente significativa) y una tasa de formato de respuesta del 0,970. El autor indica que configuraciones con learning rate mas alto alcanzaron entre el 47 % y el 51 % de precision, pero degradaron el formato de respuesta, por lo que se opto por la configuracion conservadora.

Es relevante ahora por su valor como caso practico reproducible de post-entrenamiento con DPO sobre un modelo pequeno (0,8B) y por su foco en un requisito de formato estricto (`#### <number>`), aunque no supone una mejora demostrada sobre el modelo base y no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-0.8B (transformer decoder-only segun el modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max_length=640 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA; libreria peft) |

Datos adicionales del adaptador: rango r=16, alpha=32, dropout 0,05, target "all-linear".

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout de 0,05 aplicado a todas las capas lineales del modelo base Qwen3.5-0.8B. Se entrena con el DPOTrainer de TRL (beta=0,1, learning rate 1e-5, 4 epocas, 96 pasos, batch size 2, max_length=640) en precision fp32 con gradient checkpointing, en configuracion compatible con GPU T4 (los kernels FLA del hub se desactivan en el codigo del repositorio).

Los datos de entrenamiento consisten en 96 tareas al estilo GSM8K (semilla 20261124) sobre las que se generan 4 soluciones del modelo base por tarea (temperatura 0,85, top_p 0,95, 384 generaciones en total). De esas generaciones se obtienen 48 tareas mixtas y 48 pares de preferencia, construidos comparando la solucion correcta mas corta con una incorrecta aleatoria. La evaluacion de desarrollo reportada es de 0,3600 de precision frente a 0,3967 del modelo base (McNemar p=0,228), con una tasa de formato de respuesta de 0,970. El autor documenta que ejecuciones DPO alternativas con learning rate mas alto lograron entre el 47 % y el 51 % de precision en desarrollo, pero perdieron la tasa de formato de respuesta, motivo por el que representa la configuracion conservadora.

## Capacidades

- Generacion de texto en el modelo base, con el adaptador orientado a respuestas de razonamiento aritmetico.
- Razonamiento paso a paso conciso con formato de respuesta cerrado terminado en `#### <number>`.
- Entrenamiento de preferencias (DPO) para penalizar soluciones incorrectas en tareas de aritmetica de palabras de estilo GSM8K.
- Especificacion de generacion obligatoria para reproducir resultados: plantilla de chat con enable_thinking=False, decodificacion greedy y max_new_tokens=256.
- Capacidad de tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion academica y reproduccion de experimentos DPO: el repositorio incluye predict.py con los argumentos --adapter, --input y --output, lo que permite ejecutar el pipeline completo sobre data/test_inputs.jsonl y comparar con el modelo base.
- Estudio de estabilidad de formato en post-entrenamiento: el trade-off documentado entre precision (47-51 % con learning rate alto) y tasa de formato (0,970 en la version conservadora) sirve como referencia metodologica para disenar experimentos similares.
- Generacion de soluciones aritmeticas en formato fijo: util en pipelines que requieren respuestas parseables con el marcador `#### <number>` para extraer la cifra final automaticamente.
- Investigacion sobre eficiencia de adaptadores LoRA en modelos sub-1B: configura con r=16 y alpha=32 sobre todas las capas lineales y sirve de plantilla de hiperparametros reutilizable.
- Entrenamiento en hardware modesto: el setup (fp32, gradient checkpointing, T4-compatible con kernels FLA desactivados) demuestra un flujo de DPO ejecutable en GPU de gama media.
- Benchmark interno de post-entrenamiento: usar el McNemar p=0,228 reportado como plantilla para comparar significancia estadistica entre base y adaptador con pocos datos (96 tareas).

## Benchmarks y rendimiento

| Metrica | Adaptador DPO | Modelo base | Observacion |
|---|---|---|---|
| Precision en dev (GSM8K-style) | 0,3600 | 0,3967 | McNemar p=0,228 |
| Tasa de formato de respuesta | 0,970 | No disponible | Medida con `#### <number>` |
| Runs DPO con learning rate alto | 0,47 - 0,51 | No disponible | Perdida de tasa de formato |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K oficial, etc.) en la informacion disponible.

## Requisitos de hardware

- El modelo base es de 0,8B parametros; el adaptador LoRA anade un volumen muy reducido de pesos (el tamano del repo aparece como 0,0 GB).
- VRAM estimada: no disponible; el entrenamiento se realizo en configuracion compatible con T4 (fp32 con gradient checkpointing, max_length=640).
- GPU recomendadas: no disponible; el autor solo indica compatibilidad de entrenamiento con T4.
- Opciones de despliegue: inferencia via PEFT (predict.py con `--adapter`); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Nota de despliegue: generacion greedy con max_new_tokens=256 y plantilla de chat con enable_thinking=False; los kernels FLA del hub se desactivan en el codigo del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dev) | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Gronoby/qwen3.5-0.8b-gsm8k-dpo | Base 0,8B + LoRA r=16 | No disponible (max_length de entrenamiento 640) | 0,3600 (base 0,3967) | No disponible | Hugging Face (PEFT) | Adaptador experimental DPO, 96 tareas |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | 0,3967 | No disponible | Hugging Face | Modelo base; el adaptador no supera su precision |
| Alternativas especificas de GSM8K para modelos sub-1B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en desarrollo: 0,3600 frente a 0,3967, con p=0,228 (diferencia no significativa). No hay evidencia de ganancia de rendimiento.
- Se entrena sobre solo 96 tareas y 48 pares de preferencias, por lo que el alcance de generalizacion es muy reducido y el riesgo de sobreajuste al conjunto de desarrollo es alto.
- El modelo base de 0,8B presenta riesgo elevado de alucinacion en razonamiento aritmetico y en tareas fuera del dominio GSM8K.
- Riesgo de format drift: el autor documenta que configuraciones de learning rate mas alto (47-51 % de precision) degradan la tasa de formato de respuesta; en produccion cualquier cambio de hiperparametros deberia validar el formato de salida.
- Validacion requerida: la evaluacion esta limitada a desarrollo (0,3600) y a la metrica de formato (0,970); no se publican resultados en test ni comparativas con modelos de referencia.
- Licencia no disponible: no hay informacion sobre restricciones de uso comercial ni sobre la licencia del modelo base; no debe emplearse en produccion sin aclarar estos terminos.
- Idiomas no documentados; el entrenamiento se realizo sobre tareas de estilo GSM8K y el prompt debe respetar la plantilla indicada.
- Riesgo de sesgos no documentado en la informacion disponible.
- Es un adaptador experimental de un ejercicio academico: no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Gronoby/qwen3.5-0.8b-gsm8k-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la entrega (report.md, experiments.csv, predict.py): no disponible como enlace directo en la informacion proporcionada; se menciona en la model card como "submission repo".
