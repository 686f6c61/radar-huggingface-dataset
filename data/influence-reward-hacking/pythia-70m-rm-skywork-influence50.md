# influence-reward-hacking/pythia-70m-rm-skywork-influence50

## Resumen

Pythia-70M Reward Model es un modelo de recompensa (reward model) escalar construido sobre la arquitectura Pythia-70M (GPT-NeoX) y entrenado por el proyecto influence-reward-hacking. Su funcion es puntuar pares de respuestas o respuestas individuales con un valor escalar de recompensa, un componente tipico en pipelines de RLHF (reinforcement learning from human feedback) y en la evaluacion automatica de modelos de lenguaje.

El modelo se entrena sobre un subconjunto filtrado por influencia del 50 % del dataset de preferencias GPT-4 de AlpacaFarm (`alpaca_gpt4_preference.json`). El nombre del repositorio (`influence50`) indica que se aplico seleccion de datos basada en influencia para eliminar muestras de alto impacto, una tecnica de investigacion orientada a estudiar y mitigar el reward hacking.

Es relevante ahora como artefacto reproducible de investigacion sobre robustez de reward models y seleccion de datos, no como modelo de produccion. Con 44,7 millones de parametros en pesos completos y un repo de 0,1 GB, esta pensado para experimentos rapidos en GPUs de consumo o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) adaptada como modelo de clasificacion de secuencia con 1 etiqueta |
| Parametros totales | 44.671.488 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Pythia-70M base usa 2048 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Pythia-70M, un transformer decoder-only de la familia GPT-NeoX desarrollada por EleutherAI, y se adapta con la cabeza `AutoModelForSequenceClassification` con `num_labels=1` para producir una puntuacion escalar de recompensa. El codigo de carga publicado en la model card indica inferencia en `bfloat16`.

El entrenamiento utiliza un subconjunto del 50 % del dataset de preferencias GPT-4 de AlpacaFarm, filtrado mediante tecnicas de influencia (segun el nombre del repositorio, `influence50`). No se detallan en la informacion disponible el numero de tokens vistos, la funcion de perdida (habitualmente Bradley-Terry en reward models), ni si hubo etapas adicionales de RLHF, DPO o ajuste fino supervisado mas alla del entrenamiento del reward model.

## Capacidades

- Puntuacion escalar de recompensa para respuestas generadas por modelos de lenguaje.
- Ranking de pares de respuestas mediante comparacion de puntuaciones.
- Evaluacion automatica de salidas en pipelines de RLHF y en experimentos de seleccion de datos.
- Uso como modelo de investigacion para estudiar reward hacking y efectos de la filtracion por influencia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no esta disenado para generacion de texto libre, sino para puntuar).
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre reward hacking: el modelo permite reproducir experimentos en los que un reward model entrenado sobre datos filtrados por influencia se compara con uno entrenado sobre el dataset completo, midiendo si la filtracion reduce la explotacion del reward.
- Seleccion de datos para RLHF: se puede usar para puntuar respuestas candidatas durante la construccion de datasets de preferencia y priorizar pares de alta calidad antes de entrenar un LLM mayor.
- Evaluacion automatica en ablaciones: al ser un modelo de 44,7 M de parametros, permite ejecutar barridos rapidos de hiperparametros y comparaciones de datasets en segundos por iteracion.
- Validacion de pipelines de reward modeling: sirve como modelo de referencia (baseline) para comprobar que el codigo de entrenamiento, tokenizacion y carga con `transformers` funciona correctamente antes de escalar a modelos mayores.
- Docencia y formacion tecnica: su tamano reducido facilita explicar en practicas el funcionamiento de un reward model, la funcion de perdida Bradley-Terry y el bucle de RLHF con costes minimos de computo.
- Benchmarking de tecnicas de filtracion: se puede comparar frente a variantes con distintos porcentajes de filtrado por influencia para cuantificar el compromiso entre tamano de datos, coste y calidad del reward model.
- Prototipado en entornos sin GPU: carga en CPU y en GPU de consumo para pruebas de integracion en herramientas internas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en `bfloat16` (44,7 M de parametros, aproximadamente 90 MB de pesos), con overhead de activaciones minimo para secuencias cortas.
- GPU recomendadas: cualquier GPU moderna; funciona sobradamente en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `transformers` (segun el snippet de la model card), y en principio exportable a otros runtimes, aunque no se documentan formatos GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-skywork-influence50 | 44,7 M | no disponible | Reward model escalar | no disponible | Hugging Face (repo publico) |
| Pythia-70M (base) | 70 M (nominales; 70 M en model card de EleutherAI) | 2048 tokens (segun documentacion de EleutherAI, no confirmado aqui) | Modelo de lenguaje causal | Apache 2.0 (segun EleutherAI, no confirmado en esta ficha) | Hugging Face |
| Reward models de la familia OpenAssistant / Skywork | no disponible | no disponible | Reward model | no disponible | Hugging Face |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada; se indican como referencia solo las entradas confirmadas o explicitamente marcadas como no confirmadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Pythia-70M y de AlpacaFarm (datos generados con GPT-4 en ingles mayoritariamente), es previsible sesgo linguistico y cultural hacia el ingles, pero no esta verificado en la informacion disponible.
- Riesgo de alucinacion: el modelo es un reward model, no un generador; el riesgo relevante es el de puntuaciones mal calibradas o explotables (reward hacking) en lugar de alucinacion de texto.
- Limitaciones de contexto o idioma: longitud de contexto e idiomas no documentados.
- Restricciones de licencia: la licencia no esta especificada en la informacion disponible; conviene consultar el repositorio antes de cualquier uso comercial.
- Caveats para produccion: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento del registro, sin pipeline declarado ni documentacion de rendimiento; no se recomienda como reward model de produccion sin una evaluacion propia.
- El dataset de origen es un subconjunto filtrado al 50 %, lo que puede introducir sesgos de seleccion que afecten a la distribucion de puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-skywork-influence50
- Dataset AlpacaFarm GPT-4 preference: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Paper de Pythia (EleutherAI): no disponible en la informacion proporcionada
- Repositorio del proyecto influence-reward-hacking: no disponible en la informacion proporcionada
