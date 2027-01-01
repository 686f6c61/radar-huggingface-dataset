# hanzoai/zen-3d

## Resumen

Zen 3D (`hanzoai/zen-3d`) es una edición empresarial ("Hanzo AI Edition") de un modelo abierto de generación de geometría y activos 3D, publicado bajo el paraguas de Zen LM y desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización sin ánimo de lucro 501(c)(3)). Es un fine-tune del modelo canónico `zenlm/zen-3d`, orientado a la distribución empresarial y agéntica en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo se etiqueta con el pipeline `image-to-3d`, aunque la model card también incluye la etiqueta `text-to-3d`, lo que sugiere soporte para generación de malla o geometría a partir de imagen y, potencialmente, de texto. Se distribuye en formato compatible con la librería `transformers`, con un tamaño de repositorio de 3,3 GB, licencia MIT e inglés como único idioma declarado.

Su relevancia radica en ser una alternativa de pesos abiertos y licencia permisiva para pipelines de generación 3D, un nicho donde la mayoría de los modelos publicados recientes son propietarios o restrictivos. No obstante, la información pública disponible es muy escasa: no se detallan arquitectura, número de parámetros, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el pipeline declarado es `image-to-3d`; se desconoce la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (compatible con `transformers`; el repo ocupa 3,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Los metadatos indican únicamente que se trata de un `finetune` del modelo base `zenlm/zen-3d` (relación `base_model_relation: finetune`), empaquetado para la librería `transformers` y con el pipeline `image-to-3d`. El tamaño del repositorio (3,3 GB) permite acotar el orden de magnitud de los pesos, pero no es posible derivar de forma fiable el número de parámetros ni el tipo de red (por ejemplo, si emplea representaciones implícitas como campos de distancia firmada, gaussianas 3D, o transformers de malla).

Tampoco hay información disponible sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación (RLHF, DPO) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La edición Hanzo se presenta como una distribución derivada del modelo maestro canónico, sin cambios documentados respecto a él más allá del empaquetado y la orientación a la plataforma Hanzo.

## Capacidades

- Generación de activos y geometría 3D a partir de imagen (`image-to-3d`), según el pipeline declarado.
- Generación 3D a partir de texto (`text-to-3d`), según las etiquetas del repositorio; no se documenta el procedimiento ni la calidad.
- Integración con la librería `transformers`.
- Distribución orientada a entornos agénticos y empresariales mediante `hanzo-engine` y `api.hanzo.ai`, según la model card.
- Soporte multilingüe: limitado a inglés.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de una imagen de referencia (concept art o fotografía de un objeto), generar una malla preliminar que sirva como base para retopología y texturizado manual en Blender o Maya.
- Catálogos de comercio electrónico con vista 3D: convertir fotos de producto en modelos 3D para visores web (por ejemplo, `<model-viewer>`) y permitir rotación e inspección del artículo sin sesión fotográfica adicional.
- Realidad aumentada en aplicaciones móviles: generar modelos ligeros de objetos cotidianos para superponerlos en escenas AR, aprovechando la licencia MIT para su redistribución dentro de la app.
- Automatización de pipelines de contenido en Hanzo Cloud: invocar el modelo a través de `api.hanzo.ai` o `hanzo-engine` para producir activos 3D bajo demanda dentro de flujos agénticos ya existentes en la plataforma.
- Generación de assets para simulación y robótica: crear mallas de objetos de entrenamiento o de escenarios sintéticos a partir de imágenes de referencia, reduciendo el coste de modelado manual.
- Investigación en generación 3D: servir como punto de partida (fine-tuning con `transformers`) para experimentos académicos gracias a la licencia MIT y a la disponibilidad de pesos abiertos.
- Educación y demostraciones: ilustrar conceptos de reconstrucción 3D en cursos y talleres sin depender de servicios propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,3 GB, por lo que, como referencia orientativa, la carga de pesos en precisión nativa requeriría del orden de 4-6 GB de VRAM, cantidad que no debe tomarse como una medición del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que quepa en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (librería declarada) y, presumiblemente, la plataforma Hanzo (`api.hanzo.ai`, `hanzo-engine`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría (generación image-to-3d / text-to-3d). La tabla siguiente recoge únicamente los datos verificables del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hanzoai/zen-3d | no disponible | no disponible | MIT | Hugging Face (`hanzoai/zen-3d`) |
| zenlm/zen-3d (base) | no disponible | no disponible | MIT (según model card del derivado) | Hugging Face (`zenlm/zen-3d`) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia casi total de documentación técnica: no hay arquitectura, número de parámetros, datos de entrenamiento ni benchmarks publicados, lo que impide evaluar su calidad antes de desplegarlo.
- Riesgo de alucinacion geométrica: como en todo modelo generativo 3D, las mallas producidas pueden presentar topología no manifold, huecos, normales invertidas o proporciones incorrectas; se recomienda validación y limpieza posterior.
- Idioma: solo se declara inglés, lo que puede afectar a la interpretación de prompts en modo `text-to-3d`.
- Sin evidencia pública de adopción: 0 descargas y 0 likes en el momento de la consulta, y fecha de creación muy reciente; no hay comunidad ni informes independientes.
- Licencia MIT: permisiva para uso comercial y redistribución, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- Dependencia de la plataforma Hanzo: parte de la propuesta de valor (distribución empresarial y agéntica) está ligada a servicios propietarios de Hanzo, lo que puede limitar la portabilidad.
- No se documenta si el modelo requiere hardware especial o dependencias adicionales para la generación de mallas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hanzoai/zen-3d
- Modelo base canónico: https://huggingface.co/zenlm/zen-3d
- Archivos del repositorio base: https://huggingface.co/zenlm/zen-3d/tree/main
- Colección Zen 3D: https://huggingface.co/collections/zenlm/zen-3d-shape-generation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador (Zach Kelling): https://www.linkedin.com/in/zeekay/
