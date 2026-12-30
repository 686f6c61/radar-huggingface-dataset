# Archemimi/sandra

## Resumen

`Archemimi/sandra` es un adaptador LoRA de tipo DreamBooth para generacion de imagenes texto-a-imagen sobre el modelo base `krea/Krea-2-Raw`. Lo publica el usuario Archemimi en Hugging Face y su funcion es incorporar un concepto visual concreto, invocado mediante el token de activacion `sandra`, sin necesidad de reentrenar el modelo base completo. Por el tipo de muestras incluidas en la model card (tabla de madera, cesped, fondo plano), el concepto parece corresponder a un objeto o personaje de referencia, aunque la model card no lo describe de forma explicita.

El adaptador se distribuye con la libreria `diffusers` (pipeline `Krea2Pipeline`) y esta pensado para cargarse sobre Krea 2 RAW para entrenamiento o sobre Krea 2 Turbo para inferencia rapida: las imagenes de ejemplo se generaron sobre Turbo con 8 pasos y `guidance_scale=0.0`. La licencia declarada es Apache 2.0 y el repositorio ocupa aproximadamente 0.8 GB.

Su relevancia actual es limitada pero ilustrativa: se trata de una publicacion recien creada (29 de diciembre de 2026) con 0 descargas y 0 likes, sin resultados de benchmarks ni datos de entrenamiento publicados. Sirve como ejemplo practico de como se estructura un LoRA DreamBooth para la familia Krea 2 en el ecosistema diffusers, mas que como un recurso con validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (repo de 0.8 GB; numero de parametros del adaptador no declarado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; contexto de texto no declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con `diffusers` (repo con libreria diffusers; extension exacta de fichero no declarada) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de tipo DreamBooth para la familia Krea 2. No define una arquitectura propia: hereda la del modelo base `krea/Krea-2-Raw` y anade adaptadores de bajo rango entrenados para asociar el token `sandra` a un concepto visual concreto. La model card indica que se entreno sobre Krea 2 RAW y que las muestras se obtuvieron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere un flujo de destilacion o turbo caracteristico de Krea 2.

No se publican datos sobre el conjunto de imagenes de entrenamiento (numero de imagenes, resolucion, pasos, learning rate, rank del LoRA ni composicion del dataset), ni se indica si hubo tecnicas adicionales como regularizacion con imagenes de clase, captioning con modelos de vision-lenguaje o filtrado previo. No hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token de activacion `sandra`.
- Composicion del concepto entrenado en escenas arbitrarias: la model card muestra ejemplos sobre una mesa de madera, sobre cesped y en un primer plano con fondo plano.
- Integracion nativa con `diffusers` mediante `pipe.load_lora_weights(...)` en un pipeline `Krea2Pipeline`.
- Inferencia rapida sobre Krea 2 Turbo en 8 pasos con `guidance_scale=0.0`.
- Soporte de prompts en ingles en los ejemplos publicados; no se documenta comportamiento multilingue.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento: es un modelo puramente generativo de imagenes.

## Casos de uso

- Prototipado de personajes o mascotas de marca: cargando el LoRA en un pipeline Krea 2 Turbo es posible generar variaciones del concepto `sandra` en distintos escenarios (interior, exterior, primer plano) en 8 pasos, lo que acelera la exploracion de estilo antes de producir renders finales.
- Generacion de imagenes de producto en contexto: si el concepto corresponde a un objeto de referencia, el LoRA permite colocarlo sobre superficies como una mesa de madera o cesped manteniendo consistencia visual, util para mockups comerciales.
- Aumento de datos sinteticos: usar el adaptador para generar variaciones del concepto en entornos controlados con el fin de ampliar un dataset de entrenamiento o de validacion visual.
- Creacion de assets para entornos simulados: generar el concepto en fondos neutros o controlados para su uso en escenas virtuales, prototipos o videojuegos.
- Pruebas de concepto de personalizacion en pipelines de difusion: validar el flujo completo de entrenamiento LoRA DreamBooth sobre Krea 2 RAW y su uso en Turbo como referencia para crear otros adaptadores similares.
- Generacion de imagenes de muestra para documentacion o catálogos: obtener imagenes en distintos planos (plano medio, primer plano, fondo liso) del concepto entrenado con un coste de inferencia bajo al usar Turbo en 8 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similaridad con imagenes de referencia ni comparaciones con otros LoRA).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El repo del adaptador ocupa 0.8 GB, pero el modelo base Krea 2 Turbo/RAW debe cargarse aparte y sus requisitos de VRAM no se documentan en la ficha del LoRA.
- GPU recomendadas: no disponibles. La model card solo muestra `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que implica una GPU con soporte de bfloat16.
- Cabe en GPU de consumo: no disponible. No se indica si Krea 2 Turbo funciona en GPU consumer (por ejemplo, RTX 4090 o series superiores) con bfloat16.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` es la unica via documentada. No se mencionan llama.cpp, Ollama, vLLM ni TGI (no son aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. Solo se indica que las muestras se generaron en 8 pasos con `guidance_scale=0.0`, sin tiempos de ejecucion.

## Comparativa con modelos similares

| Aspecto | Archemimi/sandra (LoRA Krea 2) | LoRA DreamBooth estandar para SDXL / Flux | Modelo base Krea-2-Turbo |
|---|---|---|---|
| Tipo | Adaptador LoRA DreamBooth | Adaptador LoRA DreamBooth | Modelo texto-a-imagen completo |
| Parametros | no disponible (repo de 0.8 GB) | decenas a centenares de MB tipicamente | no disponible |
| Contexto | no aplica | no aplica | no aplica |
| Licencia | Apache 2.0 | variable segun el autor | no disponible en esta ficha |
| Formatos | diffusers | safetensors / diffusers | diffusers |
| Uso comercial | permitido por Apache 2.0 (sujeto al modelo base) | variable | no disponible |
| Benchmarks | no disponibles | no disponibles para comparacion | no disponibles |

No se dispone de modelos comparables documentados en la informacion proporcionada mas alla de la familia de LoRA DreamBooth y del propio Krea 2; no se han encontrado datos de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay documentacion sobre sesgos del adaptador ni del modelo base Krea 2.
- Riesgo de alucinacion: inherente a los modelos texto-a-imagen; el LoRA puede reproducir el concepto `sandra` de forma imprecisa fuera de los escenarios de ejemplo o con prompts no relacionados.
- Limitaciones de contexto o idioma: solo se documentan prompts en ingles; no hay evidencia de comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 en el adaptador. Es importante verificar la licencia del modelo base `krea/Krea-2-Raw` y de `Krea-2-Turbo` antes de uso comercial, ya que la ficha del LoRA no la explicita.
- Produccion: el repositorio tiene 0 descargas y 0 likes, no incluye benchmarks ni datos de entrenamiento; no hay validacion externa de calidad. No debe asumirse robustez fuera de los tres ejemplos publicados.
- No se mejoran las muestras sobre Turbo si el prompt no invoca el token `sandra`; el adaptador esta disenado para ese concepto concreto y puede degradar la generacion de otros contenidos si no se ajusta su escala de peso.

## Enlaces

- Hugging Face: https://huggingface.co/Archemimi/sandra
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo (usada en los ejemplos): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://huggingface.co/docs/diffusers
