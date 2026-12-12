# itzmnv/data266-lab2-sd15-pokemon-lora-r8

## Resumen

Este repositorio contiene un adaptador LoRA de rango 8 para Stable Diffusion 1.5, ajustado por el usuario itzmnv sobre el conjunto de datos reach-vb/pokemon-blip-captions (825 imagenes de personajes Pokemon con leyendas BLIP). No es un modelo de lenguaje ni un modelo fundacional: es un adaptador ligero de difusion texto-a-imagen que modifica el comportamiento del UNet de SD 1.5 para sesgar la generacion hacia el estilo visual y la paleta cromatica del dataset de Pokemon. Su relevancia es acotada: se trata de un artefacto de laboratorio docente (etiquetado como Lab2 en el identificador y en la model card) con 0 descargas y 0 likes en el momento de la consulta.

El interes tecnico esta en su documentacion de entrenamiento: 2200 pasos, learning rate 1e-4, batch efectivo 4, 1.594.368 parametros entrenables contados desde los pesos guardados, 4,44 GB de VRAM pico y 1,16 GPU-hours de coste total. Incluye un protocolo de evaluacion con 20 prompts fijos y una regla de seleccion entre checkpoints basada en KID en dominio y CLIP score, lo que lo convierte en un ejemplo didactico de comparacion rigurosa de adaptadores mas que en un modelo listo para produccion.

La model card advierte explicitamente de que el dataset es pequeno (825 imagenes), de un solo estilo y con leyendas BLIP cortas y genericas; el adaptador tiende a fondos blancos planos y depende mas de palabras de color que de la identidad o la pose de la criatura. El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion 1.5 |
| Parametros totales | no disponible (el adaptador declara 1.594.368 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen, sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas de entrenamiento estan en ingles) |
| Licencia | creativeml-openrail-m (declarada como "other" en los tags, con enlace a la licencia de SD 1.5) |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 sobre el modelo base stable-diffusion-v1-5/stable-diffusion-v1-5, un UNet de difusion latente con encoder de texto CLIP. El entrenamiento se realizo durante 2200 pasos con learning rate 0.0001 y batch efectivo 4 (batch 1 con acumulacion de gradientes 4), sobre el dataset reach-vb/pokemon-blip-captions, compuesto por 825 imagenes con leyendas generadas por BLIP. El coste registrado es de 4,44 GB de VRAM pico, 69,7 minutos de reloj y 1,16 GPU-hours, cifras compatibles con una GPU de consumo de gama media-alta. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado estandar de difusion.

La innovacion metodologica no esta en la arquitectura sino en el protocolo de evaluacion: 20 prompts fijos, generacion de 16 imagenes en dominio comparadas con 82 imagenes de test, KID con subsets=100 y semilla 266, CLIP score medio sobre los 20 prompts y LPIPS entre semillas 0 y 1. La regla de seleccion entre checkpoints prioriza el KID en dominio mas bajo; si la diferencia de KID cae dentro de la desviacion tipica, gana el CLIP score medio; y si la diferencia de CLIP es inferior a 0.005, se elige el rango 8 por tener menos parametros. El run documentado en esta ficha es el de comparacion, no el final.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por prompts en ingles, heredada del pipeline de SD 1.5.
- Especializacion estilistica hacia la estetica del dataset Pokemon: paleta de colores saturada y motivos de criaturas.
- Composicion con el modelo base mediante carga de adaptador LoRA, sin necesidad de reentrenar el UNet completo.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de razonamiento multi-paso, modo thinking ni capacidades de vision o audio.
- Capacidades multilingues no documentadas; las leyendas de entrenamiento estan en ingles y el modelo base tambien.

## Casos de uso

- Docencia y practicas de ajuste fino: sirve como ejemplo completo de entrenamiento LoRA con registro de hiperparametros, coste en GPU-hours y protocolo de evaluacion reproducible, adecuado para asignaturas de aprendizaje automatico.
- Experimentacion con evaluacion de adaptadores: su regla de seleccion basada en KID y CLIP score puede reutilizarse como plantilla para comparar checkpoints en otros proyectos de difusion.
- Generacion de arte conceptual de criaturas: util para bocetos rapidos de personajes con paletas saturadas, asumiendo que el resultado dependera mas del color que de la identidad solicitada.
- Pruebas de composicion de LoRAs: permite estudiar como interactua un adaptador de rango 8 con otros adaptadores o con el modelo base en pipelines de SD 1.5.
- Prototipado de interfaces texto-a-imagen: al ser un adaptador ligero, se puede cargar en demos de Gradio o ComfyUI para validar flujos de usuario sin coste de inferencia elevado.
- Investigacion sobre sesgos de dataset: su limitacion documentada a fondos blancos y a palabras de color lo convierte en un caso de estudio sobre como un dataset pequeno y homogeneo condiciona el comportamiento del generador.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| KID en dominio | 0.0642 +/- 0.0101 | 16 generaciones en dominio frente a 82 imagenes de test, subsets=100, semilla 266, excluyendo marcadores NSFW negros |
| CLIP score medio | 27.9351 | Media sobre 20 prompts fijos |
| LPIPS | 0.7670 | Semilla 0 frente a semilla 1, media |
| Evaluacion humana ciega | pendiente | 25 pares frente al modelo base; tasa de victoria y acuerdo aun no publicados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de difusion. Los datos anteriores son los unicos disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM de entrenamiento registrada: 4,44 GB pico, compatible con GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070.
- VRAM de inferencia: no disponible de forma explicita; al ser un adaptador sobre SD 1.5, se suma al peso del modelo base (aproximadamente 4 GB en fp16), por lo que cabe en GPUs de 8 GB en adelante.
- GPUs recomendadas para reproducir el entrenamiento: cualquier GPU con al menos 6 GB de VRAM; para inferencia, RTX 3060, RTX 4090, A100 o H100 segun volumen.
- Despliegue: al ser un LoRA de SD 1.5, es compatible con diffusers (load_lora_weights), ComfyUI, Automatic1111 y InvokeAI; no aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste de entrenamiento fue de 69,7 minutos de reloj y 1,16 GPU-hours.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| itzmnv/data266-lab2-sd15-pokemon-lora-r8 | LoRA r8 sobre SD 1.5 | 1.594.368 entrenables | no aplica | KID 0.0642, CLIP 27.9351 | creativeml-openrail-m | 0 descargas, 0 likes |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | UNet de difusion completo | no disponible en la informacion | no aplica | linea base de referencia del adaptador | creativeml-openrail-m | ampliamente disponible |
| reach-vb/pokemon-blip-captions | Dataset (no modelo) | 825 imagenes | no aplica | no aplica | CC BY-NC-SA 4.0 | disponible en Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores LoRA comparables en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a la linea base del modelo padre y al dataset de entrenamiento.

## Limitaciones y advertencias

- Dataset pequeno y homogeneo: 825 imagenes de un solo estilo con leyendas BLIP cortas y genericas, lo que provoca deriva hacia fondos blancos planos y dependencia de palabras de color por encima de la identidad o la pose de la criatura.
- Alucinacion visual: al no modelar la identidad de las criaturas, el adaptador puede generar formas genericas que no corresponden al Pokemon solicitado.
- Restriccion de licencia: la model card declara uso exclusivamente no comercial para investigacion, porque los personajes Pokemon estan protegidos por derechos de autor; el dataset de entrenamiento es CC BY-NC-SA 4.0, lo que anade restricciones de atribucion y compartir igual.
- Doble marco de licencia: los tags indican "other" mientras la model card y el campo de licencia apuntan a creativeml-openrail-m; conviene revisar ambas antes de cualquier uso.
- Sesgos heredados del modelo base y del dataset: estilo artistico limitado, posible infrarrepresentacion de poses y composiciones fuera del dominio de entrenamiento.
- Evaluacion incompleta: la evaluacion humana ciega de 25 pares sigue pendiente y la metrica KID es ruidosa por el tamano muestral del lado de generacion.
- Repositorio sin traccion: 0 descargas y 0 likes, sin validacion externa de la comunidad; el tamano del repo aparece como 0.0 GB, por lo que la disponibilidad real de los pesos debe verificarse.
- Sin soporte de contexto largo, tool calling ni agentes: no es apto para tareas de lenguaje, razonamiento o automatizacion conversacional.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/itzmnv/data266-lab2-sd15-pokemon-lora-r8
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia del modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
