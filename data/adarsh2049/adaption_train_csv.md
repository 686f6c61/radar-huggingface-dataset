# Adarsh2049/adaption_train_csv

## Resumen

`adaption_train_csv` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros. Lo publica el usuario Adarsh2049 en Hugging Face y su entrenamiento se ha realizado con AutoScientist, la plataforma de Adaption Labs, sobre un dataset tabular denominado `train.csv` de dominio empresarial (corporate-business al 100 %). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El adaptador se entreno con precision mixta BF16 y pesos maestros FP32, guardados como tensores float32 sin cuantizar, con rango LoRA r=16, alpha=32, dropout=0,05 y 2 epocas sobre 2.604 filas de datos adaptados en formato chat. El objetivo es especializar un modelo pequeno de 2B en tareas de negocio corporativo manteniendo el coste de inferencia del modelo base.

Su relevancia es limitada pero ilustrativa: muestra el flujo tipico de especializacion barata de un LLM pequeno mediante LoRA y evaluacion con win rate frente al base. La model card reporta un win rate del 40 % frente al modelo base en el dominio corporate-business, lo que indica que el adaptador no supera de forma consistente al base en ese conjunto de evaluacion. Ademas, la model card mezcla informacion de otro proyecto (Hinglish Commerce Support Model) con resultados de un modelo distinto (`Qwen/Qwen2.5-0.5B-Instruct`), lo que reduce la fiabilidad de los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B; rango r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el base admite cuantizacion segun su model card |
| Idiomas soportados | en, fr, pt |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de entrenamiento | SFT con LoRA (r=16, alpha=32, dropout=0,05) |
| Dataset de entrenamiento | 2.604 filas, dominio corporate-business (100 %) |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento es un SFT con LoRA sobre los modulos `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`, con rango r=16, alpha=32, dropout 0,05, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,01, batch size 8, 2 epocas y `max_grad_norm` 1. Se entreno en BF16 con pesos maestros FP32 y se guardo el adaptador en FP32 sin cuantizar. `train_on_inputs` es false, es decir, la perdida se calcula solo sobre las respuestas.

Los datos son 2.604 filas en formato chat, todas del dominio corporate-business. No se detalla la composicion del dataset, la procedencia de las filas ni si hubo filtrado o deduplicacion. La evaluacion se hizo sobre un conjunto held-out in-distribution y un conjunto de dominio mas amplio; la unica metrica publicada es un win rate del 40 % frente al modelo base en corporate-business. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en formato chat (rol user/assistant), heredada del modelo base Qwen3.5-2B.
- Especializacion en tareas de dominio empresarial (corporate-business) segun el dataset de entrenamiento.
- Soporte multilingue limitado a ingles, frances y portugues segun los metadatos del repositorio.
- Capacidad de fusionar el adaptador con el base (`merge_and_unload`) para inferencia sin sobrecoste de LoRA.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte de contexto largo mas alla del que ofrezca el modelo base.

## Casos de uso

- Clasificacion y redaccion de documentos corporativos: el adaptador se entreno exclusivamente con datos corporate-business, por lo que puede usarse para generar borradores de comunicaciones internas, resumenes de actas o respuestas a consultas de negocio en ingles, frances o portugues, siempre que el modelo base 2B sea suficiente para la tarea.
- Prototipado rapido de asistentes de dominio: al ser un adaptador de 0,1 GB sobre un base de 2B, permite desplegar un asistente especializado en una GPU consumer sin reentrenar el modelo completo.
- Fine-tuning incremental en pipelines de investigacion: sirve como ejemplo reproducible de un flujo AutoScientist con hiperparametros documentados (r=16, alpha=32, lr=1e-4, 2 epocas) para replicar la receta en otros datasets tabulares.
- Evaluacion comparativa de adaptadores LoRA: el win rate del 40 % frente al base permite usar este adaptador como referencia negativa o linea base en experimentos de especializacion.
- Generacion de respuestas en formato chat para integracion en aplicaciones de soporte interno: el formato de datos es chat y el adaptador se fusiona con `merge_and_unload`, lo que simplifica el despliegue en pipelines de transformers.
- Experimentacion academica sobre SFT de bajo coste: el repositorio documenta la configuracion completa de AutoScientist, util para estudiar el efecto de LoRA en modelos de 2B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Win rate vs. modelo base (corporate-business) | 40 % |
| Evaluacion held-out in-distribution | No disponible (solo se publica el win rate agregado) |
| Evaluacion de dominio amplio | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye ademas resultados de un proyecto distinto (Hinglish Commerce Support Model) medidos sobre `Qwen/Qwen2.5-0.5B-Instruct` (152/200) y sobre `Qwen/Qwen3.5-2B` con este adaptador (176/200) con una rubrica automatizada de 50 preguntas; estos datos corresponden a otro modelo base y a otro dominio, y la propia model card advierte de claves de adaptador ausentes durante la carga, por lo que no deben atribuirse a `adaption_train_csv`.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion 4 bits alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas segun el presupuesto de contexto y batch.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en BF16 y en tarjetas con 4 GB en cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft (con `merge_and_unload`), vLLM tras fusionar el adaptador, llama.cpp u Ollama si se convierte el base fusionado a GGUF, y TGI tras fusionar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_train_csv (este) | LoRA sobre 2B | No disponible | other | Hugging Face, 0 descargas | Win rate 40 % vs. base en corporate-business |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Hugging Face | Modelo base sin especializar |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible | No disponible | Hugging Face | Usado en la model card como baseline de otro proyecto (152/200) |

No se dispone de datos suficientes para comparar con adaptadores LoRA equivalentes de dominio empresarial. La comparativa se limita al modelo base y al baseline citado en la model card, que pertenece a otro experimento.

## Limitaciones y advertencias

- El win rate frente al modelo base es del 40 %, inferior al 50 %, lo que sugiere que el adaptador no mejora de forma consistente al base en el conjunto de evaluacion publicado.
- La model card mezcla informacion de dos proyectos distintos (adaption_train_csv y Hinglish Commerce Support Model) y cita resultados medidos sobre otro modelo base (`Qwen/Qwen2.5-0.5B-Instruct`), lo que introduce ambiguedad sobre que metricas corresponden a este adaptador.
- La model card advierte de claves de adaptador ausentes durante la carga con PEFT en el experimento Hinglish; conviene verificar la integridad del adaptador antes de usarlo en produccion.
- La licencia es "other" sin texto explicito en la informacion disponible; es necesario consultar el repositorio para conocer las restricciones de uso comercial.
- El dataset de entrenamiento es pequeno (2.604 filas) y de un unico dominio (corporate-business), por lo que el riesgo de sobreajuste y de degradacion fuera de dominio es alto.
- Riesgo de alucinacion propio de un modelo de 2B sin datos de evaluacion de fidelidad factual.
- Idiomas soportados limitados a en, fr y pt; no se documenta soporte de espanol.
- No se documentan capacidades de tool calling, agentes ni contexto largo, lo que limita su uso en pipelines complejos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Adarsh2049/adaption_train_csv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
- Proyecto Hinglish (citado en la model card, no relacionado directamente): https://huggingface.co/Adarsh2049/hinglish-commerce-support-model
- GitHub del proyecto Hinglish: https://github.com/Adarsh-Singh07/hinglish-commerce-support-model
- Kaggle del proyecto Hinglish: https://www.kaggle.com/code/adarshsingh45/hinglish-commerce-support-model
