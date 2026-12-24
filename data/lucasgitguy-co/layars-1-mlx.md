# Lucasgitguy-co/Layars-1-MLX

## Resumen

Layars-1-MLX es la conversión al formato MLX (Apple Silicon) de Layars-1, un adaptador pequeño entrenado por Lucasgitguy-co para la descomposición de imágenes en capas RGBA. El adaptador se inyecta en el decodificador de imagen (VAE) de la pipeline Ming-Image-0.2-Design-Layer y permite separar una imagen en capas con canal alfa, una tarea útil para edición no destructiva, generación de assets y flujos de diseño por capas.

El repositorio contiene únicamente el adaptador (dos tensores en un fichero `adapter.safetensors`), no un modelo completo: se aplica mediante `adapter_runtime.py` sobre el modelo base fijado en `adapter.json`. La arquitectura resultante no es ejecutable directamente con llama.cpp ni con mlx-lm. El modelo está publicado bajo licencia MIT, con fecha de creación el 6 de diciembre de 2026 y última actualización el 22 de diciembre de 2026.

Es relevante porque demuestra un patrón de distribución ligero (adaptadores en lugar de checkpoints completos) para tareas de visión generativa en hardware Apple. No obstante, el propio autor advierte de que la validación se ha hecho sobre una convolución aislada de la misma forma, no sobre la pipeline completa, que según la model card del modelo base requiere una GPU de 80 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador entrenado sobre el decodificador (VAE) de Ming-Image-0.2-Design-Layer; conversión a MLX con convoluciones en orden channels-last |
| Parametros totales | No disponible (el repo contiene 2 tensores en 1 fichero `adapter.safetensors`; no se indica el número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) / no disponible |
| Tipos de cuantizacion | No disponible (pesos en `adapter.safetensors`; existe variante GGUF en Layars-1-GGUF) |
| Idiomas soportados | No disponibles (tarea de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); adaptador de 2 tensores, uno de ellos en eje channels-last |

## Arquitectura y entrenamiento

Layars-1-MLX no es un transformer de lenguaje sino un adaptador de imagen que se instala en el VAE de la pipeline Ming-Image-0.2-Design-Layer, en la revisión fijada en `adapter.json`. El repositorio incluye `adapter_runtime.py` con la función `install_ming_decoder(vae, "adapter.safetensors")`, que inyecta el adaptador en el decodificador del VAE de la pipeline. El modelo base está pensado para descomponer una imagen en capas RGBA, es decir, generar capas separadas con canal alfa.

La conversión a MLX mantiene los valores idénticos al checkpoint original de Layars-1 en el commit `fafaeb8`: los 2 tensores del repo son iguales valor a valor, y uno de ellos se almacena con un orden de ejes distinto (channels-last) para las convoluciones en MLX. Los scripts de entrenamiento, ajuste fino y calibración están en el repositorio de GitHub `Gitguy268/layars-1`, con la herramienta `lvw-calibrate` para calibración y la carpeta `training/` para el procedimiento de entrenamiento y fine-tuning. La model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Descomposición de imágenes en capas RGBA con canal alfa mediante el decodificador VAE adaptado.
- Pipeline de image-to-image: entrada una imagen, salida un conjunto de capas separadas.
- Integración con la pipeline Ming-Image-0.2-Design-Layer mediante la función `install_ming_decoder`.
- Compatibilidad con el ecosistema MLX de Apple (Apple Silicon).
- El adaptador se puede aplicar de forma selectiva sobre una convolución concreta del VAE.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo: es un componente de visión.

## Casos de uso

- Edición no destructiva en flujos de diseño: separar una ilustración o un mockup en capas RGBA permite recolorear, mover o eliminar elementos sin volver a generar la imagen completa. El adaptador actúa sobre el VAE de Ming-Image-0.2-Design-Layer y produce capas con alfa directamente.
- Preparación de assets para interfaces: a partir de una captura o composición se obtienen capas independientes (fondo, iconos, texto) reutilizables en Protopie, Figma o pipelines de build.
- Descomposición de láminas de sprites o ilustraciones en 2D: útil en videojuegos para separar personajes, fondos y efectos en capas para animación esquelética o variaciones de color.
- Automatización de catálogos de producto: separar el producto del fondo y de elementos decorativos para generar variantes de fondo o composiciones en lote.
- Experimentación en Apple Silicon: el formato MLX permite probar y depurar el adaptador en Mac con chip Apple sin necesidad de una GPU de 80 GiB, evaluando el comportamiento de la convolución adaptada antes de lanzar la pipeline completa.
- Investigación sobre adaptadores de VAE: el repositorio sirve como ejemplo reproducible de distribución de adaptadores ligeros con verificación de equivalencia tensor a tensor frente al checkpoint original.
- Integración en herramientas propias de segmentación por capas: `adapter_runtime.py` expone una función de instalación simple que puede llamarse desde scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una comprobación de equivalencia numérica: el 8 de diciembre de 2026 se verificó que los 2 tensores del repositorio MLX son idénticos valor a valor al checkpoint original de Layars-1 (commit `fafaeb8`), con un tensor reordenado en eje channels-last. El autor indica que, al ser los pesos los mismos, los resultados del modelo original aplican sin cambios a esta copia MLX. La prueba de ejecución del adaptador se limitó a una convolución de la misma forma, no a la pipeline completa.

| Benchmark | Layars-1-MLX | Layars-1 (original) |
|---|---|---|
| Equivalencia de pesos | 2/2 tensores idénticos (1 en channels-last) | Referencia |
| Evaluación de pipeline completa | No disponible | No disponible |

## Requisitos de hardware

- VRAM: no disponible para el adaptador, que es un fichero de dos tensores. La pipeline completa con Ming-Image-0.2-Design-Layer requiere, según su model card, una GPU de 80 GiB.
- GPU recomendadas: para la pipeline completa, GPUs de centro de datos como A100 80GB; para probar el adaptador de forma aislada, el formato MLX está orientado a Apple Silicon (Mac con chip M series).
- Cabe en GPU de consumo: no hay confirmación de que la pipeline completa quepa en GPUs de consumo; el autor indica explícitamente que su prueba se hizo sobre una convolución aislada.
- Opciones de despliegue: MLX con `adapter_runtime.py`; llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente. Existe una variante GGUF en Layars-1-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Pipeline | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Layars-1 | Checkpoint original | MIT | image-to-image | Hugging Face | Modelo base del que deriva este repo |
| Layars-1-MLX | Adaptador MLX (safetensors) | MIT | image-to-image | Hugging Face | Conversión channels-last, pesos idénticos |
| Layars-1-GGUF | Adaptador GGUF | MIT | image-to-image | Hugging Face | Variante para ecosistema llama.cpp, no ejecutable directamente por la arquitectura |
| Ming-Image-0.2-Design-Layer | Checkpoint de pipeline | No disponible | image-to-image | Hugging Face | Pipeline base en la que se inyecta el adaptador; requiere 80 GiB de GPU |

No se dispone de datos suficientes para una comparativa de rendimiento con otros modelos de descomposición en capas, por lo que la comparación se limita al formato, licencia y pipeline.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo sino un adaptador de dos tensores: requiere la pipeline Ming-Image-0.2-Design-Layer en la revisión fijada en `adapter.json` y el script `adapter_runtime.py`.
- La validación publicada es parcial: el autor probó el adaptador sobre una convolución puntual, no sobre la pipeline completa, que necesita 80 GiB de GPU.
- llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente, pese a existir variante GGUF.
- No se documentan sesgos, límites de idioma ni comportamiento con entradas fuera de distribución; no hay información sobre alucinación en el sentido de texto, aunque resulta aplicable el riesgo habitual de artefactos en decodificadores VAE.
- Licencia MIT: permite uso comercial y redistribución con atribución, pero debe respetarse también la licencia del modelo base Ming-Image-0.2-Design-Layer, cuyo detalle no está disponible.
- Fecha de creación reciente (diciembre de 2026) y popularidad baja (38 descargas, 0 likes): poca validación comunitaria y pocos casos reportados en producción.
- Al ser una conversión, la actualización del modelo base o del adaptador original no se refleja automáticamente en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo original Layars-1: https://huggingface.co/Lucasgitguy-co/Layars-1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Modelo base de la pipeline: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Código, entrenamiento y evaluación: https://github.com/Gitguy268/layars-1
- Sección de descomposición en capas: https://github.com/Gitguy268/layars-1#decompose-an-image
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificación de equivalencia: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
