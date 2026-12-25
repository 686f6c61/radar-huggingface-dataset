# Milfbabe/Wan2.2-I2V_General-NSFW-LoRA

## Resumen
Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA para el modelo base Wan-AI/Wan2.2-I2V-A14B, publicado por el usuario Milfbabe en Hugging Face como espejo de un modelo alojado en Civitai (ID 1307155). Su finalidad es ajustar el modelo base de generacion de imagen/video a partir de imagen (I2V) para producir contenido para adultos (NSFW), activado mediante la palabra detonante `nsfwsks`.

El repositorio ocupa 1,2 GB y se distribuye bajo licencia MIT en formato compatible con la libreria diffusers, con la etiqueta `template:diffusion-lora`. La model card indica que existe una version mas reciente en `lopi999/Wan2.2-I2V_General-NSFW-LoRA`. En el momento de la consulta el modelo registra 0 descargas y 0 likes, y no incluye resultados de benchmarks ni detalles tecnicos de entrenamiento.

Es relevante ahora como ejemplo de adaptacion LoRA de bajo coste sobre un modelo de difusion de gran tamano (A14B), aunque su uso Practico queda restringido por el contenido adulto y por la ausencia de documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Wan-AI/Wan2.2-I2V-A14B |
| Parametros totales | no disponible (peso del repo: 1,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | diffusers (LoRA); safetensors no confirmado |
| Palabra detonante | `nsfwsks` |
| Modelo base | Wan-AI/Wan2.2-I2V-A14B |
| Libreria | diffusers |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se superponen a las capas del modelo base Wan-AI/Wan2.2-I2V-A14B sin modificar sus pesos originales. El modelo base es un sistema de difusion para generacion de video a partir de imagen (image-to-video) de la familia Wan 2.2 en su variante A14B; no se dispone de detalles adicionales sobre el rango del LoRA, las capas objetivo ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre una mezcla de datasets de contenido para adultos declarados en los metadatos: vBogdan/blowjob_dataset, d14945921/wan_blowjob-dataset, d14945921/blowjob, Deenchik/blowjob_1, Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank, yesidobyte/nsfw1024 e Intuit-GenSRF/sexting-nsfw-adultconten. No se documenta el numero de pasos, la tasa de aprendizaje, el tamano del dataset ni si hubo etapas de refinamiento. La unica innovacion tecnica implicita es el uso de LoRA para especializar un modelo I2V grande con un coste de almacenamiento reducido (1,2 GB).

## Capacidades
- Generacion de imagen/video a partir de imagen (I2V) mediante el modelo base Wan2.2.
- Especializacion en contenido NSFW activada por la palabra detonante `nsfwsks`.
- Compatible con la libreria diffusers y con el flujo de plantillas `diffusion-lora`.
- Soporte multilingue limitado al ingles segun los metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (no aplica a un modelo de difusion).
- No se documentan capacidades de audio ni de vision analitica.

## Casos de uso
- Generacion de video para adultos a partir de una imagen de referencia: el adaptador aplica el estilo NSFW sobre el modelo base I2V, permitiendo animar imagenes fijas dentro de un flujo de produccion de contenido para adultos.
- Prototipado de flujos de difusion personalizados: desarrolladores que trabajan con diffusers pueden cargar el LoRA sobre Wan2.2-I2V-A14B para experimentar con adaptadores de bajo rango.
- Integracion en pipelines de generacion por lotes: al ser un LoRA de 1,2 GB, puede cargarse y descargarse sobre el modelo base sin duplicar los pesos completos, lo que facilita cambiar entre estilos.
- Investigacion sobre especializacion de modelos de difusion: util como caso de estudio de adaptacion LoRA sobre modelos I2V de gran tamano.
- Demostraciones artisticas o creativas para adultos en entornos controlados con verificacion de edad.
- Comparacion de tecnicas de ajuste fino: permite contrastar el efecto de un LoRA NSFW frente al modelo base sin ajustar en tareas de generacion de video.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Wan-AI/Wan2.2-I2V-A14B (etiquetado A14B, lo que sugiere del orden de 14.000 millones de parametros) y de la precision usada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base se requeririan GPU de gama alta (A100, H100 o similares) para inferencia comoda.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador LoRA en si ocupa 1,2 GB, pero el modelo base completo excede lo habitual en GPU de consumo.
- Opciones de despliegue: diffusers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA NSFW para I2V sobre Wan2.2). El unico modelo relacionado mencionado es la version mas reciente `lopi999/Wan2.2-I2V_General-NSFW-LoRA`, que el autor indica como `new_version` en la model card.

## Limitaciones y advertencias
- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y genera material NSFW; su uso debe restringirse a entornos con verificacion de edad y cumplimiento legal.
- Sesgos conocidos: no documentados, pero los datasets de origen pueden introducir sesgos de representacion.
- Riesgo de alucinacion y artefactos: propio de los modelos de difusion; no se documenta calidad ni fidelidad de salida.
- Limitaciones de idioma: solo ingles segun los metadatos.
- Licencia: MIT, lo que permite uso comercial segun los terminos de la licencia, aunque el contenido generado puede estar sujeto a normativa local sobre material adulto.
- Falta de documentacion tecnica: no se indican hiperparametros de entrenamiento, rango del LoRA ni evaluaciones; el modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- Dependencia del modelo base: el rendimiento final depende de Wan-AI/Wan2.2-I2V-A14B y de su propia licencia y requisitos.
- Posible desactualizacion: existe una version mas reciente indicada por el autor (`lopi999/Wan2.2-I2V_General-NSFW-LoRA`), por lo que este repositorio puede no reflejar la ultima iteracion.

## Enlaces
- Hugging Face: https://huggingface.co/Milfbabe/Wan2.2-I2V_General-NSFW-LoRA
- Civitai (origen): https://civitai.com/models/1307155
- Version mas reciente: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/vBogdan/blowjob_dataset
  - https://huggingface.co/datasets/d14945921/wan_blowjob-dataset
  - https://huggingface.co/datasets/d14945921/blowjob
  - https://huggingface.co/datasets/Deenchik/blowjob_1
  - https://huggingface.co/datasets/Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank
  - https://huggingface.co/datasets/yesidobyte/nsfw1024
  - https://huggingface.co/datasets/Intuit-GenSRF/sexting-nsfw-adultconten
