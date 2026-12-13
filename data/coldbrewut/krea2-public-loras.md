# ColdBrewUT/krea2-public-loras

## Resumen

`ColdBrewUT/krea2-public-loras` no es un modelo de lenguaje ni un modelo de difusion completo, sino un repositorio espejo que agrupa 86 adaptadores LoRA (Low-Rank Adaptation) de estilo artistico para el modelo de generacion de imagenes Krea 2. Los LoRA fueron publicados originalmente en CivitAI por distintos creadores y aqui se recopilan bajo la condicion de que sus autores permitieran derivados (`allowDerivatives: true`) y no marcaran contenido para adultos (`poi: false`). El repositorio lo mantiene el usuario ColdBrewUT y actua como cache publica para facilitar la descarga masiva de estilos.

Cada archivo es un `.safetensors` independiente que modifica el comportamiento estetico de Krea 2 (estilos de ilustracion, pintura al oleo, grabado, anime, cubismo, etc.) sin reentrenar el modelo base. El pipeline declarado es `text-to-image` y el tamano total del repositorio es de 24,2 GB, coherente con la suma de decenas de adaptadores de bajo rango.

La relevancia es practica: agrupa en un solo lugar un catalogo curado de estilos con atribucion y permisos de uso comercial declarados por cada autor, lo que simplifica la trazabilidad legal en comparacion con descargar cada LoRA por separado desde CivitAI. No aporta arquitectura propia ni pesos base: depende por completo de Krea 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base Krea 2; arquitectura del base no disponible |
| Parametros totales | no disponible (depende del rango y tamano de cada LoRA; no se publican cifras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | no disponible; los archivos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | no disponible; los prompts se interpretan segun el tokenizador del modelo base Krea 2 |
| Licencia | other (cada LoRA conserva la licencia y permisos de su autor original en CivitAI) |
| Formato de pesos | safetensors |
| Numero de LoRA incluidos | 86 |
| Tamano del repositorio | 24,2 GB |
| Pipeline | text-to-image |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Contiene adaptadores LoRA que se aplican sobre Krea 2, un modelo de difusion texto-a-imagen cuyo detalle arquitectonico no se documenta en la model card. Cada LoRA ha sido entrenado por su autor original en CivitAI con su propio dataset y configuracion, y aqui solo se redistribuye el artefacto resultante en formato safetensors.

La unica innovacion tecnica del repositorio es la curaduria: filtra por `allowDerivatives: true` y `poi: false`, mantiene atribucion por creador y pagina de CivitAI, y organiza los archivos en una jerarquia de carpetas (`loras/01_Krea2/01_Styles_and_Art/`, subcarpetas `ZZZ-Auto` y `ZZZAuto`). No se documentan hiperparametros de entrenamiento, numero de pasos, resoluciones ni metodos de regularizacion de cada LoRA.

## Capacidades

- Aplicar estilos artisticos concretos a la generacion de imagenes con Krea 2 (ilustracion, oleo, grabado, linograbado, cubismo, anime vintage, etc.).
- Modificar la estetica de salida sin reentrenar el modelo base, mediante carga de adaptadores de bajo rango.
- Combinar varios LoRA potencialmente en un mismo pipeline (no documentado por el autor; depende del runtime).
- Replicar estilos de referencia publicados en CivitAI con atribucion explicita al creador.
- Uso en flujos text-to-image estandar (ComfyUI, Automatic1111, etc. segun compatibilidad con Krea 2).
- No ofrece tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: hereda las del modelo base.
- No incluye vision, audio ni modo thinking.

## Casos de uso

- Produccion de ilustracion editorial: cargar un LoRA de estilo (por ejemplo `GravenBloomKREA2V1` o `VintageAnime`) sobre Krea 2 para generar ilustraciones coherentes con una linea grafica concreta en un pipeline de publicacion.
- Diseno de portadas y carteles: usar adaptadores como `LINOCUTKrea2TurboV1` o `MINERAL_INKV1` para obtener esteticas de grabado o tinta mineral de forma reproducible.
- Prototipado rapido de direccion de arte: probar varios LoRA de estilo sobre el mismo prompt para comparar resultados antes de fijar una identidad visual.
- Generacion de assets para videojuegos indie: emplear `Potion_Craft-Alchemist` u otros estilos tematicos para producir arte conceptual consistente con la ambientacion del juego.
- Investigacion sobre adaptacion de bajo rango: usar el catalogo como corpus de LoRA para estudiar como distintos estilos afectan a la distribucion de salida de un mismo modelo base.
- Automatizacion de contenido visual con trazabilidad legal: al incluir permisos `allowCommercialUse` por LoRA, permite filtrar que adaptadores pueden usarse en produccion comercial y cuales solo en uso personal.
- Curaduria y archivado: servir como espejo de respaldo de LoRA publicos que podrian desaparecer de CivitAI, manteniendo atribucion y enlaces originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: depende del modelo base Krea 2, no del LoRA en si; un adaptador LoRA anade una sobrecarga minima (tipicamente cientos de MB) sobre la VRAM del base.
- GPU recomendadas: no disponibles para Krea 2 en la informacion proporcionada; en general, modelos de difusion de imagen de gran tamano requieren GPUs con 16-24 GB o mas.
- Compatibilidad con GPU de consumo: no confirmada; depende de si Krea 2 cabe en GPUs como RTX 4090 o RTX 3090 con la cuantizacion adecuada.
- Despliegue: los LoRA en safetensors se cargan en runtimes compatibles con Krea 2 (ComfyUI, Automatic1111, Diffusers); no se documenta soporte en vLLM, llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| ColdBrewUT/krea2-public-loras | Espejo de LoRA para Krea 2 | 86 LoRA de estilo, 24,2 GB | other (por LoRA) | Hugging Face |
| CivitAI (catalogo original) | Plataforma de modelos | Los mismos LoRA y muchos mas | Variable por autor | CivitAI |
| Repositorios de LoRA para Flux / SDXL | Espejo de LoRA | Adaptadores para otros modelos base | Variable | Hugging Face / CivitAI |

No se dispone de datos de rendimiento comparativo entre estos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Krea 2 no genera nada; la calidad final depende del base y del prompt.
- La licencia es `other` y cada LoRA conserva los permisos de su autor; algunos no permiten uso comercial (`None` en la columna de permisos, como el caso de `CalligraphyART`). Es obligatorio revisar la columna `allowCommercialUse` antes de usar un adaptador en produccion.
- Varios LoRA figuran con creador `unknown` o permisos vacios, lo que impide verificar su procedencia y condiciones de uso.
- Riesgo de atribucion incorrecta o incompleta: el repositorio es un espejo y el autor declara que retirara archivos a peticion de los creadores.
- No hay garantia de compatibilidad con versiones futuras de Krea 2 ni de que los LoRA hayan sido validados por sus autores en este espejo.
- El contenido esta filtrado a SFW (`poi: false`), por lo que no cubre estilos o tematicas para adultos.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a un repositorio de adaptadores de imagen.
- El tamano de 24,2 GB puede ser problematico para descargas parciales; conviene usar `huggingface-cli` con filtros por archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ColdBrewUT/krea2-public-loras
- CivitAI (plataforma de origen de los LoRA): https://civitai.com
- Ejemplos de paginas originales citadas en la model card:
  - https://civitai.com/models/1295553
  - https://civitai.com/models/2868113
  - https://civitai.com/models/2744307
  - https://civitai.com/models/3051950
  - https://civitai.com/models/2920995
  - https://civitai.com/models/2609267
  - https://civitai.com/models/930804
  - https://civitai.com/models/3046813
  - https://civitai.com/models/2759107
  - https://civitai.com/models/2998037
  - https://civitai.com/models/2877293
  - https://civitai.com/models/2819847
  - https://civitai.com/models/3007062
  - https://civitai.com/models/2994754
  - https://civitai.com/models/1461927
  - https://civitai.com/models/2919212
  - https://civitai.com/models/2774099
  - https://civitai.com/models/2826509
  - https://civitai.com/models/657789
  - https://civitai.com/models/2861285
  - https://civitai.com/models/1321740
