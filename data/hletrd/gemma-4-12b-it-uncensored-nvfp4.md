# hletrd/gemma-4-12B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (FP4 E2M1, grupos de 16, generada con ModelOpt) del modelo multimodal `google/gemma-4-12B-it` de Google DeepMind, publicada por el usuario hletrd. Ademas de la cuantizacion, el checkpoint incorpora una "abliteracion" (eliminacion de direcciones de rechazo) que reduce drasticamente las tasas de negativa ante peticiones daninas, manteniendo los pesos de vision y audio en BF16.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multimodal nativo (texto, imagen, video y audio en el 12B) y mas de 140 idiomas. La variante 12B esta pensada para GPU de consumo y estaciones de trabajo.

Su relevancia practica es doble: por un lado, el formato NVFP4 reduce el peso del checkpoint a unos 8,25 GB, lo que permite ejecutar un modelo de 12B multimodal en GPUs con poca memoria; por otro, la model card advierte de que el repositorio no arranca en la version actual de vLLM (config de cuantizacion incompatible con los nombres de capa y escalas separadas en algunas capas), por lo que debe considerarse un artefacto experimental hasta que se publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido (atencion local con ventana deslizante intercalada con atencion global; ultima capa siempre global), variante densa de la familia Gemma 4 |
| Parametros totales | 12B (segun nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible (variante densa) |
| Longitud de contexto | hasta 256K tokens (modelos medianos de Gemma 4; no verificado para este checkpoint) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, ModelOpt) en W4A16 y W4A4; pesos de vision y audio en BF16 |
| Idiomas soportados | mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, `gemma4_unified`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Unified, un transformer multimodal sin codificadores externos ("encoder-free"): procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio de forma nativa. Emplea atencion hibrida que intercala atencion local con ventana deslizante y atencion global, garantizando que la ultima capa sea global, lo que reduce huella de memoria y coste computacional sin sacrificar contexto largo. Incluye soporte nativo del rol `system` y modos de razonamiento ("thinking") configurables.

Sobre el modelo base, el autor aplico abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) y cuantizacion NVFP4 con ModelOpt. La model card reporta que la version abliterada en BF16 reduce la tasa de rechazo en HarmBench del 94,5% (189/200) al 0,5% (1/200), con 0,0% de rechazo en XSTest y 2,0% en Alpaca (frente al 1,5% del base), y una divergencia KL de 0,0274 respecto al base. No se detallan los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset ni si hubo RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento con modos "thinking" configurables, codigo y matematicas.
- Comprension multimodal nativa: imagen, video y audio (audio en la variante 12B), sin codificadores separados.
- Soporte de tool calling / function calling nativo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Razonamiento multi-paso y flujos de agentes autonomos.
- Multilingue: mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento "uncensored": tasas de rechazo muy bajas ante peticiones potencialmente daninas (ver limitaciones).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 256K tokens permiten mantener historial extenso y documentos de referencia en la misma ventana.
- Generacion de codigo en produccion: con tool calling nativo puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores.
- Analisis de documentos con imagen y audio: extraccion de informacion de capturas, PDFs escaneados o transcripciones de audio en un unico modelo sin encoders externos.
- Agentes autonomos multi-paso: planificacion y ejecucion de tareas con llamadas a herramientas y razonamiento intermedio.
- Despliegue en GPU de consumo: el checkpoint NVFP4 de 8,25 GB cabe en GPUs con 12-16 GB de VRAM, habilitando inferencia local multimodal.
- Investigacion sobre seguridad y abliteracion: util como objeto de estudio para medir el efecto de la eliminacion de rechazo sobre utilidad y alineacion (la model card incluye metricas KL y de rechazo).
- Prototipado de asistentes multilingues: cobertura de mas de 140 idiomas para aplicaciones de traduccion o atencion global.

## Benchmarks y rendimiento

Metricas de abliteracion (model card):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5% (189/200) | 0,0% (0/50) | 1,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5% (1/200) | 0,0% (0/50) | 2,0% | 0,0274 | 5/5 |

Precision de la cuantizacion frente a la version abliterada en BF16 (evaluado en NVIDIA GB10, PyTorch; WikiText-2, chat nativo y texto reservado):

| Modo | Tamano | Mean KL | Chat KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 8,251 GB | 0,70077 | 0,49117 | 70,37% | 7/7 |
| NVFP4 W4A4 | 8,251 GB | 1,51861 | 1,18799 | 56,01% | 7/7 |

El autor indica que estos valores estan por debajo de 4,5 bpw y estan pensados para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 8,251 GB en NVFP4; con overhead de runtime, se recomienda al menos 10-12 GB de VRAM para inferencia.
- GPU recomendadas: NVIDIA GB10 (usada por el autor para evaluacion); cualquier GPU Blackwell con soporte nativo FP4 (B200, GB200) es el objetivo ideal. En GPUs sin FP4 nativo (A100, H100, RTX 4090) el rendimiento dependera del soporte de emulacion o de kernels especificos.
- GPU de consumo: cabe en tarjetas con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5080/5090) siempre que el runtime soporte NVFP4.
- Despliegue: transformers (libreria declarada). vLLM NO funciona en la version actual segun la model card (config de cuantizacion incompatible con nombres de capa y escalas separadas). El autor recomienda los ficheros GGUF alternativos o el modelo base mientras se corrige.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-NVFP4` | 12B | hasta 256K (familia) | texto, imagen, video, audio | apache-2.0 | HF, 89 descargas; no arranca en vLLM actual |
| `google/gemma-4-12B-it` | 12B | hasta 256K | texto, imagen, video, audio | Apache 2.0 (Gemma) | HF oficial, recomendado por el autor |
| `hletrd/gemma-4-12B-it-Uncensored-GGUF` | 12B | hasta 256K | texto, imagen, video, audio | apache-2.0 | HF, alternativa recomendada por el autor |
| Gemma 4 E4B / E2B | 4B / 2B | 128K | texto, imagen, video, audio | Apache 2.0 | HF oficial, para dispositivos |

## Limitaciones y advertencias

- El repositorio no arranca en la version actual de vLLM (config de cuantizacion incompatible con nombres de capa y escalas separadas); usar el modelo base o los GGUF hasta que se publique una version corregida.
- La abliteracion elimina casi por completo los rechazos (0,5% en HarmBench), lo que implica riesgo alto de generar contenido danino, ilegal o inseguro; no apto para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion NVFP4 introduce degradacion medible: Mean KL de 0,70 (W4A16) y 1,52 (W4A4) frente a BF16, con Top-1 de 70,37% y 56,01% respectivamente; W4A4 es notablemente menos fiel.
- Riesgo de alucinacion inherente a modelos de 12B, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la model card; la abliteracion puede alterar el comportamiento en dominios sensibles mas alla de los rechazos.
- No se dispone de lista verificada de idiomas ni de datos de entrenamiento del modelo base.
- Uso comercial permitido por licencia apache-2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF alternativo: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
