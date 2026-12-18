# GenuX-Tech/object-anchor

## Resumen

Object Anchor es un adaptador de control para generación de vídeo a partir de imagen (image-to-video) desarrollado por GenuX-Tech en colaboración con la SSE de la Chinese University of Hong Kong, Shenzhen. Su propuesta es "anclar" la generación de vídeo a los objetos de una escena 3D: en lugar de depender solo del aspecto del objeto en el fotograma actual, utiliza correspondencias 3D a nivel de instancia para vincular observaciones del mismo objeto a lo largo de distintos puntos de vista y del tiempo.

El modelo se construye sobre la base MiniMax H3 y modifica la codificación posicional relativa del transformer de vídeo para que la atención pueda explotar esas correspondencias entre vistas y entre instantes temporales. El objetivo es preservar la identidad de los objetos cuando la cámara se mueve, los objetos interactúan o una vista queda ocluida.

La versión publicada actualmente es el adaptador de control por normales de superficie (Normal-control), condicionado por un vídeo de normales, el primer fotograma, un prompt de texto y la información de instancias correspondiente. Los checkpoints de control por BBox, semántico y low-poly están anunciados pero aún no liberados. El repositorio ocupa 9,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo (base MiniMax H3) con codificación posicional relativa modificada para correspondencias de instancia |
| Parametros totales | no disponible (el checkpoint publicado es un adaptador de 56k pasos, no el modelo base completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`normal/ema.safetensors`) y configuración JSON (`normal/run_config.json`) |

## Arquitectura y entrenamiento

Object Anchor parte de MiniMax H3, un transformer de generación de vídeo, y lo adapta mediante un adaptador de control. La innovación principal descrita en la model card es la modificación de la codificación posicional relativa del transformer: las poses de cámara y las identidades de objeto definen qué observaciones pertenecen al mismo objeto 3D, incluso cuando su posición en la imagen cambia, y esa relación se inyecta en la atención para que opere con correspondencias entre vistas y entre instantes temporales.

El entrenamiento se realiza con el dataset HyperScene, que empareja apariencia renderizada con controles geométricos y anotaciones de instancia, cubriendo escenas estáticas, objetos en movimiento y trayectorias de cámara más largas. El checkpoint publicado corresponde a un adaptador de normales de superficie entrenado durante 56.000 pasos. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video) con control geométrico por normales de superficie.
- Control de identidad de objetos a nivel de instancia a lo largo del tiempo y de distintos puntos de vista.
- Preservación de la identidad del objeto ante movimiento de cámara, interacción entre objetos y oclusiones.
- Condicionamiento conjunto por vídeo de normales, primer fotograma, prompt de texto y correspondencias de instancia.
- Capacidad de manejar escenas estáticas, objetos en movimiento y trayectorias de cámara largas (según el dataset de entrenamiento).
- Idiomas: inglés para los prompts de texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista ni audio.

## Casos de uso

- Renderizado de vídeo con consistencia de objeto para previsualización de escenas 3D: el adaptador usa el vídeo de normales y las correspondencias de instancia para mantener la identidad de cada objeto mientras la cámara recorre la escena, algo útil en pipelines de previsualización de animación o videojuegos.
- Reconstrucción y aumento de contenido con oclusiones: cuando un objeto desaparece parcialmente detrás de otro, las correspondencias 3D a nivel de instancia permiten al modelo recuperar su apariencia coherente al reaparecer.
- Generación de vídeo controlada por geometría en investigación en visión por computador: el condicionamiento por normales de superficie ofrece una señal geométrica explícita que facilita experimentos reproducibles sobre control 3D en generación de vídeo.
- Prototipado de escenas con múltiples objetos en movimiento: HyperScene incluye objetos en movimiento, por lo que el adaptador es adecuado para probar interacciones entre objetos con identidades persistentes.
- Evaluación comparativa de métodos de control 3D en generación de vídeo: al ser un adaptador sobre MiniMax H3 con checkpoint auditado (SHA-256 registrado en `checkpoints.json`), sirve como referencia reproducible en estudios académicos.
- Exploración mediante la demo alojada en Hugging Face Spaces: permite inspeccionar ejemplos sin descargar los pesos, aunque la descarga de pesos no activa la generación GPU alojada.
- Integración en pipelines de renderizado híbrido 3D-2D: el vídeo de normales puede generarse desde un motor 3D y usarse como control para producir el vídeo final con apariencia fotorrealista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que las pruebas del adaptador Normal superaron la inferencia a pasos completos, la decodificación y la revisión visual en dos GPU A800 de 80 GB.

## Requisitos de hardware

- El adaptador no es autónomo: requiere el modelo base MiniMax H3 y la implementación de Object Anchor, además del vídeo de normales, la imagen del primer fotograma, el prompt y las correspondencias de instancia.
- Las pruebas registradas se realizaron en dos GPU A800 de 80 GB, lo que sugiere que la inferencia a pasos completos necesita hardware de centro de datos con memoria agregada elevada.
- No se dispone de estimaciones de VRAM para cuantizaciones reducidas ni de confirmación de que quepa en GPU de consumo (RTX 4090 u otras).
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el repositorio proporciona pesos safetensors y código de inferencia en GitHub.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Object Anchor es un adaptador de control 3D sobre MiniMax H3 y no se detallan alternativas de la misma categoría ni sus métricas.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse si se permite uso comercial.
- El checkpoint publicado es solo el adaptador Normal-control; los controles BBox, semántico y low-poly están anunciados como pendientes de publicación.
- El adaptador no funciona de forma aislada: necesita el modelo base MiniMax H3 y la implementación de Object Anchor, además de correspondencias de instancia que describan la misma escena y movimiento.
- El idioma soportado es únicamente inglés según la etiqueta del repositorio.
- La demo alojada sirve solo para explorar ejemplos; descargar los pesos no habilita la generación GPU alojada.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinación ni límites de contexto.
- El repositorio no registra descargas ni likes, lo que indica una validación comunitaria muy limitada en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/GenuX-Tech/object-anchor
- Página del proyecto: https://genuxtech.com/research/object-anchor/
- Paper (arXiv): https://arxiv.org/abs/2612.14777
- Código (GitHub): https://github.com/GenuX-Tech/ObjectAnchor
- Dataset HyperScene: https://huggingface.co/datasets/GenuX-Tech/hyperscene
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/GenuX-Tech/object-anchor
