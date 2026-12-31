# beatapi/flux2-klein-4b-consistency-edit-lora

## Resumen

`beatapi/flux2-klein-4b-consistency-edit-lora` es un adaptador LoRA de rango 128 para el modelo de edicion de imagen `black-forest-labs/FLUX.2-klein-4B`, orientado a la restauracion de detalle fino y a la edicion consistente de fotografias. Lo publica el usuario BeatAPI, que no entrena el adaptador desde cero: reempaqueta los pesos originales de `xocialize/consistence-edit-FLUX.2-klein-4B-lora` con verificacion SHA-256 y los acompaña de un flujo de trabajo de ComfyUI de 49 nodos.

El adaptador resuelve un problema concreto de los pipelines de imagen-a-imagen: recuperar microtextura de alta frecuencia y nitidez en fotos suaves o comprimidas sin alterar el color, la geometria ni la disposicion del sujeto respecto a la imagen de origen. Esto lo hace util para catalogos de producto, moda, alimentacion y arquitectura, donde la fidelidad compositiva es requisito.

Su relevancia practica radica en que el LoRA pesa 367,53 MB en BF16 (200 tensores, rango 128) y se distribuye bajo licencia Apache-2.0, con ajustes recomendados de 4 pasos y guidance 1.0 sobre la variante destilada del 4B, lo que permite procesar lotes de restauracion con coste computacional bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion `black-forest-labs/FLUX.2-klein-4B` |
| Parametros totales | No disponible (LoRA de rango 128 con 200 tensores; el modelo base declara 4B en su nombre) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion de imagen) |
| Tipos de cuantizacion | BF16 en los pesos del adaptador; el modelo base admite las cuantizaciones soportadas por diffusers y ComfyUI (no detalladas en la informacion disponible) |
| Idiomas soportados | No disponible (modelo de imagen; las prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`f2k_4B_consist_20260314.safetensors`, BF16, 367,53 MB, SHA-256 prefijo `bed1e7e8747b...`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 128 (200 tensores, pesos BF16) que se aplica sobre `black-forest-labs/FLUX.2-klein-4B`, un modelo base de difusion de tipo FLUX.2 en su variante Klein de 4B. El adaptador esta especializado en edicion de imagen instruccional con un doble objetivo: restaurar microtextura de alta frecuencia y enfocar imagenes suaves o comprimidas manteniendo bloqueados el color, la geometria y la disposicion del sujeto respecto al fotograma de origen. La informacion disponible no detalla la composicion del conjunto de entrenamiento, el numero de imagenes, ni si se emplearon tecnicas de RLHF/DPO; tampoco se especifican innovaciones de arquitectura propias del adaptador mas alla del rango y la precision de los pesos.

La distribucion incluye un flujo de trabajo oficial de ComfyUI de 49 nodos (`workflow_comfyui.json`) para la edicion con FLUX.2 Klein 4B, donde el nodo `LoraLoaderModelOnly` permite calibrar la fuerza del adaptador entre 0,6 y 0,9 (0,8 por defecto): valores altos fijan mejor la composicion de origen y valores bajos permiten ediciones mas libres. Los ajustes recomendados son 4 pasos con guidance 1.0 sobre la variante destilada 4B, o 28 pasos con guidance 3.5 sobre la variante base 4B, y se recomienda igualar la relacion de aspecto de la entrada (1024x1024 o 1280x832) para evitar derivas de la geometria de los bordes.

## Capacidades

- Edicion de imagen instruccional (pipeline `image-to-image`) con LoRA sobre FLUX.2 Klein 4B.
- Restauracion de detalle y microtextura de alta frecuencia en fotografias suaves o comprimidas.
- Enfoque selectivo manteniendo el color, la geometria y la disposicion del sujeto anclados al fotograma original.
- Edicion guiada por prompt en ingles: los ejemplos publicados cubren restauracion editorial de alimentacion y producto, limpieza de indumentaria comercial y enfocado de detalle arquitectonico.
- Control de fidelidad mediante la fuerza del LoRA (0,6 a 0,9) y la coincidencia de la relacion de aspecto con la imagen de entrada.
- Integracion en ComfyUI mediante flujo de 49 nodos y en flujos basados en diffusers.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Catalogos de producto en comercio electronico: pasar fotos de estudio suavizadas o recomprimidas por el LoRA con prompts de restauracion para recuperar el tejido, la costura y la microtextura de la piel manteniendo la pose, la iluminacion y el fondo originales, lo que permite estandarizar lotes sin reencuadrar.
- Restauracion editorial de alimentacion y bebida: con el prompt de ejemplo de croissant, taza de ceramica y camara de laton, recuperar grano de masa hojaldrada y reflejos del metal sin cambiar el encuadre ni la luz solar filtrada, util para fotografia de menu o reportaje.
- Enfocado de detalle arquitectonico: mejorar grano de mamposteria, reflejos en ventanas y texturas de madera en renders o fotografias de interior con la perspectiva y el plano bloqueados, aplicable a fichas tecnicas y portfolios.
- Limpieza de indumentaria comercial en moda: recuperar el tejido de lino y las costuras en fotos de prendas con compresion alta, manteniendo la pose y el fondo de estudio, apto para portales de ecommerce con alto volumen.
- Procesado por lotes en ComfyUI: gracias a los ajustes de 4 pasos y guidance 1.0 sobre la variante destilada, se pueden encadenar restauraciones de catalogos completos con el flujo de 49 nodos y el nodo `LoraLoaderModelOnly` variando la fuerza entre 0,6 y 0,9 segun el nivel de liberty de edicion deseado.
- Integracion en pipelines de imagen con diffusers: cargar el safetensors (367,53 MB, BF16) como adaptador sobre `black-forest-labs/FLUX.2-klein-4B` en un servicio de imagen-a-imagen para preprocesar capturas antes de tareas de etiquetado, segmentacion o publicacion.
- Prototipado de edicion fiel en equipos con GPU de consumo: al ser un LoRA pequeno sobre un base de 4B, permite experimentar con restauracion consistente sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 367,53 MB en BF16, de modo que la VRAM relevante la determina el modelo base FLUX.2 Klein 4B, no el adaptador; no se proporciona una cifra de VRAM oficial en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; la model card apunta a GPU locales para inferencia con ComfyUI y menciona una API en la nube como alternativa cuando no hay GPU local.
- Compatibilidad con GPU de consumo: no se indica una lista concreta; el modelo base de 4B es el factor limitante y no hay datos publicados sobre que tarjetas consumer lo soportan.
- Opciones de despliegue: ComfyUI con el flujo `workflow_comfyui.json` (49 nodos, nodo `LoraLoaderModelOnly`) y la libreria `diffusers` del ecosistema Hugging Face. El autor menciona ademas una API REST en la nube (BeatAPI) para ejecutar sin GPU local.
- Latencia y throughput estimados: no disponible; la recomendacion de 4 pasos y guidance 1.0 sobre la variante destilada se presenta como suficientemente rapida para restauracion de catalogos por lotes, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/flux2-klein-4b-consistency-edit-lora` | LoRA de edicion/restauracion sobre FLUX.2 Klein 4B | LoRA de rango 128 (200 tensores, 367,53 MB) sobre base 4B | No aplica | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en la informacion disponible |
| `xocialize/consistence-edit-FLUX.2-klein-4B-lora` | LoRA original citado por el autor | Rango 128 (pesos originales no reempaquetados) | No aplica | No disponible | Citado como origen en la model card |
| `black-forest-labs/FLUX.2-klein-4B` | Modelo base de difusion de imagen | 4B (segun el nombre del modelo) | No aplica | No disponible | Hugging Face (modelo base declarado) |

La comparativa se limita a estos tres elementos porque la informacion proporcionada no incluye otros adaptadores ni modelos de la misma categoria con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los prompts de ejemplo estan en ingles; la model card no documenta soporte multilingue para instrucciones de edicion.
- Es un adaptador para imagenes, no un modelo de lenguaje: no ofrece generacion de texto, codigo, tool calling ni capacidades de agente.
- La fuerza recomendada del LoRA (0,6 a 0,9) implica un compromiso entre fidelidad a la composicion original y libertad de edicion; fuera de ese rango no hay datos publicados de comportamiento.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni limites de resolucion distintos de las recomendaciones de 1024x1024 y 1280x832 con relacion de aspecto igual a la entrada.
- El repositorio indica 0 descargas y 0 likes y fue creado el mismo dia de la consulta; no hay evidencia publica de validacion por terceros ni resultados objetivo de calidad.
- El contenido de la model card incluye enlaces promocionales a los servicios de API del autor y un fragmento de codigo; no son necesarios para usar el LoRA y deben tratarse como informacion comercial.
- La licencia Apache-2.0 se aplica al artefacto del adaptador; no se especifica en la informacion disponible la licencia del modelo base ni de los datos de entrenamiento, que conviene verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/flux2-klein-4b-consistency-edit-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- LoRA original citado en la model card: https://huggingface.co/xocialize/consistence-edit-FLUX.2-klein-4B-lora
- Enlaces promocionales del autor (no necesarios para el uso del LoRA):
  - https://beatapi.io/flux-3-1-image-api
  - https://beatapi.io/gpt-image-2-6-api
  - https://beatapi.io/dashboard/apikeys
