# karthikeya1212/Quantum-Intelligence

## Resumen

Quantum-Intelligence es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario karthikeya1212. No es un modelo completo, sino un conjunto de pesos de ajuste fino que debe cargarse junto al modelo base para su uso. El adaptador ha sido entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un dataset llamado quantum_mutation_diagnosis y quantum_prompt_templates.

El objetivo declarado es especializar al modelo base de 4.000 millones de parametros en tareas relacionadas con diagnostico de mutaciones cuanticas y plantillas de prompts cuanticos. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA de rango 32 en FP32 y no con pesos completos. Es relevante para desarrolladores que quieran un ajuste ligero y reutilizable sobre Qwen3.5-4B sin necesidad de reentrenar el modelo completo.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; muchos datos tecnicos del modelo base no estan detallados en el repositorio del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador en FP32; modelo base segun el formato elegido al cargarlo |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 (alpha 64, dropout 0) |
| Modulos entrenables | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El ajuste se realizo con LoRA de rango 32 (alpha 64, dropout 0) sobre los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se ejecuto en precision mixta BF16, con pesos maestros FP32 guardados directamente como tensores FP32 sin cuantizacion.

Los hiperparametros registrados en la configuracion de AutoScientist son: 3 epocas, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max_grad_norm 1 y batch_size "max". Se realizaron 5 evaluaciones durante el entrenamiento. El dataset de entrenamiento contiene 86.469 filas en formato chat, con la siguiente distribucion por dominio: science 52%, code 31%, how-to 5%, writing-editing-communication 3%, other 3%, corporate-business 2%, medical 2%, culture 1%, personal-growth 1%, language 1%, math 0%, technology 0%, governance 0%, academic-education 0% y data-analysis-visualization 0%. No se indica el numero total de tokens ni si hubo etapas de RLHF o DPO; el metodo declarado es unicamente SFT.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, heredada del modelo base Qwen3.5-4B.
- Especializacion en el dominio de diagnostico de mutaciones cuanticas y plantillas de prompts cuanticos, segun el dataset de entrenamiento.
- Razonamiento y generacion de codigo, con peso significativo en el dataset (31% code, 52% science).
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.
- Soporte de tool calling y comportamiento de agente: no disponible en la informacion proporcionada (depende del modelo base y no se documenta en la model card).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Diagnostico asistido de mutaciones cuanticas: el adaptador ha sido entrenado especificamente sobre el dataset quantum_mutation_diagnosis, por lo que puede usarse como asistente de analisis en ese dominio concreto, cargando el LoRA sobre Qwen3.5-4B y consultando en formato chat.
- Generacion de plantillas de prompts cuanticos: el dataset quantum_prompt_templates sugiere que el modelo puede producir plantillas estructuradas para experimentos o simulaciones cuanticas, util en flujos de trabajo de investigacion.
- Asistente cientifico generalista: dado que el 52% del dataset es de dominio science, el adaptador puede emplearse en tareas de divulgacion o apoyo a la investigacion cientifica, aunque con las cautelas de un ajuste ligero.
- Generacion y revision de codigo cientifico: con un 31% de datos de codigo, puede integrarse en pipelines de asistencia a la programacion orientada a calculo cientifico o simulacion.
- Prototipado rapido de asistentes especializados: al ser un adaptador de 0,2 GB, permite experimentar con especializacion de dominio sin desplegar un modelo completo nuevo, cargando y descargando el LoRA segun la tarea.
- Evaluacion comparativa de tecnicas de ajuste: util para investigadores que quieran reproducir o comparar el pipeline de AutoScientist frente a otros metodos de SFT/LoRA sobre el mismo modelo base.
- Educacion y documentacion tecnica: el modelo puede emplearse para explicar conceptos de computacion cuantica en ingles, aprovechando la mezcla de datos de ciencia y how-to.

## Benchmarks y rendimiento

La model card incluye una unica metrica de evaluacion: win rate frente al modelo base en el dominio science.

| Dominio | Win rate vs. modelo base |
|---|---|
| science | 33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 33% en science indica que, en la evaluacion realizada, el adaptador no supera al modelo base en la mayoria de comparaciones; conviene interpretarlo con cautela dado que no se detalla el protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8-10 GB en FP16/BF16 y alrededor de 3-5 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100, H100 o similares para FP16/BF16 con contexto largo; RTX 4090 o RTX 3090 suficientes para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; en 16-24 GB en FP16.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card con merge_and_unload), vLLM tras fusionar el adaptador, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quantum-Intelligence (este adaptador) | LoRA sobre 4B | No disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Segun el modelo base | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3.5-4B | LoRA sobre 4B | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- El win rate frente al modelo base en science es del 33%, lo que sugiere que el ajuste no mejora de forma consistente al modelo base en la evaluacion reportada.
- La licencia es "other" sin texto adicional en la model card; es necesario revisar los terminos exactos antes de cualquier uso comercial.
- El modelo esta etiquetado solo en ingles; el rendimiento en castellano no esta documentado.
- El dataset de entrenamiento tiene una distribucion muy sesgada hacia science (52%) y code (31%), con dominios como math, technology o governance por debajo del 1%.
- Al ser un adaptador LoRA, cualquier limitacion del modelo base Qwen3.5-4B (alucinaciones, sesgos, contexto maximo) se hereda.
- No se documenta el protocolo de evaluacion ni el tamano del conjunto de test, lo que dificulta interpretar el win rate.
- Riesgo de alucinacion en dominio cuantico: el ajuste sobre un dataset especifico no garantiza precision factual en afirmaciones cientificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karthikeya1212/Quantum-Intelligence
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento Adaption Labs: https://adaptionlabs.ai
