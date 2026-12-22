# AIgazouForest/Tsukikage-Lite-MOSS-Image

## Resumen

Tsukikage Lite (月影) es un LoRA de prueba gratuita para el modelo de generacion de imagenes MOSS-Image, desarrollado por AIgazouForest como parte del proyecto Elf Kingdom Aimoria (エルフ王国アイモリア). Su proposito es incorporar el aspecto de una elfa oscura con orejas, piel y rostro estables, actuando como adaptador sobre el modelo base MOSS-Image. Es la edicion Lite de Tsukikage (月影, Isil), la version completa del LoRA de elfa oscura del mismo proyecto.

El artefacto publicado es un unico fichero `MI_isil_lite.safetensors` de 72.608.528 bytes (aproximadamente 69,2 MiB), con SHA-256 `e454665740ecfe37a595fc6edb4673bb5b1fd35b386a209693cbc2f2aebf7ffb`. Se activa mediante la palabra clave (trigger word) `isil` y se recomienda aplicarlo con fuerza 0.9 tanto en el modelo (UNet/transformer) como en el codificador CLIP.

Su relevancia es acotada: no es un modelo fundacional sino un adaptador de estilo y personaje para un modelo base concreto, distribuido como muestra gratuita de una version completa de pago disponible en BOOTH y Civitai. La licencia es especifica del autor (`elf-kingdom-aimoria-lora-terms`), no estandar, por lo que su uso comercial requiere revisar `LICENSE.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MOSS-Image |
| Parametros totales | no disponible (fichero de pesos de 72.608.528 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes; la model card esta en ingles y japones) |
| Licencia | elf-kingdom-aimoria-lora-terms (campo `license: other`, enlace a `LICENSE.md`) |
| Formato de pesos | safetensors (`MI_isil_lite.safetensors`) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Modelo base | MOSS-Image |
| Palabra clave (trigger word) | `isil` |
| Fuerza recomendada | 0.9 en modelo / 0.9 en CLIP |
| SHA-256 | e454665740ecfe37a595fc6edb4673bb5b1fd35b386a209693cbc2f2aebf7ffb |
| Tamano del repositorio | 0.1 GB |
| Edicion | Lite (prueba gratuita) |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base MOSS-Image para modificar su comportamiento sin reentrenar los pesos originales. No se especifica el rango, las capas objetivo (attention, cross-attention, MLP), el optimizador, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

Tampoco se documenta el dataset de entrenamiento, el numero de imagenes, la resolucion de entrenamiento ni si se emplearon tecnicas de regularizacion o captions automatizados. El unico dato tecnico concreto sobre el objetivo del entrenamiento es que busca estabilizar orejas, piel y rostro en la representacion de una elfa oscura, lo que sugiere un enfasis en consistencia de personaje mas que en estilo generico. La model card incluye seis imagenes de ejemplo en el directorio `examples/`.

## Capacidades

- Generacion de imagenes en el dominio del personaje "elfa oscura" cuando se usa junto con MOSS-Image.
- Activacion mediante la palabra clave `isil` en el prompt.
- Control de intensidad del efecto mediante la fuerza del LoRA, con valor recomendado de 0.9 en modelo y 0.9 en CLIP.
- Estabilizacion de rasgos concretos: orejas, tono de piel y estructura facial.
- Aplicable a prompts de personaje elfo y, segun los ejemplos publicados (`05_lite_human_1.png`, `06_lite_human_2.png`), tambien a figuras humanas.
- Soporte de tool calling: no disponible (no aplica a un LoRA de imagen).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible; los prompts dependen de lo que soporte MOSS-Image.
- Capacidades especiales: no se documentan (ni modo thinking, ni vision, ni audio).

## Casos de uso

- Ilustracion de personajes de fantasia: generar retratos y escenas de elfas oscuras coherentes entre si usando el trigger `isil` con fuerza 0.9, aprovechando el enfasis del entrenamiento en la estabilidad de orejas, piel y rostro.
- Creacion de hojas de personaje (character sheets): producir variaciones de un mismo personaje en distintas poses y expresiones, donde la consistencia facial es el requisito critico y el LoRA actua como ancla de identidad.
- Prototipado de arte conceptual para videojuegos o narrativa: generar referencias visuales rapidas de una elfa oscura antes de encargar arte final, con la ventaja de que el adaptador es ligero (72,6 MB) y se puede intercambiar sin recargar el modelo base.
- Evaluacion previa a la compra de la version completa: probar la edicion Lite de forma gratuita para decidir si la version de pago de BOOTH cubre las necesidades del proyecto.
- Generacion de material para proyectos personales o de aficion: al ser una muestra gratuita con licencia propia, encaja en flujos no comerciales sujetos a los terminos del autor.
- Integracion en pipelines de difusion ya existentes con MOSS-Image: al ser un safetensors estandar, se carga como cualquier LoRA en herramientas de inferencia compatibles con el modelo base, sin cambios en la arquitectura del pipeline.
- Experimentacion con pesos de fuerza: ajustar por debajo de 0.9 para mezclar el efecto con otros LoRA o estilos, y por encima para reforzar los rasgos de elfa oscura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de personaje para generacion de imagenes, no aplican metricas de texto como MMLU, HumanEval o GSM8K, y la model card no incluye evaluaciones cuantitativas (FID, CLIP score ni comparativas con otros LoRA).

## Requisitos de hardware

- VRAM para el LoRA en si: despreciable; el fichero ocupa 72.608.528 bytes (aproximadamente 69,2 MiB), por lo que la carga del adaptador anade un consumo marginal sobre el modelo base.
- VRAM total: determinada por MOSS-Image, no por el LoRA. No se dispone de datos del modelo base en la informacion proporcionada.
- GPU recomendadas: no disponible; depende del modelo base MOSS-Image.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: cualquier runtime que soporte MOSS-Image y carga de LoRA en formato safetensors. No se especifican en la model card herramientas concretas como vLLM, llama.cpp, Ollama o TGI (ninguna de ellas aplica a un LoRA de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA para MOSS-Image ni de adaptadores de personaje comparables, por lo que no es posible construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsukikage Lite (este LoRA) | no disponible (69,2 MiB en disco) | no aplica | no disponible | elf-kingdom-aimoria-lora-terms | Hugging Face, Civitai (prueba gratuita) |
| Tsukikage (version completa) | no disponible | no aplica | no disponible | no disponible | BOOTH (pago) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una edicion Lite de prueba gratuita: el autor indica explicitamente que la version completa se distribuye aparte en BOOTH, por lo que la calidad y cobertura de la version Lite pueden ser inferiores.
- Dependencia estricta del modelo base: el LoRA esta entrenado para MOSS-Image y no se garantiza su funcionamiento con otras arquitecturas de difusion.
- Licencia no estandar: `elf-kingdom-aimoria-lora-terms` con campo `license: other`. Es obligatorio leer `LICENSE.md` antes de usar el modelo; las condiciones de uso comercial no se detallan en la informacion disponible.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos de lenguaje; en generacion de imagenes el riesgo equivalente es la deriva de identidad del personaje fuera de la fuerza recomendada.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar el origen de las imagenes ni posibles problemas de derechos sobre ellas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El campo `pipeline` no esta disponible, lo que dificulta la integracion automatica en herramientas que dependen de ese metadato.
- No se especifican idiomas soportados ni requisitos de prompt; el comportamiento con prompts en castellano no esta verificado.
- Fecha de creacion y actualizacion del repositorio: 2026-12-22, sin historial de versiones posterior.

## Enlaces

- Hugging Face: https://huggingface.co/AIgazouForest/Tsukikage-Lite-MOSS-Image
- Version completa en BOOTH: https://aigazouforest.booth.pm/items/9364282
- Prueba gratuita en Civitai: https://civitai.com/models/3081419
- Licencia: LICENSE.md (referenciado en la model card, no se incluye URL absoluta en la informacion disponible)
