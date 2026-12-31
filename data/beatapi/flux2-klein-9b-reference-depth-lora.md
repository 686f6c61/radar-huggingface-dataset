# beatapi/flux2-klein-9b-reference-depth-lora

## Resumen

FLUX.2 Klein 9B Reference Depth Control LoRA es un adaptador LoRA de doble entrada espacial desarrollado por beatapi (reempaquetado a partir de los pesos originales de thedeoxen) sobre el modelo base `black-forest-labs/FLUX.2-klein-base-9B`. Su funcion es combinar un mapa de profundidad en escala de grises (geometria de layout y perspectiva) con una imagen de referencia de material o estilo, de modo que el modelo genere o edite imagenes preservando proporciones espaciales exactas mientras aplica los materiales y la iluminacion solicitados.

El adaptador esta pensado para arquitectura de interiores, staging de producto y reiluminacion de escenas, con un flujo de trabajo completo de ComfyUI (subgrafo de 30 nodos) empaquetado junto a los pesos. El fichero tiene rango 32, 224 tensores, precision BF16 y un tamano de 158,03 MB, con verificacion SHA-256 documentada.

Es relevante porque ataca uno de los cuellos de botella del control espacial en modelos de difusion de ultima generacion: mantener la geometria de una escena (a traves de un depth map) mientras se transfieren materiales y estilo desde una referencia independiente, algo critico en flujos de diseno de interiores donde la fidelidad de proporciones no es negociable. La licencia Apache-2.0 y el empaquetado para ComfyUI facilitan su adopcion en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2 Klein 9B |
| Parametros totales | 9B (modelo base); LoRA de rango 32, 224 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen) |
| Tipos de cuantizacion | LoRA en BF16; cuantizaciones del modelo base no especificadas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

Parametros adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Trigger word | `refcontrol` |
| Rank | 32 |
| Tensores | 224 |
| Tamano del fichero | 158,03 MB |
| Strength recomendado | 0.85 - 1.0 (1.0 para bloqueo estricto de profundidad) |
| Pasos / guidance | 50 pasos, guidance 4.0 (Base 9B) / 4 pasos, guidance 1.0 (Distilled 9B) |
| Entrada de profundidad | DepthAnything V2 / MiDaS (mapa en escala de grises) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con 224 tensores y precision BF16, disenado para inyectarse sobre `black-forest-labs/FLUX.2-klein-base-9B`. La innovacion tecnica principal es la doble entrada: el adaptador condiciona la generacion simultaneamente sobre un mapa de profundidad en escala de grises (con primer plano brillante y fondo oscuro, tipicamente generado con DepthAnything V2 o MiDaS) y sobre una imagen de referencia de material o estilo. De este modo, el modelo respeta la geometria y perspectiva del depth map mientras extrae materiales, texturas e iluminacion de la referencia.

El trigger word necesario es `refcontrol` y se incluye en el prompt de edicion junto con los materiales y la iluminacion objetivo. El adaptador funciona en modo image-to-image con el pipeline de diffusers. Los detalles sobre el dataset de entrenamiento, numero de tokens, composicion y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada. Los pesos son un reempaquetado por BeatAPI de los pesos originales de RefControl depth de `thedeoxen`, con verificacion SHA-256 y un subgrafo de ComfyUI de 30 nodos incluido.

## Capacidades

- Generacion y edicion de imagenes con control espacial exacto mediante mapas de profundidad.
- Transferencia de materiales y estilo desde una imagen de referencia independiente (doble entrada).
- Preservacion de proporciones arquitectonicas y perspectiva.
- Control de iluminacion y reiluminacion de escenas.
- Integracion con DepthAnything V2 y MiDaS para extraccion de profundidad.
- Funcionamiento con el modelo base FLUX.2 Klein 9B a 50 pasos (mayor fidelidad) o con la variante distilled a 4 pasos.
- Flujo end-to-end en ComfyUI mediante workflow JSON incluido.
- Compatibilidad con la libreria diffusers.
- Capacidades de prompt guiado con trigger word `refcontrol`.
- No soporta tool calling, agentes, vision ni audio; es exclusivamente generacion/edicion de imagen.

## Casos de uso

- Diseno de interiores arquitectonico: partiendo de un plano o depth map de una estancia y una foto de referencia de materiales (travertino, cuero, madera), el modelo genera la misma estancia con los acabados deseados manteniendo proporciones exactas. Es adecuado porque el control de profundidad bloquea la geometria.
- Staging de producto comercial: se usa un depth map de una escena de bodegon y una referencia de materiales (ceramica mate, piedra caliza) para generar imagenes de producto con iluminacion de estudio controlada.
- Reiluminacion de escenas: a partir de una imagen de referencia de iluminacion y un depth map, se reilumina una escena existente sin alterar su layout.
- Visualizacion de escaparatismo y retail: generar imagenes de flagship stores o exhibidores con materiales especificos (acero cepillado, roble ranurado) preservando la arquitectura del local.
- Prototipado rapido de conceptos para estudios de arquitectura: iterar entre variantes de materiales sobre la misma geometria sin rehacer el modelo.
- Generacion de material de marketing editorial: crear fotografia de interior de calidad editorial condicionada por depth map y referencias de estilo.
- Integracion en pipelines locales de ComfyUI: el workflow de 30 nodos permite automatizar la generacion a partir de depth maps y referencias en un subgrafo reutilizable.
- Exploracion de diseno via API en la nube: la model card documenta un ejemplo de llamada a una API de BeatAPI para generar imagenes desde texto y referencias, util cuando no hay GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada de forma explicita; el adaptador LoRA en si ocupa 158,03 MB, pero requiere cargar el modelo base FLUX.2 Klein 9B completo en memoria (el requisito de VRAM lo determina el modelo base).
- GPU recomendadas: no disponible. Para modelos base de 9B de difusion se suelen requerir GPUs de gama alta como A100, H100 o RTX 4090, pero este dato no esta confirmado en la informacion disponible.
- Encaje en GPU de consumo: no disponible de forma confirmada; depende del modelo base y de las cuantizaciones aplicadas.
- Opciones de despliegue: ComfyUI (workflow incluido), diffusers, y la API en la nube de BeatAPI descrita en la model card.
- Latencia y throughput estimados: no disponibles; la model card recomienda 50 pasos con guidance 4.0 para la variante Base 9B y 4 pasos con guidance 1.0 para la variante Distilled 9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeatAPI FLUX.2 Klein 9B Reference Depth LoRA | LoRA rango 32 sobre base 9B | no aplica | no disponible | Apache-2.0 | Hugging Face |
| thedeoxen/refcontrol-FLUX.2-klein-9B-reference-depth-lora | Origen de los pesos | no aplica | no disponible | no disponible en la info | Hugging Face |
| FLUX.2-klein-base-9B (modelo base) | 9B | no aplica | no disponible en la info | no disponible en la info | Hugging Face |

No hay datos comparativos de rendimiento ni de contextos disponibles para modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir detalles no presentes en el depth map o la referencia; el bloqueo estricto de profundidad solo se garantiza con strength 1.0.
- Dependencia de la calidad del depth map: la fidelidad espacial depende de que el mapa de profundidad (DepthAnything V2 / MiDaS) sea preciso.
- Requiere la palabra de disparo `refcontrol` en el prompt; sin ella el adaptador puede no comportarse como se espera.
- Modo image-to-image: no es un modelo texto-a-imagen puro; necesita las entradas de profundidad y referencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de thedeoxen que se reempaquetaron.
- Es un reempaquetado de terceros (BeatAPI) de pesos de thedeoxen; la model card original debe consultarse para el origen exacto de los datos de entrenamiento.
- Sin datos de benchmarks publicados, el rendimiento real en tareas concretas no esta cuantificado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta (creado el 31 de diciembre de 2026), por lo que es un adaptador muy reciente y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/flux2-klein-9b-reference-depth-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Pesos originales mencionados: https://huggingface.co/thedeoxen/refcontrol-FLUX.2-klein-9B-reference-depth-lora
- API en la nube de BeatAPI (mencionada en la model card): https://beatapi.io/flux-3-1-image-api
- Panel de API keys de BeatAPI (mencionado en la model card): https://beatapi.io/dashboard/apikeys
