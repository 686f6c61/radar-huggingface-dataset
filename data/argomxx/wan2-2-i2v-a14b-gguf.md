# argomxx/Wan2.2-I2V-A14B-GGUF

## Resumen

Wan2.2-I2V-A14B-GGUF es una conversion al formato GGUF del modelo Wan2.2-I2V-A14B, un modelo de generacion de video a partir de imagen (image-to-video) desarrollado originalmente por Wan-AI (Alibaba). Esta version concreta la publica el usuario argomxx en Hugging Face y mantiene intactos los terminos de licencia del modelo original (Apache 2.0). El modelo resuelve la tarea de animar una imagen estatica generando una secuencia de video coherente a partir de ella, y su relevancia radica en que el formato GGUF permite ejecutar la inferencia en hardware de consumo mediante herramientas como ComfyUI con el nodo personalizado ComfyUI-GGUF.

El modelo base cuenta con aproximadamente 14.288 millones de parametros (14,29 mil millones) segun el dato real de safetensors, lo que lo situa en la categoria de modelos de difusion de gran tamano para video. El repositorio GGUF ocupa 232,2 GB, lo que refleja que contiene multiples variantes de cuantizacion del modelo completo. La conversion esta pensada para flujos de trabajo locales en ComfyUI, colocando los ficheros en el directorio `ComfyUI/models/unet`.

La informacion disponible sobre esta ficha es limitada: la model card del autor es muy escueta y se limita a indicar que es una conversion directa del modelo original, que la licencia se mantiene y como usarlo en ComfyUI. No se detallan datos de entrenamiento, benchmarks ni arquitectura interna mas alla de lo que se puede inferir del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para image-to-video; arquitectura interna del modelo base no detallada en la informacion) |
| Parametros totales | 14.288.901.184 (14,29 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica de forma directa a un modelo de difusion de video) |
| Tipos de cuantizacion | GGUF (multiples variantes incluidas en el repo de 232,2 GB; niveles concretos no especificados) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 232,2 GB); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El modelo base Wan-AI/Wan2.2-I2V-A14B es un modelo de generacion de video condicionado por imagen, y la nomenclatura "A14B" sugiere una variante de aproximadamente 14 mil millones de parametros, coherente con el recuento real de safetensors. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO o innovaciones como decodificacion especulativa o atencion lineal.

Esta version concreta es una conversion directa a GGUF realizada por argomxx, sin reentrenamiento ni ajuste fino. El unico detalle tecnico documentado es el metodo de uso: los ficheros se integran en ComfyUI mediante el nodo ComfyUI-GGUF de city96, situandolos en `ComfyUI/models/unet`. Cualquier informacion adicional sobre la arquitectura del modelo base debe consultarse en la model card original de Wan-AI.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video): anima una imagen estatica produciendo una secuencia de video.
- Soporte multilingue limitado a ingles (en) y chino (zh) segun los metadatos del modelo.
- Ejecucion local mediante cuantizacion GGUF, lo que permite desplegar el modelo en hardware de consumo a traves de ComfyUI.
- Integracion en flujos de trabajo de ComfyUI mediante el nodo personalizado ComfyUI-GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Animacion de imagenes para creadores de contenido: a partir de una fotografia o ilustracion, el modelo genera un clip de video animado que se puede integrar en proyectos de video corto o redes sociales, aprovechando la ejecucion local en ComfyUI.
- Prototipado de storyboards: convertir fotogramas clave estaticos en secuencias animadas para previsualizar escenas antes de una produccion mayor, sin depender de servicios en la nube.
- Generacion de video para publicidad y marketing: animar productos o imagenes de catalogo para crear anuncios cortos, con la ventaja de que el formato GGUF permite iterar localmente con coste marginal bajo.
- Investigacion en generacion de video: servir como base cuantizada para experimentos academicos sobre modelos de difusion image-to-video, comparando el efecto de distintas cuantizaciones GGUF sobre la calidad del resultado.
- Creacion de contenido para juegos y entornos interactivos: generar animaciones de personajes o elementos a partir de arte conceptual estatico, integrándolas en pipelines de assets.
- Educacion y demostraciones tecnicas: mostrar en talleres o clases como se ejecuta un modelo de video de 14 mil millones de parametros en hardware local mediante ComfyUI y GGUF.
- Automatizacion de contenido en lote: procesar lotes de imagenes para generar clips animados de forma desatendida en una estacion de trabajo con GPU, gracias a la naturaleza offline de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repo GGUF ocupa 232,2 GB e incluye varias cuantizaciones; las variantes mas agresivas (Q4, Q5) de un modelo de ~14 mil millones de parametros suelen requerir del orden de 8-12 GB de VRAM, mientras que las de mayor precision se acercan a los 28 GB o mas. Estos valores son estimaciones generales, no datos confirmados para este modelo.
- GPU recomendadas: no especificadas en la informacion. Por tamano, cabria esperar buen funcionamiento en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A100, H100) para las cuantizaciones de mayor calidad.
- Cabe en GPU de consumo: probablemente en GPUs con 8-24 GB segun la cuantizacion elegida, aunque no hay confirmacion oficial en la model card.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF (city96), colocando los ficheros en `ComfyUI/models/unet`. No se documentan otros backends como vLLM, llama.cpp, Ollama o TGI (este ultimo no aplica a modelos de difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de image-to-video, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- La model card es minima: no documenta sesgos conocidos, tasas de alucinacion (aplicable a coherencia temporal del video), ni limitaciones especificas de contexto o idioma.
- Idiomas soportados limitados a ingles y chino (en, zh); el castellano no figura entre los idiomas declarados.
- Al ser una cuantizacion GGUF, la calidad de salida puede degradarse respecto al modelo original en funcion del nivel de cuantizacion utilizado.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor advierte de que "todos los terminos de licencia y restricciones de uso originales siguen vigentes"; conviene revisar la model card de Wan-AI/Wan2.2-I2V-A14B antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-13), lo que sugiere que no ha sido validado por la comunidad.
- Requiere el nodo personalizado ComfyUI-GGUF y una instalacion manual de ficheros en `ComfyUI/models/unet`; no es un modelo listo para usar con librerias estandar de transformers.
- El elevado tamano del repositorio (232,2 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argomxx/Wan2.2-I2V-A14B-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Nodo ComfyUI-GGUF (city96): https://github.com/city96/ComfyUI-GGUF
- Perfil de city96 en Hugging Face: https://huggingface.co/city96
