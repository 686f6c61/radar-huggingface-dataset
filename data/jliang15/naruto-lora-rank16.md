# jliang15/naruto-lora-rank16

## Resumen

Naruto LoRA Rank 16 es un adaptador LoRA de bajo rango entrenado sobre Stable Diffusion 1.5 para la generacion de imagenes de estilo Naruto a partir de texto. Lo desarrolla el usuario jliang15 y se publica en Hugging Face como un adaptador (no un modelo completo) que se carga junto al checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5`. Su proposito es especializar un modelo text-to-image generico en un dominio visual concreto: personajes, escenas y estetica del universo Naruto.

El modelo resuelve el problema de que Stable Diffusion 1.5, por si solo, no reproduce de forma fiable el estilo ni los personajes de Naruto. Mediante un ajuste fino ligero (3.188.736 parametros entrenables, rango LoRA 16) sobre el dataset `lambda/naruto-blip-captions`, el adaptador reduce drasticamente el error de distribucion (KID de 0,125323 en el modelo base a 0,028747 en el LoRA) manteniendo una puntuacion CLIP practicamente identica.

Es relevante como ejemplo de adaptacion eficiente de difusion: el entrenamiento completo consumio 0,5381 GPU-horas y un pico de 2,47 GB de VRAM, lo que lo hace reproducible en hardware de consumo. No obstante, su uso esta restringido a investigacion y educacion no comercial por la naturaleza del dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 3.188.736 parametros entrenables (adaptador); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion text-to-image, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas del adaptador) |
| Idiomas soportados | no disponible (los prompts se procesan via el text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | no disponible en la informacion (repo de 0,0 GB; el adaptador se distribuye como pesos LoRA compatibles con el ecosistema diffusers/PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre Stable Diffusion 1.5, un modelo de difusion latente compuesto por un UNet, un VAE y un text encoder CLIP. El entrenamiento se realizo sobre `lambdalabs/naruto-blip-captions`, un conjunto de 1.221 imagenes de Naruto con leyendas generadas por BLIP. Tras verificar que no habia imagenes corruptas ni duplicadas, se dividio el dataset con semilla 266 en 1.098 imagenes de entrenamiento y 123 de test reservadas. Las imagenes se redimensionaron y recortaron al centro a 512x512.

Los hiperparametros documentados son: tasa de aprendizaje 1e-4, 1.000 pasos de entrenamiento, tamano de lote 1 con acumulacion de gradiente 4 (lote efectivo 4), precision mixta FP16 y semilla 266. El entrenamiento consumio un pico de 2,47 GB de VRAM, duro 1.937,01 segundos y supuso 0,5381 GPU-horas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion de imagenes text-to-image especializadas en el dominio visual de Naruto (personajes, escenas y estetica).
- Ajuste ligero sobre SD 1.5: se combina con el checkpoint base sin reentrenar el modelo completo.
- Reproduccion de estilo de dominio: mejora sustancial en KID frente al modelo base (0,028747 frente a 0,125323).
- Mantenimiento de la alineacion prompt-imagen: CLIP score de 30,664423, muy cercano al 30,854467 del base.
- Diversidad de salida razonable: LPIPS de 0,769214 frente a 0,792621 del base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es un modelo puramente generativo de imagen a partir de texto.

## Casos de uso

- Generacion de arte conceptual de estilo Naruto: el adaptador permite producir ilustraciones coherentes con la estetica del dominio usando prompts en el espacio de SD 1.5, aprovechando la reduccion de KID frente al base.
- Investigacion en adaptacion eficiente de difusion: sirve como caso reproducible de ajuste LoRA (0,5381 GPU-horas, 2,47 GB de pico) para estudiar el equilibrio entre especializacion y alineacion prompt-imagen.
- Docencia sobre fine-tuning de modelos generativos: el bajo coste de entrenamiento y la documentacion detallada de hiperparametros lo hacen adecuado para practicas de laboratorio.
- Experimentos de evaluacion comparada: su tabla de metricas (KID, CLIP, LPIPS, filtrado NSFW) y la evaluacion humana ciega con 3 evaluadores y 25 pares permiten replicar protocolos de comparacion base frente a adaptador.
- Prototipado de pipelines text-to-image con diffusers: al ser un adaptador sobre SD 1.5, se integra en flujos existentes que ya cargan el checkpoint base.
- Estudio de sesgos y seguridad en modelos especializados: el hecho de que 3 de 40 salidas del LoRA fuesen filtradas por el comprobador de seguridad (frente a 0 de 40 del base) lo convierte en un caso de analisis de riesgos en dominios con contenido protegido.

## Benchmarks y rendimiento

| Metrica | Base SD 1.5 | Rank 16 LoRA |
|---|---:|---:|
| KID (menor es mejor) | 0,125323 | 0,028747 |
| CLIP score (mayor es mejor) | 30,854467 | 30,664423 |
| LPIPS diversity (mayor es mejor) | 0,792621 | 0,769214 |
| Salidas filtradas por NSFW | 0/40 | 3/40 |

Evaluacion humana ciega: 3 evaluadores, 25 pares de imagenes. El LoRA Rank 16 fue preferido sobre el modelo base en el 74,7% de las valoraciones de estilo de dominio y en el 50,7% de las valoraciones de coincidencia con el prompt.

## Requisitos de hardware

- VRAM de entrenamiento documentada: pico de 2,47 GB con FP16, lote efectivo 4 y resolucion 512x512.
- VRAM de inferencia: no documentada en la informacion; al ser un adaptador sobre SD 1.5, la inferencia requiere cargar el checkpoint base completo, cuyo consumo depende de la precision y del backend.
- GPU recomendadas: no disponible en la informacion. El bajo pico de entrenamiento sugiere viabilidad en GPU de consumo, pero no se confirma modelo concreto.
- Cabe en GPU de consumo: probable segun el pico de 2,47 GB en entrenamiento, aunque no se detalla el modelo de GPU utilizado.
- Opciones de despliegue: no documentadas; el adaptador es compatible con el ecosistema de SD 1.5 (diffusers/PEFT) por su formato LoRA, pero no se enumeran backends concretos (vLLM, llama.cpp, Ollama, TGI no aplican a difusion o no se mencionan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naruto LoRA Rank 16 | LoRA sobre SD 1.5 | 3.188.736 entrenables | no aplica | creativeml-openrail-m | Hugging Face (0 descargas, 0 likes) |
| Stable Diffusion 1.5 (base) | Difusion latente completa | no disponible en la informacion | no aplica | creativeml-openrail-m | Ampliamente disponible |
| Otros LoRA de dominio sobre SD 1.5 | Adaptadores LoRA | variable | no aplica | variable | no disponible en la informacion |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otros adaptadores de dominio; la unica comparacion documentada es frente al propio modelo base.

## Limitaciones y advertencias

- Especializacion estrecha: el dataset contiene unicamente imagenes de Naruto, por lo que generaliza mal a estilos o prompts fuera de dominio.
- Leyendas generadas por BLIP: pueden ser imprecisas o demasiado genericas, lo que afecta a la fidelidad prompt-imagen.
- Detalles de personaje incorrectos y dificultad con prompts composicionales complejos.
- Riesgo de contenido no seguro: 3 de 40 salidas del LoRA fueron filtradas por el comprobador de seguridad, frente a 0 de 40 del base.
- Restriccion de licencia: uso previsto solo para investigacion y educacion no comercial; el dataset contiene personajes e imagenes con derechos de autor.
- Obligacion de cumplir la licencia CreativeML Open RAIL-M del modelo base y los derechos aplicables sobre los datos de entrenamiento.
- Sin datos publicados sobre sesgos demograficos, idiomas soportados ni comportamiento multilingue.
- Repo de 0,0 GB y sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jliang15/naruto-lora-rank16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambda/naruto-blip-captions
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
