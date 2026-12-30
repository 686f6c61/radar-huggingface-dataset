# ai-forever/Kandinsky3D-geo

## Resumen

Kandinsky3D-geo es un modelo de generacion de mallas 3D a partir de imagenes (image-to-3d) desarrollado por ai-forever, el equipo responsable de la familia Kandinsky. Se distribuye a traves de Hugging Face con la libreria diffusers y una pipeline especifica, `Kandinsky3DGeometryPipeline`, orientada a la generacion de geometria de mallas.

El modelo cuenta con 4.354.699.136 parametros en sus pesos completos (aproximadamente 4,35 mil millones) y un repositorio de 14,7 GB en formato safetensors. Esta publicado bajo licencia Apache 2.0, aunque el acceso es restringido (gated) y requiere aceptar las condiciones en la pagina del repositorio.

Su relevancia radica en que amplia el ecosistema open source de generacion 3D con un modelo de gran tamano integrado en diffusers, lo que facilita su uso en pipelines de prototipado de activos 3D. No obstante, la ficha del repositorio no publica detalles sobre arquitectura interna, datos de entrenamiento, contexto ni idiomas, y el modelo tiene un uso todavia muy limitado (4 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline diffusers `Kandinsky3DGeometryPipeline`, generacion image-to-3d) |
| Parametros totales | 4.354.699.136 (aprox. 4,35 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF, fp8 ni int8) |
| Idiomas soportados | no disponible (tarea image-to-3d, no textual) |
| Licencia | Apache 2.0 (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. Los unicos datos tecnicos confirmados son el tipo de tarea (image-to-3d), la pipeline de diffusers asociada (`Kandinsky3DGeometryPipeline`) y el recuento de parametros (4.354.699.136). El nombre del modelo, "geo", sugiere un componente dedicado a la generacion de geometria, pero no se detalla si se trata de un modelo de difusion sobre representaciones implicitas, una red de prediccion de mallas o un modulo auxiliar de una pipeline mayor.

Tampoco se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa. Toda esta seccion debe considerarse no disponible a partir de la informacion proporcionada.

## Capacidades

- Generacion de geometria 3D (mallas) a partir de una imagen de entrada (image-to-3d).
- Integracion nativa con la libreria diffusers mediante `Kandinsky3DGeometryPipeline`.
- Carga de pesos en formato safetensors compatible con el ecosistema Hugging Face.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, uso de agentes ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni capacidades de audio.
- No se documenta soporte de function calling ni de ejecucion multi-paso.

## Casos de uso

- Prototipado rapido de activos 3D: a partir de una imagen de referencia, generar una malla inicial que sirva como base para modelado posterior en Blender o Maya, reduciendo el tiempo de bloqueo de conceptos.
- Generacion de props para videojuegos: crear mallas de objetos sencillos (cajas, utensilios, mobiliario) a partir de capturas o bocetos y exportarlas para su refinado en el pipeline de arte.
- Exploracion de conceptos en diseno de producto: convertir renders o fotografias de producto en geometrias aproximadas para evaluar proporciones antes de invertir en modelado detallado.
- Investigacion en generacion 3D: utilizar el modelo como linea base en experimentos de image-to-3d dentro de pipelines de diffusers, dado que su licencia Apache 2.0 permite modificacion y redistribucion.
- Automatizacion de catalogos 3D: procesar lotes de imagenes de articulos para obtener primeras versiones de mallas y acelerar la creacion de visores 3D en comercio electronico.
- Docencia y formacion: demostrar el funcionamiento de pipelines de difusion aplicadas a geometria 3D en cursos de vision por computador, con un modelo de pesos abiertos y carga estandar en diffusers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 4,35 mil millones de parametros, la inferencia en precision completa (fp32) requiere del orden de 17-18 GB solo para pesos, mas activaciones y buffers de la pipeline; en bf16/fp16 se reduce a unos 9-10 GB de pesos, sin contar el resto de componentes.
- GPU recomendadas: no se especifican en la documentacion disponible. Por tamano de pesos, encajan GPU de datacenter como A100 40/80 GB o H100, y GPU de consumo de gama alta con 16-24 GB (RTX 4090, RTX 4080, RTX 3090) en bf16, siempre que el resto de la pipeline no exceda la memoria.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 24 GB en bf16; en tarjetas de 12-16 GB dependeria de tecnicas de offload no documentadas.
- Opciones de despliegue: diffusers es la via documentada (`Kandinsky3DGeometryPipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de generacion de mallas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky3D-geo | 4,35 mil millones | no disponible | image-to-3d | Apache 2.0 | Hugging Face (gated) |
| Alternativas de image-to-3d | no disponible | no disponible | image-to-3d | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que impide su uso automatizado sin aprobacion previa.
- Adopcion muy baja: 4 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por la comunidad.
- Ausencia de documentacion tecnica: no se publican arquitectura, datos de entrenamiento, benchmarks ni requisitos de hardware, lo que dificulta evaluar su calidad y reproducibilidad.
- Riesgo de geometrias defectuosas: al no haber metricas publicadas de calidad de malla (como Chamfer distance o IoU), no se puede garantizar la fidelidad topologica de las mallas generadas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero deben cumplirse las condiciones de la licencia y las del acceso gated del repositorio.
- Sin informacion sobre sesgos, idiomas ni limitaciones de entrada (resolucion de imagen, rango de vistas), por lo que en produccion conviene validar el comportamiento con datos propios.
- Tamano del repositorio (14,7 GB) y de los pesos (4,35 mil millones de parametros): requiere infraestructura de GPU con memoria suficiente y almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Kandinsky3D-geo
- Repositorio de modelos de ai-forever en Hugging Face: https://huggingface.co/ai-forever
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
