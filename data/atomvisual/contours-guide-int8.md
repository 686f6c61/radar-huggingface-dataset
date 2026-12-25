# atomvisual/contours-guide-int8

## Resumen

`atomvisual/contours-guide-int8` es una version cuantizada a int8 del modelo de difusion ControlNet `Z-Image-Turbo-Fun-Controlnet-Union-2.1`, desarrollado por alibaba-pai. Se trata de un adaptador ControlNet de proposito general ("Union") que guia la generacion de imagenes de Z-Image-Turbo a partir de mapas de contorno y otras condiciones de control, con un regimen de inferencia optimizado a 8 pasos. El autor de la cuantizacion, atomvisual, reduce el fichero original de 6,7 GB a 3,4 GB fusionando las matrices q, k y v y almacenando los pesos 2D de los bloques de control en int8.

La relevancia practica de esta ficha es acotada: es una publicacion de un tercero, sin descargas ni likes en el momento de la consulta, y con una advertencia explicita de que el nodo `ModelPatchLoader` de ComfyUI no lee el fichero tal cual. Resulta util para quien quiera ejecutar ControlNet de Z-Image-Turbo con menor huella de memoria, pero exige verificar la compatibilidad del cargador antes de integrarlo en un pipeline.

No hay informacion disponible sobre arquitectura interna detallada, parametros, idiomas ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador ControlNet sobre un modelo de difusion Z-Image-Turbo; detalles no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica contexto de texto) |
| Tipos de cuantizacion | int8 (formato `int8_tensorwise` de ComfyUI, escala por fila, rotacion de grupo de 256) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico, 3,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de una copia cuantizada de `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors`, de la revision `5155fc56d17821007d6f62ac192c09e0f0e72016` del repositorio `alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1`. El modelo base es un adaptador ControlNet de tipo "Union", es decir, disenado para aceptar varias modalidades de condicion de control, y esta ajustado para inferencia en 8 pasos.

Las modificaciones aplicadas por atomvisual son de cuantizacion, sin reentrenamiento: fusion de las matrices q, k y v, y almacenamiento en int8 de los pesos 2D de los bloques de control con escala por fila (`int8_tensorwise`) y rotacion de grupo de 256. La reduccion de tamano va de 6,7 GB a 3,4 GB. No se dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de imagenes condicionada por mapas de contorno mediante ControlNet de tipo Union.
- Inferencia en regimen de pocos pasos (8 pasos), segun la denominacion del modelo base.
- Soporte de multiples condiciones de control al tratarse de un adaptador Union (el detalle de las modalidades concretas no esta documentado en la informacion disponible).
- No hay informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de difusion, no un modelo de lenguaje.
- No se documentan modos especiales (thinking, vision, audio) en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes a partir de bocetos de contorno: el adaptador ControlNet permite condicionar la salida a un mapa de bordes, de modo que el resultado respete la estructura del dibujo de entrada, con la ventaja de ejecutarse en 8 pasos.
- Prototipado de pipelines de imagen en ComfyUI: util para pruebas de menor consumo de memoria (3,4 GB frente a 6,7 GB), siempre que se use un cargador compatible, ya que `ModelPatchLoader` no lee el fichero tal cual.
- Despliegue en entornos con VRAM limitada: la cuantizacion int8 reduce la huella del adaptador, lo que facilita cargar ControlNet junto al modelo de difusion base en GPUs de gama media.
- Edicion guiada de imagenes por contorno: aplicar el control sobre una imagen existente para reestilizar o recomponer manteniendo la silueta.
- Experimentacion en investigacion sobre cuantizacion de adaptadores ControlNet: el fichero sirve como caso de estudio de fusion q/k/v y cuantizacion int8 con rotacion de grupo, sin reentrenamiento.
- Integracion en flujos de generacion por lotes: al reducir el peso del adaptador, es viable mantenerlo cargado en memoria junto a otros componentes del pipeline durante sesiones de generacion repetida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero de pesos ocupa 3,4 GB en disco; la VRAM necesaria para inferencia depende del modelo de difusion base y del resto del pipeline, datos no disponibles.
- La cuantizacion int8 reduce la memoria frente al original de 6,7 GB, pero no se especifican cifras de VRAM pico.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; solo se confirma que el formato es `int8_tensorwise` de ComfyUI.
- Opciones de despliegue: ComfyUI con un cargador compatible; el nodo `ModelPatchLoader` estandar no lee el fichero tal cual. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles; el modelo base esta ajustado a 8 pasos, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atomvisual/contours-guide-int8 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1 (original) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores ControlNet Union | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el fichero original del que deriva: mismo modelo base, misma licencia Apache 2.0, y una reduccion de tamano de 6,7 GB a 3,4 GB mediante cuantizacion int8 y fusion de q, k y v. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El nodo `ModelPatchLoader` de ComfyUI no lee este fichero tal cual; es necesario un cargador compatible con el formato `int8_tensorwise` o convertir los pesos.
- La cuantizacion int8 puede introducir degradacion en la calidad de generacion respecto al original; no se aportan metricas que la cuantifiquen.
- Es una publicacion de un tercero (atomvisual) sin descargas ni likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas ni limitaciones de contexto, al no ser un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero `LICENSE` del repositorio.
- El SHA-256 del fichero es `fc91ab94cf90cf0cee88deb9e2cadd0b09a4be03c4935c3dca3dbe35965dd516`; conviene verificarlo tras la descarga.
- No se documenta el proceso de cuantizacion mas alla de la fusion q/k/v y la rotacion de grupo de 256; la reproducibilidad del pipeline no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atomvisual/contours-guide-int8
- Modelo base: https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1
- Revision del modelo base citada: 5155fc56d17821007d6f62ac192c09e0f0e72016
