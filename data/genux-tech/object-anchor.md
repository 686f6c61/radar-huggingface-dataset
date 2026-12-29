# GenuX-Tech/object-anchor

## Resumen

Object Anchor es un adaptador de generacion de video image-to-video desarrollado por GenuX-Tech junto a la Universidad China de Hong Kong (Shenzhen) que vincula el video generado con las identidades de los objetos presentes en una escena 3D. En lugar de depender unicamente de la apariencia del objeto en el fotograma actual, el modelo emplea correspondencias 3D a nivel de instancia para conectar observaciones del mismo objeto a traves de distintos puntos de vista y momentos temporales, lo que ayuda a preservar la identidad del objeto cuando la camara se mueve, los objetos interactuan o una vista queda ocluida.

El modelo se construye sobre el sistema base MiniMax H3 como adaptador especifico de control y, en su version actual, acepta como condicionamiento un video de normales de superficie junto al primer fotograma, un prompt de texto y la informacion de instancias correspondiente. El checkpoint publicado es el adaptador Normal-control de 56.000 pasos, con un tamano de repositorio de 9,2 GB, y esta pensado para ejecutarse junto al modelo base MiniMax H3 y la implementacion de Object Anchor, no como un modelo autonomo.

Su relevancia actual radica en que aborda un problema abierto en la generacion de video: la coherencia de instancia y la consistencia 3D entre vistas, un requisito previo para aplicar generacion de video en pipelines de renderizado, edicion y sintesis de escenas controladas. El proyecto se distribuye con un articulo en arXiv (2612.14777), un repositorio de codigo, un dataset (HyperScene) y una demo publica, y tiene anunciados futuros adaptadores de control por BBox, semantico y low-poly que aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de video (adaptador sobre MiniMax H3) con codificacion posicional relativa modificada para correspondencias de instancia |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Object Anchor se plantea como un adaptador que modifica la codificacion posicional relativa de la atencion del Transformer de video de MiniMax H3 para que la atencion pueda apoyarse en correspondencias entre vistas y entre instantes temporales determinadas por la identidad de instancia de los objetos en la escena 3D. El flujo parte de una escena con poses de camara e identidades de objeto conocidas, que establecen que observaciones pertenecen al mismo objeto 3D aunque su posicion en la imagen cambie; esa relacion se propaga al calculo de atencion. La version publicada corresponde al adaptador de control por normales de superficie, condicionado por un video de normales junto con el primer fotograma, el prompt de texto y la correspondencia de instancias.

El entrenamiento se apoya en el dataset HyperScene, que empareja apariencia renderizada con controles geometricos y anotaciones de instancia, e incluye escenas estaticas, objetos en movimiento y trayectorias de camara mas largas. El checkpoint publicado es un adaptador Normal-control de 56.000 pasos. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Generacion de video image-to-video condicionada por un primer fotograma y un prompt de texto.
- Control geometrico mediante video de normales de superficie.
- Control a nivel de instancia mediante correspondencias 3D que mantienen la identidad del objeto a traves de camaras, tiempo y oclusiones.
- Coherencia entre vistas para objetos que interactuan, se mueven o cambian de posicion en la imagen.
- Soporte para escenas estaticas, objetos en movimiento y trayectorias de camara largas durante el entrenamiento.
- Capacidad de adaptador bajo MiniMax H3, no de modelo autonomo.
- Otros modos de control (BBox, semantico, low-poly) anunciados pero no publicados en el momento de esta ficha.
- Soporte multilingue: solo ingles en las etiquetas del modelo; no se documenta soporte de otros idiomas.

## Casos de uso

- Renderizado de video con consistencia de instancia: usar el adaptador para generar secuencias donde un objeto concreto mantenga su identidad al cambiar de punto de vista, aprovechando las correspondencias 3D de instancia en la atencion.
- Edicion y sustitucion de objetos en escenas 3D: condicionar la generacion con el video de normales de superficie para que la geometria de control se respete mientras el modelo rellena apariencia.
- Prototipado de planos para previsualizacion cinematografica: generar tomas de camara largas y movimientos de personajes y objetos con control geometrico y prompt en ingles.
- Investigacion en generacion de video controlable: usar el adaptador Normal-control como linea base reproducible para comparar tecnicas de condicionamiento geometrico e identidad de instancia.
- Sintesis de datos para vision 3D: generar pares video-apariencia y video-normales alineados con identidad de instancia para entrenar o evaluar modelos de correspondencia.
- Escenas con interaccion y oclusion: generar planos donde un objeto pasa detras de otro o es manipulado, apoyandose en las correspondencias de instancia para no perder su identidad.
- Demostraciones e investigacion en el espacio de Hugging Face: explorar los ejemplos servidos en la demo publica antes de descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor documenta pruebas de inferencia completa (full-step), decodificacion y revision visual sobre dos GPU A800 de 80 GB.
- VRAM estimada para inferencia en configuracion documentada: mas de 80 GB distribuidos en dos A800 de 80 GB; no disponible para cuantizaciones inferiores.
- GPU recomendadas segun la documentacion: dos A800 de 80 GB; no se documentan alternativas como H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: entorno de inferencia de Object Anchor con el modelo base MiniMax H3; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: descargar los pesos no activa la generacion en el espacio alojado; la demo actual solo sirve exploracion de ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Control 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Object Anchor (Normal-control) | no disponible | no disponible | Normales de superficie, correspondencias de instancia | no disponible | Pesos safetensors y demo en HF |
| MiniMax H3 (modelo base) | no disponible | no disponible | Condicionado por primer fotograma y prompt | no disponible | Requerido como base |
| Alternativas de video image-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar Object Anchor con otros modelos de generacion de video controlable mas alla del propio MiniMax H3 sobre el que se construye.

## Limitaciones y advertencias

- El checkpoint publicado es un adaptador, no un modelo autonomo: sin MiniMax H3 y la implementacion de Object Anchor no puede ejecutarse.
- Solo se libera el modo de control por normales de superficie; los modos BBox, semantico y low-poly estan anunciados pero no publicados.
- Requiere, ademas del primer fotograma y el prompt, un video de normales y las correspondencias de instancia que describan la misma escena y movimiento; no hay un flujo de inferencia documentado sin esa informacion.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial de los pesos ni del modelo base.
- El idioma documentado es solo ingles; no se garantiza el comportamiento en otros idiomas.
- No se han publicado benchmarks ni metricas cuantitativas de rendimiento o fidelidad.
- La demo alojada no permite generar con GPU: descargar los pesos no habilita la generacion en el espacio de Hugging Face.
- Los costes de hardware documentados (dos A800 de 80 GB) excluyen el despliegue en GPU de consumo.
- Riesgo de alucinacion, sesgos y precisión geometrica: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GenuX-Tech/object-anchor
- Dataset HyperScene: https://huggingface.co/datasets/GenuX-Tech/hyperscene
- Article en arXiv: https://arxiv.org/abs/2612.14777
- Codigo en GitHub: https://github.com/GenuX-Tech/ObjectAnchor
- Pagina del proyecto: https://genuxtech.com/research/object-anchor/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/GenuX-Tech/object-anchor
- Pesos Normal-control: https://huggingface.co/GenuX-Tech/object-anchor/tree/main/normal
