# achu-mohith/pixel-miser-inkling-2-small-lora

## Resumen

Pixel Miser es un adaptador LoRA de rango 8 desarrollado por M Mohith (usuario `achu-mohith` en Hugging Face) sobre el modelo base Thinking Machines/Inkling-2-Small. Su proposito es convertir una imagen de un icono pixel-art generado en un programa de dibujo delimitado por un bloque de codigo, empleando unicamente las primitivas `rect`, `line`, `circle` y `px`. El adaptador no genera la imagen directamente, sino la representacion programatica reproducible que la produce.

El problema que aborda es el exceso de razonamiento del modelo base: Inkling 2 Small tiende a agotar el limite de respuesta (4.096 tokens) antes de cerrar el programa de dibujo, lo que provoca fallos de parseo y una tasa de finalizacion del 49% en la evaluacion del autor. Tras un unico ajuste supervisado con 1.290 pares de iconos y programas de referencia, la tasa de finalizacion asciende al 99% y la fidelidad media de pixeles pasa de 0,4553 a 0,9465.

Se trata de un artefacto de investigacion muy acotado: un adaptador de 4,2 GB en formato safetensors con nomenclatura de parametros de Tinker, sin pipeline declarado y sin verificacion end-to-end publicada sobre el modelo base. Su relevancia es metodologica (demuestra que el SFT breve puede corregir el desbordamiento de contexto en tareas de generacion estructurada) mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer Inkling-2-Small; export con nombres de parametros de Tinker y factores de expertos compartidos |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no declara cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa un tope de respuesta de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (solo se publica safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (adaptador y modelo base); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 sobre el checkpoint fijado de Inkling-2-Small (revision `885d78bfca61a7e9a498e33cfa7ad35850533b8c`). El export de safetensors emplea la nomenclatura de parametros de Tinker e incluye factores de expertos compartidos, por lo que requiere un cargador que soporte esos nombres y factores. Los 433 objetivos LoRA se validaron contra las dimensiones de entrada y salida del checkpoint base usando su indice y cabeceras de tensores, sin cargar los pesos reales. El campo `base_model_name_or_path` se anadio despues del export, ya que Tinker lo deja nulo.

El entrenamiento consistio en una unica ejecucion de ajuste supervisado en Tinker con 1.290 pares de iconos procedurales y programas de referencia, distribuidos en seis familias. Se uso una epoca, rango 8, tamano de lote 32 y tasa de aprendizaje 0,0001. La perdida supervisada se aplico unicamente al programa de referencia delimitado y a su frontera de parada, no a los tokens de razonamiento previos. Un seguimiento con rejection sampling se descarto antes del ajuste porque los grupos de candidatos devolvian flujos de tokens identicos.

## Capacidades

- Conversion de imagenes de iconos pixel-art en programas de dibujo estructurados con las primitivas `rect`, `line`, `circle` y `px`.
- Generacion de codigo dentro de bloques delimitados con frontera de parada explicita.
- Cierre fiable del programa dentro de un limite de 4.096 tokens (99% de finalizacion frente al 49% del base).
- Reduccion drastica de tokens devueltos: media de 73,9 frente a 3.108,85 del base, incluyendo tokens de razonamiento.
- Fidelidad de reconstruccion alta: 0,9465 de media y 68% de dibujos con al menos 95% de pixeles correctos.
- No soporta tool calling, function calling, agentes multi-paso, vision general ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion reproducible de sprites pixel-art: dado un icono de referencia, el adaptador emite un programa que un renderizador reconstruye de forma determinista, lo que permite versionar y diffear el arte como codigo en lugar de como binario.
- Ahorro de tokens en pipelines de generacion de arte: al pasar de una media de 3.108 a 73,9 tokens devueltos, reduce el coste por inferencia en flujos que generan muchos iconos.
- Investigacion sobre control de sobre-razonamiento: sirve como caso de estudio reproducible de como un SFT breve con perdida solo en la salida final corrige el agotamiento de contexto en modelos con modo de razonamiento.
- Prototipado de herramientas de dibujo programatico: el adaptador puede alimentar un editor que traduzca bocetos a instrucciones vectoriales simples para su posterior edicion manual.
- Generacion de assets para videojuegos en fases tempranas: produce programas de iconos de baja resolucion que un motor 2D puede rasterizar a distintas escalas sin perdida.
- Benchmark interno de fidelidad de reconstruccion: el esquema de evaluacion del autor (renderizador en CPU, umbral del 95% de pixeles, intervalos bootstrap) es reutilizable como prueba de regresion de adaptadores de dibujo.
- Docencia sobre LoRA y SFT: el repositorio incluye ajustes de entrenamiento, auditoria de muestreo y resultados por icono, utiles como material didactico.

## Benchmarks y rendimiento

Evaluacion del autor sobre 100 iconos generados y bloqueados, con prompt identico de un ejemplo, ajustes deterministas, esfuerzo de razonamiento 0,0 y tope de 4.096 tokens. Los intervalos son bootstrap al 95% con remuestreo de iconos emparejados.

| Metrica | Base con prompt | Pixel Miser |
| --- | ---: | ---: |
| Tasa de finalizacion | 49% [40%, 59%] | 99% [97%, 100%] |
| Proporcion fiel (>=95% pixeles) | 40% [31%, 50%] | 68% [60%, 75%] |
| Fidelidad media de pixeles | 0,4553 [0,3649, 0,5475] | 0,9465 [0,9225, 0,9635] |
| Tokens devueltos (media) | 3.108,85 [2.881,9, 3.316,9] | 73,9 [71,1, 76,8] |

En los 32 iconos que ambas variantes dibujaron con fidelidad, la mediana del cociente de comandos adaptador/base fue de 1,00 [1,00, 1,00], es decir, sin reduccion en la complejidad del dibujo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,2 GB, pero corresponde al adaptador y artefactos, no a una estimacion de memoria en ejecucion.
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no verificada; depende del modelo base Inkling-2-Small, cuyas dimensiones no se detallan.
- Opciones de despliegue: se requiere un cargador compatible con la nomenclatura de parametros de Tinker y los factores de expertos compartidos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; el autor declara explicitamente que la latencia no se evaluo.
- Estado de integracion: la carga end-to-end y la inferencia con el base publico permanecen sin probar segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para generacion de arte programatico sobre modelos con razonamiento), ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El estudio se basa en una unica ejecucion de SFT; no se midio la variabilidad entre semillas de entrenamiento.
- No se evaluo el rendimiento sobre obras externas al conjunto procedural de seis familias.
- La carga end-to-end y la inferencia con el checkpoint base publico no estan verificadas; el adaptador usa nombres y factores propios de Tinker.
- El seguimiento con rejection sampling se aborto porque los grupos de candidatos producian flujos de tokens identicos, lo que sugiere baja diversidad de muestreo.
- El adaptador esta especializado en una tarea muy estrecha (iconos pixel-art con cuatro primitivas); no debe esperarse transferencia a otras tareas de vision o generacion.
- Riesgo de alucinacion en la estructura del programa: los fallos de parseo reciben fidelidad cero en la evaluacion, de modo que en produccion conviene validar la salida con un renderizador antes de usarla.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: el adaptador y el base son Apache 2.0, pero los datos de entrenamiento (iconos y programas procedurales) son CC BY 4.0 y exigen atribucion a M Mohith.
- No hay datos sobre idiomas soportados ni sobre comportamiento multilingue.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/achu-mohith/pixel-miser-inkling-2-small-lora)
- [Modelo base Inkling-2-Small](https://huggingface.co/thinkingmachines/Inkling-2-Small)
- [Checkpoint base fijado](https://huggingface.co/thinkingmachines/Inkling-2-Small/tree/885d78bfca61a7e9a498e33cfa7ad35850533b8c)
- [Codigo del proyecto](https://github.com/mohi-devhub/pixel-miser)
- [Entrada de blog del autor](https://www.mohith.xyz/blog/teaching-inkling-to-stop-overthinking)
- [Ajustes de entrenamiento](https://github.com/mohi-devhub/pixel-miser/blob/main/evidence/sft-preflight.md)
- [Datos y licencia](https://github.com/mohi-devhub/pixel-miser/tree/main/data)
- [Resultados y intervalos](https://github.com/mohi-devhub/pixel-miser/blob/main/RESULTS.md)
- [Resultados por icono](https://github.com/mohi-devhub/pixel-miser/blob/main/results/locked-icons.csv)
- [Auditoria de diversidad de muestreo](https://github.com/mohi-devhub/pixel-miser/blob/main/evidence/sampling-diversity.md)
- [Licencia del adaptador](https://huggingface.co/achu-mohith/pixel-miser-inkling-2-small-lora/blob/main/LICENSE)
- [Licencia de los datos de entrenamiento](https://github.com/mohi-devhub/pixel-miser/blob/main/data/README.md)
