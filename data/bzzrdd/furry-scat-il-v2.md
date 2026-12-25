# bzzrdd/furry-scat-il-v2

## Resumen

Furry Scat (Illustrious) v2 es un adaptador LoRA para generacion de imagenes texto-a-imagen orientado a contenido explicito de tematica furry y escatologica, desarrollado por el usuario bzzrdd y publicado en Hugging Face. No es un modelo autonomo: funciona como adaptador sobre modelos base de la familia Illustrious y NoobAI, en concreto entrenado sobre OnomaAIResearch/Illustrious-XL-v2.0, que a su vez derivan de la arquitectura Stable Diffusion XL.

El adaptador se distribuye en formato diffusers con un tamano de repositorio de 0,5 GB y se integra en el entorno OneHandUI. Su relevancia es limitada y muy de nicho: no aporta innovaciones de arquitectura, sino un ajuste fino de bajo rango (LoRA dim 64, alpha 32) para mejorar la representacion de un contenido especifico que los modelos base no resuelven bien, segun el autor.

Es un modelo marcado como not-for-all-audiences, sin datos de descargas ni valoraciones en el momento de la consulta, y con una licencia CreativeML OpenRAIL-M que impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (base Illustrious-XL v2.0), UNet + text encoder |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-m |
| Formato de pesos | diffusers (safetensors implicito en el repo de diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 32 aplicado sobre el UNet y el text encoder de Illustrious-XL v2.0, un modelo de difusion de la familia Stable Diffusion XL. El entrenamiento se realizo con kohya sd-scripts sobre 350 imagenes extraidas de e621, usando las etiquetas de e621 como captions sin trigger word. La resolucion de entrenamiento fue 1024x1024 con buckets.

La configuracion de entrenamiento incluye optimizador AdamW, learning rate de 1e-4 para el UNet y 2e-5 para el text encoder, scheduler coseno y 10 epocas (3.050 pasos). Las imagenes se agruparon por contenido: las que no contenian genitales, crowning y liquido se repitieron 3 veces, y el resto una vez. Se excluyeron imagenes de personajes menores o de aspecto joven, ponis, panales y entornos escolares. El peso recomendado de inferencia es 0,6.

## Capacidades

- Generacion de imagenes texto-a-imagen sobre modelos base Illustrious y NoobAI.
- Mejora de la forma y textura de heces respecto a los modelos base, segun el autor.
- Mejor definicion del anillo anal y separacion de los testiculos respecto al bolo, segun el autor.
- Uso mediante prompt con etiquetas de e621 (feces, scat, pooping, defecating, anus, crowning, feces_pile), sin trigger word.
- Compatible con OneHandUI, donde puede instalarse durante la configuracion.
- Probado sobre modelos furry de Illustrious y NoobAI (ReKemono, IV NoobAI).

## Casos de uso

- Generacion de ilustraciones de nicho dentro de comunidades furry adultas: el adaptador permite obtener resultados mas consistentes que el modelo base al invocar etiquetas especificas de e621.
- Integracion en OneHandUI: el LoRA esta pensado para instalarse durante la configuracion de esta interfaz, lo que facilita su uso a usuarios de ese entorno.
- Composicion sobre modelos base Illustrious y NoobAI: al ser un adaptador, se combina con checkpoints derivados para mantener el estilo de cada modelo base mientras se anade la capacidad especifica.
- Experimentacion con pesos de LoRA: con un peso recomendado de 0,6, permite ajustar la intensidad del efecto sin reentrenar.
- Prototipado de prompts con etiquetas e621: sirve para estudiar como responde el modelo base a vocabulario etiquetado de e621 antes de integrarlo en pipelines mayores.
- Uso en investigacion sobre sesgos y contenido explicito en modelos de difusion: puede emplearse como caso de estudio controlado de adaptadores entrenados con datos de e621.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al depender de Illustrious-XL v2.0 (base SDXL), la inferencia del modelo base requiere aproximadamente entre 8 y 12 GB de VRAM en funcion de la precision y de las optimizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base SDXL es ejecutable en GPU consumer de gama alta (por ejemplo, RTX 4090, RTX 3090) y en GPU de datacenter (A100, H100).
- Compatibilidad con GPU consumer: si, siempre que el modelo base SDXL quepa en la VRAM disponible; el adaptador LoRA anade una sobrecarga minima (repo de 0,5 GB).
- Opciones de despliegue: diffusers como libreria principal; OneHandUI como interfaz; otras herramientas compatibles con LoRA SDXL no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| bzzrdd/furry-scat-il-v2 | LoRA SDXL | Illustrious-XL v2.0 | creativeml-openrail-m | Hugging Face, diffusers |
| OnomaAIResearch/Illustrious-XL-v2.0 | Checkpoint SDXL | SDXL | no disponible en la informacion | Hugging Face |
| NoobAI (mencionado, sin identificador) | Checkpoint SDXL | SDXL | no disponible en la informacion | no disponible |
| ReKemono (mencionado, sin identificador) | Checkpoint SDXL | SDXL | no disponible en la informacion | no disponible |

Los datos comparativos de parametros, contexto y rendimiento no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido adulto explicito y fetichista: el modelo esta marcado como not-for-all-audiences y no es apto para entornos generalistas.
- El autor indica que el bolo a menudo sigue apareciendo como una sola pieza desde el ano hasta el suelo.
- En algunos modelos base, el extremo del bolo puede parecer la punta de un pene.
- A veces anade un bolo colgante aunque no se haya pedido en el prompt.
- La licencia CreativeML OpenRAIL-M incluye restricciones de uso: prohibe usos daninos y exige respetar los terminos de la licencia; conviene revisarla antes de cualquier distribucion o uso comercial.
- No hay datos de idiomas soportados ni de cuantizaciones, y el modelo depende por completo del checkpoint base para su calidad final.
- No se han publicado benchmarks ni metricas objetivas de rendimiento; la calidad descrita proviene unicamente de la valoracion subjetiva del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bzzrdd/furry-scat-il-v2
- OneHandUI: https://github.com/onehandui/onehandui
- Modelo base: OnomaAIResearch/Illustrious-XL-v2.0 (referenciado como `base_model` en la model card; no se proporciona URL directa en la informacion disponible)
