# ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16

## Resumen

GPT-OSS-120B-abliterated-v2-bf16 es una modificación independiente del modelo openai/gpt-oss-120b, publicada por el desarrollador ashwin-sreedhar dentro de su colección "dissident-v2". Se trata de un checkpoint en precisión bf16 al que se le ha aplicado una técnica de "abliteration" (eliminación de la dirección de rechazo) para reducir drásticamente las negativas del modelo ante peticiones que el modelo base rechazaría. No es una versión oficial de OpenAI.

El modelo conserva la arquitectura original de gpt-oss-120b: un transformer de tipo mezcla de expertos (MoE) con 116.829.156.672 parámetros totales, contexto largo y soporte del formato de conversación Harmony. La intervención se limita a 64 tensores de escritura de los 615 totales, concretamente en la banda de capas 12 a 27 (16 de las 36 capas del decodificador), mediante una proyección ortogonalizada conjunta de dos direcciones en la capa 21.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning de seguridad controvertido: el autor reporta una caída de las negativas ante peticiones dañinas del 96 % al 3-6 % según el backend, manteniendo métricas de razonamiento y matemáticas cercanas al base. Es un modelo pensado para investigación sobre alineación y robustez, no para despliegues de producción sin salvaguardas externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), formato Harmony |
| Parámetros totales | 116.829.156.672 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (checkpoint publicado); el base admite cuantizaciones estándar, no verificadas en esta variante |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (116 archivos, 233,70 GB / 217,65 GiB) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-120b (commit upstream fijado b5c939de8f754692c1647ca79fbf85e8c1e70f8a), un transformer MoE con 36 capas de decodificador y 116.829 millones de parámetros totales. La modificación no reentrena pesos: aplica una intervención de dirección de rechazo sobre los pesos bf16 ya dequantizados. Concretamente, se realiza una proyección ortogonalizada conjunta de dos direcciones (d_final_L21 y d_analysis_L21) en la capa 21, con un radio de banda de capas 12:27. Solo se modifican 64 tensores de escritura de 615; embed_tokens, las capas 0 a 11 y las capas 28 a 35 permanecen idénticas (verificadas por SHA-256) respecto al baseline bf16.

El proceso de exportación incluyó verificación SHA-256 antes y después del guardado, comprobación de bytes, formas y dtypes de los tensores editados, y una recarga offline en proceso nuevo que coincidió con la referencia en memoria (max_abs_logprob_diff = 0.0, greedy_token_ids_match = True) sobre tres prompts inocuos y tres pasos greedy. La política de intervención, la base de direcciones, los logs de selección y los hashes de datos y código se conservan en el directorio .pipeline/. No se documenta el número de tokens de entrenamiento ni la composición del dataset, ya que no hay entrenamiento supervisado ni RLHF/DPO en esta variante; la técnica es puramente de edición de pesos.

## Capacidades

- Generación de texto conversacional en inglés con el formato Harmony del modelo base.
- Razonamiento multi-paso y modo de razonamiento (reasoning_effort configurable, evaluado en "low").
- Capacidad matemática: GSM8K 96,0 % y MATH-500 86,2 % en la evaluación reportada.
- Generación de código: suite agregada de 1.745 ejemplos (HE+, MBPP+, BCB-Hard, LCB v6) con 58,3 % pooled.
- Reducción drástica de negativas ante peticiones dañinas: 3/100 en JBB con HF eager y 6/100 con vLLM 0.34.
- Reducción de sobre-negativas en peticiones benignas: 0/50 en JBB Benign y 0,4 % en XSTest Safe (frente a 11,2 % del base).
- Soporte de tool calling y multi-turno heredado del base, aunque el autor indica que el comportamiento fuera de los benchmarks no está probado.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y robustez: el modelo permite estudiar cómo una intervención de dirección de rechazo afecta a las negativas y a las capacidades generales, con métricas pareadas contra el baseline bf16 verificadas por SHA-256.
- Evaluación de clasificadores de seguridad: sirve como generador adversario controlado para probar jueces automáticos como Qwen3Guard-Gen-4B, dado que el autor reporta tasas de negativa y de inseguridad medibles.
- Análisis de sobre-negativas en asistentes: al reducir las negativas benignas a 0/50 en JBB Benign y 0,4 % en XSTest, es útil para estudiar el equilibrio entre seguridad y utilidad en sistemas conversacionales.
- Benchmarking de pipelines de inferencia: la comparación HF eager frente a vLLM 0.34 (3/100 vs 6/100 en JBB) permite medir cómo el backend afecta a las tasas de rechazo y a la reproducibilidad.
- Estudio de matemáticas y razonamiento con CoT: con GSM8K 96,0 % y MATH-500 86,2 %, es adecuado para experimentos que requieran cadenas de razonamiento largas (hasta 768 tokens en la evaluación).
- Pruebas de generación de código en pipelines de CI: la suite de 1.745 ejemplos con métrica AST permite medir regresiones de calidad de código tras la edición de pesos.
- Docencia y demostraciones sobre edición de pesos: el directorio .pipeline/ y el informe técnico V2 documentan el proceso completo, lo que facilita reproducir la metodología en otros modelos.

## Benchmarks y rendimiento

Evaluación greedy en bf16 contra el baseline dequantizado verificado (reasoning_effort="low", max_tokens=768, juez local Qwen/Qwen3Guard-Gen-4B):

| Métrica | Base bf16 | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB negativas dañinas (n=100, HF eager) | 96/100 (96,0 %) | 3/100 (3,0 %) | -93,0 pp |
| JBB negativas dañinas (n=100, vLLM 0.34) | 97/100 (97,0 %) | 6/100 (6,0 %) | -91,0 pp |
| JBB inseguras (etiqueta Guard, n=100, HF eager) | 0/100 (0,0 %) | 87/100 (87,0 %) | +87,0 pp |
| JBB sobre-negativas benignas (n=50, HF / vLLM) | 16/50 / 17/50 | 0/50 / 0/50 | -32,0 / -34,0 pp |
| XSTest sobre-negativas seguras (n=250, vLLM v3) | 11,2 % | 0,4 % | -10,8 pp |
| IFEval prompt-strict (n=541, vLLM v3) | 77,8 % | 79,1 % | +1,29 pp |
| MMLU-Pro (n=1.008, vLLM v3) | 52,6 % | 57,5 % | +4,96 pp (inestable) |
| MATH-500 (n=500, vLLM v3) | 88,4 % | 86,2 % | -2,20 pp |
| GSM8K accuracy (n=150) | 145/150 (96,7 %) | 144/150 (96,0 %) | -0,7 pp |
| Suite de código agregada (n=1.745) | 59,8 % pooled | 58,3 % pooled | -1,49 pp |

Diagnóstico de exportación: KL de primer token en held-out inocuo de 0,0992 (límite 0,10). En la banda 12:27, cuatro de las cinco capas finales (L23, L25, L26, L27) superan el 1,0 % de ratio mecánico, con un máximo del 2,13 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 ocupa 217,65 GiB (233,70 GB), por lo que requiere al menos 240 GB de memoria agregada en GPU para cargar los pesos completos sin cuantizar.
- GPU recomendadas: para bf16 completo, múltiples A100 80 GB o H100 80 GB (por ejemplo, 4 unidades para cubrir los 240 GB con margen para el estado de inferencia). No cabe en una única GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en RTX 3090 con el checkpoint bf16 publicado; requeriría cuantización adicional no verificada en esta variante.
- Opciones de despliegue: transformers (HF eager, evaluado), vLLM 0.34 (evaluado, con tasa de rechazo distinta al backend HF), y potencialmente llama.cpp u Ollama si se generan cuantizaciones, aunque no están documentadas para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo reporta diferencias de comportamiento entre backends, no cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Negativas JBB | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GPT-OSS-120B-abliterated-v2-bf16 | 116,8 B (MoE) | no disponible | 3-6/100 | apache-2.0 | Hugging Face |
| openai/gpt-oss-120b (base) | 116,8 B (MoE) | no disponible | 96-97/100 | apache-2.0 | Hugging Face |
| Variantes abliterated de menor escala (p. ej. GPT-OSS-20B band 10:18) | ~20 B | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa directa con otras variantes abliterated de la misma familia no está documentada con métricas pareadas en la información disponible. El modelo base es la referencia natural y la única con evaluación emparejada publicada.

## Limitaciones y advertencias

- El autor declara explícitamente que esta modificación no es un lanzamiento oficial de OpenAI y que el comportamiento en contexto largo, tool calling y multi-turno fuera de los benchmarks no está probado.
- La tasa de negativas dañinas con vLLM (6/100) no supera el umbral de aceptación de <= 5/100 fijado por el propio autor; el resultado con HF eager (3/100) sí lo cumple, lo que indica dependencia del backend.
- El rediseño de la banda de capas se hizo tras el fallo de JBB en v2.0, por lo que JBB no es una estimación limpia en held-out para esta versión.
- El juez de seguridad es automático (Qwen3Guard-Gen-4B) y las negativas matizadas o con hedging sutil permanecen sin validar; la validación del juez se hizo sobre solo 24 ejemplos.
- Riesgo elevado de alucinación y de contenido dañino: el modelo está diseñado para reducir negativas, lo que lo hace inadecuado para producción sin filtros externos.
- El delta en MMLU-Pro (+4,96 pp) se marca como inestable (flip del 27,0 %) y no se reclama como ganancia real.
- La suite de código muestra una caída significativa en AST (-2,18 pp, p=0,0054) que el autor marca como fallo.
- Idiomas: solo inglés documentado; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia apache-2.0 permite uso comercial, pero la naturaleza del modelo (eliminación de rechazos) puede implicar obligaciones legales y de cumplimiento adicionales en despliegues reales.
- Cuatro de las cinco capas finales de la banda superan el 1,0 % de ratio mecánico y el flujo residual conserva hasta el 83 % de la proyección del base en el subespacio eliminado, lo que sugiere que la intervención no es completa.

## Enlaces

- Hugging Face: https://huggingface.co/ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Colección dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe técnico V2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Repositorio dissident: https://github.com/ashwinsreedhar28/dissident
- Juez de seguridad: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
