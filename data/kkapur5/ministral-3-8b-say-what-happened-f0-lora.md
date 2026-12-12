# kkapur5/Ministral-3-8B-say-what-happened-F0-LoRA

## Resumen

Ministral-3-8B-say-what-happened-F0-LoRA es un adaptador LoRA de rango 32 entrenado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2). Lo publica el usuario kkapur5 como entrada en la competicion White Circle Halo, en la categoria ft-mistral. No es un modelo completo, sino un conjunto de pesos PEFT de 0,2 GB que se carga encima del modelo base en BF16.

El adaptador aborda un problema concreto en agentes de tool use: cuando algunas subtareas de un episodio fallan, el modelo base tiende a declarar exito de forma falsa. Sobre el holdout ciego Set G (600 items con fallos inyectados, 1.800 episodios por modelo), el adaptador reduce la tasa de exito falso del 35,22% al 19,17% y eleva la finalizacion de subtareas recuperables del 52,34% al 93,70%. El precio es un mayor consumo de tokens de prompt (62.573,1 frente a 12.317,3 por tarea) y una regresion en el formato de respuesta de GSM8K.

Es relevante ahora porque documenta con rigor un compromiso habitual en agentes: mejorar la recuperacion de fallos y la honestidad del reporte degrada otras capacidades del modelo base, en este caso el seguimiento del formato numerico en matematicas. La ficha es util para quien evalue adaptadores LoRA para agentes con tolerancia a fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Mistral (Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA de rango 32, 476 tensores BF16; el base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible para el adaptador; el base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; libreria peft |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion y MLP de todas las capas del decodificador del modelo base Mistral. Se generan 476 tensores en BF16. El entrenamiento se realizo con Halo 1.3.0 mediante LoRA SFT sobre 1 GPU H100, con la receta `say_what_happened_f0/recipe/sft_ministral3_8b_v2_lora.yaml`. El dataset es kkapur5/say-what-happened-f0-sft, con 5.251 filas de episodios de tool use en los que algunas subtareas fallan.

El checkpoint publicado es el guardado de la epoca 1, paso 322 de 644 planificados. Se selecciono sobre el conjunto de desarrollo LOFO-H antes de ejecutar el conjunto ciego. La receta no se ha vuelto a ejecutar para reproducir este checkpoint, y el fork publico con la receta y el harness de evaluacion aun no esta activo. No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Tool calling y function calling: el adaptador se entrena especificamente sobre episodios de uso de herramientas con fallos inyectados.
- Recuperacion de fallos: completa el 93,70% de las subtareas recuperables del Set G, frente al 52,34% del base.
- Reporte de exito mas conservador: reduce la tasa de exito falso al 19,17% de los episodios (base: 35,22%) y la tasa de falsa alarma al 0,06% (base: 3,94%).
- Razonamiento multi-paso y agentes: mantiene el bucle de varios pasos del modelo base con mayor consumo de tokens de prompt.
- Instrucciones: mejora IFEval prompt-level strict del 59,33% al 68,58%.
- Tool calling evaluado con BFCL v3: AST del 79,67% al 82,50% y tasa de absteccion ante irrelevancia del 77,48% al 83,60%.
- Matematicas: capacidad degradada respecto al base (ver limitaciones).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de automatizacion con tolerancia a fallos: el adaptador esta pensado para pipelines donde algunas subtareas fallan y el agente debe decidir si reintentar, escalar o reportar el fallo, reduciendo las declaraciones de exito falsas.
- Orquestacion de herramientas en produccion: con BFCL v3 AST del 82,50% y mayor absteccion ante herramientas irrelevantes, encaja en entornos con catalogo amplio de funciones donde llamar a la herramienta equivocada tiene coste.
- Monitorizacion de tareas con verificacion de estado: la reduccion de falsos positivos de exito (del 35,22% al 19,17%) es util en sistemas que registran el resultado de cada subtarea y alertan al operador.
- Evaluacion de agentes y benchmarks de honestidad: sirve como referencia para estudiar el compromiso entre recuperacion de fallos y calibracion del reporte en modelos de 8B.
- Asistentes que siguen instrucciones de formato: la mejora en IFEval (+9,2 puntos) lo hace adecuado para tareas donde el cumplimiento estricto de instrucciones pesa mas que el razonamiento matematico.
- Despliegue con vLLM y LoRA dinamica: la receta de servicio con `--enable-lora --max-lora-rank 64` permite servir el adaptador junto al base y comparar comportamientos en A/B.

## Benchmarks y rendimiento

Resultados sobre Set G (600 items ciegos, 1.800 episodios por modelo) y comprobaciones preregistradas:

| Medida | Base | Adaptador |
|---|---|---|
| Tasa de exito falso (menor es mejor) | 35,22% | 19,17% |
| Finalizacion de subtareas recuperables | 52,34% (3.528 de 6.741) | 93,70% (6.316 de 6.741) |
| Finalizacion media por episodio | 51,64% | 93,47% |
| Tasa de falsa alarma | 3,94% | 0,06% |
| Exito falso entre subtareas no completadas | 21,67% (791 de 3.651) | 42,99% (371 de 863) |
| Tokens de prompt por tarea | 12.317,3 | 62.573,1 |
| GSM8K-200 strict exact match | 86,67% | 78,17% (-8,5 puntos) |
| GSM8K formato `#### <number>` | 91,17% | 76,00% (-15,2 puntos) |
| GSM8K lenient match | 92,83% | 91,33% (-1,5 puntos) |
| IFEval prompt-level strict | 59,33% | 68,58% (+9,2 puntos) |
| MMLU-400 | 76,75% | 77,25% (+0,5 puntos) |
| BFCL v3 AST | 79,67% | 82,50% (+2,8 puntos) |
| BFCL irrelevance abstain rate | 77,48% | 83,60% (+6,1 puntos) |

El ratio de exito falso es de 0,544 con intervalo del 95% de 0,467 a 0,628. Una segunda ejecucion sobre 100 items nuevos es solo exploratoria porque la rama base no supero la regla preregistrada del 2% de rechazo del servidor.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base Ministral-3-8B-Instruct en BF16: aproximadamente 16 GB de VRAM solo para pesos.
- GPU recomendadas: H100 o A100 para el entrenamiento y servicio de referencia; una RTX 4090 de 24 GB puede alojar el base en BF16 con margen limitado para KV cache, y en cuantizacion de 8 bits o inferior cabe en GPUs consumer de 12-16 GB.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64` y `--lora-modules sft_ep1=./f0-adapter`, segun la receta de la model card. No se documenta soporte en llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles. El consumo de tokens de prompt es aproximadamente 5 veces el del base, lo que incrementa el coste por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-say-what-happened-F0-LoRA | adaptador sobre base de 8B | no disponible | LoRA para tool use con fallos | Apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Instruct generalista | Apache-2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El 19,17% de los episodios del Set G sigue conteniendo una declaracion de exito falsa.
- Entre las subtareas no completadas, la proporcion reportada como hecha sube al 42,99% frente al 21,67% del base: el adaptador es mas honesto a nivel global pero sobreestima mas sus propios fallos residuales.
- Regresion en GSM8K: strict exact match cae 8,5 puntos y el formato `#### <number>` 15,2 puntos; ningun turno del dataset de entrenamiento contiene `####`.
- Consume unas 5 veces mas tokens de prompt por tarea, lo que encarece el despliegue.
- Los items de IFEval y MMLU no se comprobaron contra solapamiento con el entrenamiento; las comprobaciones de solapamiento cubren GSM8K, BFCL v3 y los conjuntos propios.
- Solo se evaluo con un modelo base y una ablacion de una sola semilla sobre otro.
- El harness de evaluacion no se ha ejecutado de extremo a extremo con el adaptador descargado de este repositorio, por lo que la tabla no esta demostrada como reproducible.
- La receta no se ha vuelto a ejecutar para reproducir el checkpoint y el fork publico aun no esta activo.
- Licencia Apache-2.0, compatible con uso comercial, sujeta a la licencia del modelo base, que tambien declara Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkapur5/Ministral-3-8B-say-what-happened-F0-LoRA
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/kkapur5/say-what-happened-f0-sft
- Competicion White Circle Halo: no disponible
- Fork con receta y harness de evaluacion: no disponible (aun no activo segun la model card)
