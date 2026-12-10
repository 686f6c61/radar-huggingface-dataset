# Lucasgitguy-co/Layars-1-MLX

## Resumen

Layars-1-MLX es la conversión al formato MLX del modelo Layars-1, un modelo de capas de imagen (image-layers) con salida RGBA orientado a la generación y manipulación de capas con canal alfa. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia MIT. El repositorio contiene únicamente el adaptador entrenado (2 tensores en 1 fichero) junto con `adapter_runtime.py`, que lo aplica sobre el modelo base fijado en `adapter.json`. No es un modelo de lenguaje: la arquitectura es de tipo VAE aplicada a capas de imagen, y ni llama.cpp ni mlx-lm pueden ejecutarla directamente.

La relevancia de esta ficha es acotada: se trata de una conversión de formato (de PyTorch/GGUF a MLX) de un adaptador pequeño, verificada tensor a tensor contra el checkpoint original en el commit `fafaeb8`. El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, coherente con un adaptador de dos tensores. Los resultados de evaluación del modelo original son los que aplican a esta copia, ya que los pesos son idénticos salvo el orden de ejes en una convolución.

La ficha se limita a lo que consta en la información disponible. No hay datos sobre parámetros totales, longitud de contexto, idiomas ni benchmarks numéricos, por lo que esos campos se marcan como no disponibles en lugar de estimarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE para capas de imagen con salida RGBA (image-layers); no es un transformer de lenguaje |
| Parametros totales | no disponible (el repo contiene 2 tensores en 1 fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible; el repo MLX almacena los pesos en formato MLX nativo |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | MLX (1 fichero, 2 tensores); existe variante GGUF en Layars-1-GGUF y original en Layars-1 |

## Arquitectura y entrenamiento

La model card describe el modelo como un VAE orientado a capas de imagen con canal alfa (tags `image-layers`, `rgba`, `vae`). El repositorio MLX no contiene el modelo completo, sino un adaptador pequeño entrenado que se aplica sobre el modelo base fijado en `adapter.json` mediante `adapter_runtime.py`. La conversión a MLX ha reordenado un tensor a formato channels-last para las convoluciones, manteniendo los valores idénticos al original.

La verificación publicada el 2026-12-08 confirma que los 2 tensores del repo son idénticos, valor a valor, al checkpoint original de Layars-1 en el commit `fafaeb8`. El entrenamiento y el procedimiento de fine-tuning se documentan en el directorio `training/` del repositorio de código, y la calibración aplicable en `calibration/README.md`. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO, lo que es esperable en un modelo de imagen de este tipo.

## Capacidades

- Generación y manipulación de capas de imagen con canal alfa (RGBA), según los tags del repositorio.
- Aplicación como adaptador sobre el modelo base Layars-1 mediante `adapter_runtime.py`.
- Compatibilidad con el ecosistema MLX (Apple Silicon) para la variante de este repo.
- Variante GGUF disponible en el repositorio Layars-1-GGUF para otros entornos.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.
- Capacidades especiales: no disponible más allá de la salida RGBA por capas.

## Casos de uso

- Edición de imágenes por capas en pipelines de diseño: el modelo genera capas RGBA que pueden componerse directamente en herramientas de diseño, evitando el recorte manual de fondos.
- Extracción de primer plano con alfa: al producir canal alfa de forma nativa, es adecuado para separar sujetos del fondo en flujos de postproducción.
- Integración en aplicaciones macOS/iOS: la variante MLX permite ejecutar el adaptador en Apple Silicon dentro de apps nativas sin depender de CUDA.
- Prototipado de investigación en VAEs de imagen: el adaptador pequeño y el runtime explícito facilitan experimentar con la arquitectura sobre el modelo base fijado.
- Automatización de assets en entornos de diseño generativo: la salida por capas encaja en la generación de recursos reutilizables (PNG con transparencia) para catálogos o banners.
- Reproducción y auditoría de pesos: al estar verificada la equivalencia tensor a tensor con el original, sirve para validar conversiones de formato en pipelines propios.
- Despliegue en entornos con restricciones de licencia: la licencia MIT permite uso comercial sin las restricciones de licencias copyleft o de uso limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de la tarjeta de Layars-1 aplican sin cambios a esta copia MLX porque los pesos son idénticos, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y contiene solo el adaptador, por lo que el consumo real depende del modelo base Layars-1.
- GPU recomendadas: no disponible. La variante MLX está pensada para Apple Silicon (memoria unificada), no para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? No disponible para la variante MLX; la variante GGUF podría ejecutarse en hardware de consumo, pero no se especifican requisitos.
- Opciones de despliegue: `adapter_runtime.py` con MLX para esta variante; llama.cpp para la variante GGUF. Ni llama.cpp ni mlx-lm ejecutan la arquitectura directamente según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VAEs de capas de imagen con alfa) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para generación de texto o código.
- Requiere el runtime específico `adapter_runtime.py` y el modelo base fijado en `adapter.json`; no funciona en llama.cpp ni en mlx-lm de forma directa.
- El repositorio contiene solo el adaptador (2 tensores), no el modelo completo; el tamaño real de despliegue depende del base.
- Riesgo de alucinación: no aplica en el sentido de texto, pero no hay evaluación publicada sobre fidelidad de las capas generadas.
- Sesgos: no disponible; no se documentan sesgos del dataset de entrenamiento.
- Limitaciones de idioma: no aplica (modelo de imagen).
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia del modelo base Layars-1 antes de redistribuir.
- Madurez baja: 12 descargas y 0 likes; no hay evidencia de uso en producción ni de soporte de la comunidad.
- Fechas del repositorio (creado y actualizado en diciembre de 2026) poco habituales; conviene verificar la integridad de los artefactos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Layars-1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/layars-1
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificación (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
