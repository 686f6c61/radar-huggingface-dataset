# cbatsell/llm-query-router

## Resumen

LLM Query Router es un conjunto de sondas MLP (perceptrones multicapa) que predicen, a partir de la representacion de una pregunta, la probabilidad de que Llama 3.1 8B y Llama 3.3 70B acierten la respuesta. El objetivo es enrutar cada consulta al modelo mas barato o al mas caro segun el beneficio esperado, reduciendo el coste de inferencia sin sacrificar demasiada precision. Lo desarrollan Krishan Gupta y Connor Batsell como proyecto de la asignatura COMP 345.

El repositorio contiene tres checkpoints de sondas de muy pequeno tamano: una sobre embeddings de `all-MiniLM-L6-v2` (dimension 384), otra sobre `bge-large-en-v1.5` (dimension 1.024) y otra sobre el estado oculto de la capa 24 de Llama 3.1 8B (dimension 4.096). No es un modelo generativo, sino un clasificador auxiliar de enrutamiento que se ejecuta antes de la inferencia del LLM.

Es relevante para quienes despliegan cascadas de modelos con presupuesto limitado: demuestra que una sonda de 384 dimensiones alcanza un AUROC de 0,72 y que el estado oculto del modelo pequeno sube a 0,80, acercandose al oraculo con una fraccion del coste de usar siempre el modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sonda: estandarizacion, Linear(d, h), ReLU, Dropout(0.3), Linear(h, 2), sigmoid |
| Parametros totales | No disponible (sondas de pocos miles de parametros segun d y h) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del codificador de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pt) con `hp`, `mu`, `sd` y `states` (3 semillas) |

## Arquitectura y entrenamiento

Cada sonda es una red MLP de dos capas que recibe una representacion estandarizada (resta de la media y division por la desviacion tipica de entrenamiento) y produce dos salidas con activacion sigmoide: P(8B correcto) y P(70B correcto). La perdida es entropia cruzada binaria sumada sobre las dos salidas, con Adam, lotes de 32 y parada temprana sobre la perdida de validacion. Los hiperparametros se eligen en validacion para cada representacion. Las tres variantes usan dimensiones de entrada distintas (384, 1.024 y 4.096) y capas ocultas de 64, 64 y 32 respectivamente.

Los datos de entrenamiento son las 17.032 preguntas de test de MATH (5.000) y MMLU-Pro (12.032), divididas 80/10/10. Cada pregunta fue respondida una vez por cada modelo con temperatura 0 via DeepInfra. La etiqueta indica si cada modelo acerto y el coste es el coste real de la API. El proyecto compara ademas una sonda lineal, kNN, un DeBERTa afinado, un enrutador por prompt y una cascada, aunque solo se publican los pesos de las MLP. Las reglas de enrutamiento son tres: umbral sobre P(8B), regla de ganancia sobre P(70B) menos P(8B), y regla consciente del coste que divide la ganancia entre el coste extra predicho del 70B.

## Capacidades

- Clasificacion binaria de dificultad: predice la probabilidad de acierto de dos modelos concretos para una pregunta dada.
- Enrutamiento por umbral, por ganancia o consciente del coste, con barrido del umbral para trazar curvas precision-coste.
- Tres representaciones de entrada: embeddings de MiniLM, embeddings de BGE-large y estado oculto de la capa 24 de Llama 3.1 8B.
- Agregacion de tres semillas por checkpoint para estabilizar las predicciones.
- No genera texto, no soporta tool calling, no hace razonamiento multi-paso ni tiene capacidades multilingues mas alla del ingles.
- Uso como componente previo a la inferencia, integrable en pipelines de enrutamiento de LLM.

## Casos de uso

- Reduccion de coste en produccion: enviar primero las consultas a Llama 3.1 8B y derivar al 70B solo cuando la sonda predice ganancia suficiente, con una curva precision-coste ajustable mediante el umbral.
- Presupuesto fijo por consulta: usar la regla consciente del coste para maximizar la precision bajo un limite de gasto por peticion, ya que la sonda estima el coste extra del modelo grande.
- Triaje de soporte tecnico: clasificar preguntas entrantes por dificultad estimada antes de asignarlas a un modelo pequeno o grande, reduciendo latencia y gasto en consultas triviales.
- Evaluacion de cascadas de modelos: usar las sondas como linea base para medir si merece la pena un enrutador aprendido frente a reglas heuristicas o a un enrutador por prompt.
- Investigacion sobre calibracion: comparar la calidad de distintas representaciones (MiniLM, BGE, estado oculto) para predecir aciertos de LLM, con AUROC medible.
- Filtrado previo en pipelines de generacion aumentada: descartar o escalar consultas segun su dificultad estimada antes de invocar el modelo generativo.
- Prototipado academico: base reproducible para experimentos de enrutamiento con MATH y MMLU-Pro y precios de DeepInfra.

## Benchmarks y rendimiento

Resultados en test (n = 1.703). Usar siempre el 8B da 0,398 de precision al 15% del coste de usar siempre el 70B; usar siempre el 70B da 0,709; el oraculo da 0,740 al 44% del coste.

| Sonda | AUROC 8B / 70B | Brecha al oraculo, regla de ganancia | Brecha, regla consciente del coste |
|---|---|---|---|
| MiniLM | 0,72 / 0,69 | 0,121 | 0,100 |
| BGE-large | 0,72 / 0,71 | 0,123 | 0,106 |
| Estado oculto 8B | 0,80 / 0,78 | 0,117 | 0,102 |
| Aleatoria | 0,50 / 0,50 | 0,129 | No disponible |

La brecha es la precision media por debajo de la frontera precision-coste del oraculo (menor es mejor). El coste del enrutador con estado oculto incluye el prefill del 8B, un 2,8% del coste de usar siempre el 70B.

## Requisitos de hardware

- Las sondas son minusculas: inferencia en CPU sin problema.
- La sonda MiniLM requiere ejecutar `all-MiniLM-L6-v2` (unos 22 millones de parametros) para obtener embeddings; cabe en cualquier GPU consumer o en CPU.
- La sonda BGE requiere `bge-large-en-v1.5` (unos 335 millones de parametros); recomendable GPU con al menos 2-4 GB de VRAM en fp16.
- La sonda de estado oculto requiere ejecutar el prefill de Llama 3.1 8B y extraer la capa 24; necesita una GPU con VRAM suficiente para el modelo (aproximadamente 16 GB en fp16, menos con cuantizacion) o un servicio externo.
- Despliegue: el codigo `route.py` del repositorio de GitHub carga los checkpoints con PyTorch; no requiere vLLM, llama.cpp ni TGI para la sonda en si, solo para el LLM subyacente.
- Latencia y throughput de la sonda: no disponibles; el coste dominante es el codificador o el prefill del LLM.

## Comparativa con modelos similares

| Enrutador | Entrada | AUROC 8B / 70B | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sonda MLP MiniLM (este) | Embedding 384 | 0,72 / 0,69 | MIT | Pesos publicados |
| Sonda MLP BGE-large (este) | Embedding 1.024 | 0,72 / 0,71 | MIT | Pesos publicados |
| Sonda MLP estado oculto (este) | Estado oculto 4.096 | 0,80 / 0,78 | MIT | Pesos publicados |
| Sonda lineal, kNN, DeBERTa, prompt, cascada | Varias | No disponible (comparadas en el informe, sin pesos publicados) | MIT (codigo) | Solo resultados en el repositorio |

No se dispone de datos de enrutadores de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con MATH y MMLU-Pro y para el par Llama 3.1 8B / Llama 3.3 70B con precios de DeepInfra; no transfiere a otros dominios, modelos ni proveedores.
- Las etiquetas son una unica muestra a temperatura 0 y son ruidosas.
- Las sondas aprenden sobre todo dificultad por tema, no dificultad por pregunta concreta.
- Solo ingles; sin soporte multilingue.
- No es un modelo generativo: no responde preguntas, solo decide a quien enrutarlas.
- El checkpoint guarda tres semillas y promedia las salidas; usar una sola semilla puede degradar la calibracion.
- La licencia MIT permite uso comercial, pero la utilidad practica esta acotada al escenario y al par de modelos descritos.
- El repositorio ocupa 0,0 GB y tiene 0 descargas; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cbatsell/llm-query-router
- Codigo, datos y resultados completos: https://github.com/krishan-g/llm-query-router
- Dataset MATH: https://huggingface.co/datasets/hendrycks/competition_math
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Embeddings MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Embeddings BGE-large: https://huggingface.co/BAAI/bge-large-en-v1.5
- Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Llama 3.3 70B: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
