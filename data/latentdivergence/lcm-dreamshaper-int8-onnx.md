# latentdivergence/lcm-dreamshaper-int8-onnx

## Resumen

lcm-dreamshaper-int8-onnx es una exportación a ONNX con cuantización int8 del modelo de generación de imágenes SimianLuo/LCM_Dreamshaper_v7, publicada por el usuario latentdivergence. Se trata de un trabajo derivado que no introduce reentrenamiento ni fusión de pesos: únicamente convierte los pesos originales de PyTorch a ONNX mediante optimum y aplica cuantización dinámica a int8 sobre el UNet. El objetivo declarado es ejecutar la inferencia completamente en el dispositivo (CPU) de teléfonos Android, sin depender de servidores.

El modelo base es un Latent Consistency Model (LCM), una variante de Stable Diffusion 1.5 destilada para generar imágenes aceptables en tan solo 4-8 pasos de muestreo, lo que reduce drásticamente el coste computacional frente a los 20-50 pasos habituales de los modelos de difusión estándar. Esta característica, combinada con la cuantización int8 del UNet, lo hace adecuado para entornos con recursos limitados.

El repositorio ocupa aproximadamente 1,69 GB y se distribuye bajo licencia MIT, heredada del modelo original. Es relevante para desarrolladores que necesiten integrar generación de imágenes texto-a-imagen en aplicaciones móviles o en hardware sin GPU dedicada, donde el tamaño y la latencia son factores críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 destilada como Latent Consistency Model (UNet + text encoder CLIP + VAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | int8 dinámica (QInt8) solo en UNet; text encoder y VAE en fp32 |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder CLIP del modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX (unet/model.onnx + model_int8.onnx.data, text_encoder, vae_decoder, vae_encoder) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.5, compuesta por un UNet para la difusión en el espacio latente, un text encoder CLIP para codificar los prompts y un VAE para codificar y decodificar entre píxeles y latentes. El modelo base LCM_Dreamshaper_v7 aplica destilación de consistencia latente para permitir la generación en 4-8 pasos de muestreo en lugar de las decenas habituales, manteniendo una calidad razonable.

Esta exportación concreta no incluye entrenamiento adicional ni ajuste fino. El proceso aplicado fue: exportación de PyTorch a ONNX mediante optimum y cuantización dinámica a int8 (QInt8) únicamente sobre el UNet. El text encoder (492 MB) y el VAE permanecen en fp32. El desglose de tamaños es: UNet int8 0,86 GB, text encoder 0,49 GB, VAE decoder 0,20 GB y VAE encoder 0,14 GB. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en esta información.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) en 4-8 pasos de muestreo.
- Inferencia completamente en CPU, orientada a dispositivos Android.
- Ejecución en local sin conexión a servidores externos.
- Compatibilidad con el ecosistema ONNX Runtime.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto.
- No se documentan capacidades multilingües explícitas más allá de las del text encoder CLIP del modelo base.

## Casos de uso

- Generación de imágenes en aplicaciones Android: el modelo puede empaquetarse en una app móvil y ejecutar la inferencia en CPU, permitiendo crear ilustraciones o avatares sin conexión y sin coste de servidor.
- Prototipado rápido de interfaces gráficas: desarrolladores que necesiten imágenes de relleno o mockups pueden generar resultados en 4-8 pasos, reduciendo el tiempo de iteración frente a modelos de difusión estándar.
- Filtros y efectos creativos en tiempo casi real: gracias al bajo número de pasos del LCM, es viable integrarlo en flujos interactivos donde la latencia percibida importa.
- Aplicaciones de privacidad estricta: al ejecutarse en el dispositivo, los prompts y las imágenes no salen del terminal, lo que encaja en escenarios con requisitos de confidencialidad.
- Demos educativas de difusión: sirve para ilustrar cómo funcionan los modelos de difusión y la cuantización en entornos con hardware modesto.
- Generación de contenido para juegos o apps ligeras: assets de baja/media resolución generados localmente en dispositivos sin GPU dedicada.
- Pruebas de integración ONNX Runtime: útil como referencia para validar pipelines de exportación y cuantización en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo está pensado para CPU. En memoria RAM, el conjunto de pesos ronda 1,69 GB, por lo que se recomienda al menos 2-3 GB de RAM libre para la carga y ejecución.
- GPU recomendadas: no disponibles; el objetivo es CPU. Podría ejecutarse en GPU mediante ONNX Runtime con proveedor CUDA, pero no se documenta.
- Cabe en GPU de consumo: no se especifica; el diseño apunta a CPU de móviles Android.
- Opciones de despliegue: ONNX Runtime (incluido en Android), con los ficheros ONNX del repositorio. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| lcm-dreamshaper-int8-onnx | no disponible | no aplica | ONNX int8 | MIT | Texto-a-imagen en CPU móvil |
| SimianLuo/LCM_Dreamshaper_v7 | no disponible | no aplica | PyTorch (safetensors) | MIT | Texto-a-imagen LCM, 4-8 pasos |
| Stable Diffusion 1.5 | no disponible | no aplica | PyTorch / ONNX | CreativeML OpenRAIL-M | Texto-a-imagen estándar, más pasos |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato ONNX int8 y el enfoque en ejecución móvil; frente a SD 1.5, el menor número de pasos y la licencia MIT son ventajas operativas.

## Limitaciones y advertencias

- Es un trabajo derivado sin reentrenamiento: hereda todas las limitaciones y sesgos del modelo base LCM_Dreamshaper_v7.
- La cuantización int8 solo se aplica al UNet; el text encoder y el VAE en fp32 elevan el tamaño total y pueden limitar el ahorro de memoria esperado.
- Riesgo de artefactos y degradación de calidad por la cuantización dinámica int8, especialmente en detalles finos.
- Riesgo de alucinación visual: puede generar imágenes incoherentes o anatómicamente incorrectas, como es habitual en modelos de difusión.
- No se documentan idiomas soportados; la calidad con prompts en idiomas distintos del inglés puede ser limitada por el text encoder CLIP.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y licencia del modelo original al redistribuir.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad ni de pruebas de producción.
- No se documentan métricas de latencia real en dispositivos Android concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/lcm-dreamshaper-int8-onnx
- Modelo base: https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7
- Repositorio del modelo base (revisión citada): https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7/tree/a85df6a8bd976cdd08b4fd8f3b73f229c9e54df5
