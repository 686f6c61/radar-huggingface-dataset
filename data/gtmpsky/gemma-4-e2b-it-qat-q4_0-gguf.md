# gtmpsky/gemma-4-E2B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E2B-it QAT Q4_0 GGUF es la version cuantizada de 4 bits del modelo Gemma 4 E2B en su variante instruction-tuned, publicada como espejo no modificado del repositorio oficial de Google DeepMind. Se trata de un modelo multimodal any-to-any (entrada de texto, imagen y audio; salida de texto) que emplea Quantization-Aware Training (QAT) para mantener una calidad cercana a bfloat16 mientras reduce drasticamente los requisitos de memoria. El propietario del repositorio es el usuario gtmpsky, que replica el archivo `gemma-4-E2B_q4_0-it.gguf` original.

El modelo pertenece a la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante E2B es la mas pequena, disenada para ejecucion en dispositivos como moviles y portatiles, con una ventana de contexto de 128K tokens, soporte de mas de 140 idiomas y una arquitectura de atencion hibrida que combina atencion local de ventana deslizante con atencion global completa.

Su relevancia actual radica en que permite desplegar un modelo multimodal de Google DeepMind con licencia Apache 2.0 en hardware de consumo mediante GGUF, manteniendo las capacidades de razonamiento configurable (modos de pensamiento), function calling nativo y procesamiento de audio e imagen propios de la familia Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion local de ventana deslizante + atencion global completa) con soporte multimodal |
| Parametros totales | 2.3B efectivos (5.1B con embeddings); metadatos del Hub: 4.628.569.635 |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q4_0 (GGUF); el checkpoint base QAT se publica en versiones Q4_0 sin cuantizar, GGUF Q4_0, mobile-optimized wNa8o8 y compressed-tensors w4a16 |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la capa final sea siempre global. Las capas globales utilizan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo consta de 35 capas y un vocabulario de 262K tokens, con soporte nativo de los roles `system`, `user` y `assistant`, y entrada multimodal de texto, imagen y audio.

La variante QAT ha sido entrenada con Quantization-Aware Training, lo que permite conservar una calidad comparable a bfloat16 con pesos cuantizados a 4 bits. El proceso de entrenamiento completo (numero de tokens, composicion del dataset, y si hubo RLHF o DPO) no esta disponible en la informacion proporcionada. La model card menciona que las versiones QAT de la familia incluyen checkpoints para modelos drafter (decodificacion especulativa) que deben ser compatibles en precision con el modelo objetivo.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas.
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variable.
- Procesamiento de audio nativo (disponible en E2B, E4B y 12B).
- Modos de pensamiento configurables (thinking modes).
- Function calling y tool calling nativo.
- Soporte para agentes y razonamiento multi-paso.
- Capacidad multilingue en mas de 140 idiomas.
- Soporte nativo de system prompt.
- Decodificacion especulativa con modelos drafter compatibles.
- Entrada any-to-any (texto, imagen, audio; salida de texto).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno gracias a su ventana de contexto de 128K tokens y a su soporte nativo del rol `system` para definir el comportamiento del asistente, ademas de function calling para consultar sistemas externos.
- **Asistentes agenticos en movil o portatil**: al ser una variante E2B optimizada para on-device con cuantizacion Q4_0, permite ejecutar agentes con razonamiento multi-paso en hardware de consumo sin conexion a la nube.
- **Analisis de imagenes en aplicaciones de campo**: el modelo admite imagen con relacion de aspecto y resolucion variable, por lo que puede usarse en aplicaciones moviles para describir, clasificar o extraer informacion de fotos en tiempo real.
- **Transcripcion y comprension de audio en aplicaciones locales**: la entrada de audio nativa en E2B permite construir aplicaciones de dictado, accesibilidad o analisis de notas de voz completamente locales.
- **Generacion de codigo asistida en IDE**: con soporte de function calling y 128K de contexto, puede integrarse en flujos de desarrollo para autocompletar, explicar o refactorizar codigo dentro del editor sin depender de servicios en la nube.
- **Procesamiento de documentos largos multilingues**: con 128K de contexto y mas de 140 idiomas, es adecuado para resumir, traducir o responder preguntas sobre documentos extensos en entornos con recursos limitados.
- **Pipelines de CI/CD con verificacion automatizada**: el function calling y los modos de pensamiento permiten usarlo como componente de agentes que revisan codigo o generan cambios controlados en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la familia menciona mejoras en benchmarks de codigo y capacidades agenticas, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3.3 GB, correspondiente a pesos Q4_0; se recomienda al menos 4-6 GB de VRAM para inferencia con contexto moderado, y mas memoria cuanto mayor sea el contexto utilizado.
- GPU recomendadas: RTX 3060/4060 o superiores para uso en consumo; A100, H100 o GPUs de servidor para despliegues con contextos largos o lotes grandes.
- Cabe en GPU de consumo: si, en GPUs consumer con 6 GB o mas de VRAM, y potencialmente en dispositivos integrados que soporten GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI recomiendan las variantes compressed-tensors w4a16 publicadas oficialmente por Google.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it QAT Q4_0 (este) | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en HF y espejo |
| Gemma 4 E4B-it QAT Q4_0 | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en HF |
| Gemma 4 12B Unified QAT Q4_0 | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | GGUF y compressed-tensors |
| Gemma 4 31B Dense QAT Q4_0 | 30.7B | 256K | Texto, imagen | Apache 2.0 | GGUF y compressed-tensors |

La informacion proporcionada no incluye benchmarks comparativos entre estas variantes; la comparativa se limita a parametros, contexto, modalidades y licencia. No se dispone de datos de modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo multimodal entrenado con datos web, son previsibles sesgos culturales y linguisticos.
- Riesgo de alucinacion: como todos los modelos generativos, puede producir contenido incorrecto; la cuantizacion Q4_0 puede introducir degradaciones adicionales frente a bfloat16.
- Limitaciones de contexto o idioma: ventana de 128K tokens en E2B (menor que los 256K de las variantes medias); el soporte de mas de 140 idiomas no garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a los terminos de licencia de Gemma 4 en ai.google.dev; conviene revisar dichos terminos antes de produccion.
- Este repositorio es un espejo no modificado subido por un tercero (gtmpsky), no el repositorio oficial de Google; para produccion se recomienda usar el repositorio oficial `google/gemma-4-E2B-it-qat-q4_0-gguf`.
- La decodificacion especulativa requiere que el modelo drafter sea tambien un checkpoint QAT de la misma precision.
- No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre el uso de RLHF/DPO.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/gtmpsky/gemma-4-E2B-it-qat-q4_0-gguf
- Repositorio oficial: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Coleccion Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
