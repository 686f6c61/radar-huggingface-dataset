# Nbunberry/7ora

## Resumen

`Nbunberry/7ora` es un adaptador LoRA de tipo DreamBooth para el modelo de generacion de imagenes Krea 2, publicado por el usuario Nbunberry en Hugging Face. El adaptador se entreno sobre Krea 2 RAW y se muestra funcionando sobre Krea 2 Turbo con 8 pasos de inferencia, segun indica la model card del autor. El concepto aprendido se invoca mediante el token `7ora`, que actua como instance prompt en los prompts de texto a imagen.

El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, con la libreria diffusers. Se trata de un adaptador de bajo rango (LoRA) que no modifica los pesos del modelo base: se carga sobre la pipeline `Krea2Pipeline` de Krea 2 Turbo o RAW. Por su naturaleza, no es un modelo de lenguaje ni un modelo fundacional, sino un complemento de personalizacion para text-to-image.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no publica benchmarks ni detalles de entrenamiento, y la informacion disponible se reduce a la model card y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; no se especifica la arquitectura interna del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | no disponible; la model card usa `torch.bfloat16` en el ejemplo de inferencia |
| Idiomas soportados | no disponible; los prompts de ejemplo estan en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en detalle; el repositorio usa la libreria diffusers y ocupa 1,0 GB |
| Modelo base | krea/Krea-2-Raw |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Tamano del repositorio | 1,0 GB |
| Trigger token | `7ora` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth entrenado sobre Krea 2 RAW, segun la model card. La model card no detalla el rango del LoRA, la tasa de aprendizaje, el numero de pasos de entrenamiento, el tamano del dataset ni la composicion de las imagenes de entrenamiento. Tampoco se especifica si se aplicaron tecnicas de regularizacion, aumento de datos o tecnicas de personalizacion adicionales.

El ejemplo de uso de la model card carga el LoRA sobre `krea/Krea-2-Turbo` con `pipe.load_lora_weights("Nbunberry/7ora")` y genera imagenes con `num_inference_steps=8` y `guidance_scale=0.0`. Esto indica que el adaptador esta pensado para funcionar con el modo Turbo del modelo base, aunque fue entrenado sobre la variante RAW. No se documenta la compatibilidad con Krea 2 RAW en inferencia ni el impacto del LoRA sobre el rendimiento del modelo base.

## Capacidades

- Generacion de imagenes text-to-image mediante prompts en lenguaje natural que incluyen el token `7ora`.
- Personalizacion de un concepto concreto (el objeto o sujeto aprendido bajo el token `7ora`) en escenas variadas: interior, exterior, primer plano.
- Integracion con la libreria diffusers mediante `Krea2Pipeline` y `load_lora_weights`.
- Compatibilidad declarada con el modo Turbo de Krea 2 (8 pasos de inferencia, `guidance_scale=0.0`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision por comprension, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion de imagenes de producto personalizadas: el LoRA permite renderizar el concepto aprendido bajo el token `7ora` en escenas controladas (mesa de madera, cesped, fondo neutro), util para prototipos de catalogos o mockups.
- Creacion de material visual para redes sociales: con 8 pasos de inferencia sobre Krea 2 Turbo, el coste por imagen es bajo y permite iterar rapidamente sobre variaciones de escena.
- Pruebas de concepto de personalizacion con DreamBooth: el adaptador sirve como ejemplo reproducible de un flujo LoRA sobre Krea 2 para equipos que quieran entrenar sus propios adaptadores.
- Integracion en pipelines de diffusers: al cargarse con `load_lora_weights`, puede insertarse en scripts de generacion por lotes o en servicios de generacion de imagenes basados en diffusers.
- Experimentacion academica con adaptadores de bajo rango: el repositorio permite estudiar el efecto de un LoRA DreamBooth sobre un modelo de difusion reciente sin necesidad de reentrenar el modelo base.
- Generacion de fondos y escenas para prototipado de interfaces: los prompts de ejemplo (interior, exterior, primer plano) cubren escenarios habituales de maquetacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud de concepto ni comparativas con otros LoRA).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base Krea 2 Turbo o RAW, no del adaptador; el LoRA anade una sobrecarga pequena sobre la memoria del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte de bfloat16.
- Cabe en GPU consumer: no disponible; depende de los requisitos de Krea 2, que no se detallan en la informacion proporcionada.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. La model card indica 8 pasos de inferencia en modo Turbo, pero no publica tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de Krea 2 ni adaptadores comparables con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un LoRA de DreamBooth sobre un concepto concreto, hereda los sesgos del modelo base Krea 2 y de las imagenes de entrenamiento, que no se describen.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la generacion puede producir artefactos o no reproducir fielmente el concepto `7ora` fuera de las escenas de ejemplo.
- Limitaciones de contexto o idioma: no aplica contexto; los prompts de ejemplo estan en ingles y no se documenta el soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del adaptador esta sujeto tambien a la licencia del modelo base `krea/Krea-2-Raw` y de Krea 2 Turbo, que no se detalla en la informacion proporcionada.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no publica detalles de entrenamiento ni evaluaciones, y la model card no especifica el rango del LoRA ni el dataset. No se recomienda su uso en produccion sin una evaluacion propia de la fidelidad del concepto y de la calidad de las imagenes.
- La model card no documenta compatibilidad con Krea 2 RAW en inferencia, solo con Turbo en los ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/Nbunberry/7ora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo usado en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
