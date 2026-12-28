# bot-boyz/coffeebench-deepseek-flash

## Resumen

CoffeeBench DeepSeek Flash es un adaptador LoRA publicado por el usuario bot-boyz sobre el modelo base DeepSeek V4.1 Flash (deepseek-ai/DeepSeek-V4.1-Flash-1214). Su proposito es muy concreto: dada la descripcion de un cafe (origen, proceso, tueste, notas de cata), un metodo de filtrado y una dosis, devuelve una receta de cafe pour-over en JSON con gramos de agua, temperatura, molienda, tiempo total y vertidos. No es un modelo de proposito general, sino un ajuste fino especializado en una tarea de generacion estructurada.

El adaptador se distribuye como repositorio PEFT en formato safetensors, con licencia MIT y un peso de aproximadamente 7,0 GB en el repositorio (el autor indica unos 6,5 GB para el adaptador, grande porque adapta todos los expertos del modelo base). Segun la model card, obtiene la puntuacion mas alta entre los ajustes finos publicos de CoffeeBench y es el mas barato de servir, con un coste estimado de unos 0,009 USD por 1.000 recetas.

Es relevante ahora porque demuestra un patron de despliegue muy economico: LoRA de rango 16 sobre un MoE grande, entrenado en Tinker, que supera en la tarea especifica a un modelo frontera con ejemplos en contexto (Claude Fable 5.2, puntuacion 0.501) a una fraccion del coste, aunque sin diferencia estadisticamente significativa frente a este ultimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE DeepSeek V4.1 Flash; rango 16 en todos los expertos |
| Parametros totales | No disponible para el adaptador; repositorio de 7,0 GB (adaptador de ~6,5 GB segun el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre todos los expertos del modelo base DeepSeek V4.1 Flash, que segun la informacion disponible es un modelo de mezcla de expertos (MoE). El adaptador se carga con la libreria PEFT sobre deepseek-ai/DeepSeek-V4.1-Flash-1214. El entrenamiento se realizo en Tinker con tasa de aprendizaje 3.4e-4, 2 epocas y tamano de lote 16.

Los datos de entrenamiento son 1.074 recetas de pour-over publicadas, extraidas de paginas de tostadores, guias de preparacion y competiciones. Solo se incluyeron fuentes que permiten la reutilizacion; las fuentes restringidas o que se oponen al entrenamiento con IA se eliminaron antes del entrenamiento. El conjunto de entrenamiento no se publica. Ningun tostador presente en los conjuntos de desarrollo o de prueba de CoffeeBench aparece en el entrenamiento. El autor indica que el adaptador es grande porque adapta cada experto del modelo base.

## Capacidades

- Generacion de recetas de cafe pour-over en JSON estructurado con los campos water_g, temp_c, grind, total_time_s y pours.
- Interpretacion de una descripcion de cafe (nombre, paises de origen, nivel de tueste, metodo de descafeinado, notas de cata), un metodo de filtrado y una dosis.
- Formato de salida JSON estricto, aprendido a partir del prompt de sistema usado en la evaluacion.
- Conversion de ajustes de molienda entre molinillos y micras (aproximada para molinillos poco vistos en entrenamiento).
- Recomendado para uso con razonamiento desactivado (thinking off) y decodificacion greedy, segun la evaluacion del autor.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Escribe una unica receta por peticion; no explica ni ajusta recetas tras una cata.

## Casos de uso

- Generacion de recetas automaticas en una tienda online de cafe: al seleccionar un producto, el modelo devuelve una receta JSON para el metodo de filtrado elegido, lista para mostrar o imprimir junto al envase.
- Asistente de barra en una cafetera o aplicacion de recetas: dado el cafe en stock y la dosis, genera parametros de partida (agua, temperatura, molienda, vertidos) que el barista ajusta despues.
- Integracion en un pipeline de evaluacion de modelos: al ser un adaptador pequeno y barato de servir (unos 0,009 USD por 1.000 recetas), sirve como referencia en pruebas de generacion estructurada.
- Prototipado de funciones de recomendacion: la salida JSON encaja directamente en una API que persista o valide recetas, sin necesidad de parseo de texto libre.
- Herramienta educativa para formacion en metodos de filtrado: muestra una receta de partida coherente con el origen y tueste del cafe, que el instructor o alumno corrige.
- Investigacion sobre LoRA en MoE: el adaptador esta entrenado sobre todos los expertos con rango 16 y documenta el proceso en Tinker, por lo que es un caso de referencia replicable.
- Benchmarking de coste: permite comparar el coste de servir un ajuste fino frente a usar un modelo frontera con ejemplos en contexto para una tarea acotada.

## Benchmarks y rendimiento

Conjunto de prueba de CoffeeBench: 108 recetas de tostadores nunca vistos en entrenamiento.

| Sistema | Puntuacion | Coste por 1.000 recetas |
|---|---|---|
| Este adaptador | 0.531 | ~0,009 USD |
| Fine-tune Glimmer (publico) | 0.524 | ~0,12 USD |
| Claude Fable 5.2 (24 ejemplos en contexto) | 0.501 | ~17 USD |
| Baseline de gradient boosting | 0.469 | ~0 USD |
| DeepSeek V4.1 Flash sin ajustar | 0.448 | ~0,20 USD |

- Frente al baseline de gradient boosting: +0.061 (IC 95 % +0.019 a +0.102).
- Frente a Claude Fable 5.2: +0.030 (IC 95 % -0.012 a +0.070), sin diferencia estadisticamente significativa.
- En el conjunto de desarrollo obtuvo 0.486, practicamente igual al baseline de gradient boosting (0.495); con una sola ejecucion de entrenamiento el autor no puede determinar cuanto de la brecha entre desarrollo y prueba es ruido.
- Puntuaciones por campo: ratio 0.570, temperatura 0.510, molienda 0.498, tiempo 0.616, vertidos 0.468.
- El coste se estima con el precio del modelo base en OpenRouter, asumiendo 4 caracteres por token.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Requiere cargar el modelo base DeepSeek V4.1 Flash mas un adaptador de unos 6,5 GB; la VRAM total depende de los parametros del modelo base y de la cuantizacion, datos no documentados.
- GPU recomendadas: no disponible. El autor indica que hace falta un servidor que sirva DeepSeek V4.1 Flash con soporte de adaptadores LoRA.
- Cabe en GPU consumer: no disponible; depende del modelo base, que no se especifica.
- Opciones de despliegue: carga como adaptador PEFT con la libreria peft sobre el modelo base; el autor no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible. El autor aporta coste estimado por 1.000 recetas (unos 0,009 USD) usando el precio del modelo base en OpenRouter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion CoffeeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoffeeBench DeepSeek Flash (este adaptador) | LoRA rango 16 sobre todos los expertos; ~6,5 GB | No disponible | 0.531 | MIT | Hugging Face (PEFT) |
| CoffeeBench Glimmer | No disponible | No disponible | 0.524 | No disponible | Hugging Face (bot-boyz/coffeebench-glimmer) |
| Claude Fable 5.2 con 24 ejemplos en contexto | No disponible | No disponible | 0.501 | Propietaria | API comercial |
| Baseline de gradient boosting | No aplica | No aplica | 0.469 | No disponible | No disponible |

El adaptador obtiene la puntuacion mas alta de la tabla con un coste de unos 0,009 USD por 1.000 recetas, inferior al de Glimmer (~0,12 USD) y al de Claude Fable 5.2 (~17 USD). La diferencia frente a Claude Fable 5.2 no es estadisticamente significativa segun el intervalo de confianza del autor.

## Limitaciones y advertencias

- Riesgo de sobreajuste a estilos de tostador: ha aprendido recetas publicadas que siguen estilos de casa y no conoce la calibracion de un molinillo concreto, el agua ni el gusto del usuario; la respuesta es un punto de partida, no una receta final.
- Molienda aproximada: los ajustes para molinillos distintos de los pocos frecuentes en entrenamiento se convierten desde micras y son imprecisos.
- Vertidos: puntuacion mas baja (0.468); el modelo suele dejar los tiempos de inicio de vertido a 0.
- Una receta por peticion: no explica ni ajusta recetas tras una cata.
- Conjunto de desarrollo y prueba: la puntuacion en desarrollo (0.486) es practicamente igual al baseline de gradient boosting (0.495), y con una sola ejecucion de entrenamiento el autor no puede separar el ruido de la senal.
- Dependencia de un servidor compatible con LoRA: necesita un host que sirva DeepSeek V4.1 Flash con adaptadores LoRA; no se documenta soporte en motores de inferencia habituales.
- Licencia MIT para el adaptador, pero el uso comercial del modelo base DeepSeek V4.1 Flash depende de los terminos del modelo base, que no se detallan en la informacion disponible.
- Idioma e idiomas soportados: no disponible; la model card esta en ingles y el prompt de evaluacion tambien.
- Sesgos: no se documentan sesgos conocidos; el corpus de entrenamiento procede de fuentes que permiten reutilizacion, lo que puede filtrar estilos y tostadores concretos.
- Etiquetas think: el autor recomienda razonamiento desactivado para la evaluacion; el comportamiento con razonamiento activado no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/bot-boyz/coffeebench-deepseek-flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Benchmark, codigo de puntuacion y leaderboard: https://github.com/bot-boyz/coffeebench
- Otro fine-tune de la misma serie: https://huggingface.co/bot-boyz/coffeebench-glimmer
- Otro fine-tune de la misma serie: https://huggingface.co/bot-boyz/coffeebench-clef
