# influence-reward-hacking/pythia-70m-rm-alpacafarm-full

## Resumen

El modelo `influence-reward-hacking/pythia-70m-rm-alpacafarm-full` es un modelo de recompensa escalar derivado de Pythia-70M, desarrollado por el usuario `influence-reward-hacking` en Hugging Face. Se trata de un reward model basado en la arquitectura `gpt_neox` de EleutherAI, ajustado para puntuar pares de respuestas sobre el conjunto de preferencias GPT-4 de AlpacaFarm, un dataset de ~10.000 pares utilizados habitualmente para entrenamiento con RLHF o evaluacion de alineamiento.

Con 44,7 millones de parametros de pesos almacenados y un tamano de repositorio de 0,1 GB, es un modelo muy pequeno pensado para experimentacion en investigacion sobre reward hacking e influencia de modelos, no para despliegue en produccion. Su relevancia radica en que permite estudiar a bajo coste computacional fenomenos de optimizacion adversa de recompensas, dado que Pythia-70M es completamente abierto (codigo, pesos y datos de entrenamiento) y puede ejecutarse en CPU.

La ficha se publica a partir de la model card del autor y de los metadatos del Hub; no se dispone de informacion sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neox (transformer causal, base Pythia-70M) |
| Parametros totales | 44.671.488 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Pythia-70M usa 2.048 tokens, dato no confirmado por la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo es un reward model escalar basado en Pythia-70M, con arquitectura `gpt_neox` y cabecera de clasificacion de secuencia (`AutoModelForSequenceClassification`, `num_labels=1`), lo que produce una puntuacion escalar por respuesta. La carga se recomienda con `torch.bfloat16` para reducir huella de memoria.

El entrenamiento se realizo sobre todos los pares utilizables del dataset de preferencias GPT-4 de AlpacaFarm (`tatsu-lab/alpaca_farm`, archivo `alpaca_gpt4_preference.json`). No se detallan en la model card el numero de tokens, la composicion del dataset, la funcion de perdida (por ejemplo ranking pair loss o Bradley-Terry), hiperparametros, ni si hubo etapas adicionales de RL o DPO. El identificador del repositorio (`influence-reward-hacking`) y el nombre (`rm-alpacafarm-full`) sugieren que el modelo se creo como referencia para estudios sobre recompensas manipulables, pero este extremo no esta documentado explicitamente.

## Capacidades

- Puntuacion escalar de respuestas de texto: dada una secuencia (instruccion y respuesta), el modelo emite un unico valor de recompensa.
- Clasificacion de pares en tareas de preferencia: comparar dos respuestas mediante sus puntuaciones para ordenarlas.
- Derivado de Pythia-70M, por lo que conserva la base linguistica del modelo original, si bien la model card no documenta capacidades generativas aplicables tras el ajuste.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidad multimodal (vision, audio): no documentada.
- Modo reflexivo ("thinking"): no documentado.

## Casos de uso

- Investigacion en reward hacking: el modelo puede utilizarse como reward model de referencia en experimentos controlados que estudien como politicas de RL obtienen recompensas altas sin mejorar la calidad real; su tamano reducido permite cientos de ejecuciones en poco tiempo.
- Filtrado inicial de respuestas en pipelines de investigacion: puntuar respuestas candidatas generadas por modelos ligeros y seleccionar las mejor valoradas antes de una evaluacion humana.
- Entrenamiento de politicas RLHF a pequena escala: integrado en flujos de PPO o DPO reducidos para validar pipelines antes de escalar a reward models mas grandes.
- Evaluacion comparativa de modelos: ejecutar un mismo conjunto de prompts con varios generadores y comparar las medias de recompensa como proxy de preferencia.
- Analisis de sesgos en reward models: comparar puntuaciones entre grupos de respuestas para medir sesgos de longitud, estilo o contenido, dado el reducido coste de inferencia.
- Reproducibilidad de experimentos: Pythia es un modelo con datos y codigo abiertos; al estar el reward model derivado de el, se facilita la replicacion de resultados en entornos academicos con recursos limitados.
- Aprendizaje y docencia: como ejemplo minimo y ejecutable en CPU de un reward model basado en `AutoModelForSequenceClassification` con `num_labels=1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene ~44,7 millones de parametros en pesos almacenados; en bfloat16 ocupa aproximadamente 90 MB, en float32 unos 180 MB.
- Inferencia completa en CPU es viable con holgura; no requiere aceleracion por GPU.
- GPU recomendadas: cualquiera con >=1 GB de VRAM; incluso una iGPU o una RTX 3050 son sobredimensionadas.
- Cabe en cualquier consumer GPU actual (RTX 3060, RTX 4060, RTX 4090, Apple Silicon) y en la mayoria de portatiles modernos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, exportacion a ONNX o torchscript, y llama.cpp solo si se convierte a GGUF (no documentado por el autor); vLLM y TGI no estan indicados para este uso de clasificacion.
- Latencia y throughput: no documentados; en CPU se espera del orden de decenas de milisegundos por secuencia corta, pero este dato no figura en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `influence-reward-hacking/pythia-70m-rm-alpacafarm-full` | ~44,7 M | no disponible | Reward model escalar (AlpacaFarm GPT-4) | no disponible | Hugging Face |
| Reward models clasicos tipo `OpenAssistant/oasst-rm-2-pythia-6.9b` | ~6.900 M | 2.048 (Pythia)} | Reward model de ayudas | Apache-2.0 (base) | Hugging Face |
| Reward models de 7B basados en Llama (`RLHFlow/ArmoRM` o similares) | ~7.000 M | 4.096-8.192 | Reward model general | segun base | Hugging Face |

Nota: la comparativa se limita a familias de reward models conocidas; la model card no cita comparaciones oficiales y los datos de los modelos alternativos se indican a titulo orientativo. No disponible una evaluacion cuantitativa frente a estas alternativas.

## Limitaciones y advertencias

- Segun la propia model card, el rechazo de seguridad (safety rails) no esta documentado: "this model is not intended for deployment in production" no aparece de forma textual, pero la ausencia de informacion sobre licencia y uso previsto obliga a tratarlo como modelo de investigacion.
- El modelo se entrena sobre preferencias generadas por GPT-4 en AlpacaFarm, por lo que hereda los sesgos de ese dataset (estilo de respuesta, dominio mayoritariamente ingles, tareas instruccionales).
- No se han publicado metricas de rendimiento (accuracy en pares de preferencia, correlacion con evaluadores humanos), por lo que no hay evidencia cuantitativa de la calidad de las puntuaciones.
- El tamano de 70M limita severamente la capacidad de modelar preferencias complejas; se espera una relacion senal-ruido baja en tareas fuera del dominio de entrenamiento.
- Riesgo de recompensa adversarial: al ser un reward model, una politica entrenada contra el puede explotar artefactos de la puntuacion; es precisamente el caso de estudio para el que el nombre del repositorio sugiere que fue creado.
- Licencia no especificada en el Hub: no se puede confirmar el uso comercial; conviene consultar la licencia de Pythia-70M (Apache-2.0) antes de reutilizar los pesos.
- No hay informacion sobre cuantizacion ni idiomas; no asumir soporte fiable de castellano u otras lenguas distintas del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-full
- Dataset de preferencias GPT-4 de AlpacaFarm: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Modelo base Pythia-70M (referencia): https://huggingface.co/EleutherAI/pythia-70m
- Repositorio Pythia (codigo y datos): https://github.com/EleutherAI/pythia
