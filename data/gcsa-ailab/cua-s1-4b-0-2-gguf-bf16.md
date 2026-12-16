# GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16

## Resumen

cua-s1-4b-0.2-GGUF-BF16 es una conversión a formato GGUF en precisión BF16 del modelo multimodal cua-s1-4b-0.2, publicado por GCSA-AiLab. El modelo original, desarrollado por cua-ai, está especializado en computer use: procesa capturas de pantalla junto con instrucciones en lenguaje natural para interpretar interfaces gráficas y decidir acciones sobre ellas. Deriva de Qwen/Qwen3.5-4B, sobre el que se ha aplicado un LoRA multimodal de Cua-S1 ya fusionado en los pesos, con un total de 4.205.751.296 parámetros.

El repositorio distribuye únicamente el GGUF en BF16 (unos 8,472 GiB de descarga) junto con el proyector de visión en F16, imprescindible para el procesamiento de imágenes. La relevancia de esta ficha radica en que permite ejecutar un modelo de visión-lenguaje orientado a agentes de escritorio en backends compatibles con GGUF, sin necesidad de infraestructura de servidor dedicada. La licencia Apache-2.0 facilita su uso comercial, aunque el modelo es muy reciente (creado en diciembre de 2026) y no cuenta aún con descargas ni validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basada en Qwen3.5-4B, con LoRA multimodal de Cua-S1 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo) y F16 (proyector de visión mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo multimodal BF16 + proyector mmproj F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros aproximadamente, y le incorpora un adaptador LoRA multimodal procedente de cua-ai/cua-s1-4b-0.2. Ese adaptador, orientado a computer use, ya está fusionado en los pesos finales, de modo que el repositorio no requiere cargar LoRA por separado. El pipeline declarado es image-text-to-text, con entrada de imágenes (capturas de pantalla) y texto, y salida de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del proyector de visión más allá de su formato F16 en GGUF. El proceso de conversión a GGUF y la fusión del LoRA son las únicas innovaciones técnicas documentadas en la información disponible.

## Capacidades

- Procesamiento de imagen y texto: entrada de capturas de pantalla junto con instrucciones en lenguaje natural (pipeline image-text-to-text).
- Computer use: interpretación de interfaces gráficas para decidir acciones sobre ellas, según la especialización declarada del modelo base cua-s1.
- Generación de texto conversacional: el tag conversational indica soporte para diálogo.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque la orientación a computer use implica toma de decisiones secuenciales.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatización de tareas de escritorio: el modelo recibe capturas de pantalla y genera instrucciones o acciones para operar aplicaciones, aprovechando su especialización en computer use.
- Agentes de navegador: interpretación de páginas web renderizadas para extraer información o completar formularios en flujos automatizados.
- Asistentes de soporte visual: análisis de capturas enviadas por usuarios para diagnosticar errores de interfaz y proponer pasos de resolución.
- Pruebas de interfaz asistidas: generación de descripciones y comprobaciones sobre estados de pantalla en pipelines de QA visual.
- Documentación de procesos: conversión de secuencias de capturas en instrucciones paso a paso para manuales de usuario.
- Despliegue local en equipos de desarrollo: al ser un GGUF de 4B en BF16, puede ejecutarse en estaciones de trabajo con GPU de gama alta o en backends de inferencia local compatibles con visión, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa unos 8,472 GiB en BF16; con la sobrecarga de contexto y del proyector F16, se recomienda al menos 12-16 GB de VRAM para una ejecución cómoda.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16 sin cuantizar; GPUs con 16 GB o más para el modelo completo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores (por ejemplo, RTX 4080/4090); en tarjetas de 8-12 GB requeriría cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: backends GGUF compatibles con Qwen3.5 vision y carga de proyector mmproj (el autor menciona oMLX); llama.cpp y otros motores GGUF con soporte multimodal son candidatos, aunque no se confirma compatibilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1-4b-0.2-GGUF-BF16 | 4,2B | no disponible | Computer use, visión-lenguaje | Apache-2.0 | GGUF BF16 en HF |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Modelo base multimodal | no disponible | HF |
| cua-ai/cua-s1-4b-0.2 | ~4B | no disponible | Computer use, visión-lenguaje | no disponible | HF |

El modelo base Qwen3.5-4B carece de la especialización en computer use que aporta el LoRA de Cua-S1, mientras que cua-ai/cua-s1-4b-0.2 es el modelo original sin conversión a GGUF. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; en tareas de computer use, errores de interpretación de la pantalla pueden derivar en acciones incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribución al redistribuir; el software de ejecución tiene sus propios términos.
- Caveats para producción: el repositorio solo incluye el GGUF BF16 y el proyector F16; es obligatorio cargar el mmproj para procesar imágenes. El autor advierte que una descarga correcta no garantiza que un backend concreto pueda ejecutar el modelo, y que el tamaño en disco excluye la memoria en tiempo de ejecución. El modelo es muy reciente y no tiene validación comunitaria (0 descargas, 0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo original cua-ai/cua-s1-4b-0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Repositorio Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16/blob/main/LICENSE
- Guía original (GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
