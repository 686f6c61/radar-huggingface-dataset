# krishnah27/smolvla-aegis-ft-step10607-full

## Resumen

SmolVLA Aegis FT step 10607 (full) es un modelo de vision-lenguaje-accion (VLA) derivado de SmolVLA y ajustado mediante LoRA para la tarea de manipulacion robotica del benchmark LIBERO. Lo publica el usuario krishnah27 en Hugging Face y se distribuye con la libreria LeRobot en formato safetensors, con el adaptador LoRA (rango 16, alpha 32) ya fusionado en los pesos base en precision bf16, de modo que no requiere PEFT para su carga.

El experimento consiste en mezclar fotogramas de exito con fotogramas etiquetados como fallo en una proporcion aproximada de 3 a 1 e incorporar esa etiqueta de fallo en el texto de la tarea, con el objetivo de que la politica aprenda a distinguirlos. Las etiquetas de fallo son sinteticas. El entrenamiento completo duro 8 horas sobre una Tesla T4 de 14,6 GB, con tamano de lote efectivo de 64 y semilla 0.

Es relevante como ejemplo de ajuste fino de bajo coste de una politica VLA en hardware consumer y de publicacion de checkpoints intermedios para estudiar la evolucion del entrenamiento. No obstante, el autor no publica tasa de exito ni comparacion frente a SmolVLA sin el ajuste, por lo que no debe interpretarse como una mejora demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, con adaptador LoRA fusionado (rango 16, alpha 32) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados verificados en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es una politica SmolVLA para control robotico de vision-lenguaje-accion, ajustada sobre un modelo base de la misma serie (krishnah27/smolvla-aegis-ft-step917). El ajuste emplea LoRA con rango 16 y alpha 32, que se fusiona en los pesos base y se verifica en bf16. Incluye un modulo de experto de accion con una tasa de aprendizaje especifica distinta de la del adaptador LoRA.

El entrenamiento se realizo con el conjunto de datos lerobot/libero y una estrategia de mezcla de fotogramas: se combinan fotogramas de exito con fotogramas marcados como fallo en proporcion aproximada 3:1, y la marca de fallo se inserta en el texto de la tarea. Las etiquetas de fallo son sinteticas. Se uso una Tesla T4 de 14,6 GB, lote efectivo de 64 (4 x acumulacion de 16), tasa de aprendizaje de 1e-4 para LoRA y 1e-5 para el experto de accion, 8 horas de ejecucion y semilla 0. El repositorio corresponde al paso 10607 de una serie de checkpoints publicados para estudiar la evolucion del entrenamiento.

## Capacidades

- Generacion de acciones de manipulacion robotica condicionadas por observaciones visuales y texto de tarea en el entorno LIBERO.
- Inferencia de politica de vision-lenguaje-accion con dos camaras de entrada (requiere renombrar las camaras a camera1 y camera2 en la evaluacion LIBERO).
- Carga directa como SmolVLAPolicy mediante LeRobot, sin necesidad de PEFT por tener el adaptador fusionado.
- Distincion de estados etiquetados como fallo en el texto de la tarea, gracias al entrenamiento con fotogramas negativos sinteticos.
- No se documentan capacidades de generacion de texto general, razonamiento conversacional, tool calling, agentes ni multilingue.

## Casos de uso

- Investigacion academica sobre manipulacion de bajo coste: entrenar politicas VLA en una unica Tesla T4 y reproducir el ajuste de SmolVLA sobre LIBERO con semilla fija y configuracion documentada.
- Estudio del efecto de datos negativos: aprovechar la mezcla 3:1 de fotogramas de exito y fallo etiquetados para analizar como el texto de tarea puede condicionar la politica ante estados de error.
- Analisis de trayectorias de entrenamiento: los checkpoints publicados de la serie smolvla-aegis-ft-step permiten comparar la evolucion temporal de los pesos y la perdida a lo largo de 10607 pasos.
- Evaluacion de protocolos de carga: servir como ejemplo verificable de fusion de LoRA en bf16 y de integracion directa con SmolVLAPolicy.from_pretrained en LeRobot.
- Punto de partida para ajustes posteriores: cargar este checkpoint como base para nuevos experimentos con otros conjuntos de datos roboticos o para prototipar politicas con dos camaras.
- Reproducibilidad de referencia: documentar una receta de entrenamiento concreto (Lote 64, lr 1e-4/1e-5, 8 horas en T4, semilla 0) que otros grupos pueden replicar o variar de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explicita que todavia no se publica tasa de exito y que no existe comparacion con una ejecucion sin fotogramas de fallo.

## Requisitos de hardware

- Tamaño del repositorio: 0.9 GB en safetensors, lo que orienta a un despliegue en una GPU con al menos 4-8 GB de VRAM en bf16; no se dispone de medicion de VRAM en inferencia.
- El ajuste documentado se ejecuto en una unica Nvidia Tesla T4 de 14,6 GB gratuita con lote efectivo de 64 (acumulacion 16).
- Cabe en GPU consumer de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4090) por la carga de pesos, aunque la inferencia real depende de las camaras y del entorno de simulacion LIBERO.
- Opciones de despliegue: LeRobot (SmolVLAPolicy.from_pretrained) como via documentada; el autor no confirma soporte de vLLM, llama.cpp, Ollama ni TGI, dado que es una politica robotica y no un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-aegis-ft-step10607-full (este) | no disponible | no disponible | Sin tasa de exito publicada | no disponible | Hugging Face, 8 descargas, lerobot/safetensors |
| SmolVLA (modelo base de la familia) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |
| krishnah27/smolvla-aegis-ft-step917 | no disponible | no disponible | Sin tasa de exito publicada | no disponible | Hugging Face, checkpoint de la misma serie |

No hay datos suficientes en la informacion disponible para comparar cuantitativamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se publica tasa de exito en LIBERO ni comparativa frente a una ejecucion sin fotogramas de fallo; el autor advierte de que no debe leerse como una mejora sobre SmolVLA.
- Entrenado con una unica semilla (semilla 0) y no probado en un robot real.
- Las etiquetas de fallo son sinteticas, por lo que su validez distribuida fuera del entorno LIBERO es incierta.
- No se documenta licencia, por lo que el uso comercial queda sin garantia legal hasta que el autor la especifique.
- Los idiomas soportados no estan disponibles y las entradas de texto se limitan al formato de tarea usado en LIBERO.
- Requiere renombrar las camaras a camera1 y camera2 para evaluar en LIBERO, lo que anade un paso de preprocesado manual.
- Los demas repositorios smolvla-aegis-ft-step... son checkpoints intermedios de la misma serie y no todos son el "full weights" recomendado.
- Sesgos y riesgo de alucinacion no evaluados; el modelo genera acciones, no texto libre.
- Riesgo de sobreajuste a una unica configuracion de simentrenamiento (Lote 64, lr 1e-4/1e-5) y a un solo simulador.
- No se dispone de datos de latencia ni de consumo de VRAM en inferencia real, por lo que la planificacion de produccion exigiria medicion propia.
- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Modelo base (adapter y base_model): https://huggingface.co/krishnah27/smolvla-aegis-ft-step917
- Conjunto de datos: https://huggingface.co/datasets/lerobot/libero
- Biblioteca LeRobot: https://github.com/huggingface/lerobot
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
