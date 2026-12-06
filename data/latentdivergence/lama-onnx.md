# latentdivergence/lama-onnx

## Resumen

LaMa big-lama es un modelo de inpainting de imagenes disenado para eliminar objetos o rellenar regiones enmascaradas de forma robusta a la resolucion, mediante convoluciones de Fourier. Lo desarrolla el Samsung AI Center Moscow (autores: Suvorov, Logacheva, Mashikhin, Remizova, Ashukha, Silvestrov, Kong, Goka, Park y Lempitsky) y el checkpoint big-lama es el release de referencia del proyecto original.

La ficha que nos ocupa, `latentdivergence/lama-onnx`, no es un modelo nuevo ni un reentrenamiento: es una copia byte a byte del port ONNX publicado por Carve en `Carve/LaMa-ONNX` (revision `c3c0c9e468934d62e79c329e35d82dd09ff8c444`), rehospedada por Latent Divergence para que las descargas de Latent Studio no dependan de una cuenta de terceros. El unico artefacto es `lama_fp32.onnx` (208.044.816 bytes, unos 0,2 GB), con SHA-256 `1faef5301d78db7dda502fe59966957ec4b79dd64e16f03ed96913c7a4eb68d6`.

Es relevante ahora por su uso practico: es un modelo de vision ligero, con licencia Apache 2.0, pensado para borrado de objetos y relleno de huecos en un canvas fijo de 512 x 512, y ejecutable en CPU mediante ONNX Runtime. En Latent Studio se emplea para la funcion Erase en telefonos que no disponen del build NPU de LaMa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de inpainting con convoluciones de Fourier (FourierUnit exportable), big-lama; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 512 x 512) |
| Tipos de cuantizacion | solo se distribuye fp32; no se han publicado otras cuantizaciones en este repo |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`lama_fp32.onnx`) |

## Arquitectura y entrenamiento

LaMa (Large Mask Inpainting) es una red de inpainting basada en convoluciones de Fourier, que permiten al modelo tener un campo receptivo global sin aumentar el coste computacional de forma cuadratica. El checkpoint big-lama es el release oficial del proyecto original de Samsung AI Center Moscow. La conversion a ONNX se realizo con un FourierUnit exportable, desarrollada en el repositorio `Carve-Photos/lama`.

Sobre el entrenamiento no se aporta informacion en la model card de este repo: no se indica numero de tokens ni de imagenes, composicion del dataset, ni si hubo etapas de ajuste fino posteriores al release big-lama. El checkpoint upstream no esta fijado a un commit concreto por parte del conversor. El modelo opera con entrada fija de 512 x 512 y produce salida en rango 0-255.

## Capacidades

- Inpainting de regiones enmascaradas: rellena el area indicada por una mascara a partir del contexto circundante.
- Borrado de objetos: elimina elementos de una imagen sustituyendolos por contenido sintetizado coherente con el entorno.
- Robustez a la resolucion: la arquitectura con convoluciones de Fourier esta disenada para mantener calidad con mascaras grandes.
- Inferencia en CPU: el artefacto ONNX esta pensado para ejecutarse con ONNX Runtime sin GPU.
- Integracion en pipelines de edicion: uso como paso de "Erase" dentro de Latent Studio.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para inpainting.

## Casos de uso

- Borrado de objetos en fotografia de consumo: el usuario pinta una mascara sobre un objeto no deseado y el modelo rellena la region con el fondo circundante; adecuado por su robustez a mascaras grandes y su ejecucion en CPU.
- Edicion en dispositivos moviles sin acelerador NPU: al distribuirse como ONNX fp32 y ejecutarse con ONNX Runtime, permite la funcion Erase en telefonos que no disponen del build NPU de LaMa.
- Limpieza de marcas de agua o elementos superpuestos: eliminacion de logotipos, sellos o anotaciones sobre superficies estructuradas, siempre que la mascara no cubra contenido estructurado complejo (donde puede aparecer desenfoque).
- Preprocesado para datasets de vision: retirada de objetos o personas de imagenes de entrenamiento para reducir sesgos o cumplir requisitos de privacidad antes de alimentar otros modelos.
- Restauracion basica de imagenes: relleno de huecos pequenos o danos localizados en escaneos y fotografias, con la limitacion de la resolucion fija de 512 x 512.
- Herramienta integrada en editores graficos o apps de retoque: servicio de inpainting embebido en flujos de edicion por capas, aprovechando el formato ONNX para despliegue multiplataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto es fp32 de unos 0,2 GB; en CPU el consumo de memoria es moderado y no requiere GPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeno en ONNX puede ejecutarse en GPU consumer (por ejemplo, RTX 4090) mediante ONNX Runtime con provider CUDA, aunque no es el escenario objetivo.
- Cabe en GPU consumer: si, cualquier GPU con unos pocos GB de memoria libre es suficiente; el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en Latent Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LaMa big-lama (este repo, ONNX) | Inpainting con convoluciones de Fourier | 512 x 512 fija | Apache 2.0 | ONNX en HF | Copia byte a byte del port de Carve; ejecucion en CPU |
| LaMa big-lama (original PyTorch, `advimman/lama`) | Inpainting con convoluciones de Fourier | Resolucion variable | Apache 2.0 | GitHub | Checkpoint de referencia de Samsung AI Center Moscow |
| LaMa NPU build (mencionado en la model card) | Inpainting | no disponible | no disponible | no disponible | Variante para acelerador NPU usada en Latent Studio en telefonos compatibles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada fija de 512 x 512: no acepta otras resoluciones sin reescalado previo, lo que puede degradar el resultado en imagenes de mayor tamano.
- Mascaras grandes sobre contenido estructurado pueden producir desenfoque en la region rellenada.
- Rango de salida 0-255: requiere el tratamiento de normalizacion adecuado en el pipeline.
- No es un modelo generativo de texto ni multimodal: no debe emplearse para tareas de lenguaje, codigo o razonamiento.
- Es una copia rehospedada: Latent Divergence no creo, entreno ni convirtio el modelo; cualquier problema de calidad es atribuible al checkpoint original y al port ONNX de Carve.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero obliga a conservar LICENSE y NOTICE y a declarar cambios (en este caso no hay cambios, es copia byte a byte).
- No se documentan sesgos especificos del modelo en la informacion disponible; como modelo de inpainting, puede reflejar los sesgos de su dataset de entrenamiento original, no detallado aqui.
- Riesgo de alucinacion visual: el contenido sintetizado en la region enmascarada puede no corresponder con la escena real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/lama-onnx
- Repo origen del port ONNX: https://huggingface.co/Carve/LaMa-ONNX
- Codigo del port ONNX: https://github.com/Carve-Photos/lama
- Repositorio original de LaMa: https://github.com/advimman/lama
