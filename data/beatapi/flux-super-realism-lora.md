# beatapi/flux-super-realism-lora

## Resumen

`beatapi/flux-super-realism-lora` es un adaptador LoRA de realismo fotografico para el modelo de difusion texto-a-imagen `black-forest-labs/FLUX.1-dev`, publicado por el usuario `beatapi`. Su funcion es eliminar el acabado "plastico" tipico de las imagenes generadas por IA y sustituirlo por textura de piel con poros, tejido de lana y fibra reconocible, iluminacion organica de ventana y renderizado optico equivalente a lentes de 35 mm y 85 mm.

Tecnicamente es un LoRA de rango alto (`Dim 64 / Alpha 32`) con 912 tensores en precision F16 y un peso de 584,36 MB, empaquetado junto a un flujo de trabajo para ComfyUI (`workflow_comfyui.json`). Se activa mediante la frase disparadora "Super Realism" y se recomienda aplicarlo con una fuerza de 0,7 a 0,9 sobre FLUX.1-dev.

Su relevancia practica es acotada pero concreta: permite obtener estetica fotografica creible sin reentrenar el modelo base, con una licencia MIT declarada en el repositorio (aunque el modelo base FLUX.1-dev tiene su propia licencia, que condiciona el uso comercial). El repositorio figura con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.1-dev; rango 64, alpha 32, 912 tensores |
| Parametros totales | No disponible (adaptador de 584,36 MB en F16; el modelo base FLUX.1-dev tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | Pesos del adaptador en F16; el modelo base admite cuantizaciones de terceros (no especificadas por el autor) |
| Idiomas soportados | No disponible (las indicaciones se proporcionan en texto; la model card usa ejemplos en ingles) |
| Licencia | MIT declarada en el repositorio; el modelo base FLUX.1-dev tiene licencia propia no comercial restrictiva |
| Formato de pesos | safetensors (`super-realism.safetensors`, verificacion SHA-256, prefijo `4eac4ce670b7...`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un LoRA de rango alto (dimension 64, alpha 32, 912 tensores) pensado para inyectarse en los bloques de atencion de FLUX.1-dev, un transformer de difusion con mecanismo de flujo (flow matching) y arquitectura MMDiT (transformer multimodal de doble flujo) de 12 000 millones de parametros. La model card no detalla que capas concretas se adaptan ni el esquema de ponderacion por bloque.

No se publica informacion sobre el dataset de entrenamiento: ni numero de imagenes, ni resolucion, ni composicion, ni uso de regularizacion o tecnicas de captions sinteticos. La model card indica que los pesos originales de rango 64 provienen de `strangerzonehf/Flux-Super-Realism-LoRA` y que BeatAPI los ha reempaquetado con verificacion SHA-256 y un flujo de trabajo de ComfyUI, por lo que el autor del repositorio no es el entrenador original. Tampoco hay datos sobre pasos de entrenamiento, tasa de aprendizaje ni si hubo ajuste fino con datos fotograficos reales.

Los hiperparametros de inferencia recomendados por el autor son: frase disparadora "Super Realism" al inicio del prompt, fuerza del LoRA entre 0,7 y 0,9 (0,8 como valor equilibrado), 28 pasos de muestreo, escala de guia entre 3,0 y 3,5, y resolucion de 1152x896 o 896x1152 para favorecer el grano y la profundidad de campo. El autor senala que una guia mas baja (2,5-3,0) produce tonos mas suaves y de aspecto cinematografico.

## Capacidades

- Generacion de imagenes fotorrealistas por indicacion de texto, orientada a retrato editorial, documental urbano y bodegon comercial.
- Eliminacion del efecto de suavizado excesivo ("AI plastic"), con enfasis en poros de piel, trenzado de tejidos y gotas de agua.
- Simulacion de optica: referencias a lentes de 85 mm f/1.8 y 35 mm para retratos y escenas nocturnas, con bokeh y grano de pelicula.
- Control de iluminacion natural: luz de ventana, hora azul, sombras duras de manana.
- Compatible con diffusers (`FluxPipeline.load_lora_weights`) y con ComfyUI mediante el archivo `super-realism.safetensors`.
- Se puede combinar con la escala de guia del modelo base para variar entre resultado natural y resultado mas procesado.
- No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento: es un adaptador de generacion de imagen.
- Capacidades multilingues: no documentadas; los ejemplos de prompt publicados estan en ingles y se recomienda usarlo en ese idioma.

## Casos de uso

- Retrato editorial y de producto: con la frase disparadora y fuerza 0,8, el adaptador genera primeros planos con textura de piel creible para catalogos de moda o joyeria, donde el acabado plastico del modelo base resulta identificable y perjudicial.
- Documental urbano y fotoperiodismo simulado: los prompts recomendados con 35 mm y hora azul producen escenas callejeras con reflejos en adoquin mojado y bokeh de farolillos, utiles como material de concepto o storyboard.
- Bodegon comercial de gastronomia y bebidas: una jarra vertiendo cafe sobre encimera de nogal con gotas de agua reales; el LoRA mejora la lectura de materiales (vidrio mate, madera, liquido) frente al base.
- Ilustracion de concepto para preproduccion audiovisual: permite entregar propuestas de vestuario y ambientacion con referencias de lente reales antes de rodar.
- Generacion de imagenes para simulaciones de fotografia de producto en e-commerce, reduciendo la necesidad de sesiones fotograficas para pruebas de composicion y luz.
- Integracion en herramientas internas de creatividad basadas en ComfyUI: el repositorio incluye `workflow_comfyui.json`, lo que permite cargar el nodo LoRA en un grafo ya existente sin escribir codigo.
- Prototipado de estetica fotografica en estudios de diseno: sirve para evaluar direccion de arte con un coste de inferencia muy inferior al de un ajuste fino completo de FLUX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, preferencia humana) ni comparaciones con otros LoRA de realismo.

## Requisitos de hardware

- El adaptador ocupa 584,36 MB en F16 y se suma al modelo base FLUX.1-dev (12B parametros). La VRAM necesaria la determina el modelo base, no el LoRA: en bf16 se requiere del orden de 24 GB para el modelo completo (no confirmado por el autor).
- GPU recomendadas: segun el peso del adaptador, no hay requisitos especificos del mismo; para el modelo base se usan habitualmente A100-80GB y H100 para lotes, y RTX 4090 (24 GB) para una imagen simultanea en bf16.
- Cabe en GPU de consumo era RTX 30/40 (3090, 4090, 4080) siempre que se cuente con al menos 24 GB; en tarjetas de 12-16 GB es necesario recurrir a cuantizacion del base o a offload sistemico, no documentado por el autor.
- Opciones de despliegue: `diffusers` con `FluxPipeline` y `load_lora_weights`, y ComfyUI con el flujo incluido. No hay soporte documentado para vLLM, llama.cpp ni Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card solo fija 28 pasos de inferencia y resoluccion 1152x896, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Rango base | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `beatapi/flux-super-realism-lora` | LoRA sobre FLUX.1-dev | 64 / 32 | Resolucion 1152x896 recomendada | No disponible | MIT (repositorio); base FLUX.1-dev restrictiva | Hugging Face, 0 descargas |
| `strangerzonehf/Flux-Super-Realism-LoRA` | LoRA sobre FLUX.1-dev (origen del repackaging) | 64 | No disponible | No disponible | No disponible en la informacion | Hugging Face (referenciada en la model card) |
| FLUX.1-dev sin LoRA | Modelo base texto-a-imagen | No aplica | Admite resoluciones variables | No disponible en la informacion | Licencia propia no comercial restrictiva | black-forest-labs, ampliamente difundido |
| Otros LoRA de realismo sobre FLUX.1-dev | LoRA | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- El autor no documenta el conjunto de datos de entrenamiento ni la procedencia de las imagenes, por lo que se desconoce el sesgo demografico o estetico incorporado al adaptador.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede producir anatomia incorrecta (manos, ojos, dientes) y objetos imposibles; el LoRA no corrige ese comportamiento, solo la textura.
- La fuerza del LoRA por encima de 0,9 tiende a sobreenfocar la textura; el propio autor recomienda no superar esa franja.
- Licencia: el repositorio declara MIT, pero el modelo base FLUX.1-dev tiene una licencia propia restrictiva que condiciona el uso comercial del resultado. Es imprescindible revisar los terminos de la licencia de FLUX.1-dev antes de un despliegue comercial; no se puede asumir MIT de forma aislada.
- Sin revisiones, descargas ni likes en el momento de la consulta (0/0), lo que reduce la evidencia publica sobre su calidad frente a alternativas con comunidad activa.
- La model card incluye codigo y enlaces a una API de pago del autor (BeatAPI) para generar imagenes en la nube; esos servicios no forman parte del repositorio ni estan cubiertos por la licencia del LoRA.
- No hay datos de evaluacion objetiva ni comparativa con otros LoRA de realismo, lo que obliga a evaluar el resultado de forma subjetiva antes de integrarlo en produccion.
- Tomar precauciones con la legitimidad del repositorio: es un reempaquetado de pesos de terceros y la verificacion SHA-256 solo cubre la integridad del archivo, no la ausencia de cambios respecto al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beatapi/flux-super-realism-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Origen de los pesos Declarado en la model card: https://huggingface.co/strangerzonehf/Flux-Super-Realism-LoRA
- Bloque de promocion del autor: https://beatapi.io/gpt-image-2-6-api , https://beatapi.io/nano-banana-3-api , https://beatapi.io/dashboard/apikeys
- Archivos del repositorio: `super-realism.safetensors`, `workflow_comfyui.json`, `preview.jpg`
