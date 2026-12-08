# gxenos/gemma4-26b-byte258-init

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, diseñado para procesar texto e imagen y generar texto. Emplea una arquitectura Mixture-of-Experts (MoE) con 25.200 millones de parámetros totales y 3.800 millones activos por token, lo que permite un despliegue con coste computacional cercano a un modelo de 4B manteniendo la capacidad de uno de 26B. Soporta una ventana de contexto de 256.000 tokens y mantiene soporte multilingüe en más de 140 idiomas.

La variante aquí descrita (`gxenos/gemma4-26b-byte258-init`) es un fine-tuning del modelo base `google/gemma-4-26B-A4B` realizado por el usuario gxenos, con la etiqueta `halo` y el sufijo `byte258-init`, que sugiere una inicialización orientada a tokenización a nivel de byte o a un vocabulario de 258 entradas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un experimento reciente y sin validación comunitaria.

La relevancia de esta ficha reside en documentar tanto las capacidades del modelo base Gemma 4 26B A4B como las particularidades de este fine-tuning, cuya model card reutiliza en gran medida el material promocional de Google sin detallar el proceso de ajuste. El tamaño del repositorio es de 51,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (MoE) y atención híbrida (sliding window local + atención global) |
| Parametros totales | 25.806.834.992 (25,8B, según safetensors); 25,2B según model card |
| Parametros activos | 3,8B por token (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | no disponible (no se especifican en la información proporcionada) |
| Idiomas soportados | más de 140 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos del modelo base: 30 capas, ventana deslizante de 1024 tokens, vocabulario de 262.000 tokens, encoder de visión de ~550M de parámetros, modalidades texto e imagen (sin audio en esta variante).

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B emplea una arquitectura MoE con 30 capas y 128 expertos totales, de los cuales 8 se activan por token más un experto compartido, resultando en 3,8B de parámetros activos sobre 25,2B totales. La atención es híbrida: intercala capas con sliding window attention local (ventana de 1024 tokens) con capas de atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo incorpora un encoder de visión de aproximadamente 550M de parámetros para el procesamiento de imágenes.

No se dispone de información sobre el proceso de entrenamiento específico de este fine-tuning: la model card no detalla el número de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. La etiqueta `halo` y el sufijo `byte258-init` no vienen explicados en la documentación proporcionada, por lo que se desconoce qué modificación concreta introduce el autor sobre el modelo base. El modelo base, según Google DeepMind, está diseñado como razonador con modos de pensamiento configurables y soporte nativo de system prompt.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes).
- Procesamiento de imagen con soporte de relación de aspecto y resolución variables, además de vídeo.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling para flujos agénticos.
- Soporte de razonamiento multi-paso orientado a agentes autónomos.
- Capacidades multilingües en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Procesamiento de audio: no disponible en esta variante (solo en E2B, E4B y 12B).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256.000 tokens de ventana, manteniendo el hilo de la conversación y el rol de sistema para definir el tono y las políticas de respuesta.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, con un coste de inferencia contenido al activar solo 3,8B de parámetros.
- Análisis de documentos con imágenes: la combinación de texto e imagen permite extraer información de facturas, informes escaneados o capturas de pantalla y resumirlos en texto estructurado.
- Agentes autónomos multi-paso: el soporte de function calling y razonamiento configurable permite construir agentes que planifican, invocan herramientas y verifican resultados en dominios como investigación o automatización de tareas.
- Asistencia en investigación multilingüe: con más de 140 idiomas, puede resumir y traducir documentación técnica o científica entre idiomas manteniendo terminología especializada.
- Despliegue en estación de trabajo con GPU de consumo: al activar solo 3,8B de parámetros, es viable en entornos con VRAM limitada frente a modelos densos de tamaño comparable, sirviendo para prototipado local de asistentes multimodales.
- Procesamiento de vídeo para moderación o descripción: el soporte de vídeo del modelo base permite generar descripciones o etiquetas de contenido audiovisual en pipelines de catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors ocupan 51,6 GB en precisión original (probablemente bf16); en cuantización de 8 bits requeriría aproximadamente 26 GB y en 4 bits alrededor de 13-15 GB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: para precisión completa, A100 80GB o H100; para cuantización 8 bits, A100 40GB o RTX 6000 Ada; para cuantización 4 bits, RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits en RTX 4090/3090, siempre que el runtime soporte MoE de forma eficiente.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama para cuantizaciones GGUF (aunque no se confirma la disponibilidad de GGUF para este fine-tuning).
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3,8B activos, el throughput debería ser sustancialmente mayor que el de un denso de 26B, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Modalidades |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (este fine-tuning) | 25,8B | 3,8B | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 31B Dense | 30,7B | 30,7B (denso) | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 12B Unified | 11,95B | 11,95B (denso) | 256K | Apache 2.0 | Texto, imagen, audio |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | denso | 128K | Apache 2.0 | Texto, imagen, audio |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. La comparativa se limita a especificaciones estructurales.

## Limitaciones y advertencias

- Fine-tuning sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia pública de su calidad ni de que supere al modelo base.
- Proceso de ajuste no documentado: se desconoce el dataset, la metodología y el propósito de la etiqueta `halo` y del sufijo `byte258-init`, lo que impide evaluar riesgos de degradación o sobreajuste.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones específicas para esta variante.
- Sesgos: no documentados para este fine-tuning; el modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados en la información disponible.
- Idiomas: aunque el modelo base soporta más de 140 idiomas, no se confirma que el fine-tuning preserve ese soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4 de Google, que conviene revisar para confirmar compatibilidad.
- Contexto: los 256K tokens son del modelo base; no se confirma que el fine-tuning los mantenga operativos.
- Sin soporte de audio en esta variante (solo texto e imagen).

## Enlaces

- Hugging Face: https://huggingface.co/gxenos/gemma4-26b-byte258-init
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
