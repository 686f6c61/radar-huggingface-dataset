# Buuta/controlnet-union-sdxl-for-Snapdragon-X-Elite

## Resumen

`Buuta/controlnet-union-sdxl-for-Snapdragon-X-Elite` es una compilación previa del ControlNet Union de SDXL (`xinsir/controlnet-union-sdxl-1.0`) optimizada para ejecutarse íntegramente en la NPU del Qualcomm Snapdragon X Elite mediante ONNX Runtime con el QNN Execution Provider. No es un modelo generativo nuevo, sino un artefacto de despliegue: los pesos del ControlNet original se exportan a ONNX en precisión fp16 y se compilan para el backend QNN, de modo que el cómputo del ControlNet se descarga a la NPU Hexagon del SoC en lugar de ejecutarse en CPU o GPU.

El modelo base, desarrollado por xinsir, es un ControlNet unificado para Stable Diffusion XL que integra en un único conjunto de pesos múltiples condicionamientos espaciales (Canny, profundidad, pose, segmentación, líneas, etc.), lo que simplifica los pipelines de generación condicionada frente a mantener un ControlNet separado por cada tipo de control. Esta versión mantiene esa funcionalidad pero la empaqueta para un hardware concreto: portátiles con Snapdragon X Elite, una plataforma ARM64 con NPU integrada y sin GPU discreta.

La relevancia es práctica: permite ejecutar generación de imagen condicionada de forma local y privada en equipos ultraligeros Windows on ARM, sin depender de servicios en la nube ni de tarjetas gráficas dedicadas. El repositorio ocupa 7,7 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (red de control residual) sobre UNet de SDXL; exportada a ONNX y compilada para QNN EP |
| Parametros totales | no disponible (el ControlNet Union de SDXL ronda los 2,5 mil millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion para imagen; resolucion tipica de SDXL, 1024x1024, no confirmada en la ficha) |
| Tipos de cuantizacion | fp16 (unica precision indicada); no se documentan variantes int8/int4 |
| Idiomas soportados | no disponible (los prompts dependen del text encoder de SDXL, no incluido en este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compilado para QNN EP); tamano del repo 7,7 GB |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión de formato y compilación. El ControlNet Union de xinsir se basa en la arquitectura ControlNet estándar aplicada sobre el UNet de SDXL, con la particularidad de que un único conjunto de pesos acepta varios tipos de mapa de control (Canny, profundidad, pose, segmentación, líneas, etc.) en lugar de requerir un modelo por condicionamiento. En esta versión, los pesos se exportan a ONNX en fp16 y se compilan con el QNN Execution Provider para ejecutarse en la NPU del Snapdragon X Elite.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, el número de tokens o imágenes vistas, ni si hubo ajuste por preferencias. La innovación técnica de esta ficha es exclusivamente de despliegue: la compilación para NPU Hexagon vía QNN EP, que descarga el cómputo del ControlNet del CPU/GPU al acelerador neuronal del SoC. El text encoder y el UNet de SDXL no forman parte de este repositorio; deben aportarse por separado en el pipeline.

## Capacidades

- Generación de imagen condicionada por mapa de control (text-to-image con ControlNet) sobre SDXL.
- Soporte de múltiples tipos de control en un solo modelo: Canny, profundidad, pose, segmentación y líneas, entre otros que cubre el ControlNet Union original.
- Ejecución local al 100 % en la NPU del Snapdragon X Elite mediante ONNX Runtime y QNN EP.
- Precisión fp16, orientada a mantener calidad con un coste de memoria contenido en hardware de portátil.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- Capacidades multilingües: no disponibles en este artefacto; dependen del text encoder de SDXL usado en el pipeline externo.

## Casos de uso

- Edición y generación de imagen en portátiles Windows on ARM: el ControlNet se ejecuta en la NPU del Snapdragon X Elite, liberando CPU y GPU integrada para el resto del pipeline (text encoder y UNet), lo que hace viable la generación condicionada en equipos sin GPU discreta.
- Prototipado de pipelines de imagen con control espacial en local: desarrolladores que quieran probar Canny, profundidad o pose sin subir imágenes a la nube, aprovechando la compilación QNN ya lista.
- Aplicaciones de privacidad estricta: flujos donde las imágenes de entrada (por ejemplo, fotos de personas para control de pose) no pueden salir del dispositivo; la ejecución local en NPU elimina el envío a servidores.
- Herramientas creativas offline: plugins de aplicaciones de diseño o fotografía que necesiten generar variaciones guiadas por bocetos o mapas de profundidad en un portátil ultraligero.
- Demostraciones y benchmarking de NPU: comparar latencia y consumo del ControlNet en QNN EP frente a CPU, útil para evaluar el rendimiento real de la NPU Hexagon en cargas de difusión.
- Integración en flujos de trabajo de escritorio con ONNX Runtime: al ser un artefacto ONNX, encaja en aplicaciones .NET, Python o C++ que ya usen ORT con el proveedor QNN, sin reescribir el pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Snapdragon X Elite (SoC ARM64 con NPU Hexagon), típicamente en portátiles Windows on ARM.
- VRAM: no aplica en sentido estricto; el modelo usa memoria unificada del SoC. El repo pesa 7,7 GB en fp16, por lo que se requiere al menos ese espacio en disco y memoria unificada suficiente para el ControlNet más el UNet y el text encoder de SDXL.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de esta compilación; no se documenta su funcionamiento en ellas.
- Cabe en GPU de consumo: no aplica a esta versión; el artefacto está compilado para QNN EP, no para CUDA.
- Despliegue: ONNX Runtime con QNN Execution Provider; el repositorio remite a un proyecto de GitHub para el pipeline completo de SDXL en la NPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Buuta/controlnet-union-sdxl-for-Snapdragon-X-Elite | ControlNet Union SDXL compilado para QNN/NPU | SDXL (1024x1024 tipico, no confirmado) | Apache 2.0 | Hugging Face, 0 descargas |
| xinsir/controlnet-union-sdxl-1.0 | ControlNet Union SDXL original (PyTorch) | SDXL | Apache 2.0 | Hugging Face, ampliamente usado |
| ControlNets individuales de SDXL (Canny, depth, pose...) | Un modelo por condicionamiento | SDXL | variable | Hugging Face / diffusers |

La diferencia clave frente al original de xinsir es el formato y el backend: este artefacto está compilado para NPU Qualcomm, mientras que el original se ejecuta en PyTorch con GPU. Frente a los ControlNets individuales, el Union reduce el número de pesos a gestionar, a costa de un modelo algo mayor.

## Limitaciones y advertencias

- No es un modelo generativo completo: solo contiene el ControlNet; requiere el UNet y el text encoder de SDXL en el pipeline.
- Dependencia de hardware: compilado para QNN EP y Snapdragon X Elite; no funcionará directamente en CUDA, ROCm ni otras NPU sin recompilación.
- Precisión fp16 únicamente: no se ofrecen variantes cuantizadas a int8 o int4 para reducir memoria.
- Sesgos y alucinaciones: hereda los del modelo base SDXL y de su dataset de entrenamiento, no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de SDXL en el pipeline completo.
- Repositorio con 0 descargas y 0 likes: poca validación comunitaria; el soporte depende del proyecto de GitHub del autor.
- Idiomas y calidad de prompt: no documentados; dependen del text encoder de SDXL empleado.
- Fecha de creación futura en los metadatos (2026): tratar con cautela cualquier dato temporal del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Buuta/controlnet-union-sdxl-for-Snapdragon-X-Elite
- Modelo base: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- GitHub del pipeline: https://github.com/buuta-buta-butaata/SDXL-with-Snapdragon-X-Elite-NPU
