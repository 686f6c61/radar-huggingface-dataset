# anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro

## Resumen

SketchLoRA-Gemma-4-31B-MMLU-Pro es un conjunto de pesos anonimos publicados para una submission a ICML 2027, que contiene la posterior de un ajuste fino con SketchLoRA sobre el modelo base google/gemma-4-31B-it entrenado en MMLU-Pro (preguntas de opcion multiple). SketchLoRA es un metodo de aprendizaje profundo bayesiano que aproxima la distribucion posterior de los pesos mediante un conjunto de adaptadores LoRA de rango 40, lo que permite estimar incertidumbre y calibrar las predicciones del modelo sin modificar el motor de inferencia.

El repositorio incluye tres posteriores (uno por semilla de entrenamiento) en formato safetensors de 65,6 MB cada uno, almacenando por capa adaptada las entradas inductoras (`z_col`), sus escalas, la media y desviacion estandar de las variables inductoras y la escala de ruido (`lambda`). Cada muestra de la posterior se exporta como un adaptador LoRA estandar que vLLM puede servir directamente, lo que facilita la integracion en pipelines existentes.

Su relevancia radica en que separa la incertidumbre epistémica de la aleatoria en un modelo de 31B parametros, una capacidad poco habitual en adaptadores LoRA convencionales, y lo hace con un coste de almacenamiento muy reducido (0,2 GB en total) frente al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA bayesiana (SketchLoRA) sobre transformer google/gemma-4-31B-it; rango 40, targets q_proj y v_proj |
| Parametros totales | No disponible (adaptador de 65,6 MB por semilla; el modelo base tiene 31B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base google/gemma-4-31B-it; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (posterior bayesiana; exportable a adaptadores LoRA estandar) |

## Arquitectura y entrenamiento

El modelo es un adaptador bayesiano de tipo LoRA de rango 40 aplicado sobre las proyecciones `q_proj` y `v_proj` de google/gemma-4-31B-it. La aproximacion SketchLoRA representa la posterior mediante variables inductoras: cada fichero `posterior.safetensors` contiene cinco tensores por capa adaptada (`z_col`, `_d_col`, `inducing_mean`, `_inducing_sd` y `_lambda`). Al muestrear la posterior se obtienen adaptadores LoRA convencionales que funcionan en vLLM sin cambios en el motor de inferencia.

El entrenamiento se realizo sobre MMLU-Pro (preguntas de opcion multiple) con tres semillas. El checkpoint publicado por semilla es el de menor NLL de validacion: semilla 1 en el paso 1440, semilla 2 en el paso 1260 y semilla 3 en el paso 1080. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en el dominio MMLU-Pro.
- Estimacion de incertidumbre cuantificada mediante muestreo de la posterior (16 muestras por pregunta en el script de evaluacion).
- Calibracion de predicciones, al separar la incertidumbre epistémica de la aleatoria.
- Exportacion directa a adaptadores LoRA estandar servibles en vLLM.
- Razonamiento y capacidades heredadas del modelo base google/gemma-4-31B-it (no detalladas en la informacion disponible).
- No se documenta soporte de tool calling, agentes ni capacidades multimodales en la informacion proporcionada.

## Casos de uso

- Evaluacion de incertidumbre en clasificacion: muestrear 16 adaptadores por pregunta y medir la dispersion de las predicciones para detectar casos de baja confianza antes de dar una respuesta en produccion.
- Filtrado de datos anotados: usar la varianza de la posterior para priorizar ejemplos ambiguos en un conjunto de entrenamiento de opcion multiple.
- Servido con vLLM en produccion: exportar adaptadores y servirlos con `serve_vllm.py`, integrando LoRA bayesiana en un motor ya existente sin reentrenar el modelo base.
- Investigacion en calibracion: reproducir el experimento de MMLU-Pro con `train.py --test` para comparar metricas de calibracion frente a LoRA determinista.
- Seleccion de respuesta en sistemas de QA: elegir la opcion con mayor probabilidad marginal sobre las 16 muestras de la posterior en lugar de usar una unica pasada.
- Deteccion de dominio fuera de distribucion: monitorizar la varianza entre muestras de la posterior como senal de alerta cuando el modelo se enfrenta a preguntas alejadas de MMLU-Pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base google/gemma-4-31B-it requiere VRAM proporcional a 31B parametros segun cuantizacion, no especificada en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (mediante `serve_vllm.py` y adaptadores exportados); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El script de evaluacion emplea 16 muestras de pesos por pregunta, lo que multiplica el coste de inferencia respecto a una unica pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SketchLoRA-Gemma-4-31B-MMLU-Pro | Adaptador de 65,6 MB por semilla sobre base 31B | No disponible | No disponible | Hugging Face (anonimo) |
| SketchLoRA-Qwen3.6-27B-MMLU-Pro | Adaptador sobre base 27B | No disponible | No disponible | Hugging Face (anonimo) |
| SketchLoRA-Qwen3.5-9B-MMLU-Pro | Adaptador sobre base 9B | No disponible | No disponible | Hugging Face (anonimo) |

## Limitaciones y advertencias

- Pesos anonimos: autor, licencia y condiciones de uso no estan publicados, lo que impide verificar si se permite uso comercial.
- Sin resultados de benchmarks ni metricas de calibracion en la informacion disponible, por lo que no se puede confirmar la mejora sobre el modelo base.
- La evaluacion se limita a MMLU-Pro; no hay evidencia de generalizacion a otras tareas.
- El muestreo de la posterior (16 muestras) multiplica el coste computacional de la inferencia.
- Los idiomas soportados no estan documentados.
- Los pesos estan atados a la version concreta de google/gemma-4-31B-it y al uso de `q_proj` y `v_proj` como targets; cambios en el modelo base o en los targets pueden invalidar los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro
- Codigo: https://github.com/anonymouspaper987/SketchLoRA
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- SketchLoRA-Qwen3.5-9B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro
- SketchLoRA-Qwen3.6-27B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro
- SketchLoRA-Qwen3.5-9B-MATH: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH
- SketchLoRA-Qwen3.5-9B-Open-Jev: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev
