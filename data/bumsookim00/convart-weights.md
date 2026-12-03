# BumsooKim00/ConvArt-weights

## Resumen

ConvArt-weights es el repositorio de pesos asociado a ConvArt, un trabajo presentado en SIGGRAPH Asia 2026 Technical Communications por Bumsoo Kim y Sanghyun Seo. No se trata de un modelo entrenado desde cero, sino de una copia podada y convertida a fp16 del checkpoint Zero123-XL desarrollado por el Columbia Computer Vision Lab. El objetivo del repositorio es puramente operativo: permitir que la demo alojada en Hugging Face Spaces cargue aproximadamente 2 GB en el arranque en lugar de descargar 15 GB desde el host original en cada reconstruccion.

El modelo subyacente, Zero123-XL, es un modelo de difusion de image-to-image que genera vistas noveles de un objeto a partir de una unica imagen de entrada y un angulo de camara relativo. ConvArt lo utiliza como base generativa sobre la que ajusta, en tiempo de inferencia, un adaptador LoRA de pares que se descarta tras su uso, de modo que el repositorio no contiene ningun LoRA entrenado.

La relevancia de esta ficha es acotada: el repositorio es un espejo de conveniencia con licencia restringida a investigacion, sin garantias de licencia propia, y su interes principal reside en documentar el checkpoint Zero123-XL podado y el flujo de trabajo del paper ConvArt, no en ofrecer un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (image-to-image), basada en Zero123-XL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 en almacenamiento; muestreo en fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | zero123-xl-upstream-terms (uso solo de investigacion segun la model card) |
| Formato de pesos | checkpoint `.ckpt` (`zero123-xl-fp16.ckpt`, ~2 GB) |

## Arquitectura y entrenamiento

El checkpoint es una reduccion mecanica de Zero123-XL: se pliegan los pesos EMA en los parametros, se eliminan el optimizador y el estado de entrenamiento, y los tensores se convierten a fp16. No se ha entrenado, afinado ni modificado nada mas alla de esa reduccion; el muestreo sigue ejecutandose en fp32. Zero123-XL es un modelo de difusion condicionado por imagen y por angulo de camara, derivado de la linea de trabajo Zero-1-to-3, entrenado sobre renderizados de Objaverse-XL (ODC-By 1.0, con objetos individuales bajo sus propias licencias Creative Commons).

ConvArt anade una capa de adaptacion en inferencia: ajusta un pequeno adaptador LoRA especifico por par de imagenes y lo descarta despues, sin persistirlo en el repositorio. El paper se titula "Convention-Aware Creative Synthesis via Diffusion for Design Domains" y se publica en SIGGRAPH Asia 2026 Technical Communications (articulo 52). No se dispone de mas detalles sobre la composicion exacta del dataset, el numero de tokens de entrenamiento ni las innovaciones tecnicas del metodo ConvArt en la informacion proporcionada.

## Capacidades

- Generacion de vistas noveles de objetos 3D a partir de una unica imagen y un angulo de camara relativo (image-to-image).
- Sintesis creativa orientada a dominios de diseno mediante el ajuste LoRA por par en tiempo de inferencia.
- Integracion con el pipeline `image-to-image` de Hugging Face.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de generacion de texto, codigo o matematicas.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la generacion de vistas.

## Casos de uso

- Investigacion en generacion de vistas noveles: usar el checkpoint como base para reproducir los experimentos de Zero-1-to-3 y comparar metodos de sintesis de vistas.
- Reproduccion del paper ConvArt: cargar el checkpoint podado junto con el codigo del repositorio para ejecutar la demo y validar los resultados de SIGGRAPH Asia 2026.
- Prototipado de pipelines de diseno 3D: generar vistas de un objeto desde angulos arbitrarios para alimentar herramientas de modelado o renderizado.
- Demo interactiva en Spaces: desplegar la demo oficial aprovechando la carga reducida de 2 GB en el arranque.
- Evaluacion de tecnicas de adaptacion en inferencia: estudiar el ajuste LoRA por par y su descarte como estrategia de personalizacion sin reentrenamiento.
- Docencia y experimentacion con difusion condicionada por camara: usar el checkpoint como ejemplo didactico de modelos de difusion para vision 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el checkpoint ocupa ~2 GB en fp16 y el muestreo se ejecuta en fp32, por lo que se requiere memoria adicional para activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamano del checkpoint (~2 GB) sugiere que podria caber en GPUs consumer con memoria suficiente, pero no hay datos oficiales.
- Opciones de despliegue: Hugging Face Spaces (demo oficial), pipeline `image-to-image` de Hugging Face, y el codigo del repositorio ConvArt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvArt-weights (este repo) | no disponible | no aplica | no disponible | zero123-xl-upstream-terms (investigacion) | Hugging Face, espejo |
| Zero123-XL (original) | no disponible | no aplica | no disponible | solo investigacion (segun model card) | Host oficial de Columbia |
| Zero-1-to-3 | no disponible | no aplica | no disponible | MIT (codigo); pesos con restricciones | GitHub de cvlab-columbia |

No se dispone de datos de rendimiento ni de parametros para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia ambigua y restrictiva: el autor declara explicitamente que no concede licencia propia y que el archivo debe tratarse como material de uso exclusivamente investigador, no como MIT.
- El checkpoint original no esta incluido en el repositorio `cvlab/zero123-weights`, por lo que la etiqueta MIT de ese repositorio no cubre este archivo.
- El espejo puede retirarse si los autores de Zero123 lo solicitan; para certeza juridica, obtener el checkpoint desde su ubicacion oficial.
- Riesgo de sesgos y alucinaciones visuales derivado del entrenamiento sobre Objaverse-XL, con objetos bajo licencias Creative Commons heterogeneas.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- El LoRA por par se ajusta y descarta en inferencia; no hay adaptadores persistidos en el repositorio.
- Uso comercial no recomendado ni autorizado segun los terminos indicados.

## Enlaces

- Hugging Face: https://huggingface.co/BumsooKim00/ConvArt-weights
- Pagina del proyecto: https://bumsookim00.com/ConvArt/
- Paper (DOI): https://doi.org/10.1145/3829339.3847844
- Codigo: https://github.com/gh-BumsooKim/ConvArt
- Demo (Space): https://huggingface.co/spaces/BumsooKim00/ConvArt
- Checkpoint oficial Zero123-XL: https://zero123.cs.columbia.edu/assets/zero123-xl.ckpt
- Repositorio Zero-1-to-3: https://github.com/cvlab-columbia/zero123
- Repositorio de pesos Zero123: https://huggingface.co/cvlab/zero123-weights
