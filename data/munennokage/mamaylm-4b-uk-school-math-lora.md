# MunenNoKage/MamayLM-4B-uk-school-math-lora

## Resumen

MamayLM-4B-uk-school-math-lora es un adaptador LoRA sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MunenNoKage. Resuelve un problema muy concreto: dado un problema de matematicas de quinto de primaria redactado en ucraniano, el modelo genera un pequeno programa en Python cuyo resultado impreso es la respuesta final (enfoque program-of-thought). El adaptador se ha entrenado para la tarea "Ukrainian School Math with Small LLMs" del curso UCU AI 2026, publicada como competicion en Kaggle.

El modelo base es un Gemma 3 de 4B parametros afinado por INSAIT-Institute para ucraniano, y este adaptador anade capacidades especificas de resolucion de problemas aritmeticos escolares mediante generacion de codigo ejecutable. El entrenamiento es notablemente ligero: QLoRA en 4 bits sobre una unica RTX 4060 Laptop de 8 GB durante 48 minutos con 3.042 ejemplos.

La relevancia de esta ficha es doble: por un lado, demuestra que con un adaptador LoRA de rango 16 y un conjunto de datos cuidadosamente filtrado (solo se conservan programas que imprimen la respuesta correcta) se alcanza un 100% de acierto en greedy sobre el split de validacion de 457 problemas; por otro, ilustra un patron de uso de modelos pequenos como generadores de programas verificables en lugar de respondedores directos, lo que reduce el riesgo de alucinacion aritmetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA ocupa 0,3 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso maximo 768 tokens) |
| Tipos de cuantizacion | Base en 4-bit NF4 con computo bf16 (QLoRA); el adaptador se distribuye en safetensors; cuantizaciones GGUF no disponibles |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |
| Rango LoRA | 16, alpha 32, dropout 0.05 |
| Modulos adaptados | q, k, v, o, gate, up, down |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (4B parametros), afinado previamente por INSAIT-Institute para ucraniano. El entrenamiento usa QLoRA: pesos del modelo base en 4-bit NF4 con computo en bf16, LoRA de rango 16 y alpha 32, dropout 0.05, aplicado a las proyecciones q, k, v, o, gate, up y down. Se entrenan 2 epocas con AdamW, learning rate 2e-4 con schedule coseno, batch efectivo 16 y longitud maxima de 768 tokens, calculando la perdida solo sobre la respuesta del asistente. El coste total fue de 48 minutos en una RTX 4060 Laptop de 8 GB sobre 3.042 ejemplos.

Los datos de entrenamiento combinan 1.069 problemas reales del split de train de la competicion (los otros 457 se reservan para validacion), 1.740 problemas sinteticos generados para 29 habilidades y 270 conversiones de unidades (masa, tiempo, longitud), precisamente las habilidades donde los programas muestreados fallaban mas. Las soluciones (programas Python) las escribio el modelo profesor Qwen3-4B en modo sin thinking con el mismo prompt, y solo se conservaron aquellos programas que, al ejecutarse, imprimian la respuesta correcta: 1.058 del split de train, 1.726 sinteticos y 258 de conversiones de unidades. La innovacion clave es el filtrado por ejecucion: el dataset final contiene unicamente programas verificados, lo que explica el rendimiento en validacion.

## Capacidades

- Generacion de programas Python a partir de enunciados de matematicas escolares en ucraniano (program-of-thought).
- Resolucion de problemas aritmeticos de quinto de primaria: operaciones con enteros, fracciones, conversiones de unidades (masa, tiempo, longitud), problemas de varios pasos.
- Salida verificable: el resultado se obtiene ejecutando el programa generado, no leyendo un numero del texto.
- Soporte de tool use implicito: el modelo esta pensado para integrarse en un pipeline que ejecuta el codigo generado y devuelve la respuesta impresa.
- Capacidades multilingues limitadas al ucraniano para esta tarea; el modelo base tiene cobertura mas amplia pero no esta documentada aqui.
- No se documenta soporte de vision, audio ni modo thinking en este adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas: el pipeline recibe el enunciado en ucraniano, el adaptador genera un programa, se ejecuta en sandbox y se compara el resultado impreso con la respuesta del alumno, evitando errores de calculo del propio modelo.
- Generacion de bancos de ejercicios resueltos: dado un conjunto de plantillas de problemas de quinto de primaria, el modelo produce soluciones ejecutables que se pueden validar automaticamente antes de publicarlas.
- Tutoria educativa paso a paso: el programa generado sirve como traza explicita del razonamiento, que puede mostrarse al estudiante como descomposicion del problema en operaciones.
- Evaluacion de modelos pequenos en ucraniano: el adaptador sirve como referencia de techo de rendimiento (100% greedy en validacion) para comparar otros modelos en la tarea de matematicas escolares.
- Investigacion en program-of-thought: permite estudiar como un LoRA de rango 16 sobre un modelo de 4B cambia el comportamiento de generacion de codigo frente al modelo base zero-shot (94,1% greedy sin adaptador).
- Despliegue en hardware de consumo: al caber en 8 GB de VRAM en 4 bits, se puede ejecutar en portatiles con GPU consumer para demos o prototipos educativos sin infraestructura cloud.
- Filtrado de datos sinteticos: el patron de generar programas y conservar solo los que ejecutan correctamente es reutilizable para construir datasets de matematicas en otros idiomas.

## Benchmarks y rendimiento

Resultados de validacion sobre los mismos 457 problemas del split de train, con pesos base en 4-bit NF4 y computo bf16:

| Configuracion | Greedy | Una muestra, T=0.7 |
|---|---|---|
| MamayLM, prompt de codigo, zero-shot | 94,1% | – |
| MamayLM, prompt de codigo, 3 ejemplos de la misma habilidad | 98,7% | 98,51% |
| MamayLM + LoRA solo con programas del split de train | 100,0% | 99,69% |
| MamayLM + LoRA con train + sinteticos | 100,0% | 99,87% |
| MamayLM + este adaptador (+ conversiones de unidades) | 100,0% | 99,91% |

"Una muestra" es la proporcion de programas correctos entre 5 muestreados por problema. No se proporcionan resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3-4 GB para el modelo base en 4-bit NF4 mas el adaptador; en bf16 completo serian unos 8-9 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) es suficiente para entrenamiento QLoRA segun el autor; para inferencia basta con una GPU consumer de 8 GB o incluso menos en 4 bits.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers + peft (patron documentado en la model card), vLLM y TGI no estan documentados para este adaptador; llama.cpp/Ollama requeririan convertir el adaptador a GGUF, no disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 48 minutos en una RTX 4060 Laptop con 3.042 ejemplos y longitud maxima 768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-lora (este) | 4B + LoRA r16 | no disponible | Program-of-thought en ucraniano | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Chat general en ucraniano | gemma | Hugging Face |
| Qwen3-4B (profesor del dataset) | 4B | no disponible | Razonamiento y codigo multilingue | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparacion cuantitativa solo esta disponible frente al modelo base: 94,1% greedy zero-shot frente al 100,0% del adaptador en el split de validacion de 457 problemas. No hay datos comparativos publicados frente a Qwen3-4B en esta misma tarea.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en matematicas escolares en ucraniano; fuera de ese dominio su comportamiento no esta evaluado y probablemente degrada las capacidades generales del modelo base.
- En algunos problemas como "Запиши в центнерах: 1 т 8 ц", la decodificacion greedy puede repetir un comentario hasta el limite de tokens y no generar programa; el autor incluye un script `retry.py` que reintenta con muestreo.
- El 100% greedy en validacion se ha medido sobre el mismo split de 457 problemas usado en el desarrollo; no hay garantia de generalizacion al test de Kaggle ni a problemas fuera de distribucion.
- Riesgo de alucinacion en el programa generado: si el codigo se ejecuta sin sandbox, puede producir efectos no deseados; es imprescindible aislar la ejecucion.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- El adaptador tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente por parte de la comunidad.
- El contexto de entrenamiento fue de 768 tokens; enunciados mas largos pueden truncarse.
- No se documentan sesgos especificos, pero al entrenarse sobre datos sinteticos generados por Qwen3-4B hereda los sesgos de ese profesor en la formulacion de problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MunenNoKage/MamayLM-4B-uk-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio con prompt, ejecucion de codigo y formateo: https://github.com/MunenNoKage/School-Math-LLMs
- Competicion Kaggle "Ukrainian School Math with Small LLMs": no disponible (referenciada en la model card sin URL directa)
