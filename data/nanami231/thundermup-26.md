# Nanami231/thundermup-26

## Resumen

Nanami231/thundermup-26 es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto a imagen Krea 2, entrenado sobre la variante Krea 2 RAW y pensado para ser utilizado en inferencia sobre Krea 2 Turbo. Lo publica el usuario Nanami231 en Hugging Face bajo licencia Apache 2.0, con un tamano de repositorio de 1,2 GB y apenas 19 descargas en el momento de la consulta. No es un modelo fundacional, sino un ajuste fino de bajo rango que inyecta un concepto concreto en el modelo base.

El adaptador se activa mediante la cadena disparadora `THUNDERMUP@26`, que debe incluirse en el prompt para invocar el concepto aprendido. Los ejemplos de la model card giran en torno a un golden retriever en escenarios muy distintos (ciudad cyberpunk, reino submarino, biblioteca victoriana), lo que sugiere que el LoRA codifica una identidad visual concreta y no un estilo global.

Su relevancia es limitada y practica: sirve como ejemplo de flujo de trabajo LoRA sobre Krea 2 y como recurso para quien quiera reproducir la generacion de ese concepto concreto. No aporta arquitectura nueva ni datos de entrenamiento publicos; toda la informacion disponible procede de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto a imagen; el modelo base es Krea 2 (Krea-2-Raw para entrenamiento, Krea-2-Turbo para inferencia) |
| Parametros totales | no disponible (el repositorio ocupa 1,2 GB, pero no se desglosa el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo usa bfloat16 en el ejemplo de diffusers) |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers (carga mediante `load_lora_weights`); no se especifican safetensors ni GGUF de forma explicita |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth entrenado sobre Krea 2 RAW. DreamBooth es una tecnica de ajuste fino personalizado que asocia un token raro (aqui `THUNDERMUP@26`) a un sujeto o concepto concreto, de modo que el modelo base aprenda a reproducirlo cuando aparece ese token en el prompt. Al ser LoRA, solo se entrenan matrices de bajo rango inyectadas en las capas del modelo de difusion, lo que reduce drastamente los parametros entrenables y el coste de almacenamiento frente a un ajuste completo.

La model card no detalla el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset. Tampoco indica si se aplicaron tecnicas adicionales como regularizacion por clase, aumento de datos o ajuste de la escala del adaptador. Los ejemplos publicados se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que es coherente con el uso de un modelo destilado para pocos pasos.

## Capacidades

- Generacion de imagenes texto a imagen condicionada por el token `THUNDERMUP@26`.
- Inyeccion de un concepto visual concreto (aparentemente un golden retriever) en escenas diversas: urbana, submarina, interior victoriano.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Uso sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`.
- Composicion con otros LoRA o prompts de estilo no documentada.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es exclusivamente generacion de imagen.

## Casos de uso

- Prototipado de personajes recurrentes: usar `THUNDERMUP@26` para mantener la identidad de un sujeto (el golden retriever) en ilustraciones de campana o storyboards, gracias a que DreamBooth fija el concepto a un token.
- Generacion de escenas tematicas para merchandising: producir variaciones del concepto en entornos controlados (ciudad, naturaleza, interiores) con el mismo modelo base y el adaptador cargado.
- Pruebas de integracion de LoRA en pipelines de diffusers: servir de ejemplo minimo para validar el flujo `from_pretrained` + `load_lora_weights` en un entorno de CI o de experimentacion.
- Educacion y demos de DreamBooth: mostrar como un token disparador modifica la salida del modelo base sin reentrenar el modelo completo.
- Generacion rapida en produccion ligera: al ejecutarse sobre Krea 2 Turbo con 8 pasos y `guidance_scale=0.0`, encaja en escenarios donde se prioriza latencia sobre maxima fidelidad.
- Exploracion artistica de conceptos: combinar el token con prompts de estilos muy distintos para estudiar como el adaptador generaliza el concepto a dominios visuales nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio del adaptador ocupa 1,2 GB; la VRAM real dependera del modelo base Krea 2, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos de Krea 2, que no se documentan aqui.
- Opciones de despliegue: diffusers (`Krea2Pipeline` + `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo en el contexto dado).
- Latencia y throughput: no disponibles. Solo se indica que los ejemplos se generaron con 8 pasos de inferencia sobre Krea 2 Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA para Krea 2 ni de adaptadores comparables, y no se dispone de metricas de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un concepto concreto, puede reproducir sesgos del modelo base Krea 2, no descritos en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles incoherentes, especialmente con prompts fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la model card no especifica idiomas soportados; los ejemplos estan en ingles y no se garantiza el comportamiento con prompts en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo base Krea 2 puede estar sujeto a su propia licencia, no incluida en esta informacion.
- Caveat de produccion: el adaptador se entrena sobre Krea 2 RAW y se muestra sobre Krea 2 Turbo; no se documenta su comportamiento sobre otras variantes ni la escala optima del LoRA.
- Madurez: 19 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad ni de pruebas independientes.
- Token disparador obligatorio: sin `THUNDERMUP@26` en el prompt, el efecto del adaptador puede no activarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanami231/thundermup-26
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo citada en el ejemplo: https://huggingface.co/krea/Krea-2-Turbo
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
