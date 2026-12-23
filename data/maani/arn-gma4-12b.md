# Maani/ARN.GMA4-12B

## Resumen

Maani/ARN.GMA4-12B es una redistribución de cuantizaciones GGUF del modelo Gemma 4 12B Unified de Google DeepMind, publicada por el usuario Maani en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos cuantizados derivado de `google/gemma-4-12B-it` y obtenido a partir de los GGUF de Unsloth (`unsloth/gemma-4-12b-it-GGUF`). El repositorio ocupa 19,6 GB y el modelo tiene 11.907.350.576 parámetros.

El modelo base, Gemma 4 12B Unified, es un modelo multimodal de tipo image-text-to-text que procesa texto, imagen, audio y vídeo de forma nativa, sin encoders separados, y genera texto. Pertenece a la familia Gemma 4, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con ventanas de contexto de 128K y 256K tokens según el tamaño, soporte para más de 140 idiomas y modos de razonamiento configurables.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 12B parámetros en hardware de consumo mediante cuantización GGUF, con licencia Apache 2.0 y compatibilidad con endpoints. Es una opción práctica para despliegue local de asistentes multimodales y agentes con tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE) |
| Parámetros totales | 11.907.350.576 (aproximadamente 12B) |
| Parámetros activos | No aplica (variante densa; la familia incluye también variantes MoE como 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia; no se especifica el valor exacto para esta variante de 12B en la información disponible |
| Tipos de cuantización | GGUF (incluye cuantizaciones dinámicas de Unsloth Dynamic 2.0; no se detallan los niveles concretos en la información disponible) |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; no se detalla la lista específica para esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,6 GB; también existen versiones de 16 bits en la colección de Unsloth) |

## Arquitectura y entrenamiento

El modelo base emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales usan Keys y Values unificados y aplican Proportional RoPE (p-RoPE). La variante 12B Unified es multimodal nativa y sin encoders: integra comprensión de audio y visión directamente, lo que reduce el tamaño de despliegue y facilita la ejecución local en dispositivos de consumo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La familia Gemma 4 incluye variantes preentrenadas y ajustadas por instrucciones, con modos de razonamiento configurables y soporte nativo del rol `system`. Esta ficha corresponde a una redistribución cuantizada del modelo ajustado por instrucciones (`google/gemma-4-12B-it`), por lo que hereda las capacidades del modelo base sin entrenamiento adicional documentado por parte del autor de la redistribución.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión multimodal nativa: texto, imagen con soporte de relación de aspecto y resolución variables, vídeo y audio (audio nativo en las variantes E2B, E4B y 12B).
- Generación de código y capacidades agénticas mejoradas, con soporte nativo de function calling.
- Soporte de tool calling y flujos de agentes autónomos con razonamiento multi-paso.
- Capacidades multilingües en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones más estructuradas y controlables.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `image-text-to-text`.

## Casos de uso

- Asistente multimodal local en portátil: el modelo procesa imagen, audio y texto en una sola pasada sin encoders externos, lo que permite construir un asistente de escritorio que responde a capturas de pantalla o notas de voz con una única pila de inferencia.
- Atención al cliente automatizada: con contexto de hasta 256K tokens en la familia y soporte del rol `system`, puede gestionar conversaciones multi-turno largas manteniendo instrucciones de negocio persistentes.
- Generación de código en producción: el soporte nativo de function calling y las mejoras en benchmarks de código permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests o resolución de incidencias.
- Agentes autónomos multi-paso: la combinación de razonamiento configurable, tool calling y contexto largo lo hace adecuado para agentes que planifican, invocan herramientas y verifican resultados en varias iteraciones.
- Análisis de documentos con imágenes: el soporte de relación de aspecto y resolución variables permite procesar capturas, diagramas y páginas escaneadas junto con texto en un mismo flujo.
- Transcripción y comprensión de audio local: al incluir audio nativo en la variante 12B, puede usarse para resumir reuniones o extraer información de grabaciones sin depender de servicios en la nube.
- Despliegue en edge o estación de trabajo: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs de consumo y equipos con memoria limitada, útil para prototipado y demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona mejoras en benchmarks de código y capacidades agénticas para la familia Gemma 4, y enlaza a benchmarks de cuantización de Unsloth Dynamic 2.0, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo GGUF ocupa 19,6 GB, por lo que la cuantización incluida requiere del orden de 12-20 GB de VRAM según el nivel de cuantización y el contexto utilizado.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría esperar compatibilidad con GPUs de consumo de gama alta (por ejemplo, RTX 4090) y GPUs de servidor (A100, H100) para contextos largos.
- ¿Cabe en consumer GPU?: sí, en principio, con cuantizaciones GGUF de 4-8 bits en GPUs con 16-24 GB de VRAM; no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. Unsloth Studio permite ejecutar y ajustar Gemma 4 12B según la documentación enlazada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maani/ARN.GMA4-12B (esta ficha) | ~12B | Hasta 256K en la familia (valor exacto no disponible) | Texto, imagen, audio, vídeo (entrada); texto (salida) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it | ~12B | Hasta 256K en la familia | Texto, imagen, audio, vídeo (entrada); texto (salida) | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/gemma-4-12b-it-GGUF | ~12B | Hasta 256K en la familia | Texto, imagen, audio, vídeo (entrada); texto (salida) | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 26B A4B (MoE) | 26B totales, 4B activos | Hasta 256K | Multimodal | Apache 2.0 | Pesos en Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado por Google DeepMind, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento complejo o con contexto ambiguo.
- Limitaciones de contexto o idioma: el contexto máximo exacto para esta variante de 12B no está confirmado (la familia indica hasta 256K en modelos medianos); el soporte multilingüe se declara para más de 140 idiomas, pero no se detalla la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), por lo que conviene revisar ambas antes de producción.
- Caveats para producción: esta ficha es una redistribución de cuantizaciones GGUF de terceros (Maani) a partir de los GGUF de Unsloth; no hay garantía de mantenimiento, soporte ni actualizaciones. El repo tiene 21 descargas y 0 likes, lo que indica poca validación comunitaria. La cuantización puede degradar ligeramente la precisión respecto al modelo original en 16 bits.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Maani/ARN.GMA4-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Colección Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Colección Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- Guía de ejecución de Gemma 4 12B (Unsloth): https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía MTP (Unsloth): https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Banner de Gemma 4: https://ai.google.dev/gemma/images/gemma4_banner.png
