# KalponicStudio/TRELLIS.2-4B-Ojon

## Resumen

TRELLIS.2-4B-Ojon es un conjunto de pesos cuantizados en formato GGUF (esquema Ojon Q5_K) que permiten ejecutar el modelo de generacion de malla 3D y texturas PBR a partir de una imagen, TRELLIS.2, dentro del motor Rupokar. Lo publica KalponicStudio con licencia MIT y esta orientado a inferencia con poca memoria de GPU. El paquete no es un modelo autonomo: contiene unicamente los pesos cuantizados de los modelos de flujo (flow models) del pipeline de difusion, mientras que los decodificadores de TRELLIS.2, el extractor de caracteristicas DINOv3 ViT-L y el segmentador BiRefNet en FP16 siguen siendo necesarios y se rigen por las licencias del proyecto original.

El repo ocupa 4,6 GB e incluye cinco ficheros GGUF de alrededor de 912 MB cada uno: dos variantes de conversion imagen-a-forma (resolucion 1024 y 512), dos de conversion imagen+forma-a-textura (1024 y 512) y una de flujo de capa latente de forma a 64. Segun la model card, la variante de 512 funciona en una GPU de 4 GB de VRAM (medido en una RTX 3050 Laptop: unos 4 minutos para un GLB con textura PBR, con un pico de 3,85 GB), y la de 1024 se activa automaticamente cuando hay al menos 6 GB libres.

Su relevancia es practica: permite ejecutar un pipeline de generacion 3D condicionado por imagen en hardware de consumo, algo que con los pesos sin cuantizar es inviable en tarjetas de 4-8 GB. El recuento de parametros indicado en el ID es de 4B y no esta verificado; los ficheros individuales son de aproximadamente 0,9 GB, lo que corresponde a los submodulos del pipeline y no al conjunto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de flujo (flow matching / difusion) DiT sobre representacion latente de TRELLIS.2; no disponible el detalle exacto de la configuracion |
| Parametros totales | 4B segun el ID del repo; recuento no verificado. Los ficheros individuales (~912 MB en Q5_K) corresponden a submodulos de ~1,3B indicados en el nombre de los ficheros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo generativo de imagen a malla 3D y texturas, no de texto) |
| Tipos de cuantizacion | GGUF Q5_K (esquema Ojon) |
| Idiomas soportados | No disponible (el modelo no procesa texto; las entradas son imagenes) |
| Licencia | MIT para estos pesos; los componentes upstream (decodificadores TRELLIS.2, DINOv3 ViT-L, BiRefNet F16) estan sujetos a sus propias licencias |
| Formato de pesos | GGUF (cinco ficheros con SHA-256 documentado en la model card) |

## Arquitectura y entrenamiento

TRELLIS.2 genera mallas 3D y texturas PBR a partir de una imagen mediante modelos de flujo (flow models) basados en DiT que operan sobre representaciones latentes: el flujo `slat_flow_img2shape` convierte la imagen en la estructura latente de forma y el flujo `slat_flow_imgshape2tex` genera el campo de textura PBR a partir de la imagen y la forma. Cada etapa tiene variantes para resolucion 512 y 1024, ademas de un flujo `ss_flow_img` a 64. En esta publicacion los pesos de esos flujos estan cuantizados a Q5_K en GGUF mediante el esquema Ojon.

No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre etapas de RLHF, DPO o ajuste con preferencias. Tampoco se documentan innovaciones de entrenamiento propias de esta publicacion: el repo es una conversion a cuantizacion de los pesos del proyecto TRELLIS.2 para el motor Rupokar. Los decodificadores VAE/latentes de TRELLIS.2, el encoder de caracteristicas DINOv3 ViT-L y el segmentador de fondo BiRefNet F16 se ejecutan aparte, sin cuantizar en este paquete, y son necesarios para completar el pipeline.

## Capacidades

- Generacion de malla 3D a partir de una unica imagen (pipeline image-to-3d).
- Generacion de texturas PBR asociadas a la malla generada, a resolucion 512 o 1024 segun la variante.
- Salida en formato GLB con textura PBR, segun la medicion reportada en la model card.
- Ejecucion en modo de baja VRAM (variante 512) y modo de mayor resolucion (variante 1024) con seleccion automatica segun la VRAM libre.
- Integracion con el motor Rupokar (repositorio separado, no incluido en este paquete).
- No se documentan capacidades de procesamiento de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Prototipado de activos 3D para videojuegos: a partir de una captura o render de referencia, generar un GLB con textura PBR en una estacion de trabajo con 4 GB de VRAM usando la variante de 512, y revisar el resultado antes de decidir si merece un modelado manual.
- Catalogos de producto en comercio electronico: convertir fotos de productos en modelos 3D texturizados para visores web, con la variante de 1024 cuando haya al menos 6 GB de VRAM libre.
- Realidad aumentada en movil y web: generar mallas ligeras a 512 a partir de fotos de objetos fisicos para su previsualizacion en AR, aprovechando el bajo requisito de memoria.
- Iteracion rapida de diseno industrial o de mobiliario: pasar de bocetos o renders a mallas texturizadas para validar volumen, proporciones y presencia de material antes de la fase de CAD.
- Docencia y formacion en pipelines 3D: usar el modo de 4 GB en portatiles con RTX 3050 para que los alumnos ejecuten un flujo completo imagen-a-malla-a-textura con tiempos del orden de cuatro minutos por activo.
- Generacion de variantes de textura: reutilizar el flujo `imgshape2tex` con una forma ya generada para producir texturas PBR alternativas sin repetir la etapa de forma, lo que reduce el coste frente a ejecutar todo el pipeline.
- Investigacion sobre cuantizacion de modelos de difusion 3D: comparar la calidad del esquema Ojon Q5_K frente a los pesos originales en tareas de reconstruction condicionada por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4 GB para el modo 512 (pico medido de 3,85 GB); 6 GB o mas libres para el modo 1024, que se activa automaticamente a partir de ese umbral.
- Verificacion reportada: RTX 3050 Laptop de 4 GB, unos 4 minutos para un GLB con textura PBR en modo 512.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM para modo 512 (RTX 3050/3060 de portatil, GTX 1660 con 6 GB si el resto del pipeline cabe); GPU con 6-8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4090) para modo 1024.
- Caben en GPU de consumo: si, en tarjetas de 4 GB para el modo 512, y de 6-8 GB o mas para el 1024, siempre que los componentes upstream sin cuantizar (decodificadores, DINOv3 ViT-L, BiRefNet F16) tambien quepan en la VRAM restante.
- Opciones de despliegue: motor Rupokar (soporte nativo de TRELLIS.2 y GGUF Ojon); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de pipeline.
- Latencia y throughput: aproximadamente 4 minutos por activo texturizado en modo 512 sobre RTX 3050 Laptop de 4 GB; no hay mediciones publicadas para el modo 1024 ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| TRELLIS.2-4B-Ojon (este repo) | Difusion 3D, pesos cuantizados GGUF Q5_K | 4B indicados (no verificados) | No aplica | MIT (pesos); upstream aparte | Pensado para baja VRAM (4 GB en modo 512 - 6 GB en modo 1024) |
| TRELLIS.2 original (pesos sin cuantizar) | Difusion 3D | Igual que el original | No aplica | Segun el proyecto upstream | Calidad de referencia, mayor requisito de VRAM |
| Otros modelos image-to-3D de codigo abierto | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada para comparar |

## Limitaciones y advertencias

- Recuento de parametros no verificado: los ficheros individuales ocupan aproximadamente 912 MB en Q5_K, un taman o coherente con submodulos de unos 1,3B parametros, no con un modelo unico de 4B. No inferir requisitos de VRAM del dato "4B".
- No es autocontenido: requiere los decodificadores de TRELLIS.2, DINOv3 ViT-L y BiRefNet F16, que no estan en este repo y cuyas licencias no son MIT. Revisar los terminos de uso de cada componente antes de un despliegue comercial.
- Adaptado al motor Rupokar: los GGUF del esquema Ojon no son cargables directamente por llama.cpp ni por otras herramientas estandar, por lo que el despliegue queda ligado al soporte del motor compatible.
- Cuantizacion Q5_K: introduce perdida de precision frente a los pesos originales; no se han publicado comparativas de calidad (PSNR, Chamfer distance u otras metricas de malla) frente al modelo sin cuantizar.
- Repo recien creado, con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni de robustez.
- Riesgo de artefactos en la malla o las texturas generadas, habitual en modelos de difusion 3D condicionados por una unica vista; no se documenta validacion en objetos ocluidos, reflectantes o con geometria compleja.
- No aplica cobertura multilingue ni capacidades de texto: el modelo trabaja sobre imagenes de entrada y salida 3D.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre restricciones adicionales de uso comercial distintas de las heredadas de los componentes upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KalponicStudio/TRELLIS.2-4B-Ojon
- Motor Rupokar: https://github.com/jony100200/Rupokar-Engine
- Articulo o paginas de TRELLIS.2: no disponible en la informacion proporcionada.
