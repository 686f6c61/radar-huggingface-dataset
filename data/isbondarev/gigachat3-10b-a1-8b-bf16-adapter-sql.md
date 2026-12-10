# isbondarev/gigachat3-10b-a1.8b-bf16-adapter-sql

## Resumen

El repositorio `isbondarev/gigachat3-10b-a1.8b-bf16-adapter-sql` contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `ai-sage/GigaChat3-10B-A1.8B-bf16`, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Sber (ai-sage) con 10 mil millones de parametros totales y 1,8 mil millones de parametros activos por token. El adaptador, segun su nombre, esta orientado a tareas de generacion de SQL, aunque la model card no documenta explicitamente el dataset ni el objetivo concreto del ajuste.

El artefacto es un adaptador PEFT de aproximadamente 0,5 GB, entrenado con LLaMA-Factory durante una sola epoca con un learning rate de 1e-4, batch efectivo de 32 y optimizador AdamW fused con scheduler coseno. Se distribuye en formato safetensors y requiere cargar el modelo base para su uso, lo que implica disponer de los pesos completos del GigaChat3-10B-A1.8B.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion: no hay benchmarks publicados, no se especifican idiomas, el dataset de entrenamiento se denomina generico "user_dataset" y la licencia es "other" sin detallar terminos. Es util principalmente como ejemplo de adaptacion de bajo rango sobre un MoE de GigaChat3 y como punto de partida para quien quiera reproducir un ajuste similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE GigaChat3-10B-A1.8B |
| Parametros totales | no disponible (adaptador de ~0,5 GB; modelo base 10B) |
| Parametros activos | no disponible en el adaptador; modelo base 1,8B activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango no especificado en la model card, entrenado con LLaMA-Factory sobre el modelo base `ai-sage/GigaChat3-10B-A1.8B-bf16`. El modelo base es un transformer de tipo Mixture of Experts con 10B parametros totales y 1,8B activos, disenado por Sber para generacion de texto conversacional en ruso e ingles, aunque la model card del adaptador no confirma estos extremos.

Los hiperparametros de entrenamiento declarados son: learning rate 1e-4, train_batch_size 4, eval_batch_size 8, gradient_accumulation_steps 8 (batch efectivo 32), seed 42, optimizador AdamW_TORCH_FUSED con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup ratio 0,1 y una sola epoca. Las versiones de framework son PEFT 0.18.1, Transformers 4.57.1, PyTorch 2.11.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.2. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional heredada del modelo base GigaChat3-10B-A1.8B.
- Especializacion presumible en generacion de consultas SQL, segun el sufijo "sql" del nombre del repositorio (no confirmado en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas SQL a partir de lenguaje natural: el adaptador se aplicaria sobre el modelo base para traducir peticiones en lenguaje natural a sentencias SQL, aprovechando el ajuste especifico del LoRA. Es el caso de uso mas coherente con el nombre del repositorio, aunque no esta validado por benchmarks.
- Asistencia en entornos de analitica de datos: integracion en herramientas de BI o notebooks para que analistas sin conocimientos profundos de SQL obtengan consultas sobre esquemas de bases de datos relacionales.
- Prototipado interno de pipelines text-to-SQL: serviria como base para experimentar con tecnicas de prompting y evaluacion sobre un modelo ruso de tamano medio, antes de invertir en modelos mayores.
- Reproduccion de experimentos de fine-tuning: el adaptador documenta hiperparametros completos, lo que permite reproducir el entrenamiento con LLaMA-Factory y comparar variantes de rango, learning rate o dataset.
- Educacion e investigacion sobre PEFT: util como ejemplo didactico de como adaptar un MoE de 10B con un adaptador de 0,5 GB y un solo epoch.
- Base para ajustes adicionales: al ser un adaptador LoRA, puede combinarse o continuar entrenandose con datos propios para dominios especificos (por ejemplo, dialectos SQL como PostgreSQL o BigQuery), aunque no hay evidencia publicada de que esto funcione correctamente.

## Benchmarks y rendimiento

El model-index del repositorio declara una entrada `lora_adapter` con `results: []`, es decir, sin resultados numericos. La model card no incluye ninguna tabla de evaluacion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; requiere cargar el modelo base GigaChat3-10B-A1.8B, cuyo consumo depende de la cuantizacion (no documentada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un MoE de 10B en bf16 requeriria en torno a 20 GB de VRAM solo para pesos, por lo que no cabria en GPUs de 8-12 GB sin cuantizacion.
- Opciones de despliegue: el adaptador es compatible con la libreria PEFT y Transformers; el despliegue del modelo base con vLLM, llama.cpp, Ollama o TGI no esta documentado en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| isbondarev/gigachat3-10b-a1.8b-bf16-adapter-sql | Adaptador LoRA sobre MoE 10B/1,8B | no disponible | other | Hugging Face (0 descargas) |
| ai-sage/GigaChat3-10B-A1.8B-bf16 (modelo base) | MoE 10B totales / 1,8B activos | no disponible en esta ficha | no disponible | Hugging Face |
| Otros adaptadores text-to-SQL sobre modelos abiertos | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones "More information needed": no hay descripcion del dataset, del objetivo ni de las limitaciones reales del adaptador.
- El nombre sugiere especializacion en SQL, pero no hay evidencia publicada (benchmarks, ejemplos, evaluacion) que lo confirme.
- Licencia "other" sin terminos explicitos: es imprescindible revisar la licencia del modelo base GigaChat3-10B-A1.8B antes de cualquier uso comercial, ya que el adaptador hereda sus restricciones.
- Riesgo de alucinacion: inherente a los modelos generativos; en generacion de SQL puede producir esquemas, tablas o columnas inexistentes.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento correcto fuera del ruso o el ingles del modelo base.
- Entrenamiento de una sola epoca con dataset generico: alta probabilidad de sobreajuste o de aprendizaje insuficiente, sin validacion publicada.
- Cero descargas y cero likes: no hay senales de uso comunitario ni validacion externa.
- El adaptador no es autonomo: requiere descargar y cargar el modelo base, con el coste de almacenamiento y computo asociado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/isbondarev/gigachat3-10b-a1.8b-bf16-adapter-sql
- Modelo base: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-bf16
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria): https://github.com/huggingface/peft
