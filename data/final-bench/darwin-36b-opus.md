# FINAL-Bench/Darwin-36B-Opus

## Resumen

Darwin-36B-Opus es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 34.660.610.688 parámetros totales, desarrollado por FINAL-Bench mediante su motor de evolución Darwin V7. Se obtiene por recombinación de dos modelos padre públicos: Qwen3.6-35B-A3B (base, con atención híbrida y 256 expertos enrutados) y una variante del mismo modelo destilada en razonamiento a partir de Claude 4.6 Opus. El resultado conserva la topología de expertos del padre base y el comportamiento de cadena de pensamiento del padre de razonamiento.

El modelo resuelve el problema de obtener un razonamiento de alto nivel sin reentrenar: el proceso de "cría evolutiva" es automático y produce un checkpoint en bfloat16 desplegable en menos de una hora sobre una sola GPU. Declara un 88,4% de precisión en GPQA Diamond, lo que lo sitúa en el primer nivel de la tabla publicada por el autor, empatado con Qwen3.5-397B-A17B pese a tener una décima parte de los parámetros.

Es relevante ahora porque combina tres factores poco frecuentes en modelos abiertos: licencia Apache 2.0, contexto de 262K tokens y modo de razonamiento (etiquetas think) con soporte multilingüe en nueve idiomas. La familia incluye variantes cuantizadas para CPU y móvil (POCKET) y una variante con conocimiento inyectado en inferencia (ColdWeight), lo que amplía sus escenarios de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (qwen3_5_moe_text), 256 expertos enrutados |
| Parametros totales | 34.660.610.688 (36B nominales) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | BF16 nativo; GGUF para las variantes POCKET (CPU y iPhone); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, ru, ar (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en variantes derivadas |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atención híbrida y 256 expertos enrutados, heredado del padre Qwen3.6-35B-A3B. Solo 3B parámetros están activos por token, lo que reduce el coste computacional de inferencia frente a un denso de 36B. La innovación central no es arquitectónica sino de combinación: Darwin V7 recombina los pesos de dos padres del mismo linaje (base y variante destilada en razonamiento) para producir un descendiente que preserva la fidelidad estructural de la topología de expertos del padre base y el comportamiento de cadena de pensamiento del padre de razonamiento.

El padre de razonamiento es una destilación de Claude 4.6 Opus sobre la misma base, de modo que el modelo final hereda patrones de razonamiento destilados sin un ciclo adicional de RLHF o DPO documentado. El proceso de cría es completamente automático y genera un checkpoint bfloat16 desplegable en menos de una hora en una sola GPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del algoritmo de fusión más allá de la descripción evolutiva.

## Capacidades

- Generación de texto conversacional y razonamiento avanzado con modo de pensamiento (etiquetas think) y cadena de pensamiento destilada.
- Razonamiento científico de nivel graduado: física, química y biología (GPQA Diamond).
- Capacidades multilingües en inglés, chino, coreano, japonés, alemán, francés, español, ruso y árabe.
- Manejo de contexto largo de hasta 262K tokens para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Razonamiento científico y revisión técnica: el modelo puede responder preguntas de nivel graduado en física, química y biología con un 88,4% declarado en GPQA Diamond, adecuado para asistentes de investigación y validación de hipótesis.
- Análisis de documentación extensa: con 262K tokens de contexto puede procesar manuales, expedientes o bases de código completas en una sola pasada sin fragmentación.
- Asistencia multilingüe en atención al cliente: cubre nueve idiomas, lo que permite un único modelo para mercados de Europa, Asia y Oriente Medio.
- Despliegue en hardware limitado: al activar solo 3B parámetros, es viable en GPU de gama media y, mediante las variantes POCKET en GGUF, en CPU o iPhone con llama.cpp estándar.
- Generación de contenido técnico y divulgativo: su modo de razonamiento permite producir explicaciones paso a paso verificables en dominios científicos.
- Investigación sobre fusión de modelos: sirve como caso de estudio reproducible de cría evolutiva (Darwin V7) para equipos que investigan merging y destilación.
- Sistemas con conocimiento actualizable: la variante ColdWeight inyecta hechos desde un almacén externo en inferencia, útil para dominios con datos cambiantes sin reentrenar.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Darwin-36B-Opus | Referencia en la tabla del autor |
|---|---|---|
| GPQA Diamond (accuracy) | 88,4% | Qwen3.5-397B-A17B: 88,4%; TNSA/NGen-4: 90,1%; TNSA/NGen-4-Pro: 91,1% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 69 GB solo para pesos (36B × 2 bytes), más overhead de contexto; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Al activar 3B parámetros por token, el coste computacional de inferencia es bajo, pero la memoria residente sigue siendo la de los 36B completos en BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) solo con cuantización agresiva.
- Cabe en GPU de consumo únicamente mediante cuantización GGUF de las variantes POCKET; el checkpoint BF16 original no cabe en 24 GB.
- Opciones de despliegue: transformers (librería declarada), llama.cpp para las variantes GGUF, y endpoints compatibles; vLLM, TGI y Ollama no se confirman en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-36B-Opus | 36B totales / 3B activos | 262K | 88,4% | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B | 397B | no disponible | 88,4% | no disponible | Hugging Face |
| TNSA/NGen-4 | no disponible | no disponible | 90,1% | no disponible | no disponible |
| TNSA/NGen-4-Pro | no disponible | no disponible | 91,1% | no disponible | no disponible |

Darwin-36B-Opus iguala en GPQA Diamond a un modelo diez veces mayor con una fracción de los parámetros activos, y ofrece licencia Apache 2.0 y contexto de 262K. Los datos de los competidores en la tabla proceden de la propia model card y no se han verificado de forma independiente.

## Limitaciones y advertencias

- El 88,4% en GPQA Diamond es un dato declarado por el autor y marcado como no verificado; conviene tratarlo con cautela hasta replicación independiente.
- Solo se publica un benchmark; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que limita la evaluación global.
- Riesgo de alucinación inherente a los modelos destilados en razonamiento; el modo de pensamiento no garantiza corrección factual.
- Sesgos conocidos: no documentados en la información disponible.
- El contexto de 262K puede degradar la calidad en los extremos de la ventana; no se aportan mediciones de recuperación en contexto largo.
- Aunque la licencia es Apache 2.0, el linaje incluye una destilación de razonamiento de Claude 4.6 Opus; conviene revisar las condiciones de los modelos padre antes de uso comercial a gran escala.
- El checkpoint BF16 requiere hardware de gama alta (80 GB); el despliegue en consumo depende de variantes cuantizadas externas al repo principal.
- Soporte de tool calling y agentes no confirmado; verificar antes de integrarlo en pipelines de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Padre base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Padre de razonamiento destilado: https://huggingface.co/hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled
- Demo CPU POCKET: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR MLX (iPhone): https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Variante ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Hermano Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Colección familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Paper referenciado (arXiv): arxiv:2605.14386
