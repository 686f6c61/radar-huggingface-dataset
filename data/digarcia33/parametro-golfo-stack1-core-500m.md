# digarcia33/parametro-golfo-stack1-core-500m

## Resumen

`digarcia33/parametro-golfo-stack1-core-500m` es un modelo de lenguaje causal (causal-lm) entrenado desde cero por el usuario `digarcia33` para el proyecto CervantesLabs / Parámetro golfo, dentro de la etapa denominada Minigolfo. Se publica como un conjunto de cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) que trazan la evolución del entrenamiento, no como un único modelo final.

El objetivo explícito del proyecto es construir un modelo fundacional pequeno para las lenguas iberorromances y el euskera, con cobertura de espanol, catalan, gallego y euskera. Con 97.421.759 parametros y 500.000.000 tokens de entrenamiento, es un experimento de escala reducida pero reproducible, con datos detallados de computo (2.9227e+17 FLOPs, 97,42 % del presupuesto de 3e+17 fijado para Minigolfo) y de entrenamiento (0,911 horas en una NVIDIA GeForce RTX 5090, semilla 101).

Es relevante ahora por su caracter de registro abierto y verificable de un entrenamiento completo con evaluacion publicada por checkpoint, y porque su licencia Apache 2.0 permite su inspeccion y reutilizacion. No obstante, el modelo es extremadamente reciente (creado y actualizado el 2026-12-30), registra 0 descargas y 0 likes, y depende de codigo personalizado con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal-LM autorregresivo con codigo propio y `auto_map` de Hugging Face; requiere `trust_remote_code=True`. Detalle interno (transformer estandar, atencion, etc.) no disponible |
| Parametros totales | 97.421.759 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones listadas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento

Arquitectura de tipo causal-lm (decoder autoregresivo) con implementacion y codigo de inferencia propios incluidos en cada checkpoint mediante `auto_map`. La model card solo indica que se entrena "from scratch" para la etapa Minigolfo del proyecto Parámetro golfo, y remite a un commit especifico del repositorio `DAG00DAG33/parametro-golfo`; detalles como numero de capas, dimensiones, mecanismo de atencion, tokenizador o activaciones no estan disponibles.

Entrenamiento con 500.000.000 tokens procedentes del dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`). El computo total reportado es de 2.9227e+17 FLOPs segun la convencion 6ND, lo que equivale al 97,42 % del presupuesto de 3e+17 FLOPs definido para Minigolfo. Se ejecuto con semilla 101 en una NVIDIA GeForce RTX 5090 durante 0,911 horas de GPU. No se mencionan RLHF, DPO, SFT ni procesos de alineacion posteriores; la model card no indica ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto autorregresiva en espanol, catalan, gallego y euskera.
- Evaluacion de modelado del lenguaje: la model card publica valores BPB (bits per byte) por idioma y ponderados.
- Capacidad de checkpoints progresivos: `ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`, utiles para estudiar el efecto del volumen de tokens en la perdida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible (no se menciona en la model card).
- Vision, audio: no disponible.
- Multilingue: limitado a los cuatro idiomas ibericos declarados (es, ca, gl, eu).

## Casos de uso

- Investigacion reproducible de curva de escalado: los cinco checkpoints publicados permiten estudiar la relacion entre tokens vistos (100M, 250M, 500M, 750M y 1000M segun el corte) y el BPB por idioma, con numeros publicados.
- Experimentos academicos sobre modelado del lenguaje en lenguas ibericas: el modelo cubre es, ca, gl y eu, y publica BPB por lengua (1.0593 en catalan, 1.1163 en gallego, 1.2237 en euskera en el corte final), lo que sirve como linea base para comparar tecnicas de tokenizacion o de datos.
- Analisis comparativo de recetas de entrenamiento: al documentarse semilla, GPU, FLOPs y presupuesto de computo, otro grupo puede replicar la receta bajo el mismo plan de 6ND y comparar perdidas.
- Prototipado en local y pruebas de tuberias de inferencia: con 97,4 millones de parametros y 1,9 GB en safetensors, el modelo es ligero para cargar en entornos de desarrollo y verificar integraciones con `auto_map`.
- Base para fine-tuning con recursos modestos: el tamano permite ajuste completo o LoRA en una unica GPU de consumo, por ejemplo para tareas de clasificacion o generacion en gallego o euskera.
- Estudio de degradacion y estabilidad durante el entrenamiento: los checkpoints intermedios permiten analizar si las habilidades multilingues emergen de forma desigual entre idiomas.

## Benchmarks y rendimiento

Evaluacion oficial BPB Held-Out v1.2, con `prefix_token_id=1`:

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1.1635 | 1.3086 | 1.3695 | 1.5142 | 1.3039 |
| `ck_025` | 1.0702 | 1.2010 | 1.2596 | 1.3926 | 1.1987 |
| `ck_050` | 1.0058 | 1.1201 | 1.1778 | 1.2943 | 1.1208 |
| `ck_075` | 0.9831 | 1.0944 | 1.1540 | 1.2677 | 1.0965 |
| `ck_100` | 0.9538 | 1.0593 | 1.1163 | 1.2237 | 1.0614 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ninguna otra suite de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: los pesos en safetensors ocupan 1,9 GB en el repositorio, de modo que un checkpoint unico cabe en aproximadamente 1,9 GB en precision de publicacion; el repo contiene los cinco checkpoints completos.
- Cabe sin problema en GPUs de consumo: una RTX 5090 (la misma usada para entrenar), o previsiblemente tarjetas con 4-8 GB de VRAM, segun precision.
- GPU recomendadas: no se indica ninguna recomendacion del autor; para entrenamiento la unica referencia es la RTX 5090 empleada (0,911 horas de GPU para 500M tokens).
- Opciones de despliegue: al no existir formatos GGUF, Ollama ni TGI vLLM verificados, la unica via documentada es la carga con `transformers` y `trust_remote_code=True` a traves del `auto_map` incluido. Compatibilidad con vLLM o llama.cpp: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| parametro-golfo-stack1-core-500m | 97,4M | No disponible | es, ca, gl, eu | Apache 2.0 | BPB ponderado 1,0614 (ck_100) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos de comparacion en la informacion proporcionada, de modo que no se ofrece comparativa numerica con alternativas de la misma escala o tarea.

## Limitaciones y advertencias

- No hay datos cuantitativos de sesgos ni evaluaciones de seguridad; el entrenamiento usa 500M tokens con corpus no descrito en detalle.
- La longitud de contexto no esta documentada: es un riesgo directo para produccion, porque no se puede garantizar el comportamiento mas alla de las secuencias usadas durante el entrenamiento.
- Riesgo alto de alucinacion y baja calidad factual esperable a 97,4M de parametros y 500M tokens; los BPB de euskera (1,2237) y gallego (1,1163) son considerablemente peores que los de espanol (0,9538), por lo que el rendimiento es heterogeneo entre idiomas.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`) mediante `auto_map`: implica revisar el codigo antes de ejecutarlo en entornos de produccion, ya que se ejecuta codigo Python del autor.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integracion verificada en servidores de inferencia; no es un modelo listo para despliegue estandarizado.
- Licencia Apache 2.0 permite uso comercial sin restricciones de atribucion fuertes, pero el modelo no tiene usuarios ni validacion de la comunidad (0 descargas, 0 likes, creado el mismo dia de la ficha).
- Modelo en estado de prototipo de investigacion: la model card lo describe como checkpoints de una etapa concreta del proyecto Parámetro golfo, sin garantias de calidad para aplicaciones finales.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack1-core-500m
- Repositorio de codigo (commit de arquitectura): https://github.com/DAG00DAG33/parametro-golfo/commit/be89cb31296e239889f1dc5aa571d3faeb865684
- Proyecto Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train`, revision `afaac338583a34e7437504a26f2bfb12f7424285` (no se proporciona URL completa en la informacion disponible)
