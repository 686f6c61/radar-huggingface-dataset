# balllvin/d1-omni-600M-MLX-8bit

## Resumen

`balllvin/d1-omni-600M-MLX-8bit` es una cuantización en 8 bits del modelo `LiquidAI/d1-omni-600M` de Liquid AI, publicada por el usuario `balllvin` en formato MLX para su ejecución en Apple Silicon. El modelo base pertenece a la familia d1-omni, orientada a tareas de decisión multimodal (image-text-to-text), lo que lo sitúa como una alternativa compacta para pipelines donde se combinan entradas visuales y texto en entornos con recursos limitados.

La relevancia de esta variante radica en el formato: MLX permite ejecutar el modelo de forma nativa en chips Apple (M1/M2/M3/M4), y la cuantización 8-bit reduce el peso del repositorio a 1,6 GB, facilitando su despliegue en portátiles y estaciones de trabajo sin GPU dedicada. Al tratarse de una cuantización de terceros sobre un modelo base con licencia `lfm1.0`, conviene revisar las condiciones de uso antes de integrarlo en producción.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `d1_omni`; el modelo base se asocia a la familia Liquid d1-omni) |
| Parametros totales | 600M (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `lfm1.0` (etiqueta `license:other`) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `LiquidAI/d1-omni-600M` en la información proporcionada. Las etiquetas del repositorio indican `d1_omni`, `liquid` y `mlx-vlm`, lo que sugiere un modelo multimodal de la familia Liquid AI compatible con la librería `mlx-vlm` para inferencia de visión-lenguaje en Apple Silicon. El pipeline declarado es `image-text-to-text`.

Tampoco se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La única información técnica concreta es que se trata de una cuantización en 8 bits del modelo base, con código personalizado (`custom_code`) y pesos en safetensors adaptados a MLX.

## Capacidades

- Procesamiento de entradas imagen-texto y generación de texto a partir de ellas (`image-text-to-text`).
- Tareas de decisión multimodal, según la denominación `decision` en las etiquetas del repositorio.
- Ejecución nativa en Apple Silicon mediante MLX y `mlx-vlm`.
- Soporte de cuantización 8-bit para reducir huella de memoria.
- Idiomas: únicamente inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión avanzada, audio: no disponible en la información proporcionada.

## Casos de uso

- **Clasificación y decisión sobre imágenes en dispositivos Apple**: el modelo puede recibir una imagen y texto asociado para emitir una decisión o etiqueta, aprovechando el formato MLX para ejecutarse localmente en un Mac sin GPU dedicada.
- **Asistentes locales de análisis visual**: integrado en aplicaciones de escritorio para Mac, permite describir o interpretar imágenes sin enviar datos a la nube, gracias a los 1,6 GB de pesos en 8 bits.
- **Prototipado rápido de pipelines VLM**: investigadores que trabajan con `mlx-vlm` pueden usar esta variante para validar flujos image-text-to-text en Apple Silicon antes de escalar a modelos mayores.
- **Automatización de tareas de inspección visual**: en escenarios donde se requiere una decisión binaria o categórica a partir de una imagen y una instrucción textual, el modelo compacto reduce coste de inferencia.
- **Evaluación comparativa de cuantizaciones**: sirve como referencia para medir la pérdida de calidad de la cuantización 8-bit frente al modelo base `LiquidAI/d1-omni-600M` en tareas multimodales.
- **Aplicaciones educativas o de demostración**: por su tamaño reducido y ejecución local, es adecuado para talleres y demos sobre modelos de visión-lenguaje en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,6 GB de pesos en 8 bits, más overhead de runtime MLX (no disponible con precisión).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA/AMD.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior.
- Opciones de despliegue: MLX y `mlx-vlm`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/d1-omni-600M-MLX-8bit | 600M (sin verificar) | No disponible | safetensors (MLX, 8-bit) | lfm1.0 | Gated en Hugging Face |
| LiquidAI/d1-omni-600M | 600M (sin verificar) | No disponible | No disponible | lfm1.0 | Modelo base en Hugging Face |
| Otras variantes MLX de modelos VLM pequeños | No disponible | No disponible | safetensors (MLX) | Variable | No disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible en la información proporcionada.
- **Riesgo de alucinación**: no evaluado en la información disponible; como todo VLM pequeño, puede generar descripciones incorrectas de imágenes.
- **Idioma**: solo inglés; no hay soporte declarado de castellano.
- **Licencia**: `lfm1.0` (etiqueta `license:other`); es necesario revisar las condiciones antes de uso comercial, especialmente al tratarse de una cuantización de terceros.
- **Acceso restringido**: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- **Cuantización de terceros**: el autor `balllvin` no es Liquid AI; la calidad de la cuantización 8-bit no está verificada oficialmente.
- **Recuento de parámetros sin verificar**: el tamaño de 600M proviene del nombre del modelo y no ha sido confirmado.
- **Formato MLX**: no es portable a entornos NVIDIA/AMD sin conversión adicional.
- **Uso en producción**: al no haber benchmarks ni documentación de entrenamiento, se recomienda validación propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/d1-omni-600M-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
