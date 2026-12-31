# fran8713/gemma-4-E2B-it

## Resumen

Gemma 4 E2B es un modelo multimodal de Google DeepMind, publicado como pesos abiertos y del que existe una variante ajustada por instrucciones. El repositorio analizado, `fran8713/gemma-4-E2B-it`, es un fine-tune del modelo base `google/gemma-4-E2B` con licencia Apache 2.0, orientado a tareas de extremo a extremo que aceptan texto, imagen y audio como entrada y generan texto como salida.

Se trata de un modelo de 35 capas con un diseno hibrido de atencion: capas de atencion local de ventana deslizante de 512 tokens alternadas con capas de atencion global, de modo que la capa final es siempre global. Incluye alrededor de 150 millones de parametros en el codificador de vision y unos 300 millones en el codificador de audio, y emplea Per-Layer Embeddings (PLE) para mejorar la eficiencia en dispositivos locales.

Su relevancia actual radica en que ofrece una ventana de contexto de 128.000 tokens y soporte multilingue amplio con un coste de inferencia reducido, lo que lo hace apto para ejecucion local en portatiles y equipos de consumo. No obstante, el repositorio no publica informacion de entrenamiento, resultados de benchmarks ni detalles del proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window + global), codificadores dedicados de vision y audio, y Per-Layer Embeddings (PLE) |
| Parametros totales | 5.123.178.051 (3.000 millones aproximadamente, segun los metadatos del Hub; el modelo se describe con 2,3B parametros efectivos y 5,1B con embeddings) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4); no se especifica la lista exacta en este repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la capa final sea global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo incorpora Per-Layer Embeddings (PLE), un mecanismo que proporciona a cada capa un embedding propio por token, con tablas de embedding de gran tamano cuyo consumo se limita a consultas rapidas. Esto explica la diferencia entre los parametros efectivos (2,3B) y los parametros totales con embeddings (5,1B).

Segun la informacion disponible, el modelo base es `google/gemma-4-E2B`, un modelo multimodal que acepta texto, imagen y audio y genera texto. El repositorio `fran8713/gemma-4-E2B-it` es un fine-tune del mismo. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se informa sobre innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto con soporte de modo de razonamiento configurable (etiquetas think).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo en la familia E2B, E4B y 12B.
- Capacidades de programacion y agenticas, con mejoras en benchmarks de codigo segun la documentacion.
- Function calling nativo para construccion de agentes autonomos.
- Soporte nativo del rol `system` en conversaciones.
- Soporte multilingue en mas de 140 idiomas.
- Capacidades multi-turno gracias a la ventana de 128.000 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128.000 tokens, lo que permite mantener el historial completo de una sesion sin truncar informacion relevante.
- Asistentes de accesibilidad: con entrada de audio e imagen, puede transcribir y describir contenido visual y auditivo en tiempo real para usuarios con discapacidades, con inferencia local en portatiles.
- Analisis de documentos con imagenes: al admitir texto e imagen de entrada, permite extraer informacion estructurada de capturas, formularios y graficos en un unico paso de inferencia, con soporte multi-idioma.
- Generacion de codigo asistida: el function calling nativo y el modo de razonamiento facilitan integrar el modelo en pipelines de CI/CD o editores para sugerencias de codigo y revisiones automaticas.
- Despliegue en dispositivos edge: los parametros efectivos de 2,3B y el diseno PLE lo hacen viable en portatiles y moviles para aplicaciones de resumen local sin conexion, reduciendo la exposicion de datos.
- Agentes autonomos de tareas web: el soporte del rol `system` y de function calling permite construir agentes que navegan, extraen y ejecutan acciones encadenadas en entornos con requisitos de privacidad.
- Traduccion y transcripcion multilingue: con soporte de mas de 140 idiomas y entrada de audio, resulta adecuado para transcripcion y traduccion de reuniones en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval o GSM8K, ni tablas comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, un modelo de 5,1B parametros en FP16 necesitaria aproximadamente 10,2 GB de VRAM; en cuantizacion de 8 bits, alrededor de 5,1 GB; en 4 bits, en torno a 2,6 GB. Estas cifras no estan confirmadas para este modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano efectivo (2,3B) y el diseno para dispositivos locales, es razonable esperar ejecucion en GPU de consumo como RTX 4090 (24 GB) o superiores, aunque no se confirma en la documentacion.
- Opciones de despliegue: transformers (biblioteca indicada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con modelos de la misma categoria o tamano.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- La model card del repositorio es una copia de la documentacion de la familia Gemma 4, sin informacion especifica del fine-tune sobre datos, metodologia o evaluaciones.
- No se detallan sesgos conocidos ni limitaciones especificas de idioma, mas alla de la afirmacion general de soporte en mas de 140 idiomas.
- La licencia declarada en el repositorio es Apache 2.0, pero la model card enlaza a la licencia especifica de Gemma 4; conviene verificar cual aplica al uso comercial.
- El modelo es un fine-tune no oficial de Google DeepMind; la calidad y el comportamiento respecto al modelo base no estan verificados.
- No se proporcionan cuantizaciones disponibles ni pesos en formato GGUF.
- Los parametros efectivos (2,3B) difieren de los parametros totales con embeddings (5,1B); las estimaciones de memoria deben basarse en el total.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fran8713/gemma-4-E2B-it
- Repositorio del modelo base: https://huggingface.co/google/gemma-4-E2B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
