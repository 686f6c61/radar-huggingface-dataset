# Lucasgitguy-co/ClassyImg-GGUF

## Resumen

ClassyImg-GGUF es la distribucion en formato GGUF de ClassyImg, un adaptador de clasificacion de imagenes zero-shot construido sobre una arquitectura SigLIP. Lo desarrolla el autor independiente Lucasgitguy-co (Gitguy268) y se publica bajo licencia MIT. El modelo resuelve la tarea de clasificar imagenes contra etiquetas arbitrarias definidas en el momento de la inferencia, sin necesidad de reentrenar el clasificador para cada nuevo conjunto de clases.

La particularidad de esta publicacion es que no contiene los pesos completos de un modelo SigLIP, sino un adaptador pequeno entrenado que se aplica sobre un modelo base fijado y referenciado en el fichero `adapter.json`. El recuento de parametros reportado en safetensors es de 768, lo que corresponde al adaptador y no al modelo base. Segun la model card, ni llama.cpp ni mlx-lm pueden ejecutar esta arquitectura directamente: hace falta el script `adapter_runtime.py` que acompana al repositorio para cargar el adaptador y aplicarlo al modelo base.

Es relevante ahora porque ejemplifica una tendencia de publicacion de adaptadores ligeros en formatos de cuantizacion (GGUF, MLX) para tareas de vision, aunque con un caveat importante: el formato GGUF aqui es un contenedor del adaptador, no un modelo autonomo ejecutable por el ecosistema estandar de llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (adaptador entrenado sobre modelo base SigLIP) |
| Parametros totales | 768 (adaptador; el modelo base no se especifica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); existe tambien version MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, MLX, safetensors (repo original) |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP, una familia de modelos de vision-lenguaje que emplea una funcion de perdida sigmoide en lugar de softmax contrastivo para alinear imagenes y texto. Sobre esa base se entrena un adaptador pequeno (768 parametros reportados) que ajusta el comportamiento del modelo base para la tarea de clasificacion de imagenes zero-shot. El modelo base exacto esta fijado en el fichero `adapter.json` del repositorio, aunque su identificador no se detalla en la informacion disponible.

La model card remite a la carpeta `training/` del repositorio de GitHub para la descripcion del proceso de entrenamiento y a `calibration/README.md` para los detalles de calibracion, que varian segun el repositorio. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema de adaptador aplicado en tiempo de ejecucion mediante `adapter_runtime.py`.

## Capacidades

- Clasificacion de imagenes zero-shot: permite definir etiquetas arbitrarias en tiempo de inferencia sin reentrenamiento.
- Clasificacion de imagenes supervisada (tag `image-classification` en el repositorio).
- Integracion con el pipeline `zero-shot-image-classification` de Hugging Face.
- Soporte de formato GGUF para distribucion del adaptador (requiere runtime propio, no compatible con llama.cpp estandar).
- Version alternativa en formato MLX para entornos Apple Silicon.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Moderacion de contenido visual: el modelo puede clasificar imagenes entrantes contra un conjunto de etiquetas de politica (por ejemplo, "contenido seguro", "violencia", "desnudo") definidas en tiempo de inferencia, lo que permite ajustar las categorias sin reentrenar el clasificador.
- Etiquetado automatico de catalogos de producto: en un e-commerce, clasificar imagenes de producto contra categorias de catalogo definidas dinamicamente, aprovechando la naturaleza zero-shot para anadir nuevas categorias sin reentrenamiento.
- Organizacion de bibliotecas de imagenes personales o corporativas: clasificar lotes de imagenes contra etiquetas definidas por el usuario para facilitar busqueda y archivado.
- Filtrado previo en pipelines de datos: descartar o etiquetar imagenes en un proceso de curation de datasets de vision antes de un entrenamiento posterior.
- Clasificacion en el borde con MLX: en entornos Apple Silicon, desplegar la version MLX del adaptador para clasificacion local de imagenes sin dependencia de servicios en la nube.
- Prototipado rapido de clasificadores: usar el adaptador como punto de partida para evaluar si la clasificacion zero-shot cubre las necesidades antes de invertir en un modelo supervisado a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador es minimo (768 parametros), pero el modelo base SigLIP debe cargarse en memoria y su tamano no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base SigLIP referenciado en `adapter.json`.
- Opciones de despliegue: `adapter_runtime.py` incluido en el repositorio; llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente segun la model card. Para la version MLX se requiere el entorno mlx-lm con el runtime del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassyImg-GGUF | 768 (adaptador) | no aplica | Clasificacion zero-shot | MIT | Hugging Face (0 descargas) |
| CLIP (OpenAI) | ~150M (ViT-B/32) | no aplica | Clasificacion zero-shot | MIT | Hugging Face, ampliamente usado |
| SigLIP (Google) | ~200-900M segun variante | no aplica | Clasificacion zero-shot | Apache 2.0 | Hugging Face |
| OpenCLIP | ~90-900M segun variante | no aplica | Clasificacion zero-shot | MIT / Apache 2.0 | Hugging Face |

La comparativa es orientativa: ClassyImg-GGUF es un adaptador sobre SigLIP, no un modelo autonomo, por lo que su rendimiento depende del modelo base y no es directamente comparable con los modelos completos de la tabla.

## Limitaciones y advertencias

- El repositorio GGUF no es ejecutable por llama.cpp ni mlx-lm de forma estandar; requiere el script `adapter_runtime.py` y el modelo base fijado en `adapter.json`.
- El recuento de 768 parametros corresponde al adaptador, no al modelo base; el tamano real en memoria depende del SigLIP subyacente.
- No hay informacion sobre sesgos del modelo base ni del adaptador.
- Riesgo de alucinacion en clasificacion: las etiquetas zero-shot pueden producir asignaciones erroneas con imagenes ambiguas o fuera de distribucion.
- No se documentan idiomas soportados; la clasificacion zero-shot depende de la tokenizacion de texto del modelo base SigLIP.
- Licencia MIT permite uso comercial, pero el modelo base puede tener su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- No hay benchmarks publicados que permitan evaluar la calidad del adaptador frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Version MLX: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/classyimg
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
