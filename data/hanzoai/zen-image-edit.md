# hanzoai/zen-image-edit

## Resumen

Zen Image Edit es un modelo de difusion de pesos abiertos para edicion de imagenes guiada por instrucciones en lenguaje natural, publicado bajo el paraguas Zen LM (zenlm.io) y co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. El repositorio `hanzoai/zen-image-edit` es la edicion enterprise y agentica derivada del modelo canonico `zenlm/zen-image-edit`, pensada para Hanzo Cloud, api.hanzo.ai y hanzo-engine. Se distribuye en la libreria `diffusers` con pipeline `image-to-image` y etiqueta de pipeline `image-to-image`.

A efectos practicos resuelve un problema muy demandado en produccion: aplicar una edicion sobre una imagen de entrada descrita en texto (cambios de objeto, estilo, fondo o composicion) sin reentrenar nada. Su relevancia actual radica en que es un modelo de edicion de imagenes de uso comercial permisivo, con licencia Apache 2.0 y pesos safetensors descargables, integrable en pipelines propios.

Los metadatos del Hub reportan 20.430.401.088 parametros totales en pesos y un tamano de repositorio de 57,7 GB, con el pipeline de diffusers `QwenImageEditPlusPipeline` como interfaz principal de inferencia. El modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagenes guiada por instrucciones, expuesto como pipeline `image-to-image` de diffusers (`QwenImageEditPlusPipeline`); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 20.430.401.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se ofrecen pesos safetensors en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano del repositorio 57,7 GB, biblioteca `diffusers`, pipeline `image-to-image`, modelo base `zenlm/zen-image-edit` con relacion `finetune`.

## Arquitectura y entrenamiento

El modelo se enmarca en la suite de generacion visual de Zen LM y se distribuye como modelo de difusion de edicion de imagenes condicionada por instrucciones de texto. La unica referencia concreta a su arquitectura es la clase de pipeline de diffusers declarada, `QwenImageEditPlusPipeline`, que combina la entrada de imagen y la instruccion textual para producir la imagen editada.

No se han publicado en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas especificas mas alla de las propias del pipeline. La edicion distribuida por hanzoai es un fine-tune de `zenlm/zen-image-edit` orientado a distribucion enterprise y agentica.

## Capacidades

- Edicion de imagenes guiada por instrucciones de texto a partir de una imagen de entrada (pipeline `image-to-image`).
- Generacion de variantes de una imagen aplicando cambios descritos en lenguaje natural: objetos, estilo, fondo o composicion, segun el caso de uso propio de un modelo de edicion.
- Integracion nativa con `diffusers` mediante `QwenImageEditPlusPipeline`, lo que facilita su uso en scripts Python y pipelines de datos.
- Carga y descarga de pesos en safetensors, compatible con flujos de `hf download`.
- Orientacion enterprise y agentica por ser la edicion Hanzo, pensada para Hanzo Cloud, api.hanzo.ai y hanzo-engine.
- Capacidades de tool calling, agentes multi-paso, thinking, vision de salida a texto o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Edicion de catalogo de producto en comercio electronico: se parte de la foto de un producto y se aplica una instruccion de texto para cambiar el fondo, la iluminacion o el estilo de la escena, generando variantes listas para distintas fichas de producto sin sesion fotografica nueva.
- Prototipado rapido de variantes creativas: un equipo de diseno introduce una imagen base y describe cambios esteticos, obteniendo borradores iterativos mediante el pipeline `QwenImageEditPlusPipeline` en un entorno `diffusers`.
- Produccion de contenido para marketing y redes sociales: adaptar una imagen existente a formatos o esteticas concretas descritas por texto, reduciendo el numero de activos originales necesarios.
- Automatizacion de retoque en pipelines de datos: integrar la edicion dentro de un flujo batch que aplique instrucciones estandarizadas (por ejemplo, limpieza de fondo) sobre conjuntos de imagenes usando los pesos safetensors descargados con `hf download`.
- Integracion como servicio en Hanzo Cloud: al ser la edicion enterprise de Hanzo, el modelo se puede desplegar detras de `api.hanzo.ai` o dentro de `hanzo-engine` para ofrecer edicion de imagenes por texto a aplicaciones cliente.
- Creacion de demos y herramientas internas de edicion asistida: construir una interfaz sencilla donde el usuario sube una imagen y escribe la instruccion de edicion, aprovechando la licencia Apache 2.0 para uso comunitario y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se ofrecen metricas de calidad de edicion (FID, CLIP score, preferencia humana), ni tiempos de inferencia, ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada en la informacion disponible. Como referencia de peso, los parametros totales reportados (20.430.401.088) implican un checkpoint grande; el repositorio ocupa 57,7 GB, lo que sugiere pesos en precision alta y necesidad de GPU con memoria considerable para cargar el modelo completo. No se detallan cuantizaciones que permitan reducir esta huella.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se indican modelos concretos (A100, H100, RTX 4090 u otros).
- Uso en GPU de consumo: no disponible; no se especifica si cabe en tarjetas consumer ni en cuales.
- Opciones de despliegue: `diffusers` con `QwenImageEditPlusPipeline` es la via documentada; tambien `hf download hanzoai/zen-image-edit --local-dir ./zen-image-edit` para descarga local. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican, al ser un modelo de difusion de imagenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de edicion de imagenes guiada por instrucciones en la informacion disponible, por lo que no es posible construir una comparativa con cifras verificables. Los unicos elementos comparables documentados son el modelo canonico `zenlm/zen-image-edit` (del que esta edicion derivada es un fine-tune) y la propia edicion Hanzo, ambas con la misma licencia Apache 2.0 y el mismo pipeline `image-to-image`.

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanzoai/zen-image-edit` | Edicion enterprise fine-tune | 20.430.401.088 | no disponible | Apache-2.0 | Hugging Face (hanzoai) |
| `zenlm/zen-image-edit` | Modelo base canonico | no disponible en la informacion proporcionada | no disponible | Apache-2.0 | Hugging Face (zenlm) |

## Limitaciones y advertencias

- Solo soporta ingles como idioma declarado; las instrucciones de edicion en castellano u otros idiomas no estan cubiertas oficialmente.
- Riesgo de alucinacion o deriva visual: como todo modelo de difusion condicionada por texto, la edicion puede alterar regiones no solicitadas o no respetar la instruccion; no se documentan salvaguardas concretas.
- Sesgos conocidos: no se publica informacion sobre sesgos del dataset ni evaluaciones de robustez demografica o cultural.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion; conviene revisar `LICENSE` y `NOTICE` del repositorio para obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay evidencia publica de uso en produccion ni de validacion por terceros.
- El tamano del repositorio (57,7 GB) implica costes de almacenamiento y descarga elevados; no se ofrecen variantes cuantizadas en la informacion disponible.
- La informacion tecnica publicada es escasa (sin ficha de arquitectura, dataset ni benchmarks), lo que limita la evaluacion rigurosa antes de llevarlo a produccion.
- Es la edicion Hanzo de un modelo base de terceros; el soporte y la hoja de ruta dependen de Hanzo AI y Zoo Labs Foundation.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-image-edit
- Modelo base canonico: https://huggingface.co/zenlm/zen-image-edit
- Archivos del modelo base: https://huggingface.co/zenlm/zen-image-edit/tree/main
- Coleccion Zen Image Edit: https://huggingface.co/collections/zenlm/zen-image-edit-guided-editing
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud: https://hanzo.ai
- API de Hanzo: https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil LinkedIn de la CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Perfil LinkedIn del CTO fundador (Zach Kelling): https://www.linkedin.com/in/zeekay/
