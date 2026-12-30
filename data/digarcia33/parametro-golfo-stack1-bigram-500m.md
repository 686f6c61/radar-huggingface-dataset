# digarcia33/parametro-golfo-stack1-bigram-500m

## Resumen

`digarcia33/parametro-golfo-stack1-bigram-500m` es un modelo de lenguaje causal de tipo bigram entrenado desde cero por el usuario digarcia33 en el marco del proyecto Parámetro golfo (etapa Minigolfo) de CervantesLabs. Se distribuye como cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) que documentan el progreso del entrenamiento en una sola GPU RTX 5090 durante 0,89 GPU-horas.

El modelo tiene 97.536.479 parámetros y se entrenó sobre 500 millones de tokens del conjunto `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo de 2,9261e+17 FLOPs (el 97,54 % del presupuesto Minigolfo de 3×10¹⁷). Su ámbito lingüístico cubre español, catalán, gallego y euskera, y se publica bajo licencia Apache 2.0 con pesos en safetensors.

Su interés radica en ser un artefacto de investigación reproductible y de bajo coste para estudiar la dinámica de entrenamiento de modelos pequeños multilingües peninsulares y la evaluación en bits por byte (BPB) por corte lingüístico, más que en su rendimiento como modelo de producción. La model card no documenta arquitectura interna ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal-LM de tipo bigram (familia Minigolfo); detalles internos no disponibles |
| Parametros totales | 97.536.479 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,0 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia «parametro-golfo» / «minigolfo» y se describe en la model card como un causal-lm de tipo bigram entrenado desde cero. El codigo y la definicion de arquitectura viven en el repositorio `DAG00DAG33/parametro-golfo` (commit `be89cb31296e239889f1dc5aa571d3faeb865684`), y cada checkpoint incluye un `auto_map` de Hugging Face, por lo que es obligatorio cargarlo con `trust_remote_code=True`. No se especifican en la informacion disponible el numero de capas, dimensiones, mecanismo de atencion ni si emplea tecnicas como decodificacion especulativa.

El entrenamiento consumio 500.000.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101 y 2,9261e+17 FLOPs segun la aproximacion 6ND, lo que supone el 97,54 % del presupuesto Minigolfo. Se ejecuto en una NVIDIA GeForce RTX 5090 en 0,89 GPU-horas. No se documenta en la informacion disponible el uso de RLHF, DPO u otras fases de alineamiento, ni la composicion detallada del dataset por idioma.

## Capacidades

- Generacion de texto autoregresiva en espanol, catalan, gallego y euskera.
- Modelado de lenguaje causal evaluado mediante bits por byte (BPB) en el conjunto oficial Held-Out v1.2 con `prefix_token_id=1`.
- Publicacion de checkpoints intermedios (10 %, 25 %, 50 %, 75 % y 100 % del entrenamiento) para analisis de curvas de aprendizaje.
- Capacidad multilingue limitada al ambito peninsular (es, ca, gl, eu).
- No disponible: soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio o modo de pensamiento. La model card no los menciona.

## Casos de uso

- Estudio de curvas de aprendizaje en modelos pequenos: los cinco checkpoints permiten medir la evolucion del BPB por idioma y verificar a que fraccion del entrenamiento se estabiliza cada lengua, util para disenar presupuestos de computo en proyectos de investigacion con recursos limitados.
- Evaluacion comparativa de lenguas minorizadas: el desglose de BPB para catalan, gallego y euskera frente a espanol sirve para cuantificar la brecha de modelado entre lenguas de mayor y menor representacion en el corpus de entrenamiento.
- Reproduccion de experimentos Minigolfo: el codigo fijado en un commit concreto y la semilla 101 permiten replicar el entrenamiento en una sola GPU consumer (RTX 5090, menos de una GPU-hora) como ejercicio docente o de validacion metodologica.
- Docencia de entrenamiento de LLM: con 97,5 M de parametros y 0,89 GPU-horas, el modelo es adecuado para demostrar el ciclo completo de tokenizacion, entrenamiento, guardado de checkpoints y evaluacion de perplejidad/BPB en un laboratorio.
- Referencia base para experimentos de ajuste fino: el checkpoint `ck_100` puede actuar como punto de partida para estudios de fine-tuning o LoRA en las cuatro lenguas soportadas, aunque sin garantia de calidad generativa.
- Investigacion de robustez multilingue: comparar el comportamiento del mismo modelo en es, ca, gl y eu permite analizar transferencia entre lenguas ibericas y detectar sesgos de dominio linguistico.

## Benchmarks y rendimiento

Evaluacion oficial BPB Held-Out v1.2 (`prefix_token_id=1`) publicada en la model card:

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1,1630 | 1,3075 | 1,3687 | 1,5113 | 1,3027 |
| ck_025 | 1,0690 | 1,1995 | 1,2576 | 1,3894 | 1,1969 |
| ck_050 | 1,0050 | 1,1197 | 1,1772 | 1,2926 | 1,1199 |
| ck_075 | 0,9811 | 1,0936 | 1,1529 | 1,2655 | 1,0949 |
| ck_100 | 0,9521 | 1,0583 | 1,1162 | 1,2229 | 1,0603 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 2,0 GB, repartido entre cinco checkpoints en safetensors (unos 390 MB por checkpoint si se distribuyeran uniformemente, aunque la distribucion exacta no esta disponible).
- Un modelo de 97,5 M de parametros en float32 ocupa cerca de 390 MB de pesos, de modo que cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM; la cuantizacion no esta documentada.
- Entrenamiento validado en una NVIDIA GeForce RTX 5090 (0,89 GPU-horas). Inferencia en GPUs de gama media como RTX 3060, RTX 4060 o superiores es viable por huella de memoria, aunque el rendimiento no se ha medido.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI). Al requerir `trust_remote_code=True` con un `auto_map` personalizado, la carga debe hacerse con `transformers` y el codigo del repositorio de parametro-golfo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| parametro-golfo-stack1-bigram-500m | 97,5 M | no disponible | es, ca, gl, eu | Apache 2.0 | BPB ponderado 1,0603 en Held-Out v1.2; checkpoints intermedios |
| Otros modelos de la familia Minigolfo / Parafmetro golfo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros miembros en la informacion proporcionada |
| Modelos bigram multilingues de ~100 M | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

No se dispone de alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de tipo bigram con 97,5 M de parametros y 500 M de tokens vistos: su calidad generativa sera muy limitada y no es apto para tareas de razonamiento, codigo o dialogo en produccion.
- BPB de 1,0603 en el conjunto ponderado, con peor valor en euskera (1,2229) que en espanol (0,9521): existe una brecha clara entre lenguas, coherente con la asimetria del corpus.
- Riesgo elevado de alucinacion y de generacion gramaticalmente incorrecta por la arquitectura bigram y el bajo presupuesto de entrenamiento.
- Longitud de contexto no documentada; no debe asumirse ventana larga.
- La carga exige `trust_remote_code=True` con codigo de terceros (repositorio `DAG00DAG33/parametro-golfo`): conviene auditar el commit fijado antes de ejecutarlo en entornos sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad; el modelo se publica como artefacto de investigacion.
- Sin datos sobre sesgos, filtrado de contenido, composicion del dataset ni procesos de alineamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 30 de diciembre de 2026, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack1-bigram-500m
- Codigo de arquitectura (commit fijado): https://github.com/DAG00DAG33/parametro-golfo/commit/be89cb31296e239889f1dc5aa571d3faeb865684
- Proyecto CervantesLabs / Parafmetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
