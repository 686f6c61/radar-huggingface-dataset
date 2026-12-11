# Devanshh19/adaption_v5_train

## Resumen

`adaption_v5_train` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-9B`, un transformer denso de aproximadamente 9.000 millones de parametros. Lo desarrolla el usuario Devanshh19 utilizando AutoScientist, la herramienta de entrenamiento automatico de Adaption Labs, y esta publicado en Hugging Face bajo licencia "other". No se trata de un modelo independiente, sino de un conjunto de pesos de adaptacion de bajo rango que deben combinarse con el modelo base para funcionar.

El adaptador esta especializado en tres dominios: corporate-business (54% del dataset de entrenamiento), legal (38%) y transportation (9%), con un total de 15.679 filas de datos en formato chat. Su proposito es ajustar el comportamiento del modelo base hacia tareas de esos sectores verticales, presumiblemente en tareas de generacion y asistencia conversacional especializada.

Es relevante ahora porque ejemplifica el flujo de trabajo de ajuste fino automatizado con LoRA sobre modelos de la familia Qwen 3.5, y porque el repositorio incluye la configuracion completa de hiperparametros y el desglose del dataset, lo que permite evaluar su reproducibilidad. El tamano del repositorio es de 0,3 GB, coherente con un adaptador LoRA de rango 32. No hay informacion publicada sobre la longitud de contexto efectiva del adaptador, que hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el base tiene ~9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un modelo de lenguaje autoregresivo de arquitectura transformer densa. El ajuste se realizo con LoRA de rango 32 y alpha 64, sin dropout, sobre los modulos `k_proj`, `q_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj`. El entrenamiento fue SFT (supervised fine-tuning) en formato chat, con `train_on_inputs` desactivado, dos epocas, learning rate de 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio de 0,03, weight decay 0 y max grad norm 1. Se realizaron 5 evaluaciones intermedias.

El dataset de entrenamiento consta de 15.679 filas con distribucion por dominio: corporate-business 54%, legal 38% y transportation 9%. No se especifica el numero de tokens totales ni la composicion linguistica del corpus. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el proceso es exclusivamente SFT supervisado. La innovacion tecnica principal es el uso de AutoScientist de Adaption Labs para automatizar la seleccion de hiperparametros y el pipeline de entrenamiento, con trazabilidad mediante job_id y training_experiment_id.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen3.5-9B.
- Especializacion en contenido de los dominios corporate-business, legal y transportation, segun la distribucion del dataset de entrenamiento.
- Ajuste fino supervisado sobre instrucciones en formato chat, lo que permite respuestas alineadas con el estilo de los datos de entrenamiento.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling) potencialmente preservadas, aunque no verificadas en la informacion disponible.
- Capacidades multilingues: no disponibles de forma especifica para el adaptador; dependen del modelo base.
- No se documentan modos especiales como thinking mode, vision o audio para este adaptador.

## Casos de uso

- Asistencia en redaccion de documentos corporativos: el adaptador se ha entrenado mayoritariamente con datos de corporate-business, por lo que puede generar borradores de informes, correos y resumenes con el registro y terminologia de ese dominio.
- Soporte en tareas legales de primer nivel: con un 38% del dataset dedicado a legal, es adecuado para resumir contratos, extraer clausulas o redactar borradores sujetos a revision humana posterior.
- Clasificacion y etiquetado de textos de transporte: el 9% del corpus de transportation permite usar el adaptador para categorizar incidencias, descripciones de envios o documentacion logistica.
- Generacion de respuestas en un chatbot vertical: al estar entrenado en formato chat, puede integrarse en un pipeline de atencion al cliente especializado en los tres dominios, combinado con el modelo base para tareas generales.
- Prototipado rapido de asistentes sectoriales: al ser un adaptador LoRA de 0,3 GB, permite experimentar con especializacion de dominio sin reentrenar el modelo completo, cargandolo y descargandolo sobre el base.
- Investigacion sobre ajuste fino automatizado: el repositorio documenta hiperparametros y configuracion de AutoScientist, lo que lo hace util como referencia reproducible para estudiar el efecto de LoRA r=32 en dominios verticales.
- Evaluacion comparativa de adaptadores: sirve como punto de partida para medir win rates frente al base en tareas de dominio, tal como reporta el autor.

## Benchmarks y rendimiento

El autor reporta una unica metrica de evaluacion: win rate frente al modelo base en el dominio corporate-business.

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 32% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 32% indica que, en la evaluacion realizada, el adaptador supero al base en menos de un tercio de las comparaciones en ese dominio, lo que conviene interpretar con cautela dado que no se detalla la metodologia ni el tamano de la muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa ~0,3 GB; el modelo base Qwen3.5-9B requiere aproximadamente 18 GB en FP16/BF16 y unos 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) suficiente para el base en BF16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) en BF16; en GPUs de 8-12 GB solo mediante cuantizacion del modelo base (GGUF/AWQ/GPTQ).
- Opciones de despliegue: transformers + peft (merge_and_unload para fusionar el adaptador), vLLM y TGI tras fusionar los pesos, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_v5_train (este) | ~9B (base) + LoRA r=32 | no disponible | Adaptador LoRA SFT | other | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Transformer denso | segun modelo base | Hugging Face |
| Adaptadores LoRA equivalentes de dominio | variable | heredado del base | LoRA SFT | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada. La comparacion mas directa es contra el propio modelo base, para el que el autor reporta un win rate del 32% en corporate-business.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar el base `Qwen/Qwen3.5-9B` y fusionar o aplicar los pesos LoRA.
- El win rate reportado (32% en corporate-business) sugiere que el ajuste no mejora de forma consistente al base; conviene validar en el caso de uso concreto antes de desplegar.
- El dataset esta fuertemente sesgado hacia corporate-business y legal (92% combinado), con solo un 9% de transportation; el rendimiento en otros dominios no esta evaluado.
- No se documentan idiomas soportados; el comportamiento multilingue depende del base y del corpus de entrenamiento, no especificado.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en el dominio legal, donde los errores pueden tener consecuencias graves; se requiere revision humana.
- Licencia "other": es imprescindible revisar los terminos exactos antes de uso comercial, ya que no es una licencia estandar como Apache 2.0 o MIT.
- No se especifican sesgos conocidos ni evaluaciones de seguridad; el autor no publica analisis de robustez ni de toxicidad.
- El repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devanshh19/adaption_v5_train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaption Labs (herramienta de entrenamiento): https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
