# IteraCompute/Relic-Y2K-20B-Chat-FP8

## Resumen

Relic-Y2K-20B-Chat-FP8 es la cuantización dinámica en FP8 (formato E4M3 con bloques de peso de 128×128) del modelo de razonamiento Relic-Y2K-20B-Chat, publicada por IteraCompute sobre el checkpoint base de GeneralReasoning. El modelo original es un LLM conversacional de 20.356 millones de parámetros orientado a razonamiento con "conocimiento congelado" en el año 2000 (point-in-time), es decir, entrenado para razonar sin información posterior a esa fecha.

La relevancia de esta versión reside en la eficiencia de despliegue: reduce el peso de 37,92 GiB en BF16 a 20,06 GiB en FP8 (-47,10 %), con una fidelidad de reconstrucción medida de 31,55 dB de SQNR medio, lo que permite ejecutarlo en una única GPU de 24 GB como la RTX 4090, L4, A10G o RTX 3090. Mantiene en BF16 nativo los módulos críticos (embeddings de vocabulario de 131K, lm_head, 200 capas de RMSNorm Q/K y el plugin de atención de ventana deslizante Y2kSwaForCausalLM).

Está pensado para servir con vLLM o SGLang, con soporte de contexto de hasta 32.768 tokens y licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención de ventana deslizante (Y2kSwaForCausalLM, plugin de código personalizado); familia Qwen3 según tags |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según configuración de ejemplo en vLLM/SGLang) |
| Tipos de cuantizacion | FP8 E4M3 FineGrainedFP8 con weight_block_size [128, 128] y activación dinámica; módulos protegidos en BF16 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,06 GiB / 21,54 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 20,36B parámetros de la familia Qwen3, con una variante de atención de ventana deslizante implementada mediante código personalizado (Y2kSwaForCausalLM). La cuantización de IteraCompute aplica FP8 E4M3 con bloques de 128×128 sobre 350 proyecciones lineales, dejando en BF16 nativo los subsistemas sensibles: los embeddings y la cabeza de salida (vocabulario de 131K), 200 capas de RMSNorm Q/K, todas las normas residuales y los plugins de atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El rasgo distintivo declarado es su naturaleza "point-in-time": un modelo de razonamiento con conocimiento limitado al año 2000, orientado a tareas de razonamiento histórico o contrafactual. La cuantización reporta una SQNR media de 31,5507 dB (mínima 31,5368 dB), equivalente a un RMSE del 2,645 %, validada con la herramienta `validate_artifact --format fp8`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think), según los tags del modelo.
- Razonamiento "point-in-time" con conocimiento acotado al año 2000.
- Generación de código y matemáticas (capacidad implícita en la familia Qwen3, no verificada en la model card).
- Soporte de contexto largo de hasta 32.768 tokens.
- Compatibilidad con endpoints OpenAI y despliegue en vLLM y SGLang.
- No se declara soporte de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Razonamiento histórico y contrafactual: el modelo puede analizar escenarios "qué habría pasado si" sin contaminación de información posterior al año 2000, útil en investigación educativa, simulaciones y análisis de historia contrafactual.
- Atención al cliente en inglés y chino: conversaciones multi-turno con hasta 32.768 tokens de contexto, desplegable en una sola GPU de 24 GB con vLLM y `--max-model-len 32768`.
- Generación de código en entornos con restricciones de conocimiento temporal: pipelines que requieren respuestas coherentes con un corte de conocimiento pre-2000, por ejemplo para documentación o migraciones de sistemas legados.
- Investigación sobre sesgos temporales: comparar el comportamiento de un modelo con conocimiento congelado frente a modelos actuales para estudiar cómo la información posterior afecta al razonamiento.
- Despliegue en hardware de consumo: inferencia local en RTX 4090 o RTX 3090 (24 GB) mediante vLLM o SGLang, con un peso de 20,06 GiB que deja margen para la caché KV.
- Evaluación de cuantización FP8: referencia práctica para medir el impacto de FineGrainedFP8 [128×128] sobre un modelo de 20B con SQNR de 31,55 dB.
- Servicio de API compatible con OpenAI: integración en aplicaciones existentes mediante endpoints compatibles y despliegue con `--trust-remote-code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento reportada es la fidelidad de cuantización: SQNR medio de 31,5507 dB, mínimo de 31,5368 dB y RMSE equivalente del 2,645 % frente al checkpoint BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,06 GiB de pesos en FP8 más caché KV; el autor indica que cabe en una GPU de 24 GB con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: RTX 4090, L4, A10G, RTX 3090 (todas de 24 GB). Para mayor margen de contexto o concurrencia, A100 o H100 de 40/80 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 de 24 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 32768 --gpu-memory-utilization 0.90 --trust-remote-code`) y SGLang (`python -m sglang.launch_server --context-length 32768`). Requiere `--trust-remote-code` por el plugin de atención personalizado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor huella: versiones NVFP4 y MXFP4 del mismo modelo, publicadas por IteraCompute para GPU de 12–24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-FP8 (este) | 20,36B | 32.768 | FP8 E4M3 + BF16 protegido | Apache 2.0 | Hugging Face |
| Relic-Y2K-20B-Chat (base) | 20,36B | no disponible | BF16 (37,92 GiB) | Apache 2.0 | Hugging Face |
| Relic-Y2K-20B-Chat-NVFP4 | 20,36B | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Relic-Y2K-20B-Chat-MXFP4 | 20,36B | no disponible | OCP MXFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Conocimiento congelado en el año 2000: el modelo no conoce hechos posteriores, lo que lo hace inadecuado para preguntas sobre eventos recientes salvo que se le proporcione el contexto.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a modelos conversacionales; no se han publicado evaluaciones de fiabilidad.
- Requiere `--trust-remote-code` por el plugin Y2kSwaForCausalLM, lo que implica ejecutar código personalizado del repositorio.
- La cuantización FP8 introduce un error de reconstrucción del 2,645 % (RMSE); puede afectar a tareas sensibles a la precisión numérica.
- No se declara soporte de tool calling, function calling ni capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-FP8
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Versión NVFP4: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-NVFP4
- Versión MXFP4: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-MXFP4
- Colección de cuantizaciones de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
