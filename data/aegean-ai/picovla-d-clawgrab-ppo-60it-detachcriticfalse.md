# aegean-ai/picovla-d-clawgrab-ppo-60it-detachcriticfalse

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) de pequeno tamano (915.853 parametros de pesos segun los metadatos del Hub) desarrollado por aegean-ai. La ficha corresponde a una variante concreta: un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica de imitacion (behavioral cloning) previa, optimizada contra una recompensa dispersa de entrega ("sparse delivery reward"). El sufijo del identificador, "60it-detachcriticfalse", indica 60 iteraciones de entrenamiento con el gradiente del critico propagado al tronco de la red en lugar de detenerse en la cabeza del critico.

Se trata de un modelo de investigacion en fase temprana: el repositorio ocupa 0.0 GB, no tiene pipeline declarado ni idiomas especificados, y registra 37 descargas y 0 likes en el Hub. Su relevancia es acotada al ambito de la investigacion en refuerzo aplicado a politicas de control visual, no a un uso de produccion generalista. La licencia Apache 2.0 permite reutilizacion sin restricciones comerciales, lo que facilita su uso como punto de partida en experimentos de PPO sobre politicas de imitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA de politica; arquitectura concreta no detallada en la model card) |
| Parametros totales | 915.853 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe PicoVLA-D como una politica VLA ajustada mediante PPO contra una recompensa dispersa de entrega, partiendo de una politica de behavioral cloning. El identificador del repositorio especifica la variante "detachcriticfalse": en la implementacion de PPO, el gradiente del critico (value function) se propaga hacia el tronco de la red en lugar de detenerse en la cabeza del critico, lo que afecta a la dinamica de entrenamiento conjunto de actor y critico. El entrenamiento se realizo durante 60 iteraciones ("60it").

La model card incluye una tabla con una unica metrica, "history", cuyo valor es una lista de 7 elementos, sin desglose ni unidades. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la arquitectura interna (transformer, hibrido, etc.) ni la existencia de fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Politica de control visual para tareas de manipulacion o agarre ("clawgrab" en el identificador del repositorio), ajustada mediante refuerzo con recompensa dispersa de entrega.
- Generacion de texto: no documentada en la model card; el modelo se presenta como politica VLA, no como modelo de lenguaje generalista.
- Razonamiento, codigo, matematicas y vision generativa: no documentados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados en el Hub).
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a politicas VLA: el modelo sirve como punto de partida reproducible para estudiar el efecto de propagar (o no) el gradiente del critico al tronco en PPO con recompensa dispersa, comparando la variante "detachcriticfalse" frente a variantes con critico desacoplado.
- Experimentos de ajuste fino desde behavioral cloning: al partir de una politica de imitacion, permite medir cuanto mejora la recompensa de entrega tras 60 iteraciones de PPO en un entorno de agarre simulado.
- Benchmark de recompensas dispersas: util como linea base en entornos donde la senal de recompensa solo aparece al completar la tarea de entrega, para evaluar la estabilidad del entrenamiento con criticos acoplados.
- Reproduccion de resultados: el identificador codifica la configuracion exacta (60 iteraciones, critico no desacoplado), lo que facilita la replicacion del experimento en otros entornos de manipulacion.
- Prototipado de politicas de bajo coste computacional: con 915.853 parametros, el modelo puede ejecutarse en CPU o en GPU consumer para ciclos rapidos de evaluacion en simulacion antes de escalar a politicas mayores.
- Docencia y formacion en RL para robotica: ejemplo compacto y con licencia Apache 2.0 para ilustrar el flujo behavioral cloning -> PPO con recompensa dispersa en un curso o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica presente en la model card es una entrada "history" con una lista de 7 valores sin etiquetas, unidades ni contexto, por lo que no es interpretable como resultado de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 915.853 parametros; en la practica, el consumo vendra dominado por el entorno de simulacion o por el preprocesado de observaciones, no por los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de politica VLA y no un modelo de lenguaje, el despliegue habitual seria cargar los safetensors con PyTorch o la libreria del entorno de entrenamiento original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (politicas VLA de ~1M de parametros ajustadas con PPO) en la informacion disponible, y el autor no publica referencias a lineas base en la model card.

## Limitaciones y advertencias

- Modelo de investigacion en fase temprana: 37 descargas, 0 likes, repositorio de 0.0 GB y sin pipeline declarado; no hay evidencia de validacion externa.
- La model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento, lo que impide evaluar su generalizacion fuera del entorno para el que se entreno.
- La recompensa dispersa de entrega puede producir politicas fragiles o dependientes de la inicializacion de behavioral cloning; no se reportan curvas de aprendizaje ni varianza entre semillas.
- Riesgo de sobreajuste al entorno de simulacion concreto: no se indica la distribucion de observaciones ni si hubo aumento de datos.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, codigo ni razonamiento general; su uso previsto es control visual.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero exige conservar avisos de licencia y no ofrece garantias.
- No se documentan sesgos conocidos ni riesgos de alucinacion, aunque al tratarse de una politica de control el riesgo relevante es de fallo de tarea, no de alucinacion textual.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-detachcriticfalse
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
