# farc077/Charleen_Weiss_KREA2

## Resumen

Charleen_Weiss_KREA2 es un adaptador LoRA de tipo text-to-image desarrollado por el usuario farc077, disenado para generar imagenes de la actriz Charleen Weiss sobre el modelo base krea/Krea-2-Raw. Se trata de un LoRA de identidad (denominado "ONESHOTLORA" por el autor) que se activa mediante la palabra clave CH4R133NW y que se ha generado con la herramienta oneshotlora.com. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El modelo no aporta arquitectura propia: hereda integramente la del base Krea-2-Raw y solo anade un ajuste fino de bajo rango orientado a reproducir el rostro y la apariencia de una persona concreta. Su relevancia es por tanto acotada: sirve para experimentacion con generacion de retratos fotorrealistas de una identidad especifica dentro del ecosistema ComfyUI (las imagenes de ejemplo del widget llevan el prefijo `ComfyUI_temp_`).

No se dispone de informacion sobre el dataset de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni el numero de pasos. La model card es minima y se limita a indicar el modelo base, la palabra de activacion y una nota de responsabilidad legal para el usuario. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion krea/Krea-2-Raw |
| Parametros totales | no disponible (adaptador LoRA; el base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts del widget estan en ingles) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | no disponible (el repo pesa 0,2 GB; presumiblemente safetensors de LoRA, sin confirmar) |

## Arquitectura y entrenamiento

El adaptador se monta sobre krea/Krea-2-Raw, un modelo de difusion texto-a-imagen, y emplea la tecnica LoRA para modificar un subconjunto de pesos sin reentrenar el modelo completo. El autor etiqueta el resultado como "ONESHOTLORA", lo que sugiere un entrenamiento con muy pocas imagenes de referencia de la actriz, generado a traves del servicio oneshotlora.com. No se publican detalles sobre el numero de imagenes, la resolucion de entrenamiento, el rango (rank) del adaptador, el alpha, el optimizador ni el numero de pasos.

Tampoco se documenta si el entrenamiento incluyo regularizacion, captions detallados o aumentacion de datos, ni si se uso algun tipo de RLHF o ajuste por preferencias (no habitual en LoRAs de identidad). La unica innovacion reseñable es la propia metodologia "one-shot" del servicio empleado, que promete adaptadores de identidad a partir de un conjunto minimo de imagenes, aunque no se aporta evidencia cuantitativa en el repositorio.

## Capacidades

- Generacion de imagenes fotorrealistas de la actriz Charleen Weiss a partir de descripciones textuales en ingles.
- Control de vestuario, entorno y pose mediante prompts (los ejemplos del widget cubren blazer y camisa formal en oficina, vestido rosa en un campo y camiseta con vaqueros ante una pared).
- Composicion de escenas con indicaciones de encuadre ("looking at the camera").
- Integracion en flujos ComfyUI, segun se deduce de los nombres de las imagenes de ejemplo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen.
- No se documentan capacidades multilingues; los prompts de referencia estan en ingles.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de texto a imagen.

## Casos de uso

- Pruebas de concepto de generacion de retratos: usar el LoRA con la palabra CH4R133NW para producir variaciones de una misma identidad en distintos escenarios, util para validar pipelines de difusion antes de invertir en entrenamientos propios.
- Ilustracion de ficcion o storyboards: generar consistencia visual de un personaje a lo largo de varias escenas cambiando solo el prompt de vestuario y entorno, como muestran los ejemplos del widget.
- Experimentacion con LoRAs de identidad: servir de referencia para estudiar como se comporta un adaptador "one-shot" frente a uno entrenado con datasets mayores, comparando fidelidad y deriva.
- Prototipado de moda o estilismo virtual: describir conjuntos concretos (blazer negro, vestido rosa, vaqueros) y obtener imagenes de referencia rapida sobre un mismo rostro.
- Docencia y divulgacion sobre difusion: ejemplo sencillo de como funciona un LoRA y de la importancia de la palabra de activacion en la generacion condicionada.
- Pruebas de integracion en ComfyUI: validar nodos, flujos y automatizaciones de generacion por lotes usando un adaptador ligero de 0,2 GB que no requiere cargar un modelo adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; el consumo vendra determinado por el modelo base Krea-2-Raw, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ser un LoRA de difusion, lo habitual seria una GPU con al menos 8-12 GB de VRAM para el base en precision reducida, pero no se confirma para este caso.
- Cabe en GPU de consumo: probablemente si, en funcion del base y de la cuantizacion empleada, aunque no hay datos verificables.
- Opciones de despliegue: ComfyUI (evidenciado por los nombres de las imagenes de ejemplo); otras opciones como Automatic1111, Diffusers o InvokeAI no se mencionan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Charleen_Weiss_KREA2 | LoRA de identidad | krea/Krea-2-Raw | no disponible (adaptador) | no aplica | other | Hugging Face, 0 descargas |
| LoRAs de identidad en Civitai (genericos) | LoRA de identidad | SDXL, SD 1.5, Flux | variable | no aplica | variable | Civitai |
| krea/Krea-2-Raw | Modelo base texto-a-imagen | propio | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre imagenes de una persona concreta, el LoRA puede reproducir sesgos de genero, edad, etnia y estetica presentes en esas referencias; no se documenta ninguna mitigacion.
- Alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes, manos deformes o artefactos en escenas complejas, especialmente con prompts alejados de los ejemplos de entrenamiento.
- Limitaciones de contexto e idioma: los prompts de referencia estan en ingles y no se confirma soporte de otros idiomas; prompts largos o muy detallados pueden degradar el resultado.
- Restricciones de licencia: la licencia figura como "other" sin texto adicional, por lo que no se puede confirmar el uso comercial. Es imprescindible contactar con el autor o revisar los terminos del modelo base antes de cualquier uso productivo.
- Riesgo legal y etico: la generacion de imagenes de una persona real identificable plantea problemas de derechos de imagen, privacidad y consentimiento. El autor declara que el usuario es el unico responsable del cumplimiento legal.
- Caveat de produccion: con 0 descargas y 0 likes, el modelo no tiene validacion comunitaria; no hay garantias de calidad, soporte ni mantenimiento.
- Fecha de creacion inusual (2026-12-07) en los metadatos, lo que conviene verificar antes de confiar en las marcas temporales del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/farc077/Charleen_Weiss_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Herramienta de generacion del LoRA: https://oneshotlora.com
