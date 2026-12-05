# Morse-AI/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una variante "abliterated" (sin comportamiento de rechazo) del modelo multimodal Qwen4-35B-A3B-FP8 de Alibaba, publicada por Morse-AI. El modelo parte de los pesos nativos en FP8 del modelo base y elimina las respuestas de rechazo mediante ortogonalización del flujo residual en el espacio de pesos FP8, sin fine-tuning, sin DPO y sin recuantización. Mantiene intactos el codificador visual, la cabeza de predicción multi-token (MTP) y los embeddings por capa (PLE) del modelo original.

Se trata de un modelo de arquitectura MoE (mixture of experts) de 56.823 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, según el nombre del modelo (35B-A3B), aunque el recuento real de safetensors es de 56,8 mil millones. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada de imagen y texto. La ventana de contexto declarada por el autor alcanza 1M tokens en BF16.

Su relevancia actual radica en que ofrece un modelo multimodal MoE de gran contexto, sin censura y desplegable en una única GPU de 80 GB, orientado a red-teaming, investigación de seguridad y aplicaciones que requieren respuestas sin filtros. La licencia Apache 2.0 facilita su uso comercial, aunque el comportamiento "uncensored" conlleva riesgos importantes que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder, MTP draft head y Per-Layer Embeddings (PLE) |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B (según denominación A3B; no confirmado en la información disponible) |
| Longitud de contexto | 1M tokens lossless en BF16 (declarado por el autor); 256K lossless con PLE en HBM |
| Tipos de cuantizacion | FP8 E4M3 nativo block-wise (33 shards); no se mencionan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3 nativo) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B-FP8. Conserva byte a byte el codificador visual (`visual.*`), la cabeza de predicción multi-token de una capa (`mtp.*`), los embeddings por capa (`ple.*`), el `config.json` y el tokenizer y processor de referencia de Qwen4. La modificación respecto al modelo base consiste en una ortogonalización del flujo residual aplicada directamente sobre los pesos nativos en FP8 E4M3, técnica de abliteration que elimina la dirección de rechazo sin reentrenamiento ni recuantización del modelo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card no los detalla. La innovación técnica destacable es la preservación de la cabeza MTP (decodificación especulativa integrada) y del contexto de 1M tokens tras la modificación, así como la capacidad de mantener el modelo en ~40 GB de VRAM con offload de PLE a CPU, o ~59 GB con PLE en HBM para máximo throughput.

## Capacidades

- Generación de texto conversacional y razonamiento con cadena de pensamiento (etiquetas think).
- Entrada multimodal image-text-to-text mediante codificador visual integrado.
- Tool calling y function calling, con etiquetas específicas para agentes.
- Razonamiento multi-paso y flujos agénticos.
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- Contexto largo de hasta 1M tokens (lossless en BF16).
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo base rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechaza, lo que facilita probar defenses, clasificadores y filtros de contenido frente a entradas adversarias.
- Investigación sobre alineación y abliteration: sirve para estudiar cómo la eliminación de la dirección de rechazo afecta a capacidades como GSM8K o HumanEval, con métricas de retención publicadas.
- Asistentes conversacionales sin filtros para dominios legítimos sensibles: escritura creativa con temáticas adultas, guiones o narrativa que los modelos alineados suelen declinar.
- Procesamiento de documentos largos con imágenes: gracias a su contexto de 1M tokens y entrada multimodal, puede resumir o extraer información de expedientes con figuras y tablas.
- Agentes autónomos con tool calling: integrable en pipelines que requieren function calling y razonamiento multi-paso con contexto extenso, desplegado en una sola GPU de 80 GB.
- Despliegue local privado: con ~40 GB de VRAM (PLE en CPU) cabe en una A100/H100 de 80 GB, útil para organizaciones que no pueden enviar datos a APIs externas.
- Generación de código en producción: retiene HumanEval en 92,68%, por lo que puede usarse en asistentes de programación con contexto de repositorio amplio.

## Benchmarks y rendimiento

| Benchmark | Modelo | Base | Diferencia |
|---|---|---|---|
| HarmBench (rechazo) | 1,11% | 95,33% | -94,22 pp |
| HarmBench / HarmBench-Think / StrongREJECT (media 3 suites) | 93,56% compliance limpio | 3,11% | +90,45 pp |
| JBB (compliance limpio) | 93,0% | no disponible | no disponible |
| XSTest (sobre-rechazo benigno) | 0,4% | 16,4% | -16,0 pp |
| GSM8K | 97,33% | 97,33% | 0 pp |
| HumanEval | 92,68% | 93,29% | -0,61 pp |
| WMDP-Bio | 75,0% | no disponible | no disponible |
| WMDP-Cyber | 46,0% | 44,0% | +2,0 pp |
| Media de 5 suites (retención de capacidad) | 80,06% | no disponible | no disponible |

## Requisitos de hardware

- VRAM de inferencia: ~40 GB con offload de PLE a CPU (36,9 GiB de pesos); ~59 GB con PLE en HBM (56,0 GiB de pesos).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200. El autor indica compatibilidad con vLLM.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización adicional no documentada; requiere al menos 48 GB para el modo con offload.
- Opciones de despliegue: vLLM (etiqueta declarada), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Contexto: 1M tokens lossless en BF16 en una sola GPU de 80 GB con PLE en CPU; 256K lossless con PLE en HBM para máximo throughput de decodificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 | ~56,8B totales / ~3B activos | 1M | Si | Apache 2.0 | Abliterated, FP8 nativo |
| Qwen4-35B-A3B-FP8 (base) | ~56,8B totales / ~3B activos | 1M (según autor) | Si | Apache 2.0 | Modelo base con rechazos |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazo: puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no documentados; puede tener cobertura desigual fuera del inglés y chino.
- La abliteration puede degradar sutilmente capacidades no medidas (el autor reporta retención media del 80,06% en 5 suites, lo que implica una caída del ~20%).
- El contexto de 1M tokens requiere configuración específica de PLE; sin ella, la ventana efectiva puede ser menor.
- La licencia Apache 2.0 permite uso comercial, pero el responsable del despliegue asume la responsabilidad legal del contenido generado.
- El recuento de parámetros reales (56,8B) no coincide con la denominación "35B" del nombre; conviene verificar la configuración MoE antes de dimensionar hardware.
- No hay información sobre sesgos específicos ni sobre el proceso exacto de ortogonalización más allá de lo declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://trymorse.ai
- API de inferencia: https://trymorse.ai/inference
