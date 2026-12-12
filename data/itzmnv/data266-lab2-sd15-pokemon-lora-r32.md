# itzmnv/data266-lab2-sd15-pokemon-lora-r32

## Resumen

Este repositorio contiene un adaptador LoRA de rango 32 para Stable Diffusion 1.5, ajustado por el usuario itzmnv sobre el conjunto de datos reach-vb/pokemon-blip-captions. No es un modelo de lenguaje ni un transformer de texto: es un adaptador de difusion text-to-image que modifica el comportamiento del modelo base para generar imagenes con estetica de personajes tipo Pokemon. Su relevancia es limitada y practica: sirve como ejemplo reproducible de un pipeline de fine-tuning ligero, con hiperparametros documentados y una evaluacion cuantitativa basada en KID y CLIP score.

El adaptador se entrena con 2200 pasos, learning rate 0.0001, batch efectivo de 4 (batch 1 con acumulacion de gradiente 4) y consume un pico de 4.52 GB de VRAM, con un coste total de 1.24 GPU-horas y 74.6 minutos de reloj. El numero de parametros entrenables es de 6.377.472, contado directamente desde los pesos guardados. El conjunto de datos es pequeno (825 imagenes) y de un unico estilo, con leyendas BLIP cortas y genericas, lo que condiciona fuertemente el comportamiento del modelo.

La licencia declarada es CreativeML OpenRAIL-M, pero el autor anade una restriccion explicita: los personajes Pokemon estan sujetos a copyright y los datos de entrenamiento son CC BY-NC-SA 4.0, por lo que el modelo y sus salidas se limitan a investigacion no comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el calculo de tamano no se ha materializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5, difusion latente text-to-image |
| Parametros totales | 6.377.472 parametros entrenables en el adaptador (contados desde los pesos guardados); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; la ventana la define el tokenizador CLIP del modelo base, 77 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en el formato nativo de LoRA; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el codificador CLIP de SD 1.5, orientado a ingles; no se declaran idiomas) |
| Licencia | CreativeML OpenRAIL-M, con restriccion adicional del autor a uso no comercial por copyright de Pokemon y por la licencia CC BY-NC-SA 4.0 del dataset |
| Formato de pesos | no disponible con detalle; adaptador LoRA compatible con el ecosistema diffusers/PEFT del modelo base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con un autoencoder VAE, un UNet y un codificador de texto CLIP. El LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en las capas del UNet, de modo que solo se entrenan 6.377.472 parametros. El entrenamiento usa el dataset reach-vb/pokemon-blip-captions (825 imagenes con leyendas generadas por BLIP), 2200 pasos, learning rate 1e-4 y batch efectivo de 4 mediante acumulacion de gradiente. El pico de memoria es de 4.52 GB y el coste total de 1.24 GPU-horas en 74.6 minutos.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un fine-tuning de difusion. La innovacion tecnica es la propia receta de bajo coste: el autor publica el criterio de seleccion del checkpoint final entre varios rangos y pasos, basado en KID in-domain, con desempate por CLIP score y, si la diferencia es menor que 0.005, por menor numero de parametros (rango 8). El resultado de la regla aplicada fue "paso 1: menor KID, fuera del ruido". La evaluacion usa 20 prompts fijos con el cuaderno p2_generate_eval.ipynb.

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt, heredando el pipeline de Stable Diffusion 1.5.
- Especializacion estilistica en personajes tipo Pokemon, con tendencia a fondos blancos planos y a apoyarse en palabras de color mas que en la identidad o la pose de la criatura.
- Integracion como adaptador LoRA cargable sobre el checkpoint base stable-diffusion-v1-5/stable-diffusion-v1-5.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el prompt se procesa con CLIP, orientado a ingles.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de texto a imagen.

## Casos de uso

- Prototipado de pipelines de fine-tuning LoRA: el repositorio documenta pasos, learning rate, batch efectivo, VRAM pico y GPU-horas, por lo que sirve como plantilla reproducible para experimentos docentes o de laboratorio con recursos limitados.
- Generacion de arte conceptual de criaturas ficticias: util para bocetos rapidos de personajes con estetica cartoon, aceptando que el modelo tiende a fondos blancos y a ignorar la pose solicitada.
- Investigacion sobre evaluacion de modelos generativos: los valores de KID (0.0349 +/- 0.0074), CLIP score (28.2264) y LPIPS (0.7517) permiten reproducir una comparativa cuantitativa entre variantes de rango y pasos.
- Experimentos de ablation de hiperparametros: la regla de seleccion entre rangos 8 y 32 y distintos checkpoints es un ejemplo concreto de metodologia de seleccion de modelos generativos.
- Docencia en difusion: el bajo coste (1.24 GPU-horas, 4.52 GB de pico) permite ejecutar el entrenamiento en una unica GPU consumer o en un entorno gratuito de notebooks.
- Pruebas de sesgo y limitaciones de datasets pequenos: el modelo ejemplifica como 825 imagenes y leyendas BLIP genericas producen un modelo que prioriza color sobre identidad, util para estudiar fallos de generalizacion.
- Generacion de assets no comerciales para demos o portfolios, siempre que se respete la restriccion de investigacion no comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KID (in-domain) | 0.0349 +/- 0.0074 | 16 generaciones in-domain frente a 82 imagenes de test, subsets=100, seed=266, excluyendo marcadores NSFW negros; el autor advierte que sigue siendo ruidoso por el tamano muestral |
| CLIP score (media) | 28.2264 | Media sobre los 20 prompts fijos |
| LPIPS (seed 0 vs seed 1) | 0.7517 | Media de diferencia perceptual entre dos semillas |
| Evaluacion humana | pendiente | 25 pares ciegos frente al modelo base; win rate y acuerdo se anadiran cuando esten las valoraciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de difusion. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio un pico de 4.52 GB, por lo que la inferencia del adaptador sobre SD 1.5 en precision fp16 deberia caber en GPUs consumer con 6-8 GB, aunque el dato no se documenta.
- GPU recomendadas: no disponibles; el entrenamiento se completo con un pico de 4.52 GB, compatible con GPUs consumer de gama media.
- Cabe en GPU consumer: probablemente si, dado el bajo pico de memoria del entrenamiento, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: el adaptador es compatible con el ecosistema diffusers/PEFT del modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion). Tampoco se detalla soporte en Automatic1111 o ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| itzmnv/data266-lab2-sd15-pokemon-lora-r32 | 6.377.472 entrenables (LoRA r32) | no aplica | KID 0.0349, CLIP 28.2264 | CreativeML OpenRAIL-M con restriccion no comercial | Hugging Face, 0 descargas |
| SD 1.5 LoRA rango 8 (misma receta) | no disponible | no aplica | Candidato alternativo segun la regla de seleccion | CreativeML OpenRAIL-M | Referenciado en la model card, no como repo separado |
| Stable Diffusion 1.5 base | no disponible en la informacion | no aplica | Linea base de la comparacion humana pendiente | CreativeML OpenRAIL-M | Hugging Face |
| Otros LoRA de Pokemon sobre SD 1.5 | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Entrenado con un dataset pequeno (825 imagenes) y de un unico estilo, con leyendas BLIP cortas y genericas; el autor advierte que el modelo tiende a fondos blancos planos y a apoyarse en palabras de color mas que en la identidad o la pose de la criatura.
- Riesgo de sobreajuste al estilo del dataset y de mala generalizacion fuera de dominio.
- La evaluacion KID se basa en solo 16 generaciones in-domain frente a 82 imagenes de test, con ruido reconocido por el propio autor; los resultados deben tomarse como indicativos.
- La evaluacion humana esta pendiente, por lo que no hay evidencia de mejora subjetiva frente al modelo base.
- Restriccion de licencia: aunque la licencia declarada es CreativeML OpenRAIL-M, el autor limita explicitamente el modelo y sus salidas a investigacion no comercial por el copyright de los personajes Pokemon y por la licencia CC BY-NC-SA 4.0 del dataset. No debe usarse en produccion comercial.
- Idiomas: no se declaran idiomas soportados; el codificador CLIP de SD 1.5 esta orientado a ingles, por lo que los prompts en castellano pueden degradar la calidad.
- Tamano del repositorio de 0.0 GB y 0 descargas: posible ausencia de pesos publicados o de traccion; verificar antes de depender del artefacto.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de razonamiento, codigo o agentes.
- Riesgo de sesgos heredados del dataset y del modelo base, incluyendo la representacion limitada de estilos y la posible reproduccion de estereotipos visuales.

## Enlaces

- Hugging Face: https://huggingface.co/itzmnv/data266-lab2-sd15-pokemon-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia del modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Cuaderno de evaluacion: p2_generate_eval.ipynb (referenciado en la model card, sin URL publica)
- Paquete de evaluacion humana: DATA266-Lab2/p2/rating_pack/ en Drive (referenciado en la model card, sin URL publica)
