# lorenzotumini/iris-lite-quality

## Resumen

Iris Lite Quality v1 es una conversión cuantizada a INT8 del modelo de generación de imágenes FLUX.2 Klein 4B de Black Forest Labs, publicada por el desarrollador independiente lorenzotumini. El paquete incluye el transformer, el codificador de texto Qwen3, el tokenizer y el VAE en un total de 6,87 GiB, con todos los pesos necesarios para inferencia local. Está pensado para ejecutarse con el runtime propio Iris Lite, un cargador compacto de Safetensors que entiende las proyecciones empaquetadas del modelo.

El modelo resuelve el problema de ejecutar un modelo de difusión de última generación (texto-a-imagen e imagen-a-imagen) en hardware muy limitado: en una GeForce MX330 bajo WSL, una generación de 512×512 en cuatro pasos alcanzó un pico de 4,50 GiB de RSS de proceso. La cuantización afecta a la tabla de tokens, 189 proyecciones del encoder Qwen3 y 100 proyecciones del transformer, que pasan a pesos INT8 simétricos con una escala FP32 por fila; el resto de pesos conservan su precisión original.

Es relevante porque demuestra que un modelo de ~3,88 mil millones de parámetros puede caber y ejecutarse en GPUs de portátil de gama baja, a costa de perder compatibilidad con los cargadores estándar (Diffusers y GGUF no interpretan las proyecciones empaquetadas) y de requerir el runtime específico Iris Lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión FLUX.2 Klein 4B (transformer + encoder de texto Qwen3 + VAE) |
| Parametros totales | 3.876.496.897 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el encoder de texto usa las primeras 27 capas de Qwen3) |
| Tipos de cuantizacion | INT8 simétrico (una escala FP32 por fila) en tabla de tokens, 189 proyecciones del encoder y 100 proyecciones del transformer; resto en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cargador compacto de Iris Lite; incompatible con Diffusers y GGUF estándar) |

## Arquitectura y entrenamiento

Se trata de una conversión cuantizada de FLUX.2 Klein 4B (revisión e7b7dc2 de black-forest-labs/FLUX.2-klein-4B), un modelo de difusión destilado para generación y edición de imágenes. La arquitectura combina un transformer de difusión, un codificador de texto Qwen3 (solo las primeras 27 capas, repackeadas por Iris Lite) y un VAE. El tokenizer y el VAE no se modifican respecto al original.

Las innovaciones técnicas de esta conversión son de empaquetado y cuantización: la tabla de tokens, 189 proyecciones del encoder y 100 proyecciones del transformer usan pesos INT8 simétricos con una escala FP32 por fila, mientras que el resto de pesos retenidos mantienen su precisión de origen. La ruta híbrida CUDA emplea activaciones FP32 para Qwen3, y las proyecciones del transformer pueden usar aritmética INT8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de una descripción textual.
- Edición de imágenes imagen-a-imagen: se aporta una imagen de entrada y se describe el cambio deseado en el prompt.
- Generación rápida: se recomiendan 4 pasos para imágenes terminadas y 2 pasos para vistas previas aproximadas.
- Control de semilla para reproducibilidad (aunque la cuantización puede alterar composición y detalles finos con la misma semilla).
- Decodificación acelerada opcional mediante TAEF2; también se puede forzar el VAE original con `--decoder original`.
- Ejecución local en Linux o WSL, con ruta de offload híbrido CUDA para GPUs NVIDIA antiguas.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio.

## Casos de uso

- Generación de ilustraciones para prototipado de producto: con 4 pasos y 512×512 se obtienen imágenes de calidad presentable en una GPU de portátil, suficiente para maquetas y validación temprana de conceptos.
- Edición iterativa de imágenes en local: el modo imagen-a-imagen permite modificar una imagen existente describiendo el cambio, útil para retoques rápidos sin subir material a servicios en la nube.
- Privacidad de datos visuales: al ejecutarse íntegramente en local con un pico de 4,50 GiB de RSS, es adecuado para flujos donde las imágenes no pueden salir de la máquina del usuario.
- Educación y experimentación con modelos de difusión: el paquete incluye transformer, encoder, tokenizer y VAE, lo que permite estudiar el pipeline completo y el efecto de la cuantización INT8 en la calidad de salida.
- Generación de vistas previas rápidas en pipelines de diseño: con 2 pasos se obtienen borradores aproximados que permiten descartar prompts antes de lanzar la generación de 4 pasos.
- Despliegue en entornos con hardware restringido: verificado en una GeForce MX330 bajo WSL, encaja en equipos donde otros modelos de difusión de 4B no cabrían sin cuantización agresiva.
- Creación de assets para prototipos de interfaces o videojuegos: generación de sprites, fondos o conceptos a partir de texto con control de semilla para mantener consistencia entre iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento publicado es de memoria: en una GeForce MX330 bajo WSL, la prueba de cuatro pasos a 512×512 con un prompt nuevo alcanzó un pico de 4,50 GiB de RSS de proceso, excluyendo el sistema operativo y otras aplicaciones. La velocidad y el consumo de memoria dependen del backend, la resolución, el prompt y la caché de ficheros disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico medido de 4,50 GiB de RSS de proceso en una prueba de 512×512 a 4 pasos; el repo ocupa 7,4 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; la prueba de referencia se hizo en una GeForce MX330 (GPU de portátil de gama baja). Para GPUs NVIDIA antiguas se indica la ruta `make cuda-offload`.
- Cabe en GPU de consumo: sí, al menos en una GeForce MX330 de portátil según la medición publicada.
- Opciones de despliegue: runtime Iris Lite (cargador compacto de Safetensors); se requiere Linux o WSL con Git, Make, compilador de C, OpenBLAS y la CLI de Hugging Face. Diffusers y GGUF estándar no son compatibles con las proyecciones empaquetadas.
- Latencia y throughput: no disponibles; dependen del backend, resolución, prompt y caché de ficheros.
- Requisito de memoria: mantener activado el memory mapping.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Lite Quality v1 | 3.876.496.897 | no disponible | 4,50 GiB RSS pico en MX330 (512×512, 4 pasos) | Apache 2.0 | Hugging Face, runtime Iris Lite |
| FLUX.2 Klein 4B (original) | ~4B (según nombre del modelo) | no disponible | no disponible en la información | no disponible en la información | Hugging Face, Diffusers |
| Alternativas de difusión de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base FLUX.2 Klein 4B es la más relevante: Iris Lite Quality v1 es una conversión cuantizada del mismo, con pesos INT8 en partes del encoder y del transformer, y requiere un runtime distinto. No se dispone de datos de benchmarks para comparar calidad de salida entre ambos.

## Limitaciones y advertencias

- La cuantización puede cambiar la composición y los detalles finos de las imágenes incluso con la misma semilla; hay que revisar texto, caras y geometría de objetos antes de usar una imagen.
- Al cambiar de encoder es necesario regenerar las embeddings en caché.
- Incompatibilidad con cargadores estándar: Diffusers y GGUF no entienden las proyecciones empaquetadas; es obligatorio usar el cargador de Iris Lite.
- Requisitos de entorno estrictos: Linux o WSL con Git, Make, compilador de C, OpenBLAS y la CLI de Hugging Face.
- El rendimiento (velocidad y memoria) varía según backend, resolución, prompt y caché de ficheros; el dato de 4,50 GiB corresponde a una única configuración.
- No se documentan sesgos conocidos ni idiomas soportados; para usos previstos y limitaciones del modelo original se remite a la model card de FLUX.2 Klein 4B.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es de Black Forest Labs y esta conversión es independiente; conviene revisar también las condiciones del modelo original.
- Uso de TAEF2 para decodificación más rápida requiere una instalación aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lorenzotumini/iris-lite-quality
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Revisión del modelo base usada: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/e7b7dc27f91deacad38e78976d1f2b499d76a294
- Repositorio Iris Lite: https://github.com/lorenzotumini/iris-lite
- Receta de calidad (checksums y build local): https://github.com/lorenzotumini/iris-lite/blob/main/docs/quality.md
- Offload híbrido CUDA: https://github.com/lorenzotumini/iris-lite#cuda-hybrid-offload
- Selección de decodificador FLUX.2: https://github.com/lorenzotumini/iris-lite#flux2-decoder-selection
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
