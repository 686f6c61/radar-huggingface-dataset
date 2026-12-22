# ianlebot/handpainted-single-view-qwen-edit-2511

## Resumen

`ianlebot/handpainted-single-view-qwen-edit-2511` es un LoRA de edición de imagen a imagen entrenado sobre el modelo base Qwen-Image-Edit-2511, publicado por Ian Le Bot. Su función es aplicar un acabado de textura pintada a mano (estilo "hand-painted") sobre una vista wireframe de una malla 3D, tomando como referencia de estilo una ilustración o concepto. El resultado respeta la geometría del modelo 3D por encima del boceto, de modo que puede proyectarse sobre sus coordenadas UV.

El adaptador está pensado para el flujo de trabajo de ComfyUI del propio autor (`comfyui-view-projection`) y para la producción de assets de videojuego estilizados. Se entrenó con 55 conjuntos de imágenes propios (wireframe, concepto y resultado final) a 1024x1024 usando Musubi Tuner, con modelos generados en Tripo y retocados a mano en 3DCoat en su mayoría.

Es relevante para artistas técnicos y estudios pequeños que necesitan una primera pasada de texturizado rápido sobre mallas antes de retocar a mano, reduciendo el tiempo de bloqueo inicial en pipelines de arte 3D. El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen-Image-Edit-2511 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 2,4 GB; el uso indicado es en ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo: modifica los pesos del modelo base Qwen-Image-Edit-2511 para especializarlo en una tarea concreta de edición de imagen condicionada por dos entradas. La arquitectura interna del modelo base (tipo de transformer, número de parámetros, mecanismo de atención) no se detalla en la información disponible.

El entrenamiento se realizó con Musubi Tuner sobre 55 conjuntos de imágenes propios, cada uno compuesto por wireframe, concepto y resultado final, a resolución 1024x1024. Los modelos 3D de partida se generaron con Tripo y la mayoría de las imágenes fueron editadas manualmente en 3DCoat. No se indica el número de pasos, la tasa de aprendizaje ni el rango del LoRA. El adaptador es compatible con el LoRA Qwen-Image-Lightning de 4 pasos, lo que permite inferencia acelerada.

## Capacidades

- Edición de imagen a imagen condicionada por dos imágenes: un wireframe de malla 3D y una ilustración de concepto sobre fondo plano.
- Aplicación de un estilo de textura pintada a mano sobre la vista seleccionada de la malla.
- Alineación geométrica: prioriza la silueta y estructura del wireframe frente al boceto, de forma que el resultado encaja con el modelo 3D.
- Proyección del resultado sobre las UV de la malla mediante el flujo `comfyui-view-projection` del autor.
- Funciona con el prompt `hndpnt, put the illustration onto the 3D model.` a 1024x1024.
- Compatible con el LoRA Qwen-Image-Lightning de 4 pasos.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni audio: es exclusivamente un adaptador de generación de imagen.

## Casos de uso

- Texturizado rápido de assets estilizados en producción: el LoRA genera una primera pasada de color y detalle sobre el wireframe de una malla, que el artista después retoca en 3DCoat o Substance Painter, reduciendo el tiempo de bloqueo inicial.
- Concepto a textura en pipelines de ComfyUI: integrado en el flujo `comfyui-view-projection`, permite pasar de una ilustración de concepto a una textura proyectada sobre las UV del modelo sin salir del entorno de nodos.
- Prototipado de personajes y props para juegos indie: con 55 conjuntos de entrenamiento orientados a arte estilizado, es adecuado para validar direcciones visuales antes de invertir horas de pintura manual.
- Generación de variantes de estilo: cambiando la imagen de concepto (Imagen 2) se obtienen distintas paletas y tratamientos sobre la misma malla, útil para explorar opciones de arte con el equipo.
- Previsualización de assets en motores: el resultado alineado con la geometría puede proyectarse sobre UV y aplicarse como textura de prueba en el motor para evaluar el aspecto final en contexto.
- Flujos de trabajo acelerados con Lightning: combinado con el LoRA Qwen-Image-Lightning de 4 pasos, permite iterar rápidamente sobre varias vistas o conceptos antes de fijar una dirección.
- Docencia y aprendizaje de texturizado: sirve para mostrar la relación entre wireframe, concepto y textura final en un entorno controlado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio del adaptador ocupa 2,4 GB, pero la inferencia requiere cargar además el modelo base Qwen-Image-Edit-2511, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible. Al ser un flujo de edición de imagen a 1024x1024 sobre un modelo base de edición de imagen, se espera que requiera una GPU con VRAM suficiente para el modelo base; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo principal indicado por el autor) y, presumiblemente, cualquier runtime compatible con LoRA de Qwen-Image-Edit-2511; no se confirman vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponible. El autor indica compatibilidad con Qwen-Image-Lightning de 4 pasos, lo que reduce el número de pasos de muestreo, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador depende del modelo base Qwen-Image-Edit-2511 y comparte su licencia Apache 2.0; no se han encontrado otros LoRA de texturizado hand-painted sobre el mismo base en la información disponible.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| handpainted-single-view-qwen-edit-2511 | LoRA sobre Qwen-Image-Edit-2511 | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una primera pasada, no arte final: el propio autor lo describe como un punto de partida que requiere retoque posterior.
- Solo pinta una vista de la malla; no genera texturas para el modelo completo ni vistas múltiples de forma nativa.
- Diseñado para assets de videojuego estilizados; no está pensado para resultados realistas.
- Entrenado con solo 55 conjuntos de imágenes, por lo que la generalización a estilos, materiales o geometrías muy alejados de los de entrenamiento puede ser limitada.
- La alineación con la geometría depende de que el wireframe de entrada corresponda a la vista deseada; entradas mal encuadradas o con perspectiva incorrecta degradarán el resultado.
- Riesgo de alucinación visual: el modelo puede inventar detalles de textura no presentes en el concepto, especialmente en zonas con poca información en la ilustración de referencia.
- No se especifican sesgos conocidos ni limitaciones idiomáticas porque el adaptador no procesa texto más allá del prompt fijo.
- Licencia Apache 2.0: permite uso comercial, pero el uso del modelo base Qwen-Image-Edit-2511 queda sujeto a su propia licencia, que debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- No se publican benchmarks ni requisitos de hardware, lo que dificulta estimar rendimiento y coste de despliegue antes de probarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ianlebot/handpainted-single-view-qwen-edit-2511
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Flujo ComfyUI del autor: https://github.com/ianlebot/comfyui-view-projection
- Perfil del autor: https://www.artstation.com/ianlebot
- Musubi Tuner (herramienta de entrenamiento citada): no se proporciona enlace en la información disponible.
