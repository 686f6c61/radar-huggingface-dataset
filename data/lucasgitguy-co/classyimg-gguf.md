# Lucasgitguy-co/ClassyImg-GGUF

## Resumen

ClassyImg-GGUF es la distribucion en formato GGUF de ClassyImg, un modelo de clasificacion de imagenes zero-shot construido sobre la arquitectura SigLIP y desarrollado por el usuario Lucasgitguy-co. El modelo resuelve el problema de clasificar imagenes en categorias arbitrarias definidas en tiempo de inferencia mediante etiquetas textuales, sin necesidad de reentrenar el clasificador para cada conjunto de clases. Se entrenó sobre el dataset CIFAR-100 (uoft-cs/cifar100).

Este repositorio no contiene un modelo completo, sino un adaptador pequeno en formato GGUF que se aplica sobre un modelo base fijado en `adapter.json` mediante el script `adapter_runtime.py`. Es relevante porque demuestra un patron de distribucion de adaptadores ligeros en GGUF para arquitecturas SigLIP, aunque con una salvedad importante: llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente, por lo que el GGUF solo es util a traves del runtime propio del proyecto. El repositorio tiene 65 descargas y 0 likes, y los parametros totales no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (adaptador sobre modelo base) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | GGUF (adaptador; el repo contiene 1 tensor en 1 archivo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador) y MLX en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP, un codificador vision-lenguaje que permite clasificacion zero-shot mediante la comparacion de embeddings de imagen con embeddings de etiquetas textuales. El repositorio GGUF contiene unicamente el adaptador entrenado, no los pesos completos del modelo base. Segun la model card, el unico tensor del repositorio es identico valor por valor al checkpoint original de ClassyImg en el commit `2fac160`, por lo que los resultados del modelo original aplican sin cambios.

El entrenamiento se realizo sobre el dataset CIFAR-100. La model card remite a los directorios `calibration/` y `training/` del repositorio de codigo para detalles sobre calibracion y proceso de entrenamiento, y menciona la herramienta lvw-calibrate. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Clasificacion de imagenes zero-shot: permite definir las clases en tiempo de inferencia mediante etiquetas textuales (por ejemplo, `["invoice", "photo of a dog", "map"]`).
- Clasificacion de imagenes con etiquetas arbitrarias sin reentrenamiento.
- Inferencia mediante el runtime propio `adapter_runtime.py`, que aplica el adaptador GGUF sobre el modelo base.
- Compatibilidad con el ecosistema Hugging Face para descarga de pesos.
- No se dispone de informacion sobre tool calling, capacidades de agentes, razonamiento multi-paso ni soporte multilingue.
- No se dispone de informacion sobre modos especiales (thinking, vision adicional, audio).

## Casos de uso

- Clasificacion de documentos en pipelines de gestion documental: el modelo puede etiquetar imagenes como facturas, mapas o fotografias usando etiquetas textuales definidas por el desarrollador, sin entrenar un clasificador especifico.
- Filtrado y moderacion de contenido visual: permite definir categorias arbitrarias en tiempo de inferencia para clasificar imagenes entrantes antes de almacenarlas o publicarlas.
- Organizacion automatica de bibliotecas de imagenes: clasificacion zero-shot de fotografias en categorias definidas por el usuario, util en herramientas de gestion de activos digitales.
- Prototipado rapido de clasificadores: al no requerir reentrenamiento, permite validar esquemas de etiquetas en fase de experimentacion antes de invertir en un clasificador supervisado.
- Clasificacion en entornos con recursos limitados: el adaptador GGUF es pequeno (1 tensor), lo que facilita su distribucion y despliegue junto al modelo base.
- Investigacion en vision-lenguaje: util como referencia para estudiar adaptadores ligeros sobre SigLIP y comparar con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados del modelo original ClassyImg aplican sin cambios a esta copia GGUF, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio contiene solo un adaptador (1 tensor), por lo que el consumo real dependera del modelo base SigLIP que se cargue.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: el modelo NO puede ejecutarse directamente con llama.cpp ni mlx-lm. Requiere clonar el repositorio de codigo y usar `adapter_runtime.py` con las dependencias `mlx`, `torch`, `transformers`, `pillow` y `gguf`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClassyImg-GGUF | SigLIP (adaptador) | no aplica | MIT | Hugging Face, 65 descargas |
| ClassyImg (original) | SigLIP | no aplica | MIT | Hugging Face |
| ClassyImg-MLX | SigLIP (adaptador MLX) | no aplica | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de clasificacion zero-shot en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo un adaptador, no un modelo completo; el modelo base debe descargarse por separado.
- llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente; se requiere el runtime propio `adapter_runtime.py`.
- El recuento de parametros no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base SigLIP subyacente.
- El modelo tiene muy poca adopcion (65 descargas, 0 likes), lo que limita la evidencia de uso en produccion.
- No hay datos de benchmarks publicados en la informacion disponible para validar el rendimiento de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Version MLX: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Codigo y scripts de entrenamiento: https://github.com/Gitguy268/classyimg
- Scripts de verificacion: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
