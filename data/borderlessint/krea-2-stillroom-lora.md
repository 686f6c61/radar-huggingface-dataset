# borderlessint/Krea-2-Stillroom-LoRA

## Resumen

Krea 2 Stillroom LoRA es un adaptador de estilo (LoRA) para modelos de generacion de imagen text-to-image, publicado por el usuario borderlessint el 20 de diciembre de 2026. Se monta sobre el modelo base krea/Krea-2-Turbo y reproduce el aspecto del checkpoint Stillroom de Sint.fyi: color lavado y frio, luz natural baja, interiores europeos desgastados y textura de fotografia analogica. El adaptador no anade conocimiento nuevo al modelo base, sino que desplaza su distribucion de salida hacia una estetica cinematografica melancolica concreta.

El uso previsto es la generacion de retratos y escenas de estilo cinematografico con un unico archivo de 218 MB (version Krea 1.0) o de 138 MB (version MOSS 1.0), en lugar de un checkpoint completo por cada precision. La model card indica que la palabra de activacion (`adbsint`) es opcional: a fuerza completa el estilo aparece sin ella. El modelo esta marcado como no apto para todos los publicos (18+) y su licencia es la sint-fyi-model-license, que restringe el uso a personas ficticias adultas.

No hay informacion disponible sobre arquitectura interna, numero de parametros del modelo base, licencia comercial permitida ni datos de entrenamiento. Esta ficha se limita a lo que declara el autor en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del base no disponible |
| Parametros totales | no disponible (tamano de archivo: 218 MB en la version Krea 1.0 y 138 MB en la version MOSS 1.0) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el adaptador se aplica en la precision del modelo base |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | sint-fyi-model-license (campo `license: other`) |
| Formato de pesos | safetensors (`krea-2-stillroom_krea-1-0.safetensors`, `krea-2-stillroom_moss-1-0.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea/Krea-2-Turbo mediante `LoraLoaderModelOnly`. El autor no publica detalles sobre el rango, las capas objetivo, el dataset de entrenamiento, el numero de pasos ni si se uso regularizacion o captions sinteticos. Tampoco hay informacion sobre la arquitectura del modelo base (tipo de difusion, backbone, espacio latente) mas alla de que es un text-to-image ejecutable con la libreria `diffusers`.

La innovacion practica declarada por el autor es de empaquetado, no de arquitectura: distribuir un adaptador pequeno por cada modelo base (Krea 2 y MOSS Image) en lugar de un checkpoint completo por precision, de modo que el estilo se aplica sobre el base que el usuario ya ejecuta. Las fuerzas recomendadas son 1.0 sobre Krea 2 Turbo y 1.4 sobre MOSS. Los ejemplos de la model card usan 20 o 30 pasos, CFG 1 o 3, sampler `res_multistep` o `euler` y resolucion 1024x1280.

## Capacidades

- Generacion text-to-image con estetica cinematografica fotografica: color frio y lavado, luz natural baja, grano de pelicula.
- Reproduccion de escenas de interior europeo desgastado y exteriores nocturnos humedos.
- Retrato fotorrealista de personas adultas ficticias con control de vestuario, iluminacion y encuadre mediante prompt.
- Composicion con otros LoRA de estilo: la model card documenta una receta con un LoRA de estilo adicional sobre este adaptador.
- Palabra de activacion opcional (`adbsint`); no requiere prefijos de estilo en el prompt a fuerza completa.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, audio ni video.
- Capacidad multilingue: no disponible.

## Casos de uso

- Direccion de arte para cine y publicidad: generar keyframes y referencias de iluminacion fria y melancolica para presentar a un cliente antes de rodar, con prompts descriptivos de escena y solo un archivo de adaptador que reutilizar.
- Storyboards y previsualizacion de localizaciones: producir fotogramas de interiores y calles nocturnas humedas con un aspecto coherente entre planos, gracias a que el estilo se fija en el LoRA y no en cada prompt.
- Conceptualizacion de moda: generar propuestas de vestuario y peluqueria sobre fondos urbanos realistas en formato vertical 1024x1280, listas para revision.
- Ilustracion editorial: crear imagenes de acompanamiento para articulos con una paleta apagada y un tono melancolico consistente en toda una serie.
- Generacion rapida para prototipado de videoclips y portadas: la receta documentada (20 pasos, CFG 1, `res_multistep`, seed fija) permite iterar sobre una misma composicion cambiando solo el sujeto.
- Composicion de estilos: combinacion con un segundo LoRA de estilo para explorar variantes (por ejemplo, ciudad monumental con la misma paleta), reduciendo el numero de pasos a 10 segun la receta del autor.
- Produccion en ComfyUI: integracion en flujos existentes colocando el archivo en `models/loras` y cargandolo tras el modelo oficial, sin reinstalar pipelines ni descargar checkpoints adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta recetas cualitativas con prompts, seeds y parametros de muestreo.

## Requisitos de hardware

- El adaptador ocupa 218 MB (Krea 1.0) o 138 MB (MOSS 1.0); el requisito real de VRAM lo determina el modelo base krea/Krea-2-Turbo, cuyo tamano no esta disponible.
- No hay informacion sobre VRAM minima ni recomendada para el modelo base.
- No hay informacion sobre que GPU consumidoras (RTX 4090, 3090, etc.) pueden ejecutar el base.
- Despliegue documentado: ComfyUI (carpeta `models/loras`, nodo `LoraLoaderModelOnly`) y la pagina de Civitai del autor para generacion online sin instalacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Las recetas publicadas usan 10, 20 o 30 pasos con CFG 1 o 3, lo que da una orientacion sobre el coste relativo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano del archivo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Stillroom LoRA | LoRA de estilo | krea/Krea-2-Turbo (y MOSS Image) | 218 MB / 138 MB | 1024x1280 en los ejemplos | sint-fyi-model-license | Hugging Face y Civitai |
| Stillroom (checkpoint completo) | Checkpoint text-to-image | propio | no disponible | no disponible | no disponible (misma familia Sint.fyi) | Civitai |
| Otros LoRA de estilo para Krea 2 | LoRA de estilo | krea/Krea-2-Turbo | no disponible | no disponible | dependiente del autor | no disponible |

No se dispone de datos de rendimiento de ninguno de los comparadores, por lo que la comparacion se limita a formato de distribucion y disponibilidad.

## Limitaciones y advertencias

- Contenido marcado como `not-for-all-audiences` (18+): la model card exige que todas las personas representadas sean adultas y ficticias, y prohibe expresamente representar a personas reales o menores de 18 anos.
- La licencia sint-fyi-model-license es restrictiva en ese sentido; no hay informacion disponible sobre si permite o no uso comercial general. Debe consultarse el archivo LICENSE.md antes de cualquier despliegue en produccion.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion: manos, texto en la imagen y geometrias complejas no estan garantizados.
- El adaptador no amplia la capacidad del modelo base: cualquier limitacion del base (idiomas, resolucion, sesgos) se hereda.
- Sensibilidad al prompt: el autor recomienda describir solo la escena; anadir terminos de estilo o grano puede saturar el resultado.
- La fuerza recomendada difiere entre bases (1.0 en Krea 2 Turbo y H3, 1.4 en MOSS), por lo que portar la receta entre modelos exige reajustar el peso.
- No hay informacion sobre sesgos demograficos, ni sobre datos de entrenamiento que permitan evaluarlos.
- Con 0 descargas y 0 likes en el momento de la consulta, el modelo no tiene validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Stillroom-LoRA
- Pagina de Civitai con recetas, prompts y semillas: https://civitai.red/models/3026414
- Checkpoint Stillroom: https://civitai.com/models/3027217
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
