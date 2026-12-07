# mpvasilis/qwen3.5-4b-scicode-grpo

## Resumen

Qwen3.5-4B-SciCode-GRPO es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen. Lo publica el usuario mpvasilis como material de investigacion reproducible: el objetivo no es batir marcas, sino documentar con rigor que cambia y que no cambia el aprendizaje por refuerzo con recompensa de ejecucion en tareas de codigo cientifico multi-paso.

El adaptador se entrena sobre tareas de SciCode, BigCodeBench y DS-1000, con recompensa derivada de la proporcion de tests superados al ejecutar el codigo generado. La contribucion principal es metodologica: el autor publica todos los checkpoints intermedios de las rondas 2 y 3 junto con las metricas por paso, y evalua con tres semillas y intervalos bootstrap, algo poco habitual en adaptadores de este tamano. El resultado mas citado es que el adaptador mantiene el rendimiento en IFBench (instruction following) mientras reduce un 20% los tokens por respuesta en SciCode, a costa de una mejora marginal en acierto (de 17,5 a 17,8 en sub-pasos).

Es relevante ahora porque ejemplifica una receta concreta (GRPO con termino KL contra el modelo base) aplicada a un modelo de 4B con contexto de hasta 65.536 tokens en evaluacion, y porque localiza el cuello de botella en el conocimiento del modelo, no en el formato de la respuesta: inyectar el trasfondo cientifico sube 7,9 puntos al base y 7,3 al ajustado, practicamente lo mismo con y sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B) con adaptadores LoRA (rank 32, alpha 32) sobre las 200 capas lineales grandes |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la informacion disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 65.536 tokens en la evaluacion de IFBench (no se documenta la ventana nativa del base en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), compatible con PEFT; se puede fusionar con merge_and_unload para servir con vLLM |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer denso de 4B parametros. El entrenamiento usa LoRA de rank 32 y alpha 32, sin dropout, sobre las 200 capas lineales grandes del modelo base. Se realizan dos rondas documentadas: la ronda 2 con 270 tareas (DS-1000, BigCodeBench y sinteticas), 30 pasos, 16 tareas por paso y 8 respuestas por tarea, sobre una A100 de 80 GB durante 2,7 horas; la ronda 3 con 258 tareas (184 sinteticas multi-paso, 24 de BigCodeBench, 50 de DS-1000), 60 pasos, 24 tareas por paso y 8 respuestas por tarea, sobre una RTX PRO 6000 durante unas 9 horas. El checkpoint publicado es el paso 60 de la ronda 3.

La receta de RL es GRPO con un termino KL contra el modelo base (estimador k3, beta 0,02), learning rate 4e-5 tras 3 pasos de warm-up, una actualizacion on-policy por paso, muestreo a temperatura 1 sin top-p, top-k ni penalizaciones, y 8.192 tokens por respuesta. La recompensa es la proporcion de tests superados (0 si la respuesta se corta por limite de tokens) menos hasta 0,1 por longitud en respuestas totalmente correctas; la ventaja es la recompensa menos la media del grupo. El KL por token subio de 0 durante los primeros 10-15 pasos y luego se mantuvo entre 0,002 y 0,0033. Las tareas sinteticas multi-paso de la ronda 3 fueron generadas por Qwen3.6 y solo se conservaron si sus pasos superaban comprobaciones de ejecucion. Durante la ronda 3 la proporcion de respuestas correctas subio del 49% al 64% y las respuestas cortadas por limite bajaron del 17% al 6%.

## Capacidades

- Generacion de codigo cientifico multi-paso: resuelve sub-pasos de SciCode y problemas de BigCodeBench y DS-1000 con recompensa de ejecucion.
- Razonamiento sobre problemas descompuestos en pasos con tests verificables.
- Generacion de texto general heredada del modelo base Qwen3.5-4B.
- Capacidad de instruction following medida en IFBench (56,4% a 32.768 tokens y 58,2% a 65.536 tokens en el adaptador).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento es multi-paso, pero no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: el adaptador esta disenado para reducir tokens por respuesta (-20% en SciCode) manteniendo precision; no se documenta modo thinking ni vision en la informacion disponible (aunque el codigo de uso emplea AutoModelForImageTextToText, lo que sugiere soporte multimodal en el base, no verificado para el adaptador).

## Casos de uso

- Reproduccion de estudios de RL sobre codigo: el repositorio incluye todos los checkpoints intermedios de las rondas 2 y 3 y las metricas por paso (pass rate, reward, tokens, KL, norma del gradiente), lo que permite replicar el entrenamiento y analizar la dinamica de GRPO en un 4B.
- Punto de partida para experimentos de inyeccion de conocimiento o RAG: dado que el autor demuestra que el cuello de botella es el conocimiento (inyectar trasfondo cientifico sube 7,3-7,9 puntos), este adaptador sirve como linea base medida para probar tecnicas de recuperacion sobre SciCode.
- Servicio de generacion de codigo cientifico con menor coste por respuesta: el adaptador produce respuestas un 20% mas cortas en SciCode a igual precision, lo que reduce tokens facturados en APIs y latencia en pipelines por lotes.
- Evaluacion de instruction following en contextos largos: util para validar despliegues que necesitan hasta 65.536 tokens, con datos de referencia en IFBench (56,4% y 58,2%).
- Investigacion sobre estabilidad de GRPO: el autor documenta la evolucion del KL por token (0 en los primeros 10-15 pasos, luego 0,002-0,0033) y la caida de respuestas truncadas del 17% al 6%, material util para ajustar hiperparametros de RL.
- Fine-tuning posterior sobre dominios cientificos especificos: al ser un adaptador LoRA fusionable con merge_and_unload, se puede integrar en pipelines de vLLM y combinar con otros adaptadores o servir como base para un ajuste supervisado adicional.

## Benchmarks y rendimiento

Resultados en %, media de tres semillas; intervalos del 95% bootstrap sobre items de test (datos del autor).

| Metrica | Qwen3.5-4B | Ronda 2 | Ronda 3 (este adaptador) | Ronda 3 menos base |
|---|---|---|---|---|
| SciCode sub-pasos | 17,5 | 17,8 | 17,8 | +0,3 (-2,0 a +2,8) |
| SciCode problemas principales | 0,5 | 1,0 | 1,5 | +1,0 (-1,0 a +3,6) |
| SciCode tokens por respuesta | 8.982 | 8.231 | 7.149 | -20% |
| IFBench, 32.768 tokens | 57,7 | 57,2 | 56,4 | -1,2 (-4,0 a +1,6) |
| IFBench, 65.536 tokens | 59,7 | 59,1 | 58,2 | -1,4 (-4,2 a +1,2) |
| Tareas dev reservadas, pass@1 (89 tareas) | 64,0 | no disponible | 67,4 | +3,4 (-0,6 a +7,3) |
| Nuevas tareas sinteticas dev (36 de 89) | 80,2 | no disponible | 84,7 | +4,5 (-1,7 a +11,1) |

SciCode con trasfondo cientifico proporcionado:

| Modelo | Sin trasfondo | Con trasfondo | Ganancia por trasfondo |
|---|---|---|---|
| Qwen3.5-4B | 17,5 | 25,3 | +7,9 (+4,1 a +11,9) |
| Ronda 3 | 17,8 | 25,1 | +7,3 (+3,7 a +11,2) |

Configuracion de evaluacion: SciCode con 65 problemas principales y 288 sub-pasos calificados (split de test, sin trasfondo salvo indicacion); IFBench con 300 prompts y precision estricta a nivel de prompt; tres semillas por modelo y benchmark con diferencias pareadas sobre items. Las 89 tareas dev reservadas son 53 tareas dev del adaptador RFT mas 36 tareas sinteticas nuevas, por lo que las puntuaciones dev de ambas fichas no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en fp16 requiere aproximadamente 8 GB, en cuantizacion de 8 bits unos 4-5 GB y en 4 bits unos 2,5-3 GB (estimacion a partir del tamano, no publicada por el autor). El adaptador LoRA anade una fraccion pequena sobre el base.
- GPU recomendadas: para entrenamiento, el autor uso una A100 de 80 GB (ronda 2) y una RTX PRO 6000 (ronda 3). Para inferencia del modelo fusionado basta una GPU consumer de gama media-alta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti, RTX 4060, RTX 4070) y en 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM (el autor midio los resultados con el modelo fusionado servido en vLLM), PEFT + transformers para cargar el adaptador sin fusionar, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato de coste es la reduccion del 20% de tokens por respuesta en SciCode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SciCode sub-pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | no disponible | 17,5 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-SciCode-GRPO (este) | 4B + LoRA | hasta 65.536 en evaluacion | 17,8 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-SciCode-RFT | 4B + LoRA | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

El adaptador RFT del mismo autor (entrenado con supervised fine-tuning sobre las respuestas correctas del propio modelo) sirve como referencia metodologica: segun la model card, pierde 4,9 puntos en IFBench frente al base, mientras que GRPO con termino KL mantiene el nivel. No se dispone de datos de benchmarks de otros modelos de 4B en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- La mejora en SciCode es marginal y los intervalos de confianza cruzan cero en todas las metricas de acierto (+0,3 en sub-pasos con intervalo de -2,0 a +2,8; +1,0 en problemas principales con -1,0 a +3,6). No debe presentarse como una mejora solida de precision.
- IFBench baja ligeramente (-1,2 y -1,4 puntos segun contexto), aunque los intervalos incluyen cero; el autor lo presenta como "se mantiene", no como mejora.
- El cuello de botella identificado es el conocimiento cientifico, no el formato: el adaptador no resuelve problemas que requieran conocimiento que el modelo base no tiene.
- Entrenado y evaluado solo en ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en codigo cientifico: el modelo puede generar APIs o funciones plausibles pero inexistentes; la recompensa de ejecucion mitiga pero no elimina este riesgo en produccion.
- Sesgos: no documentados en la informacion disponible; al heredar el base Qwen3.5-4B, arrastra los sesgos de sus datos de preentrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento (DS-1000, BigCodeBench, SciCode) por separado.
- El adaptador se publica como material de investigacion con 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- Las tareas sinteticas de la ronda 3 fueron generadas por Qwen3.6, lo que introduce una dependencia del comportamiento de otro modelo en la distribucion de entrenamiento.
- El codigo de ejemplo carga el base con AutoModelForImageTextToText, lo que sugiere capacidades multimodales en el base; no se documenta si el adaptador las conserva ni como afecta el entrenamiento solo sobre texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpvasilis/qwen3.5-4b-scicode-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador RFT del mismo autor (referencia comparativa): https://huggingface.co/mpvasilis/qwen3.5-4b-scicode-rft
