# devphoenix/adaption_exoplanet_names

## Resumen

`adaption_exoplanet_names` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B por el usuario devphoenix, empleando la plataforma AutoScientist de Adaption Labs. El adaptador se ha ajustado mediante SFT (supervised fine-tuning) sobre un conjunto de datos de 13.159 filas orientado a la generacion de nombres de exoplanetas y contenido cientifico relacionado, con una distribucion de dominios dominada por ciencia (49%), codigo (14%) y matematicas (5%).

El modelo es relevante como ejemplo de adaptacion ligera y de bajo coste sobre un modelo de 4.000 millones de parametros, con el adaptador almacenado en FP32 y pensado para fusionarse con el modelo base antes de la inferencia. El repositorio ocupa 0,4 GB y no registra descargas ni valoraciones en el momento de la consulta, lo que sugiere un experimento reciente o de nicho.

Al tratarse de un adaptador y no de un modelo completo, sus capacidades heredan las del modelo base Qwen/Qwen3.5-4B, y su especializacion se limita al dominio de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128; modelo base de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador en FP32; el modelo base admite las cuantizaciones soportadas por Qwen3.5-4B (no detalladas) |
| Idiomas soportados | en, zh, fr |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El ajuste se realizo con LoRA de rango 64 y alpha 128, dropout 0,05, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento se ejecuto en precision mixta BF16 con pesos maestros FP32, guardando el adaptador directamente en FP32 sin cuantizacion.

Los hiperparametros registrados incluyen 3 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01, max grad norm 1 y `train_on_inputs` desactivado, con formato de datos de chat. El conjunto de entrenamiento consta de 13.159 filas con dominios muy diversos: ciencia (49%), codigo (14%), matematicas (5%), legal (4%), finanzas personales (3%), agricultura (3%) y una cola larga de dominios con porcentajes iguales o inferiores al 2%. Se realizaron 5 evaluaciones durante el proceso (`n_evals: 5`). No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta conversacional en formato chat, heredada del modelo base.
- Especializacion en el dominio de nombres de exoplanetas y contenido cientifico, segun el dataset de entrenamiento.
- Razonamiento y generacion de codigo y matematicas, presentes en el dataset (14% codigo, 5% matematicas).
- Capacidades multilingues limitadas a ingles, chino y frances segun la model card.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de nombres de exoplanetas: el adaptador puede producir nombres candidatos coherentes con las convenciones del dataset de entrenamiento, util en catalogos astronomicos o proyectos de divulgacion cientifica.
- Asistencia en divulgacion cientifica: dado el peso del dominio cientifico (49%), el modelo puede redactar explicaciones sobre exoplanetas y astronomia para publicos no expertos.
- Prototipado rapido de asistentes de nicho: al ser un adaptador LoRA fusionable, permite desplegar un asistente especializado sobre Qwen3.5-4B sin entrenar un modelo completo.
- Generacion de codigo en tareas cientificas: el 14% de datos de codigo del dataset permite abordar scripts de analisis de datos astronomicos, siempre que el modelo base aporte la capacidad general de programacion.
- Traduccion y adaptacion multilingue (en, zh, fr): util para localizar fichas o descripciones de exoplanetas en esos tres idiomas.
- Experimentacion academica con PEFT: sirve como caso de estudio reproducible de SFT con LoRA sobre un modelo de 4B, con hiperparametros y configuracion publicados.
- Evaluacion de pipelines AutoScientist: permite validar el flujo de entrenamiento y evaluacion de Adaption Labs en un dominio concreto.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 41% |

El unico dato publicado es una tasa de victoria del 41% frente al modelo base en el dominio general, lo que indica que el adaptador no supera al modelo base en evaluacion general y que su ganancia se concentra en el dominio especifico de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4B en BF16 requiere del orden de 8-10 GB, y en cuantizacion de 4 bits puede reducirse a unos 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base de 4B es compatible con GPU consumer de gama alta y con GPU de datacenter.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas en cuantizacion, aunque no se detalla en la documentacion.
- Opciones de despliegue: transformers con peft (fusionando el adaptador con `merge_and_unload`), y las soportadas por el modelo base (vLLM, llama.cpp, Ollama, TGI) no confirmadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| adaption_exoplanet_names (LoRA sobre Qwen3.5-4B) | 4B (base) + adaptador r=64 | no disponible | other | Adaptador de nicho cientifico, 0 descargas |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Modelo base sin especializacion |
| Otros adaptadores LoRA sobre Qwen3.5-4B | 4B (base) + adaptador | no disponible | variable | No disponible comparativa concreta |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador muestra una tasa de victoria del 41% frente al modelo base en el dominio general, por lo que puede degradar el rendimiento fuera del dominio de entrenamiento.
- Riesgo de alucinacion en nombres de exoplanetas: el modelo puede inventar designaciones o datos astronomicos no verificados.
- Cobertura linguistica limitada a ingles, chino y frances; el castellano no figura entre los idiomas declarados.
- Licencia "other": no se detallan las condiciones de uso comercial, por lo que debe revisarse antes de un despliegue en produccion.
- El repositorio no registra descargas ni valoraciones, lo que reduce la evidencia externa sobre su calidad.
- No se documentan evaluaciones de sesgo, seguridad ni robustez.
- Al ser un adaptador, requiere cargar el modelo base Qwen/Qwen3.5-4B y fusionarlo o mantenerlo en memoria, lo que incrementa los requisitos de despliegue frente a un modelo independiente.

## Enlaces

- Hugging Face: https://huggingface.co/devphoenix/adaption_exoplanet_names
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
