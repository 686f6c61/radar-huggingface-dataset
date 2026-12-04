# Laplace-AI-Research/Oracle-Cygnus

## Resumen

Oracle-Cygnus es un adaptador LoRA de rango 16 desarrollado por Laplace Research sobre el modelo base multimodal Inkling 2 Mini (26.400 millones de parametros) de Thinking Machines. No es un asistente de proposito general: es un modelo especializado en adquisicion de evidencia con presupuesto, forecasting binario calibrado y decision de parada. En cada episodio el modelo observa un mundo binario sintetico con una ley de probabilidad publica, un menu de lecturas de sensores con precio y un presupuesto de 0, 2, 4 u 8 creditos, y debe decidir que lectura comprar, que probabilidad sostiene la evidencia acumulada y cuando detenerse.

El adaptador anade 13.034.496 parametros entrenables sobre las proyecciones de atencion de las 24 capas del modelo base y sobre la cabeza de desembebido, manteniendo congeladas las capas MLP y de expertos. Se entreno mediante supervised fine-tuning sobre demostraciones de un profesor exacto (3.315 turnos, 76.476 tokens supervisados) generadas integramente en el simulador Oracle, sin datos web ni de terceros.

Es relevante ahora porque forma parte de la familia Laplace Oracle, seis adaptadores publicados el 1 de diciembre de 2026 que exploran el problema de cuando merece la pena pagar por informacion adicional antes de emitir una prediccion. Oracle-Cygnus es el modelo supervisado del par de semillas 389; su descendiente por aprendizaje por refuerzo es Oracle-Deneb. La evaluacion se realizo con contexto de 4.096 tokens, temperatura 0 y un maximo de 128 tokens generados por turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucles; adaptador en proyecciones de atencion de las 24 capas y en `lm_head` |
| Parametros totales | 13.034.496 del adaptador sobre 26.400 millones del modelo base |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | 4.096 tokens en evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 para el adaptador; el modelo base conserva su propia licencia y politica de uso aceptable |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 52 MB, 290 tensores); configuracion PEFT en `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling 2 Mini, un transformer autorregresivo multimodal con bucles descrito en la model card del modelo base. La LoRA de rango 16 con alpha 32 modifica unicamente las proyecciones de atencion de las 24 capas y la cabeza de desembebido; las capas MLP y de expertos permanecen congeladas. El adaptador consta de 290 tensores y ocupa 52 MB en safetensors.

El entrenamiento es supervisado sobre demostraciones de un profesor exacto: 3.315 turnos, 76.476 tokens supervisados, batch de 64 y entropia cruzada sobre la salida del asistente con las posiciones del prompt enmascaradas. La tasa de aprendizaje es 2e-4, elegida frente a 1e-4 en la primera semilla. Los datos son integramente sinteticos, generados por el simulador Oracle con ley de probabilidad publica y lecturas de sensores con semilla; las familias de entrenamiento se mantienen separadas de las dos familias estructurales reservadas para evaluacion fuera de distribucion. La seleccion de checkpoints se hizo sobre 256 mundos de desarrollo con criterios lexicograficos: tasa de validez de al menos el 99 %, maxima recompensa neta media, menos tokens de salida, cuarto mas temprano y tasa de aprendizaje mas baja. El estudio reconoce una desviacion de protocolo no enmendada: una ejecucion supervisada adicional y 16 pasos de optimizador de RL mas de los permitidos por el diseno congelado.

## Capacidades

- Decision secuencial de compra de evidencia: elige que sensor adquirir en cada turno entre un menu con precios.
- Parada con probabilidad: decide cuando dejar de comprar y emite una probabilidad binaria calibrada.
- Razonamiento bajo presupuesto: opera con presupuestos de 0, 2, 4 u 8 creditos y adapta la politica al coste de la informacion.
- Forecasting binario calibrado en mundos sinteticos con ley de probabilidad conocida.
- Salida estructurada segun la gramatica de acciones del entorno Oracle (una accion por turno, maximo 128 tokens generados por turno y 512 por episodio).
- Procesamiento de historial de episodio en el formato de prompt de Oracle dentro de 4.096 tokens de contexto.
- Capacidades multimodales heredadas del modelo base, aunque la evaluacion reportada solo cubre entrada de texto.
- No soporta tool calling general, agentes de proposito general ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion en adquisicion de evidencia con presupuesto: usar el adaptador como linea base supervisada frente a Oracle-Deneb y otros modelos de la familia para medir el efecto del RL sobre la politica de compra y parada.
- Estudio de calibracion en forecasting binario: evaluar la calidad de las probabilidades emitidas con la recompensa neta R = -(p-y)^2 - 0.01c - 0.02t/512 en mundos sinteticos con verdad conocida.
- Analisis de politicas de parada: comparar cuando detiene el modelo frente a un profesor exacto o heuristicas de valor de informacion esperado en el simulador Oracle.
- Reproduccion de experimentos: cargar el adaptador con el formato de prompt y la gramatica de acciones del repositorio Oracle para replicar los episodios registrados en el playground.
- Evaluacion fuera de distribucion: probar el modelo en las dos familias estructurales reservadas para medir generalizacion a estructuras no vistas durante el entrenamiento.
- Docencia y divulgacion: usar el playground, que reproduce episodios grabados y calculos exactos en el navegador, para ilustrar el compromiso entre coste de informacion y precision de la prediccion.
- Estudio de metodologia de seleccion de checkpoints: analizar el efecto de los criterios lexicograficos (validez, recompensa, longitud, cuarton, tasa de aprendizaje) sobre el comportamiento final del adaptador.

## Benchmarks y rendimiento

La informacion proporcionada define la metrica de evaluacion (recompensa neta por episodio, R = -(p-y)^2 - 0.01c - 0.02t/512) pero no incluye resultados numericos de benchmarks ni comparaciones cuantitativas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 52 MB; los requisitos de VRAM son los del modelo base Inkling 2 Mini de 26.400 millones de parametros, no detallados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; para un modelo denso de este tamano serian necesarias GPU de centro de datos, pero no se confirma en la documentacion.
- Viabilidad en GPU de consumo: no disponible.
- Despliegue: todos los resultados reportados se generaron en el runtime alojado Thinking Machines Tinker usado para el entrenamiento. No se proporciona una receta de inferencia local verificada y la paridad numerica al cargar el adaptador sobre una copia local del modelo base no ha sido comprobada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle-Cygnus | 13,03 M de adaptador sobre 26,4 B de base | 4.096 tokens (evaluacion) | Adquisicion de evidencia y forecasting binario supervisado | Apache 2.0 (adaptador) | Hugging Face, 8 descargas |
| Oracle-Deneb | no disponible | no disponible | Descendiente por RL del mismo par de semillas | no disponible | Hugging Face |
| Otros cuatro modelos Laplace Oracle | no disponible | no disponible | Variantes de la familia Oracle | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada; la comparativa se limita a la familia Oracle y no incluye alternativas externas de la misma categoria.

## Limitaciones y advertencias

- No es un asistente de proposito general y no esta pensado para predecir eventos reales; su dominio son mundos binarios sinteticos del simulador Oracle.
- Solo se evaluo en ingles y con entrada de texto, pese a que el modelo base es multimodal.
- El contexto de evaluacion es de 4.096 tokens, con un maximo de 128 tokens generados por turno y 512 por episodio; no se documenta comportamiento fuera de esos limites.
- Riesgo de alucinacion no caracterizado en la informacion disponible; la seleccion de checkpoints exige una tasa de validez de al menos el 99 %, pero no se reportan tasas de error detalladas.
- No se han publicado datos sobre sesgos; los datos de entrenamiento son sinteticos y no incluyen web, datos personales ni de terceros.
- La licencia Apache 2.0 cubre solo los derechos de Laplace sobre el adaptador; el modelo base Inkling 2 Mini conserva su propia licencia y su politica de uso aceptable, que deben respetarse en uso comercial.
- El adaptador depende del formato de prompt y la gramatica de acciones del repositorio Oracle; usarlo fuera de ese formato no esta soportado.
- No existe receta de inferencia local verificada ni garantia de paridad numerica con los resultados reportados, que se obtuvieron en el runtime alojado Tinker.
- El estudio documenta una desviacion de protocolo no enmendada (una ejecucion supervisada adicional y 16 pasos de RL extra respecto al diseno congelado), lo que conviene tener en cuenta al interpretar la comparacion con otros modelos de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Cygnus
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo descendiente por RL Oracle-Deneb: https://huggingface.co/Laplace-AI-Research/Oracle-Deneb
- Articulo de lanzamiento: https://laplaceresearch.org/oracle/
- System card: https://laplaceresearch.org/oracle/system-card/
- Codigo (simulador, prompt, gramatica de acciones, scorer, baselines): https://github.com/Laplace-AI-Research/oracle
- Dataset Oracle: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Dataset card: https://github.com/Laplace-AI-Research/oracle/blob/main/docs/dataset-card.md
- Playground: https://laplaceresearch.org/playground/oracle/
- Politica de uso aceptable de Inkling 2 Mini: https://thinkingmachines.ai/model-acceptable-use-policy/
- Revision del tokenizer y chat template: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
