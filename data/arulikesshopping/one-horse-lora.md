# arulikesshopping/one-horse-lora

## Resumen

one-horse-lora es un adaptador LoRA de estilo para el modelo de generacion de imagenes Z-Image, desarrollado por el usuario arulikesshopping y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un proyecto de aprendizaje entrenado sobre una unica imagen de un caballo, cuyo objetivo es transferir un estilo visual muy concreto: lineas onduladas luminosas, relleno azul con pequenos puntos ambar y un fondo negro con aspecto de fotografia analogica.

El modelo no resuelve un problema general de generacion de imagenes, sino que actua como un experimento de personalizacion estilistica de bajo coste. Su relevancia es limitada y principalmente didactica: demuestra como un LoRA de rango 32 puede entrenarse en unos 18 minutos sobre una sola GPU L40S y producir un efecto de estilo reconocible, aunque con una evidente memorizacion de la imagen de entrenamiento.

Al ser un adaptador, no es un modelo autonomo: requiere cargarse sobre el pipeline ZImagePipeline del modelo base Tongyi-MAI/Z-Image. No dispone de datos de benchmarks, no soporta texto ni otros idiomas, y su utilidad practica esta restringida a la exploracion creativa del estilo aprendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image |
| Parametros totales | no disponible (pesos LoRA de rango 32; repo de 0.2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el pipeline base usa bfloat16) |
| Idiomas soportados | no disponible (las indicaciones de texto se proporcionan en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

El adaptador se basa en la tecnica LoRA aplicada sobre las capas de atencion y feed-forward del modelo de difusion Z-Image. El entrenamiento utilizo una unica imagen de un caballo, con rango 32, tasa de aprendizaje 1e-4 y 600 pasos, completandose en aproximadamente 18 minutos sobre una GPU NVIDIA L40S. No se especifica el numero de tokens ni la composicion de un dataset, ya que el conjunto de entrenamiento es una sola imagen.

La innovacion tecnica es minima: se trata de un ejemplo de ajuste fino parametrizado eficiente (PEFT) sobre un modelo de difusion. El autor no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El resultado es un adaptador que reproduce un patron visual concreto (lineas luminosas onduladas, relleno azul, puntos ambar y fondo negro tipo pelicula analogica) sin palabra de activacion, mediante una frase descriptiva que se anade tras el sujeto.

## Capacidades

- Generacion de imagenes text-to-image condicionada por un estilo especifico, siempre que se use junto al modelo base Z-Image.
- Transferencia de estilo mediante una frase descriptiva fija ("in glowing light-line style, dense beaded blue lines with small amber points of light, black background, analog film photo").
- Aplicacion del estilo a distintos sujetos (el autor muestra un caballo y un retrato de perfil de una mujer).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo de pensamiento, vision, audio ni otras capacidades especiales.

## Casos de uso

- Exploracion creativa de estilo: un artista puede aplicar el efecto de lineas luminosas azules sobre fondos negros a bocetos o fotografias para generar variaciones estilizadas, usando la frase descriptiva documentada.
- Prototipado rapido de conceptos visuales: en fases tempranas de diseno, el adaptador permite generar imagenes de referencia con una estetica concreta sin entrenar un modelo desde cero, gracias a su bajo coste de entrenamiento (18 minutos en una L40S).
- Educacion y aprendizaje sobre LoRA: sirve como ejemplo practico y reproducible de como entrenar un adaptador de estilo sobre un modelo de difusion, con hiperparametros y pipeline documentados.
- Generacion de fondos y texturas para ilustracion: el estilo de lineas beaded sobre negro puede emplearse como base para fondos de carteles o portadas, siempre con revision manual.
- Experimentacion con el modelo base Z-Image: permite a investigadores probar como responde el pipeline ZImagePipeline a adaptadores de bajo rango y comparar el efecto de distintos estilos.
- Demostraciones de transferencia de estilo en entornos controlados: util para talleres o tutoriales donde se quiera mostrar el flujo completo de carga de un LoRA en diffusers con semilla fija y parametros concretos (768x1024, 30 pasos, guidance 5.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador es ligero (repo de 0.2 GB), pero requiere cargar el modelo base Z-Image en bfloat16, cuyo consumo depende de su tamano (no especificado en la informacion).
- GPU recomendadas: el autor entreno en una NVIDIA L40S; para inferencia se puede usar cualquier GPU compatible con el pipeline ZImagePipeline en bfloat16.
- Cabe en GPU de consumo: no confirmado; depende del modelo base Z-Image, no del adaptador.
- Opciones de despliegue: diffusers (ZImagePipeline con load_lora_weights). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor indica unos 18 minutos de entrenamiento en una L40S, pero no reporta tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| one-horse-lora | LoRA de estilo sobre Z-Image | no disponible | no aplica | sin benchmarks | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos para difusion | LoRA de estilo | variable | no aplica | variable | variable | Hugging Face / Civitai |
| Modelos text-to-image completos (p. ej. SDXL, FLUX) | Difusion completa | miles de millones | no aplica | benchmarks publicos | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para este adaptador concreto; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Memorizacion de la pose de entrenamiento: las indicaciones "rearing" y "galloping" producen casi el mismo caballo.
- Puede introducir una tabla de datos borrosa en la esquina superior, copiada de la imagen de entrenamiento.
- Pierde los cables y etiquetas pequenas de la imagen original.
- En escenarios como un callejon, solo anade cables luminosos a las paredes.
- Fue probado con pocos sujetos y una sola semilla por caso, por lo que la generalizacion no esta validada.
- Riesgo de alucinacion y de artefactos visuales derivados del sobreajuste a una unica imagen.
- No hay informacion sobre sesgos; al entrenarse con una sola imagen, el estilo puede estar sesgado hacia esa composicion y tematica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la imagen de entrenamiento es de @takimunk y no se incluye; el autor indica que retirara el modelo si el autor original lo solicita.
- No apto para produccion sin validacion previa: es un proyecto de aprendizaje, no respaldado por el autor de la imagen ni por el equipo de Z-Image.

## Enlaces

- Hugging Face: https://huggingface.co/arulikesshopping/one-horse-lora
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Imagen de entrenamiento (credito): https://x.com/takimunk/status/2131188464892903912
