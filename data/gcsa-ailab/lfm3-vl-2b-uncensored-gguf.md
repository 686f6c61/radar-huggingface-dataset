# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF

## Resumen

LFM3-VL-2B-Uncensored-GGUF es una derivación comunitaria, publicada por GCSA-AiLab, del modelo multimodal LiquidAI/LFM3-VL-2B. Se distribuye en formato GGUF y está pensada para ejecución en dispositivos de borde (edge) con entrada conjunta de imagen y texto. El autor aplica modificaciones de tipo Abliterix sobre las proyecciones de atención del modelo base, lo que altera su comportamiento de rechazo y sus salvaguardas.

El modelo base, LFM3-VL-2B, procede de LiquidAI y pertenece a la familia LFM3 (Liquid Foundation Models 3) con capacidades de visión y lenguaje. La derivación conserva la arquitectura y el tamaño del original (2B, según el nombre), pero redistribuye los pesos en cuantizaciones GGUF para facilitar su despliegue en hardware modesto.

Es relevante ahora porque permite ejecutar un modelo visión-lenguaje de 2B parámetros en entornos locales (portátiles, mini-PC, dispositivos embebidos) mediante llama.cpp u Ollama, sin depender de APIs en la nube. La licencia es LFM Open License v1.0, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B, familia LFM3) |
| Parámetros totales | 2B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (múltiples archivos; niveles exactos no disponibles) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos sobre la arquitectura interna del modelo base en la información proporcionada. Por el nombre y la familia (LFM3-VL), se trata de un modelo visión-lenguaje de 2B parámetros, pero no se especifican el tipo de backbone (transformer, SSM o híbrido), la longitud de contexto, el número de tokens de entrenamiento ni la composición del dataset.

La derivación de GCSA-AiLab aplica cambios Abliterix en las proyecciones de atención, una técnica de edición de pesos orientada a reducir el comportamiento de rechazo. La model card advierte explícitamente de que estos cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo, y recomienda validar el formato exacto en la tarea concreta antes de usarlo. No se documentan procesos de RLHF, DPO ni datos de ajuste adicionales.

## Capacidades

- Entrada multimodal imagen-texto: acepta imágenes y texto, con pipeline `image-text-to-text`.
- Generación de texto conversacional (etiqueta `conversational`).
- Comprensión de imágenes y respuesta en lenguaje natural.
- Capacidad multilingüe limitada a inglés y chino.
- Comportamiento de rechazo reducido respecto al modelo base (modificación Abliterix), lo que cambia su respuesta ante solicitudes que el original rechazaría.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni generación de código en la información disponible.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede procesar imágenes y generar descripciones textuales en un portátil o mini-PC con GPU consumer, útil para catalogación de fotos o inventarios visuales sin subir datos a la nube.
- Asistencia visual en dispositivos de borde: al ser un modelo de 2B en GGUF, cabe en hardware embebido para tareas de accesibilidad (lectura de texto en imágenes, descripción de escenas) con latencia baja.
- Análisis de capturas de pantalla en flujos de soporte: permite interpretar imágenes de error o interfaces y generar explicaciones en inglés o chino dentro de un pipeline de atención al cliente.
- Prototipado de aplicaciones visión-lenguaje: sirve como base para experimentar con entrada de imagen y texto en entornos de investigación con recursos limitados, usando llama.cpp u Ollama.
- Filtrado y moderación de contenido visual: la reducción de rechazos permite analizar imágenes que el modelo base podría declinar describir, útil en tareas de revisión de contenido con supervisión humana.
- Evaluación de técnicas Abliterix: investigadores pueden comparar el comportamiento del derivado frente al modelo base LiquidAI/LFM3-VL-2B para medir el efecto de la edición de proyecciones de atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 2B en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1,5-2 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090 y similares) por el tamaño del modelo, aunque no se documenta.
- Opciones de despliegue: llama.cpp, Ollama u otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF (este) | 2B (no verificado) | no disponible | imagen-texto | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | imagen-texto | LFM Open License v1.0 | Hugging Face |
| Alternativas de 2B visión-lenguaje | no disponible | no disponible | imagen-texto | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La modificación Abliterix reduce el comportamiento de rechazo y puede degradar las salvaguardas del modelo base; no es apta para despliegues sin supervisión en entornos sensibles.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia LFM Open License v1.0 con restricciones; revisar los términos antes de cualquier uso comercial.
- Riesgo de alucinación inherente a modelos de 2B parámetros, no cuantificado en la información disponible.
- El recuento de parámetros (2B) procede del nombre del modelo y no está verificado.
- El repositorio ocupa 11,7 GB, lo que implica múltiples archivos GGUF con distintos niveles de cuantización; verificar el archivo seleccionado antes de descargar.
- La model card recomienda validar el formato exacto en la tarea concreta antes de usar el modelo.
- No se documentan sesgos conocidos ni evaluación de seguridad del derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/README_zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/README_zh-Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/pt.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/technical-en.md
- Notas técnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/docs/technical-zh-CN.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/main/LICENSE
