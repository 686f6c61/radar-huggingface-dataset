# adrianrob/qwen3-300m-evon

## Resumen

Qwen3-300M (EVON) es un modelo de lenguaje de 321 millones de parámetros derivado de la familia Qwen3 y preentrenado por el usuario adrianrob con el optimizador bayesiano EVON en lugar del habitual AdamW. El modelo se entrena sobre FineWeb-Edu 350BT durante 80 tokens por parámetro (aproximadamente 25 700 millones de tokens), con secuencias de 512 tokens y una planificación de tasa de aprendizaje WSD con un 30 % de decaimiento. Su interés principal no reside en el rendimiento absoluto, sino en el método: EVON mantiene una aproximación de la posterior de los pesos, lo que permite hacer Bayesian Model Averaging (BMA) muestreando múltiples configuraciones de pesos en inferencia.

El checkpoint incluye el estado completo de la posterior en `optimizer.pt`, algo poco habitual en modelos publicados, lo que lo convierte en un banco de pruebas reproducible para investigar promediado bayesiano, calibración y selección de temperatura de muestreo. La model card reporta una mejora marginal pero medible en la pérdida de validación de FineWeb-Edu al aplicar BMA@128 con temperatura calibrada (T* = 1.3346) frente a los pesos medios, y ligeras mejoras en tareas de elección múltiple de MARS-M.

Es relevante ahora porque ofrece, con licencia Apache 2.0 y formato safetensors, un caso de estudio a pequeña escala sobre si el entrenamiento bayesiano aporta ventajas prácticas frente a AdamW en modelos tipo transformer. Al ser un modelo de 300M, es asequible de ejecutar y de reproducir en hardware de consumo, lo que facilita la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), entrenado con Megatron-LM |
| Parametros totales | 321 059 712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia usada en entrenamiento; contexto maximo no confirmado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `optimizer.pt` (estado de la posterior) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion pequena (321M parametros) y se entrena con Megatron-LM usando el fork `team-approx-bayes/evon-megatron`. El optimizador es EVON (`evon_adam`) con `total_batch_size=2048` y la variante `samebatch4+declrcov`. El preentrenamiento se realiza sobre FineWeb-Edu 350BT con `sequence_length=512`, durante 80 tokens por parametro (unos 25 700 millones de tokens), con planificacion WSD y fraccion de decaimiento del 30 %.

La innovacion tecnica es el mantenimiento de una aproximacion de la posterior sobre los pesos (covarianza y precondicionador aprendidos), almacenada en `optimizer.pt`. Esto habilita Bayesian Model Averaging: en lugar de usar los pesos medios, se pueden muestrear varias instancias de la posterior y promediar sus predicciones. La model card reporta una temperatura de muestreo calibrada de T* = 1.3346 para BMA@128. No se documentan detalles sobre RLHF, DPO ni ajuste por instrucciones; el modelo es exclusivamente un checkpoint de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre FineWeb-Edu.
- Razonamiento y conocimiento general limitados por el tamano (321M) y por el corpus educativo de entrenamiento.
- Capacidad de completar tareas de eleccion multiple evaluadas en MARS-M (8 tareas, two-shot).
- Soporte de Bayesian Model Averaging mediante muestreo de la posterior guardada en `optimizer.pt`.
- No hay evidencia en la model card de soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documentan capacidades multilingues especificas; el corpus FineWeb-Edu es predominantemente en ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre optimizadores bayesianos: el modelo sirve como referencia reproducible para comparar EVON frente a AdamW en igualdad de datos y presupuesto de computo, gracias a la publicacion del estado completo de la posterior.
- Experimentos de Bayesian Model Averaging: permite medir el efecto del muestreo de la posterior (BMA@k) sobre la perdida de validacion y la calibracion, con una temperatura de referencia ya calibrada (T* = 1.3346).
- Evaluacion de calibracion y incertidumbre: util para estudiar si la posterior aprendida produce estimaciones de incertidumbre mejores que un modelo entrenado con AdamW, en tareas de eleccion multiple tipo MARS-M.
- Prototipado educativo de bajo coste: con 321M parametros cabe en GPU de consumo, por lo que sirve para docencia o tutoriales sobre preentrenamiento a escala pequena.
- Baseline para ablaciones de datos: al estar entrenado sobre FineWeb-Edu 350BT con un esquema documentado (80 TPP, WSD), puede reutilizarse como linea base en estudios que varian corpus o hiperparametros.
- Generacion de texto de dominio general en entornos con recursos limitados: adecuado para demos o pipelines de bajo rendimiento donde no se requiere alta calidad, aunque con expectativas ajustadas a su tamano.

## Benchmarks y rendimiento

Resultados reportados en la model card (80 TPP):

| Metrica | Pesos medios | EVON BMA@128 calibrado (T* = 1.3346) |
|---|---:|---:|
| Perdida de validacion FineWeb-Edu (T80) | 2.6433 | 2.6422 (-0.001076 nats, 2.20x frente a isotropica ajustada) |
| MARS-M 8 tareas, two-shot macro accuracy | 49.79 % | 49.75 % (+1.08 % frente a 300M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 56.54 % | 56.46 % (+0.60 % frente a 300M AdamW) |
| MARS-M 8 tareas, NLL medio de eleccion | 4.4196 | 4.4171 (-0.0025 de ganancia BMA; -0.1147 frente a 300M AdamW) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 1,3 GB de pesos (321M x 4 bytes), mas overhead de activaciones y KV cache.
- Inferencia en fp16/bf16: aproximadamente 0,65 GB de pesos; cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060 12 GB, RTX 4090, etc.).
- El repositorio ocupa 14,1 GB porque incluye `optimizer.pt` con el estado de la posterior; para inferencia solo es necesario `model.safetensors`.
- Despliegue: compatible con vLLM, TGI o llama.cpp si se convierte a GGUF; el formato nativo es safetensors de Megatron-LM, por lo que puede requerir conversion a un formato Hugging Face estandar.
- Para BMA se necesita cargar varias muestras de la posterior, multiplicando el uso de memoria por el numero de muestras (BMA@128 implicaria 128 evaluaciones, no 128 copias simultaneas si se procesan secuencialmente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3-300M (EVON) | 321M | 512 (entrenamiento) | Apache 2.0 | Entrenado con optimizador bayesiano EVON; incluye posterior |
| Qwen3-0.6B | ~600M | no disponible en esta ficha | Apache 2.0 | Version oficial de Qwen3, mayor tamano |
| SmolLM2-360M | ~360M | no disponible en esta ficha | Apache 2.0 | Alternativa pequena de Hugging Face |
| Modelo base 300M con AdamW | ~300M | 512 | no disponible | Linea base citada en la model card (MARS-M) |

Los datos de contexto y rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparacion se limita a tamano y licencia.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste por instrucciones: no es adecuado como asistente conversacional sin fine-tuning posterior.
- Tamano muy reducido (321M): calidad de generacion y conocimiento factual limitados; alta probabilidad de alucinacion en preguntas factuales.
- Longitud de contexto de entrenamiento de solo 512 tokens; no se documenta extension de contexto.
- Sesgos potenciales heredados de FineWeb-Edu, con sesgo hacia contenido educativo en ingles y posible infrarepresentacion de otros idiomas y registros.
- La ganancia de BMA reportada es marginal (del orden de milesimas de nat en perdida); conviene interpretarla con cautela y no como una mejora sustancial.
- El estado de la posterior (`optimizer.pt`) es necesario para reproducir BMA; sin el, el modelo funciona como un transformer convencional con pesos medios.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre calidad ni sobre el cumplimiento de requisitos regulatorios.
- No hay informacion sobre evaluaciones de seguridad, red teaming ni filtrado de datos.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-evon
- Repositorio de entrenamiento: https://github.com/team-approx-bayes/evon-megatron
- Tokenizer utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset: FineWeb-Edu 350BT (referencia en la model card, sin enlace directo proporcionado)
