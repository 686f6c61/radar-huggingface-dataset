# intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP4-AutoRound es una version cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por intel-ai mediante la herramienta AutoRound de Intel. El modelo original es un transformer de tipo Mixture of Experts (MoE) con arquitectura híbrida que combina atención lineal y mecanismos de predicción multi-token, disenado para tareas de imagen-texto a texto (image-text-to-text). La cuantizacion aplica MXFP4 (W4A4, group_size 32) con overrides de precision mixta, reduciendo el peso del repositorio a 46,5 GB.

La relevancia de esta ficha radica en que demuestra que la cuantizacion de 4 bits con precision mixta puede preservar casi integramente el rendimiento del modelo original: la recuperacion media sobre los benchmarks reportados es del 99,25%. Esto permite desplegar un modelo MoE de aproximadamente 40.700 millones de parametros totales en infraestructura mas modesta, manteniendo capacidades multimodales y de razonamiento.

El modelo conserva en BF16 los componentes criticos para la calidad (proyecciones de expertos MoE, atencion lineal, torre de vision, embeddings, LM head, router y LayerNorms), mientras que cuantiza a MXFP4 el resto de pesos y a MXFP8 determinados parametros. La licencia es Apache 2.0, lo que facilita su uso comercial con las cautelas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (qwen4_moe) con atencion lineal y prediccion multi-token |
| Parametros totales | 40.717.134.483 (aproximadamente 40,7 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4, group_size 32) con overrides de precision mixta; MXFP8 para otros parametros; BF16 para capas criticas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal y un mecanismo de prediccion multi-token (multi-token prediction). La version cuantizada mantiene en BF16 los componentes mas sensibles: proyecciones de expertos MoE, atencion lineal, prediccion multi-token, LM head, embeddings de tokens, torre de vision, proyecciones de atencion, proyecciones de expertos compartidos, router MoE (gate) y LayerNorms. El resto de parametros se cuantiza a MXFP4, con algunos elementos en MXFP8.

La cuantizacion se genero con AutoRound de Intel usando el metodo RTN (Round-To-Nearest) y el esquema MXFP4, con la opcion `--model_free`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica principal de esta publicacion es la estrategia de precision mixta, que aisla las capas criticas en BF16 para minimizar la perdida de calidad, logrando una recuperacion media del 99,25% respecto al modelo en BF16.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de tareas de conocimiento (MMLU) y sentido comun (HellaSwag, PIQA).
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K).
- Procesamiento multimodal imagen-texto a texto, gracias a la torre de vision conservada en BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.
- Prediccion multi-token como mecanismo de generacion (conservado en BF16).

## Casos de uso

- Asistencia multimodal en atencion al cliente: el modelo puede procesar imagenes adjuntas por el usuario (capturas, fotos de productos) y responder en texto, aprovechando la torre de vision conservada en BF16 para mantener la calidad perceptiva.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados y generacion de resumenes textuales, adecuado por su pipeline image-text-to-text.
- Razonamiento matematico asistido: resolucion de problemas de GSM8K con una recuperacion del 100% respecto al modelo BF16, lo que lo hace apto para tutoria o verificacion de calculos.
- Despliegue en infraestructura con VRAM limitada: al reducir el peso a 46,5 GB en MXFP4, permite servir el modelo en GPUs de 48 GB o en configuraciones multi-GPU mas economicas que el modelo BF16.
- Generacion de codigo y texto tecnico: aunque no se reportan benchmarks de codigo, el modelo conserva las capacidades generales del base y puede integrarse en pipelines de generacion de documentacion o snippets.
- Prototipado de aplicaciones multimodales en investigacion: la licencia Apache 2.0 y el formato compressed-tensors facilitan experimentacion y ajuste fino sobre la version cuantizada.
- Inferencia de alto rendimiento con vLLM: el modelo esta preparado para servirse con vLLM 0.34.0, lo que permite integrarlo en servicios con batching continuo y endpoints compatibles.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP4-Mixed | Recuperacion |
|---|---:|---:|---:|
| GSM8K | 92,80 | 92,80 | 100,00% |
| HellaSwag | 65,14 | 64,14 | 98,47% |
| MMLU | 81,95 | 80,78 | 98,57% |
| PIQA | 80,20 | 79,98 | 99,73% |
| **Media** | **80,02** | **79,42** | **99,25%** |

No se han publicado resultados de benchmarks adicionales (por ejemplo, HumanEval o tareas multimodales) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 46,5 GB en MXFP4, por lo que se requiere al menos esa cantidad de VRAM para cargar los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o GPUs con 48 GB o mas para una sola tarjeta; configuraciones multi-GPU para menor VRAM por dispositivo.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 (24 GB) no puede cargar el modelo completo. Seria necesario tensor parallelism o cuantizacion adicional.
- Opciones de despliegue: vLLM 0.34.0 (recomendado por el autor, con `--language-model-only --dtype bfloat16`); otros motores no confirmados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-AutoRound (este) | 40,7 mil millones | no disponible | Apache 2.0 | safetensors (compressed-tensors) | Cuantizado MXFP4 con precision mixta, recuperacion 99,25% |
| Qwen/Qwen4-35B-A3B (base) | 40,7 mil millones | no disponible | Apache 2.0 | safetensors | Modelo original en BF16, referencia de calidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de informacion fiable sin verificacion.
- Riesgo de generar contenido sesgado, obsceno u ofensivo debido a las limitaciones del modelo base y de sus datasets de ajuste.
- No se dispone de informacion sobre sesgos especificos ni sobre el rendimiento en idiomas distintos del ingles.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que impide planificar cargas de contexto largo con precision.
- La cuantizacion MXFP4 introduce una perdida de calidad del 0,75% de media en los benchmarks reportados; en tareas no evaluadas la degradacion podria ser mayor.
- Aunque la licencia es Apache 2.0, el autor recomienda consultar a un abogado antes de un uso comercial y realizar pruebas de seguridad antes de desplegar.
- El despliegue esta validado para vLLM 0.34.0; otros motores pueden no soportar el formato compressed-tensors con precision mixta.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound (arXiv): https://arxiv.org/abs/2309.05516
