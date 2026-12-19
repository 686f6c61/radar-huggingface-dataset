# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX

## Resumen

LFM3-VL-2B-Uncensored-MLX es un derivado comunitario del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab. El modelo original combina el modelo de lenguaje LFM3 de Liquid AI con un codificador de visión propio para comprensión de imágenes y vídeo en el dispositivo, y esta variante aplica modificaciones "Abliterix" en las proyecciones de atención para reducir los comportamientos de rechazo (refusal) del modelo base. Se distribuye en formato MLX, orientado a la ejecución en hardware Apple Silicon.

El repositorio actúa como archivo que agrupa varias cuantizaciones (4-bit, 6-bit, 8-bit y BF16) con un tamaño total de 9,2 GB, por lo que el autor recomienda descargar únicamente la variante deseada. El modelo base tiene aproximadamente 1,92B de parámetros en total (1,73B de lenguaje, 164M de codificador visual y 25M de proyector) y una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada. Es relevante para desarrolladores que necesitan un modelo de visión-lenguaje pequeño y ejecutable localmente, sin las restricciones de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language: LFM3 (lenguaje) + codificador visual propio + proyector (según el modelo base) |
| Parametros totales | ~1,92B (1,73B lenguaje + 164M vision + 25M proyector, según el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, vídeo, texto y salida) |
| Tipos de cuantizacion | 4-bit, 6-bit, 8-bit y BF16 (variantes MLX) |
| Idiomas soportados | en, zh (etiquetas del repo); el modelo base declara 16 idiomas |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | MLX (safetensors); variantes 4-bit, 6-bit, 8-bit y BF16 |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B acopla el modelo de lenguaje LFM3 de Liquid AI con un codificador de visión propio y un proyector de 25M de parámetros, orientado a la comprensión de imagen y vídeo en el dispositivo. La variante publicada por GCSA-AiLab introduce cambios "Abliterix" en las proyecciones de atención, una técnica de edición de pesos que busca suprimir la dirección de rechazo aprendida durante el alineamiento, sin reentrenar el modelo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la arquitectura multimodal y el procesador de vídeo del modelo original, que muestrea dos fotogramas por segundo por defecto. Los cambios de abliteración pueden alterar el comportamiento de rechazo y las salvaguardas, por lo que el autor recomienda validar el formato exacto en la tarea concreta antes de usarlo.

## Capacidades

- Generación de texto e interacción conversacional multimodal (entrada imagen/texto, salida texto).
- Comprensión de imágenes: lectura de documentos, gráficos y capturas de aplicaciones.
- Comprensión de vídeo: el procesador del modelo base muestrea dos fotogramas por segundo, que consumen parte de la ventana de contexto.
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Razonamiento visual y respuesta a preguntas sobre contenido visual.
- Capacidades multilingües: el modelo base declara 16 idiomas; este repositorio etiqueta en y zh.
- Comportamiento de rechazo reducido respecto al modelo original (efecto de la abliteración).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con soporte visual: el modelo puede analizar capturas de pantalla o fotos enviadas por el usuario y responder en conversaciones multi-turno, aprovechando la ventana de 128.000 tokens para mantener contexto largo.
- Procesamiento de documentos en el dispositivo: extracción y resumen de información de documentos escaneados, facturas o gráficos en un Mac con Apple Silicon, sin enviar datos a la nube.
- Accesibilidad: descripción automática de imágenes y vídeos para personas con discapacidad visual, ejecutándose localmente en hardware de consumo.
- Análisis de capturas de aplicaciones: interpretación de interfaces de usuario para tareas de automatización o soporte técnico, gracias a la capacidad de leer pantallas descrita para el modelo base.
- Moderación y análisis de contenido visual con menor sesgo de rechazo: la variante sin censura permite analizar contenido que el modelo original rechazaría, útil en flujos de revisión internos.
- Prototipado de asistentes multimodales en edge: desarrollo de aplicaciones de visión-lenguaje en dispositivos Apple con las variantes 4-bit u 8-bit según el presupuesto de memoria.
- Investigación sobre alineamiento y abliteración: comparar el comportamiento del modelo original frente a esta variante para estudiar el efecto de la edición de pesos en las proyecciones de atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene ~1,92B de parámetros y el repositorio ofrece variantes 4-bit, 6-bit, 8-bit y BF16 en formato MLX.
- GPU recomendadas: hardware Apple Silicon (MLX); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; las variantes de 4-bit y 8-bit están pensadas para reducir el consumo de memoria.
- Opciones de despliegue: MLX (formato nativo del repositorio); vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX (este) | ~1,92B (base) | 128.000 tokens | lfm1.0 | Derivado comunitario con abliteración, formato MLX |
| LiquidAI/LFM3-VL-2B | ~1,92B | 128.000 tokens | lfm1.0 | Modelo base oficial, sin modificación de rechazo |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración modifica las proyecciones de atención y puede afectar el comportamiento de rechazo y las salvaguardas; el autor recomienda validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta variante.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la ventana de 128.000 tokens es compartida entre imágenes, fotogramas de vídeo, texto y salida; los fotogramas de vídeo consumen parte de ella.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse las condiciones de uso comercial en el archivo LICENSE del repositorio.
- El repositorio es un archivo de 9,2 GB con varias cuantizaciones; descargar la variante concreta para evitar descargas innecesarias.
- El modelo está orientado a MLX (Apple Silicon); su uso en otras plataformas no está documentado en la información disponible.
- Los idiomas etiquetados en este repositorio son en y zh, aunque el modelo base declara 16 idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Variante 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Variante 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Variante 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/README_zh-CN.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Notas técnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/LICENSE
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/main
