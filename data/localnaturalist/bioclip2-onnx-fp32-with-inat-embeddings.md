# LocalNaturalist/bioclip2-onnx-fp32-with-inat-embeddings

## Resumen

BioCLIP 2 es un modelo de vision-lenguaje especializado en biodiversidad, desarrollado por el Imageomics Institute (Universidad Estatal de Ohio) como sucesor de BioCLIP. Este repositorio concreto, publicado por el usuario LocalNaturalist, no contiene los pesos originales en formato PyTorch, sino una exportacion a ONNX en precision fp32 del modelo base `imageomics/bioclip-2`, junto con un archivo DarwinCore completo de la taxonomia de iNaturalist precalculado como embeddings de texto.

El objetivo declarado del autor es servir de motor de inferencia para su aplicacion de naturalismo LocalNaturalist, de modo que el modelo pueda ejecutarse en entornos sin PyTorch y con despliegue simplificado. Se trata, por tanto, de un artefacto de distribucion mas que de un modelo nuevo: la arquitectura, los pesos y las capacidades son las del BioCLIP 2 original.

La relevancia practica esta en que empaqueta en un unico repositorio el modelo ONNX y los embeddings de texto de todo el arbol taxonomico de iNaturalist, lo que permite hacer clasificacion zero-shot de especies sin necesidad de recalcular los embeddings de las etiquetas. El repositorio ocupa 5,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (torre de vision + torre de texto) especializado en imagenes de organismos; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo de texto libre) |
| Tipos de cuantizacion | fp32 (unica variante incluida en este repositorio) |
| Idiomas soportados | no disponible (el texto se usa para etiquetas taxonomicas, principalmente nombres cientificos) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32) + embeddings de texto de iNaturalist |

## Arquitectura y entrenamiento

El modelo subyacente es BioCLIP 2, un CLIP contrastivo entrenado por Imageomics para alinear imagenes de organismos vivos con sus nombres taxonomicos. La arquitectura combina una torre de vision (codificador de imagenes) y una torre de texto (codificador de texto) que proyectan ambas modalidades a un espacio compartido, de modo que la similitud coseno entre un embedding de imagen y un embedding de etiqueta permite clasificar especies sin entrenamiento supervisado especifico para cada una.

Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino. Lo que si documenta es el proceso de exportacion: el modelo original se convierte a ONNX en fp32 y, por separado, se ejecuta la torre de texto sobre el archivo DarwinCore completo de iNaturalist para precalcular los embeddings de todas las entidades taxonomicas. Esa precomputacion es la innovacion practica del paquete: elimina el coste de inferencia de texto en cada consulta.

## Capacidades

- Clasificacion zero-shot de imagenes de organismos frente a un catalogo de especies (via similitud imagen-texto).
- Busqueda y recuperacion de imagenes por descripcion textual o por nombre taxonomico.
- Calculo de embeddings de imagen para tareas de similitud, agrupamiento o recuperacion.
- Uso directo de los embeddings de iNaturalist incluidos para clasificar contra el arbol taxonomico completo sin recalcular etiquetas.
- Inferencia sin PyTorch, gracias al formato ONNX.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el uso previsto se centra en nombres cientificos.
- Capacidades especiales: no se documentan modos de pensamiento, vision generativa ni audio.

## Casos de uso

- Identificacion de especies en aplicaciones de campo: la app captura una foto, calcula su embedding con la torre de vision ONNX y lo compara contra los embeddings de iNaturalist ya incluidos para devolver las especies mas probables.
- Clasificacion zero-shot sin datos de entrenamiento: un biologo puede evaluar un conjunto de imagenes nuevas contra cualquier subconjunto taxonomico generando embeddings de texto ad hoc, sin reentrenar el modelo.
- Indexacion y busqueda de archivos fotograficos: calcular embeddings de una fototeca y permitir consultas como "mariposas" o "aves acuaticas" mediante similitud vectorial.
- Filtrado previo en pipelines de ciencia ciudadana: descartar o etiquetar automaticamente imagenes subidas a plataformas de observacion antes de la revision humana.
- Despliegue en entornos sin PyTorch: el formato ONNX permite ejecutar el modelo con ONNX Runtime en servidores ligeros, contenedores o dispositivos con soporte ONNX, simplificando la cadena de dependencias.
- Educacion y divulgacion: aplicaciones interactivas que muestran la especie probable de una foto y su posicion en el arbol taxonomico, usando los embeddings precalculados como referencia.
- Investigacion en vision ecologica: extraer embeddings de imagen para estudios de distribucion, agrupamiento de morfologias o analisis de similitud entre taxones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, recall ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 5,6 GB en fp32; la inferencia del modelo ONNX requiere cargar los pesos en memoria, por lo que se recomienda al menos 6-8 GB de VRAM o RAM si se ejecuta en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime y al menos 8 GB de memoria (RTX 3060, RTX 4060, RTX 4090, A100, H100). En CPU es viable con ONNX Runtime, aunque con mayor latencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de memoria.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de conversion adicional a otros runtimes compatibles con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bioclip2-onnx-fp32-with-inat-embeddings | no disponible | no aplica | Clasificacion zero-shot de especies | MIT | Hugging Face (ONNX) |
| imageomics/bioclip-2 | no disponible | no aplica | Clasificacion zero-shot de especies | no disponible en la informacion | Hugging Face (PyTorch) |
| CLIP generico (p. ej. openai/clip-vit-base-patch32) | ~150 M (variante base) | 77 tokens de texto | Vision-lenguaje general | MIT | Hugging Face |
| SigLIP (variantes base) | ~200-400 M | no aplica | Vision-lenguaje general | Apache 2.0 (segun variante) | Hugging Face |

La comparacion con CLIP o SigLIP genericos es orientativa: BioCLIP 2 esta especializado en taxonomia biologica y previsiblemente supera a los modelos generales en ese dominio, aunque no se dispone de cifras en la informacion proporcionada para cuantificarlo.

## Limitaciones y advertencias

- El repositorio no incluye la model card original de BioCLIP 2, por lo que se desconocen los sesgos documentados por el equipo de Imageomics.
- Riesgo de clasificacion erronea en especies visualmente similares o en imagenes de baja calidad, fuera de distribucion o con oclusiones.
- El rendimiento depende de la calidad de los embeddings de texto precalculados; si la taxonomia de iNaturalist no cubre una especie, el modelo no podra predecirla.
- La licencia MIT se aplica a este artefacto de exportacion; conviene verificar la licencia del modelo base `imageomics/bioclip-2` antes de un uso comercial, ya que no se detalla en la informacion disponible.
- No es un modelo generativo: no produce texto libre ni admite instrucciones conversacionales; su uso esta limitado a tareas de similitud y clasificacion.
- El tamano de 5,6 GB en fp32 puede ser excesivo para dispositivos muy limitados; no se ofrece variante cuantizada en este repositorio.
- No se documentan idiomas soportados ni comportamiento multilingue en las etiquetas de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LocalNaturalist/bioclip2-onnx-fp32-with-inat-embeddings
- Modelo base: https://huggingface.co/imageomics/bioclip-2
- Organizacion Imageomics: https://huggingface.co/imageomics
- Aplicacion LocalNaturalist: https://codeberg.org/Tim8/LocalNaturalist
