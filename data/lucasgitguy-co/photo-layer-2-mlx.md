# Lucasgitguy-co/Photo-Layer-2-MLX

## Resumen

Photo-Layer-2-MLX es la conversión al framework MLX (Apple Silicon) de Photo-Layer-2, un modelo de segmentación de imagen especializado en *matting* y descomposición en capas (sujeto, primer plano y fondo). Lo desarrolla el autor independiente Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo resuelve una tarea concreta de visión por computador: separar un objeto del fondo generando una máscara alfa (matte) de alta precisión, algo crítico en edición fotográfica, composición y efectos visuales.

A diferencia de los modelos de lenguaje, este es un modelo de imagen con una arquitectura propia que no sigue el patrón transformer generativo; de hecho, la model card advierte explícitamente de que llama.cpp no puede ejecutar esta arquitectura. El repositorio MLX ocupa 0,1 GB e incluye dos checkpoints entrenados (carpetas `local/` y `modal/`) junto con un runtime en Python (`photo_runtime.py`) que ejecuta la red completa en MLX.

Su relevancia es acotada pero clara: ofrece una vía nativa para ejecutar *matting* de imágenes en hardware Apple (chips M-series) sin depender de PyTorch, con exportaciones GGUF adicionales que se cargan mediante el mismo runtime. No hay información pública sobre benchmarks, idiomas ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de *matting* / segmentación de capas (arquitectura propia, no transformer generativo; no ejecutable en llama.cpp) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | exportaciones GGUF disponibles en el repo Photo-Layer-2-GGUF; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF |
| Entrada | array MLX float32 [batch, height, width, 3] en rango 0..1 |
| Salida | logits de matte, primer plano (foreground) y fondo (background) |
| Tamaño del repo | 0,1 GB |
| Framework | MLX (Apple Silicon) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como una red completa que produce tres salidas: logits de matte, foreground y background. El runtime `photo_runtime.py` implementa la inferencia completa en MLX y expone una interfaz `PhotoLayers(path)(rgb)` que recibe un array de imagen normalizado en 0..1 y devuelve las tres componentes. Se trata, por tanto, de un modelo de *image matting* con descomposición en capas, no de un modelo generativo de texto.

Sobre el entrenamiento, la documentación remite a la carpeta `training/` del repositorio de GitHub para conocer el proceso y las instrucciones de ajuste fino, y a `calibration/README.md` para las calibraciones aplicables. No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO (poco habituales en modelos de visión de este tipo). El archivo `validation.json` compara cada exportación con el modelo original en PyTorch, lo que sugiere un proceso de verificación de equivalencia numérica entre formatos.

## Capacidades

- Segmentación de imagen y *matting*: genera una máscara alfa (matte) que separa el sujeto del fondo.
- Descomposición en capas: devuelve explícitamente primer plano (foreground) y fondo (background) además del matte.
- Inferencia nativa en MLX sobre hardware Apple Silicon.
- Carga de pesos en formato safetensors (MLX) y GGUF mediante el runtime incluido.
- Procesamiento por lotes (dimensión batch en la entrada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo *thinking*, visión general ni audio.

## Casos de uso

- Edición fotográfica profesional: extraer un sujeto con bordes finos (pelo, transparencias) usando el matte generado, e integrarlo en un fondo nuevo con el componente foreground.
- Composición y retoque en apps de escritorio para macOS: al ejecutarse en MLX, el modelo puede integrarse en aplicaciones nativas de Apple Silicon aprovechando la GPU unificada sin dependencias de PyTorch.
- Sustitución de fondo en tiempo casi real: la salida separada de foreground y background permite recomponer la imagen con un fondo distinto directamente en el pipeline.
- Preprocesado para *pipelines* de visión: generar máscaras de segmentación que alimenten etapas posteriores (detección, clasificación o generación de imágenes).
- Automatización de *workflows* de efectos visuales: procesar lotes de imágenes para aislar sujetos antes de aplicar composición digital.
- Prototipado e investigación en *matting*: el runtime MLX y los scripts de entrenamiento publicados permiten reproducir la inferencia y ajustar el modelo a dominios concretos.
- Generación de *assets* para publicidad o *e-commerce*: recortar productos del fondo de forma consistente para catálogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `validation.json`, que compara las exportaciones con el modelo PyTorch original, pero no se proporcionan métricas de calidad de *matting* (como SAD, MSE o gradient error) ni comparativas públicas.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo (0,1 GB) sugiere un modelo ligero, pero el número de parámetros no se publica.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y superiores) con soporte de MLX; la memoria unificada actúa como memoria de trabajo.
- GPU dedicadas (A100, H100, RTX 4090): no aplica para esta exportación MLX; el modelo original en PyTorch podría ejecutarse en ellas, pero no se documentan requisitos.
- Cabe en hardware de consumo: previsiblemente sí en cualquier Mac con Apple Silicon, dado el tamaño del repo, aunque no se confirma oficialmente.
- Despliegue: runtime propio `photo_runtime.py` con MLX; llama.cpp no es compatible con esta arquitectura; vLLM y TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de *matting* ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de visión, puede presentar degradación en sujetos con características poco representadas en su dataset de entrenamiento (no publicado).
- Riesgo de mattes imprecisos en bordes complejos (pelo, transparencias, movimiento) si el modelo no se calibró para esos casos; el autor remite a `calibration/README.md`.
- Sin información sobre el dataset de entrenamiento, no es posible evaluar su robustez fuera de distribución.
- No es un modelo de lenguaje: no procesa texto ni soporta idiomas.
- llama.cpp no puede ejecutar esta arquitectura; la carga GGUF requiere el runtime propietario y el paquete `gguf`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del código del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria independiente.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Exportación GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-2
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
