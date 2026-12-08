# dtrknt/sanpaku_eyes_moss_v1

## Resumen

sanpaku_eyes_moss_v1 es un adaptador LoRA de tipo text-to-image desarrollado por el usuario dtrknt y publicado en Hugging Face. Se trata de un ajuste fino ligero sobre el modelo base OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion para generacion de imagenes. El LoRA ensena al modelo base un concepto visual concreto: los ojos "sanpaku" de estilo anime, un rasgo caracteristico en el que se muestra la esclerotica (la parte blanca del ojo) por encima o por debajo del iris, lo que confiere una expresion intensa o inquietante.

El adaptador es extremadamente ligero (el repositorio completo ocupa unos 0,2 GB) y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en flujos de trabajo existentes con diffusers. No se trata de un modelo autonomo: requiere cargar el modelo base MOSS-Image-Base y aplicar el LoRA mediante la sintaxis `<lora:...>` en el prompt. La model card esta mayoritariamente en japones y describe el objetivo como "aprender ojos sanpaku naturales de estilo anime", indicando que la intensidad del efecto puede ajustarse segun necesidad.

Por su naturaleza de adaptador de estilo, su relevancia es acotada: resulta util para ilustradores y creadores que trabajen con el ecosistema MOSS y necesiten un rasgo facial especifico de forma consistente, pero no compite como modelo generalista. El modelo acumula 44 descargas y ningun "like", lo que sugiere un uso de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MOSS-Image-Base |
| Parametros totales | no disponible (adaptador LoRA; el repositorio pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible de forma explicita; compatible con diffusers (safetensors presumiblemente) |

## Arquitectura y entrenamiento

El modelo es un LoRA (Low-Rank Adaptation) que modifica los pesos de atencion del modelo de difusion base OpenMOSS-Team/MOSS-Image-Base. La tecnica LoRA congela los pesos originales e inyecta matrices de bajo rango entrenables, lo que permite un ajuste eficiente en memoria y almacenamiento; de ahi el reducido tamano del repositorio (0,2 GB). No se especifica en la informacion disponible el rango del LoRA, la tasa de aprendizaje, el numero de pasos de entrenamiento ni la composicion del dataset de imagenes utilizado.

El entrenamiento se centra en un unico concepto: los ojos sanpaku de estilo anime. La palabra de activacion (trigger word) es `sanpaku eyes`. En los ejemplos de la model card se combina este LoRA con un segundo adaptador, `moss_image_sft_4step_v2.0`, lo que sugiere que el flujo previsto emplea un paso de inferencia de 4 pasos (destilacion o schedule acelerado) junto con el LoRA de estilo. No se documentan innovaciones tecnicas adicionales ni datos sobre el proceso de curado del dataset.

## Capacidades

- Generacion de imagenes text-to-image mediante el modelo base MOSS-Image-Base con el estilo de ojos sanpaku aplicado.
- Control del grado de efecto mediante el peso del LoRA en la sintaxis `<lora:sanpaku eyes-moss-v1:1>` (ajustable).
- Compatibilidad con prompts negativos para evitar artefactos (baja resolucion, mala anatomia, marcas de agua, etc.).
- Generacion de retratos y medios cuerpos de personajes anime con expresiones intensas o "inquietantes".
- Combinacion con otros LoRA (por ejemplo, el LoRA de inferencia rapida de 4 pasos mencionado en los ejemplos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto: es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustracion de personajes anime: aplicar el LoRA para dotar a un personaje de ojos sanpaku con expresiones intensas, utiles en retratos y medios cuerpos, como muestran los ejemplos de la model card.
- Diseno de personajes para narrativa visual: generar variaciones consistentes de un mismo rasgo facial (color de ojos, peinado, vestuario) manteniendo el estilo sanpaku en toda una serie de ilustraciones.
- Creacion de arte conceptual para videojuegos o manga: producir bocetos de personajes con una estetica concreta (ojos sanpaku) de forma rapida y repetible mediante la palabra de activacion.
- Prototipado de avatares o retratos para comunidades de rol: generar imagenes de perfil con expresiones marcadas combinando el LoRA con prompts de escena (parque otonal, tienda de conveniencia, etc.).
- Exploracion de estilos para artistas: estudiar como el LoRA modifica la mirada del personaje ajustando el peso del adaptador, para integrarlo en pipelines de generacion mas amplios.
- Integracion en flujos diffusers: cargar el adaptador junto al modelo base en scripts de Python para automatizar la generacion por lotes de ilustraciones con este rasgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image-Base y de la precision de carga. El adaptador LoRA en si anade una sobrecarga minima (0,2 GB en disco).
- GPU recomendadas: no disponibles. Al tratarse de un LoRA sobre un modelo de difusion, se recomienda consultar los requisitos del modelo base; en general, modelos de difusion de imagen requieren GPUs con al menos 8-16 GB de VRAM para resoluciones medias, aunque este dato no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; depende del modelo base.
- Opciones de despliegue: diffusers (libreria indicada en los tags y en los ejemplos). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de ojos sanpaku ni de adaptadores comparables sobre MOSS-Image-Base en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere el modelo base OpenMOSS-Team/MOSS-Image-Base para funcionar.
- El entrenamiento se centra en un unico concepto (ojos sanpaku); no aporta capacidades generales de generacion.
- La model card esta en japones y ofrece documentacion minima: no se detallan hiperparametros, dataset ni condiciones de entrenamiento.
- Riesgo de sobreajuste al concepto: pesos altos del LoRA pueden producir resultados exagerados o artefactos; la model card sugiere ajustar la intensidad.
- Posibles sesgos esteticos derivados del dataset de entrenamiento (no documentado), con riesgo de reproducir estereotipos de estilo anime.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta (manos, dedos) pese a los prompts negativos.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base MOSS-Image-Base, que puede imponer condiciones adicionales.
- Sin garantias de soporte ni mantenimiento por parte del autor; el modelo tiene un uso muy limitado (44 descargas, 0 likes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtrknt/sanpaku_eyes_moss_v1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
