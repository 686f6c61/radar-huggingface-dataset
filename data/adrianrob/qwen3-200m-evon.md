# adrianrob/qwen3-200m-evon

## Resumen

Qwen3-200M-EVON es un modelo de lenguaje de 232,4 millones de parametros (232.430.848 segun los pesos en safetensors) construido sobre la arquitectura Qwen3 y entrenado por el usuario adrianrob. Su particularidad no es el tamano, sino el metodo de entrenamiento: utiliza EVON, un optimizador bayesiano variacional implementado sobre Megatron-LM, en lugar del habitual AdamW. El modelo se ha preentrenado durante 80 tokens por parametro sobre el subconjunto FineWeb-Edu 350BT, con longitud de secuencia 512 y un schedule WSD con un 30 % de fraccion de decaimiento.

El interes del modelo es fundamentalmente metodologico y de investigacion: demuestra que es posible entrenar un transformer pequeno con un optimizador bayesiano aproximado y conservar el estado posterior completo en `optimizer.pt`, lo que permite hacer Bayesian Model Averaging (BMA) mediante muestreo del posterior en lugar de usar unicamente los pesos medios. Los resultados reportados por el autor muestran mejoras marginales pero consistentes frente a los pesos medios y frente a un baseline de 200M entrenado con AdamW en tareas de MARS-M.

Por su escala, no esta pensado para produccion ni para tareas generativas de calidad: es un artefacto de investigacion para estudiar optimizacion bayesiana, calibracion y promediado de modelos en modelos de lenguaje de juguete. La licencia Apache 2.0 permite reutilizarlo libremente, incluido uso comercial, aunque sus capacidades practicas son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (checkpoint Megatron-LM) |
| Parametros totales | 232.430.848 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM crudo), mas `optimizer.pt` con estado posterior |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante pequena, con 232,4 millones de parametros densos. El checkpoint esta en formato Megatron-LM, no en el formato nativo de Hugging Face Transformers, y el tokenizador incluido es `HuggingFaceTB/cosmo2-tokenizer`. Se entreno con el framework `evon-megatron` del grupo team-approx-bayes, usando el optimizador `evon_adam` con `total_batch_size=2048` y la variante `samebatch4+declrcov`.

El preentrenamiento cubre 80 tokens por parametro sobre FineWeb-Edu 350BT, con secuencias de 512 tokens y un schedule de learning rate WSD con 30 % de decaimiento. La innovacion principal es que el repositorio conserva el estado posterior completo de EVON en `optimizer.pt` (covarianza y precondicionador aprendidos), lo que habilita el muestreo del posterior y el BMA. El autor reporta una temperatura calibrada `T* = 1.2724` para el promediado con 128 muestras.

## Capacidades

- Generacion de texto basica a nivel de modelo de 200M de parametros, limitada en calidad y coherencia mas alla de fragmentos cortos.
- Razonamiento y conocimiento factual muy restringidos por el tamano y por el dataset de entrenamiento (FineWeb-Edu, orientado a contenido educativo en ingles).
- Evaluacion mediante eleccion multiple en tareas tipo MARS-M (8 tareas, formato two-shot).
- Soporte de Bayesian Model Averaging: muestreo del posterior almacenado en `optimizer.pt` y promediado calibrado de pesos.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues no documentadas; el entrenamiento con FineWeb-Edu sugiere predominio del ingles.

## Casos de uso

- Investigacion en optimizacion bayesiana: reproducir el entrenamiento con `evon_adam` y comparar el posterior con AdamW en un modelo pequeno y asequible.
- Estudio de Bayesian Model Averaging: usar `optimizer.pt` para muestrear pesos del posterior y medir la ganancia de BMA frente a pesos medios en tareas de eleccion multiple.
- Calibracion de incertidumbre: analizar la temperatura calibrada (`T* = 1.2724`) y el comportamiento de la NLL en tareas MARS-M como caso de estudio de calibracion en modelos pequenos.
- Benchmark de metodos de entrenamiento: servir como baseline controlado de 200M para comparar optimizadores alternativos bajo el mismo dataset y schedule.
- Docencia y experimentacion: modelo ligero para ensenar tecnicas de preentrenamiento, schedules WSD y evaluacion two-shot sin grandes requisitos de computo.
- Pruebas de infraestructura Megatron-LM: validar pipelines de carga de checkpoints crudos, tokenizadores externos y estados de optimizador en entornos de investigacion.

## Benchmarks y rendimiento

Resultados reportados por el autor a 80 tokens por parametro:

| Metrica | Pesos medios | EVON BMA@128 calibrado (T* = 1.2724) |
|---|---:|---:|
| FineWeb-Edu validation loss (T80) | 2.7152 | 2.7141 (-0.001058 nats; 3,04x frente a isotropico ajustado) |
| MARS-M 8 tareas, two-shot macro accuracy | 47,81 % | 47,86 % (+0,74 % frente a 200M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 53,94 % | 53,87 % (+1,02 % frente a 200M AdamW) |
| MARS-M 8 tareas, mean choice NLL | 4.6850 | 4.6787 (-0,0062 de ganancia BMA; -0,0859 frente a 200M AdamW) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los pesos (232M parametros); en bf16/fp16, aproximadamente 0,5 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- El repositorio ocupa 10 GB por incluir `optimizer.pt` con el estado posterior completo; para solo inferencia basta con `model.safetensors` y `config.json`.
- Despliegue: al ser un checkpoint Megatron-LM crudo, requiere conversion a formato Hugging Face Transformers antes de usar vLLM, TGI o llama.cpp; no hay versiones GGUF ni Ollama publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-200M-EVON | 232,4 M | 512 | Optimizador bayesiano EVON + BMA | Apache 2.0 | Hugging Face (adrianrob) |
| Qwen3-0.6B (oficial) | ~600 M | no disponible en esta ficha | Modelo Qwen3 oficial con post-entrenamiento | Apache 2.0 | Hugging Face (Qwen) |
| Baseline 200M AdamW (referencia del autor) | ~200 M | 512 | Entrenamiento estandar con AdamW | no disponible | No publicado como checkpoint independiente en la informacion disponible |

La comparacion con modelos comerciales o de mayor tamano no es significativa por la diferencia de escala y de objetivo (investigacion metodologica frente a uso generativo).

## Limitaciones y advertencias

- Modelo de 232M parametros: calidad generativa muy limitada, propenso a incoherencias y a alucinaciones factuales.
- Entrenado solo sobre FineWeb-Edu durante 80 tokens por parametro: conocimiento del mundo y cobertura linguistica muy restringidos.
- Contexto maximo de 512 tokens, insuficiente para la mayoria de aplicaciones conversacionales o de documentos largos.
- No se documentan sesgos especificos, pero hereda los del corpus FineWeb-Edu (predominio del ingles, sesgos de contenido educativo filtrado).
- El checkpoint esta en formato Megatron-LM crudo: requiere conversion y validacion antes de usarse con herramientas estandar de Hugging Face.
- El archivo `optimizer.pt` es necesario para el flujo BMA; sin el, solo se dispone de los pesos medios y se pierde la funcionalidad principal del modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es apto para produccion por su escala y calidad.
- No hay informacion sobre evaluaciones de seguridad, red teaming ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-evon
- Repositorio del framework de entrenamiento: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
