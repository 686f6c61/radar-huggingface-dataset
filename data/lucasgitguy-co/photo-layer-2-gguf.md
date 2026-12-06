# Lucasgitguy-co/Photo-Layer-2-GGUF

## Resumen

Photo-Layer-2 es un modelo de segmentación de imagen orientado a *matting* y descomposición en capas (image layering): a partir de una imagen RGB produce una máscara alfa (matte), un primer plano (foreground) y un fondo (background) separados. Lo desarrolla Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El repositorio aquí descrito es la exportación en formato GGUF del modelo original Photo-Layer-2.

Se trata de un modelo de tamaño muy reducido: 7.995.023 parámetros (unos 8 millones), con un repositorio de aproximadamente 0,1 GB. No es un modelo de lenguaje ni un transformer generativo de texto, sino una red de visión especializada en segmentación fina con canal alfa. Su relevancia radica en que permite obtener recortes de alta calidad (pelo, bordes suaves, transparencias) en local y con requisitos de hardware mínimos.

La arquitectura no se especifica explícitamente en la información disponible más allá de que se ejecuta mediante un runtime propio en MLX (`photo_runtime.py`) y de que llama.cpp no puede ejecutar esta arquitectura. La exportación GGUF se carga a través de ese mismo runtime, no mediante el ecosistema estándar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de segmentación/matting; runtime propio en MLX) |
| Parametros totales | 7.995.023 (≈8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas); exportación MLX float32 |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo actual); checkpoint original y MLX en repos separados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que es una red de visión que procesa tensores RGB en formato float32 con forma `[batch, height, width, 3]` en el rango 0..1 y devuelve tres salidas: logits de matte, foreground y background. El runtime de referencia es `photo_runtime.py`, implementado en MLX, y los ficheros GGUF se cargan a través de ese mismo runtime con el paquete `gguf`.

El repositorio incluye dos checkpoints entrenados (carpetas `local/` y `modal/`), así como scripts de entrenamiento y evaluación en el repositorio de GitHub asociado. Existe un fichero `validation.json` que compara cada exportación (GGUF, MLX) con el modelo original en PyTorch. Los detalles sobre volumen de datos de entrenamiento, composición del dataset y uso de técnicas como RLHF o DPO no están disponibles, dado que no es un modelo de lenguaje. Tampoco se documenta en la información proporcionada ninguna innovación técnica concreta más allá de la exportación multi-formato.

## Capacidades

- Generación de máscaras alfa (matte) para recorte fino de sujetos, incluyendo bordes suaves y detalles como cabello.
- Separación de una imagen en primer plano y fondo (image layering).
- Segmentación de imagen a nivel de píxel con salida de logits.
- Procesamiento por lotes (`batch`) de imágenes RGB normalizadas en 0..1.
- Ejecución local en MLX (Apple Silicon) mediante el runtime propio.
- Carga de pesos en formato GGUF a través del runtime del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo lingüístico.

## Casos de uso

- Recorte automático de producto en e-commerce: el modelo genera el matte y separa el primer plano del fondo para producir imágenes de catálogo con fondo transparente, aprovechando su salida alfa dedicada.
- Edición fotográfica por capas: integrar el modelo en un editor para crear capas de sujeto y fondo de forma automática, facilitando cambios de fondo no destructivos.
- Sustitución de fondos en vídeo o foto en local: al ser un modelo de ~8 M de parámetros, puede ejecutarse en un portátil con Apple Silicon vía MLX sin depender de servicios en la nube.
- Preprocesado para pipelines de visión: usar el matte como máscara para tareas posteriores de composición, inpainting o análisis, reduciendo el ruido del fondo.
- Generación de assets para diseño gráfico: extraer sujetos con transparencia para maquetación, presentaciones o material publicitario.
- Automatización de flujos de retoque en lote: procesar lotes de imágenes con la API `PhotoLayers(path)(rgb)` y validar resultados frente al modelo PyTorch usando `validation.json`.
- Investigación y experimentación en matting: al ser pequeño y de licencia Apache 2.0, sirve como base para fine-tuning con los scripts de entrenamiento incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un fichero `validation.json` que compara las exportaciones GGUF y MLX con el modelo PyTorch, pero no se proporcionan métricas numéricas en la información facilitada.

## Requisitos de hardware

- VRAM estimada: muy baja; con ~8 M de parámetros el modelo ocupa del orden de decenas de MB en pesos (el repo completo es de 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; también CPU. El runtime de referencia es MLX, orientado a Apple Silicon.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: runtime propio `photo_runtime.py` en MLX con el paquete `gguf`. llama.cpp no puede ejecutar esta arquitectura según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de matting o segmentación con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- llama.cpp no puede ejecutar esta arquitectura; el despliegue requiere el runtime propio del autor.
- La arquitectura interna y los datos de entrenamiento no están documentados en la información disponible, lo que dificulta evaluar su robustez.
- Riesgo de artefactos en el matte en escenarios no cubiertos por el entrenamiento (no se detalla la composición del dataset).
- No hay métricas de benchmarks publicadas en la información disponible; el rendimiento real no puede verificarse a priori.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del repositorio de código asociado.
- Al ser una exportación GGUF reciente, la compatibilidad con herramientas de terceros no está garantizada más allá del runtime indicado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Código, entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-2
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
