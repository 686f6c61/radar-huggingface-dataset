# inlineresearch/lin-qwen-image-2-1-lora

## Resumen

Lin es un LoRA de personaje para el modelo de difusion de texto a imagen Qwen-Image 2.1, publicado por inlineresearch bajo el proyecto OmniChar. No es un modelo independiente: es un adaptador de bajo rango que se aplica sobre los pesos del modelo base para fijar la identidad de un personaje ficticio (Lin) de forma consistente en las imagenes generadas. El repositorio pesa 0,2 GB y contiene un unico archivo safetensors con 224 capas entrenadas, con rango 16 y alpha 16.

El adaptador se entrena a partir de un dataset muy pequeno (10 imagenes con descripcion) y se invoca anadiendo el prefijo `lin,` al comienzo del prompt. Segun la model card, la similitud facial media pasa de 0,19 sin LoRA a 0,863 con el modelo base a 40 pasos y a 0,902 con la variante turbo a 8 pasos. Es relevante porque demuestra un flujo de personalizacion de personajes reproducible desde una sola GPU de datacenter (NVIDIA L40S) y con muy pocos ejemplos.

La licencia es la Qwen Research License Agreement, restringida a investigacion y evaluacion no comercial, heredada del Modelo base Qwen-Image 2.1 del cual deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Qwen-Image 2.1 |
| Parametros totales | No disponible (el LoRA tiene rank 16 y alpha 16; tamano de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA; el modelo base se usa en int8 y bf16 segun la model card |
| Idiomas soportados | No disponible (texto a imagen, admite prompts en texto libre) |
| Licencia | Qwen Research License Agreement (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (`lin-qwen-image-2-1.safetensors`) |

## Arquitectura y entrenamiento

El adaptador sigue la tecnica LoRA: congela los pesos de Qwen-Image 2.1 y entrena matrices de bajo rango de factorizacion 16 con alpha 16 sobre 224 capas del modelo. El entrenamiento se realizo con la herramienta OmniChar sobre una NVIDIA L40S a razon de unos 2,3 segundos por paso. El dataset `inlineresearch/lin-moss-image-lora` contiene 10 imagenes con sus descripciones; las fotos de entrenamiento se generaron en OmniChar Cloud y no con Qwen-Image.

Hiperparametros del entrenamiento: tasa de aprendizaje 1e-4, resolucion de trabajo 1024 (cada imagen en su relacion de aspecto original), media movil exponencial (EMA) de 0,98 y 1.000 pasos totales. El checkpoint se selecciono de una ejecucion de 2.000 pasos con guardado cada 250; la similitud facial dejo de mejorar despues de los 1.000 pasos, que es el valor por defecto de OmniChar para Qwen-Image 2.1. No hay informacion sobre datos de RLHF, DPO ni tecnicas adicionales de ajuste.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada a un personaje ficticio concreto mediante el prefijo `lin,` en el prompt.
- Fijacion de identidad facial y de apariencia del personaje a traves de distintos encuadres: primer plano, plano medio, cuerpo entero y perfil.
- Soporte de multiples estilos y escenarios dentro del estilo fotografico declarado en la model card: editorial de moda, retrato de estudio, blanco y negro, luz natural.
- Compatible con las variantes base y turbo de Qwen-Image 2.1.
- Integracion en pipelines de ComfyUI (nodo `LoraLoaderModelOnly`) y en OmniChar.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo: es un adaptador de difusion para imagen, no un modelo de lenguaje.
- No se declaran capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Produccion de biblia visual de personaje: generar una galeria coherente del personaje en multiples encuadres y escenarios para proyectos narrativos, usando los 224 adaptadores cargados y el prefijo `lin,` en cada prompt.
- Prototipado de lookedevelopment fotografico: validar estilismo, iluminacion y composicion con renders de 832x1216 a 40 pasos antes de rodar o editar en produccion.
- Storytelling visual e ilustracion editorial: crear secuencias de imagenes con el mismo personaje en contextos distintos (calle, interior, playa) manteniendo la identidad facial.
- Investigacion sobre personalizacion con pocos ejemplos: reproducir el experimento de 10 imagenes y 1.000 pasos para estudiar como escala la similitud con el numero de ejemplos y pasos.
- Punto de partida para nuevos LoRA de personaje: reutilizar la configuracion (rank 16, alpha 16, lr 1e-4, EMA 0,98, 1.000 pasos) documentada por el autor como receta para otros personajes.
- Evaluacion comparativa de integraciones: medir la similitud entre OmniChar y ComfyUI (0,863 frente a 0,855 en la model card) para elegir el runtime de despliegue.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (FID, CLIP score, etc.). El unico indicador disponible es la similitud facial media a las fotos de Lin, en escala de 0 a 1, promediada sobre 16 renders (8 prompts x 2 semillas):

| Configuracion | Similitud facial |
|---|---|
| Sin LoRA | 0,19 |
| LoRA + modelo base (40 pasos), OmniChar | 0,863 |
| LoRA + modelo turbo (8 pasos), OmniChar | 0,902 |
| LoRA + modelo base, ComfyUI | 0,855 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: la VRAM exacta no esta documentada. El entrenamiento se hizo en una sola NVIDIA L40S (48 GB), pero la model card indica que existe una guia para entrenar en tarjetas de 8 GB; la inferencia del modelo base Qwen-Image 2.1 en int8 es la que marca el requisito real, no el LoRA.
- GPUs recomendadas: NVIDIA L40S, A100 o H100 para entrenamiento e inferencia comoda.
- Tarjetas de consumo: no hay datos concretos de RTX 4090, pero con el base en int8 y el LoRA a fuerza 1,0 es el escenario que la guia de OmniChar describe para tarjetas de 8 GB.
- Despliegue: OmniChar (nodo de LoRA en Qwen-Image 2.1) y ComfyUI (`LoraLoaderModelOnly` tras el modelo de difusion de Qwen-Image 2.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a difusion).
- Latencia y throughput: no disponible. El unico dato de rendimiento es el entrenamiento (2,3 s por paso en L40S).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Similitud / rendimiento | Licencia |
|---|---|---|---|---|
| Lin LoRA (este) | LoRA de personaje sobre Qwen-Image 2.1 | rank 16, alpha 16, 224 capas, 0,2 GB | 0,863-0,902 de similitud facial (base y turbo) | Qwen Research License (no comercial) |
| Qwen-Image 2.1 sin LoRA | Modelo base de texto a imagen | no disponible | 0,19 de similitud facial para el personaje | Qwen Research License |
| Otros LoRA de personaje para Qwen-Image 2.1 | Adaptadores de personaje | no disponible | no disponible | no disponible |

No se dispone de informacion de modelos comparables con datos numericos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la Qwen Research License Agreement restringe el uso a investigacion y evaluacion; no se permite uso comercial sin autorizacion adicional.
- Dependencia obligatoria del prefijo: sin `lin,` al inicio del prompt el LoRA produce rostros por defecto de Qwen-Image y no el personaje.
- Dataset de entrenamiento minimo (10 imagenes): puede limitar la diversidad de poses, iluminaciones y expresiones y provocar sobreajuste a los encuadres vistos en las fotos de origen.
- Similitud facial imperfecta: el mejor valor (0,902) no es 1,0, asique puede haber deriva de identidad en estilos o prompts alejados de los del entrenamiento.
- Es un LoRA de personaje ficticio, no un modelo general: no sirve para otras tareas (texto, codigo, agentes).
- Sesgos: no se documentan sesgos en la model card; al generarse las imagenes de entrenamiento en OmniChar Cloud, heredan las caracteristicas del modelo que las produjo.
- Riesgo de alucinacion en el prompt: al ser texto a imagen, la fidelidad del render depende de la interpretacion del modelo base Qwen-Image 2.1 y no hay garantia de resultados exactos.
- No es un producto oficial de Qwen: el autor declara no estar afiliado ni respaldado por Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inlineresearch/lin-qwen-image-2-1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Dataset: https://huggingface.co/datasets/inlineresearch/lin-moss-image-lora
- Guia de entrenamiento OmniChar para Qwen-Image 2.1: https://www.omnichar.org/lora-training/qwen-image-2-1
- Repositorio OmniChar: https://github.com/omnichar/OmniChar
- Descarga directa: `hf download inlineresearch/lin-qwen-image-2-1-lora lin-qwen-image-2-1.safetensors --local-dir "$INLINE_MODELS_DIR/loras"`
