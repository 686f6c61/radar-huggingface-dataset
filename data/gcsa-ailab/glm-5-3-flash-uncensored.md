# GCSA-AiLab/GLM-5.3-Flash-Uncensored

## Resumen

GLM-5.3-Flash-Uncensored es una derivación comunitaria no oficial del modelo multimodal zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab. Consiste en una versión completa del modelo con un LoRA v2 ya fusionado (lora-merged) y modificaciones experimentales del comportamiento de rechazo mediante técnicas de abliteration. El modelo base, desarrollado por Z.ai (Zhipu), es el primer integrante de la familia GLM-5 entrenado de forma nativa en múltiples modalidades: interpreta texto, imágenes y vídeo para generar código o planificar secuencias de llamadas a herramientas.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 320.000 millones de parámetros totales y 18.000 millones activos por token, distribuidos en 45 capas donde cada capa MoE selecciona 8 de 288 expertos enrutados más un experto compartido. Su ventana de contexto alcanza 1.048.576 tokens en la configuración original, con atención dispersa y lineal para reducir el coste de las entradas largas, y ofrece tres niveles de esfuerzo de razonamiento. El repositorio público es un archivo con dos variantes cuantizadas (FP8 y NVFP4) que suman 511 GB, lo que obliga a descargar una sola versión en lugar del conjunto completo.

Este derivado resulta relevante para equipos que necesitan un modelo multimodal de gran escala con restricciones de rechazo reducidas y despliegue en inferencia cuantizada de 8 o 4 bits. Al tratarse de un archivo comunitario con apenas descargas y sin benchmarks propios publicados, conviene evaluarlo con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y vídeo); 45 capas; 8 de 288 expertos enrutados + 1 experto compartido por capa MoE; atención dispersa y lineal |
| Parametros totales | 320.000 millones (320B) |
| Parametros activos | 18.000 millones (18B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original (sujeta a ficheros, runtime y memoria) |
| Tipos de cuantizacion | FP8 y NVFP4 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (variantes FP8 y NVFP4); LoRA v2 ya fusionado |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos con 45 capas, 320B parámetros totales y 18B activos por token. Cada capa MoE enruta 8 expertos de 288 disponibles y añade un experto compartido. La arquitectura combina atención dispersa y atención lineal para abaratar el procesamiento de entradas extensas, lo que permite una ventana de 1.048.576 tokens en la configuración original. El entrenamiento abarca tres niveles de esfuerzo de razonamiento y una modalidad nativa de entrada que cubre texto, imágenes y vídeo con salida en texto.

Según la model card, el preentrenamiento del modelo base consumió aproximadamente 30 billones (30 trillion) de tokens multimodales. La model card no especifica la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. El derivado de GCSA-AiLab aplica un LoRA v2 fusionado (etiquetas lora-merged y lora-v2) y técnicas de abliteration con cambios experimentales en el comportamiento de rechazo; no se publican detalles del dataset ni del procedimiento de estos ajustes.

## Capacidades

- Generación de texto e interpretación de imágenes y vídeo con salida textual.
- Generación de código a partir de contexto textual o visual.
- Planificación de secuencias de llamadas a herramientas para aplicaciones (comportamiento descrito en el modelo base).
- Tres niveles de esfuerzo de razonamiento configurables.
- Procesamiento de entradas largas gracias a la ventana de 1.048.576 tokens del modelo base.
- Comportamiento de rechazo experimentalmente reducido respecto al modelo original.
- Capacidades multilingües: no disponible (no se detalla la cobertura de idiomas en la información proporcionada).

## Casos de uso

- Análisis de documentación técnica con imágenes y diagramas: el modelo recibe capturas de arquitectura o esquemas junto con el texto de un README y devuelve explicaciones o código de ejemplo, aprovechando la modalidad nativa de imagen-texto.
- Generación de código desde interfaces gráficas: a partir de una captura de una aplicación, el modelo puede proponer el código de componentes o de rutas de API, útil para prototipado rápido en equipos de front-end.
- Planificación de agentes con tool calling: el modelo base planifica secuencias de llamadas a herramientas, por lo que puede usarse como cerebro de un agente que encadena consultas a APIs externas en pipelines de automatización.
- Revisión de vídeo para extracción de requisitos: el modelo acepta vídeo como entrada y puede generar texto descriptivo o código a partir de demostraciones grabadas, adecuado para documentar flujos de usuario.
- Procesamiento de expedientes extensos con ventana de 1M de tokens: casos de cumplimiento normativo, análisis de contratos o resúmenes sobre corpus largos donde un contexto grande evita trocear el material.
- Prototipado en entornos de investigación con requerimientos de contenido permisivo: su comportamiento de rechazo reducido lo orienta a pruebas de red teaming o análisis de contenido sensible, siempre con supervisión y cumplimiento legal.
- Despliegue en clústeres con cuantización de 8 o 4 bits: las variantes FP8 y NVFP4 permiten servir el modelo en hardware tipo H100/B200 conmemoria optimizada, escenario de uso típico de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 511 GB; la variante FP8 ronda los 320 GB de pesos, mientras que NVFP4 reduce el espacio a aproximadamente 160-180 GB, a lo que hay que sumar KV cache y activaciones.
- GPU recomendadas: para FP8, clústeres de 4 a 8 GPU tipo H100 (80 GB) o B200; para NVFP4, hardware Blackwell con soporte nativo de FP4; no se recomienda intentar el despliegue en GPUs consumer de 24 GB.
- GPU consumer: no cabe en configuraciones de 24 GB (RTX 4090) ni en 48-80 GB de una sola tarjeta sin cuantización adicional no publicada.
- Opciones de despliegue: la model card no detalla runtimes recomendados; las variantes FP8 y NVFP4 apuntan a despliegue en vLLM o motores compatibles con Transformer y FP8/NVFP4. No se mencionan GGUF, Ollama ni llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored (este) | 320B totales / 18B activos | 1.048.576 | Texto, imagen, vídeo | MIT | Derivado comunitario con LoRA fusionado y abliteration |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos | 1.048.576 | Texto, imagen, vídeo | MIT | Modelo base oficial de Z.ai |
| Otros modelos MoE multimodales de escala similar | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No se dispone de datos comparables en el material |

## Limitaciones y advertencias

- Al tratarse de un derivado no oficial, no dispone de garantía del fabricante original ni de soporte de Z.ai.
- La abliteration y los cambios experimentales de rechazo pueden alterar las salvaguardas originales; es necesario validar los resultados y aplicar medidas de seguridad propias antes de uso en producción.
- El modelo puede seguir generando contenido incorrecto o inapropiado: no se han publicado evaluaciones propias de alucinación ni de seguridad.
- El repositorio tiene 0 descargas y 0 likes, publicado en septiembre de 2026 y actualizado en diciembre de 2026, por lo que la comunidad no lo ha validado ampliamente.
- La lista de idiomas soportados no está disponible; el comportamiento multilingüe no está documentado específicamente para este derivado.
- Licencia MIT heredada del modelo base; es obligatorio adherirse a los términos del upstream (zai-org/GLM-5.3-Flash) y a la legislación aplicable.
- No se deben aplicar de nuevo adaptadores LoRA originales: el LoRA v2 ya está fusionado en los pesos.
- La longitud de contexto real utilizable depende del runtime, la memoria y los ficheros seleccionados; la cifra de 1.048.576 tokens es la del modelo base, no una garantía efectiva en este derivado.

## Enlaces

- [Hugging Face: GCSA-AiLab/GLM-5.3-Flash-Uncensored](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored)
- [Hugging Face: zai-org/GLM-5.3-Flash (modelo base)](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Configuración del modelo base](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json)
- [Documentación de Z.ai para GLM-5.3-Flash](https://docs.z.ai/guides/vlm/glm-5.3-flash)
- [Variante NVFP4](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4)
- [Variante FP8](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8)
- [Guía en inglés](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/en.md)
- [Guía en chino simplificado](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/zh-CN.md)
- [Guía en chino tradicional](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/zh-TW.md)
- [Guía en japonés](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/ja.md)
- [Guía en coreano](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/ko.md)
- [Guía en francés](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/fr.md)
- [Guía en portugués](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/pt.md)
- [Detalles técnicos en inglés](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/technical-en.md)
- [Detalles técnicos en chino simplificado](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/technical-zh-CN.md)
- [Licencia MIT del upstream](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE)
