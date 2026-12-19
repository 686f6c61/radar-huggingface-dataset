# Mr-J-369/SDXL-Qualcomm

## Resumen

SDXL-Qualcomm es un paquete de pesos convertidos de Stable Diffusion XL (SDXL) para ejecución en la NPU Hexagon (HTP) de los chips Snapdragon mediante el formato QNN de Qualcomm. Lo publica el usuario Mr-J-369 en Hugging Face como parte del proyecto Fancy AI, una aplicación Android que permite generar imágenes de forma totalmente local en dispositivos móviles, sin depender de la nube ni de estaciones de trabajo.

El paquete emplea cuantización W8A16 (pesos en 8 bits, activaciones en 16 bits) y soporta prompts de hasta 231 tokens mediante fragmentación (chunked) con atención enmascarada. El repositorio ocupa 33,3 GB y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de difusión de gran tamaño (SDXL, 1024×1024) íntegramente en un SoC móvil, con tiempos medidos de ~41 s en un Snapdragon 8 Elite (S25 Ultra) y ~74 s en un Snapdragon 8s Gen 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + VAE + text encoder), convertida a QNN para NPU Hexagon (HTP) |
| Parametros totales | no disponible (el repo pesa 33,3 GB en formato QNN) |
| Parametros activos | no disponible |
| Longitud de contexto | 231 tokens de prompt (con chunking y atención enmascarada) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (prompts en inglés presumiblemente, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN NPU context (paquetes calibrados para HTP), no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es SDXL, un modelo de difusión latente compuesto por un UNet, un VAE y codificadores de texto (CLIP). En este repositorio, los pesos originales en safetensors se han convertido y calibrado a contextos QNN ejecutables en la NPU Hexagon (HTP) de Snapdragon, con cuantización W8A16. El proceso de conversión se realiza con la herramienta FancyAI, que según la model card convierte checkpoints SDXL "completamente offline: safetensors de entrada, contexto NPU calibrado de salida".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO, ya que el modelo hereda el entrenamiento original de SDXL y la model card no lo detalla. La innovación principal es la propia conversión a QNN con calibración para NPU, que permite inferencia offline en dispositivos móviles sin AIMET ni estación de trabajo.

## Capacidades

- Generación de imágenes text-to-image a resolución 1024×1024.
- Soporte de prompts de hasta 231 tokens mediante chunking y atención enmascarada.
- Ejecución totalmente on-device en NPU Snapdragon (HTP), sin conexión a la nube.
- Conversión de checkpoints SDXL propios directamente en el dispositivo en flagships Snapdragon 8 Elite y superiores.
- Importación mediante el flujo "Get Models" de la app Fancy AI o sideload al directorio de modelos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específico.

## Casos de uso

- Generación de imágenes offline en móvil: el paquete permite crear ilustraciones 1024×1024 sin conexión en un Snapdragon 8 Elite en ~41 s, adecuado para apps de creatividad que priorizan privacidad.
- Aplicaciones de privacidad estricta: al no salir datos del dispositivo, encaja en escenarios sanitarios, legales o corporativos donde no se permite enviar prompts a la nube.
- Prototipado de apps Android con IA generativa: los desarrolladores pueden integrar el paquete en una app mediante el flujo de importación de Fancy AI para validar experiencias de usuario sin infraestructura de servidores.
- Demostraciones en dispositivos sin GPU dedicada: al ejecutarse en la NPU Hexagon, libera la GPU y reduce el consumo energético frente a inferencias en CPU/GPU.
- Conversión de checkpoints SDXL personalizados: en dispositivos 8 Elite o superiores, la app convierte safetensors propios a QNN offline, útil para fine-tunes específicos de dominio.
- Evaluación de rendimiento de NPU en tablets y smartphones: los paquetes sirven como benchmark reproducible para comparar HTP entre generaciones de Snapdragon.

## Benchmarks y rendimiento

| Dispositivo | Paquete | Resolución y pasos | Tiempo medido |
|---|---|---|---|
| Snapdragon 8s Gen 3 (tablet) | `8sgen3` | 1024×1024 · 20 steps | ~74 s |
| Snapdragon 8 Elite (S25 Ultra) | `8sgen3` | 1024×1024 · 20 steps | ~41 s |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- NPU Hexagon (HTP) de Snapdragon; no se especifica ejecución en GPU/CPU alternativa.
- Dispositivos confirmados: Snapdragon 8s Gen 3 (tablet) y Snapdragon 8 Elite (S25 Ultra).
- Conversión on-device de checkpoints SDXL: disponible en Snapdragon 8 Elite y superiores.
- Almacenamiento: el repo ocupa 33,3 GB, por lo que se requiere espacio libre considerable en el dispositivo.
- No cabe en GPU consumer convencional (RTX 4090, etc.) en este formato QNN; el despliegue es específico para Android con NPU Snapdragon.
- Opciones de despliegue: app Fancy AI (Google Play) mediante "Get Models" o sideload al directorio de modelos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~41 s por imagen 1024×1024 a 20 pasos en Snapdragon 8 Elite; ~74 s en 8s Gen 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Qualcomm (este) | no disponible (33,3 GB en QNN) | 231 tokens (chunked) | QNN NPU Snapdragon | Apache 2.0 | Hugging Face, app Fancy AI |
| SDXL original (Stability AI) | ~3,5 B (UNet + text encoders) | 77 tokens (estándar) | safetensors, GPU/CPU | CreativeML OpenRAIL++-M | Hugging Face |
| SDXL-Turbo | ~3,5 B | 77 tokens | safetensors | Stability AI Community | Hugging Face |
| Otros paquetes QNN SDXL para Snapdragon | no disponible | no disponible | QNN | variable | no disponible |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa de calidad de imagen.

## Limitaciones y advertencias

- El paquete está restringido a NPU Hexagon de Snapdragon; no es portable a otras plataformas sin reconversión.
- La longitud de prompt está limitada a 231 tokens con chunking; prompts más largos pueden degradar la coherencia.
- La cuantización W8A16 puede introducir pérdida de calidad respecto al SDXL original en fp16, aunque no se cuantifica en la model card.
- El repositorio tiene 0 descargas y 5 likes, lo que indica una validación comunitaria muy limitada; conviene probar exhaustivamente antes de usarlo en producción.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación visual.
- La licencia Apache 2.0 del paquete no exime de cumplir las condiciones del modelo SDXL original (CreativeML OpenRAIL++-M) si se redistribuye o se usa comercialmente; conviene revisar ambas.
- La conversión on-device solo está disponible en Snapdragon 8 Elite y superiores; en dispositivos anteriores hay que usar paquetes preconvertidos.
- No se documenta soporte para fine-tuning ni para control de estilo mediante LoRA en este formato.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/SDXL-Qualcomm
- Google Play (Fancy AI): https://play.google.com/store/apps/details?id=com.fancyai
- Ko-fi del autor: https://ko-fi.com/mrj369
