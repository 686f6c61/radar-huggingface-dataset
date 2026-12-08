# Catmeow233/TLC-Research

## Resumen

TLC-2B es un modelo de lenguaje causal bilingüe (chino-inglés) de 2.026 millones de parámetros totales entrenado desde inicialización aleatoria por el autor independiente Catmeow233. Se trata de un modelo base de preentrenamiento, sin ajuste por instrucciones, diseñado explícitamente como artefacto de investigación para reproducir entrenamiento en una sola GPU, estudiar el aislamiento de expertos y comparar el comportamiento de distintos mecanismos de enrutamiento.

La arquitectura es un transformer decoder-only de 24 capas con anchura 2.048, 16 cabezas de consulta y 4 cabezas KV (GQA), que almacena dos conjuntos de expertos SwiGLU (uno por idioma) y selecciona uno de ellos por prompt mediante el router CREST. Cada ruta de ejecución emplea 1.153.533.952 parámetros, aproximadamente el 57 % del total almacenado. Incorpora además un calibrador de salida denominado SPARC y comparte la matriz de embeddings de entrada y salida con un vocabulario de 16.384 tokens.

El checkpoint publicado corresponde al hito de 1.000 millones de posiciones objetivo de entrenamiento (500 millones en chino y 500 millones en inglés), y el autor indica que hay un continued pretraining de 5,70 mil millones de tokens en curso, con planes de extensión a 6,7 mil millones. Es relevante ahora como caso de estudio abierto (licencia MIT) sobre arquitecturas con expertos por idioma y enrutamiento por prompt, no como modelo listo para producción: el propio autor documenta repetición severa, errores factuales y fallos aritméticos en la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con dos conjuntos de expertos SwiGLU (por idioma) y router CREST |
| Parametros totales | 2.026.016.902 (2.021.754.880 según model card, sin router ni calibrador) |
| Parametros activos | 1.153.533.952 por ruta (aprox. 57 % del total) |
| Longitud de contexto | 1.024 tokens (prompt + continuación en generación por lotes, con padding a la izquierda) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 con tensores FP32 para RMSNorm, frecuencias rotatorias, router y calibrador; carga en FP32 para CPU sin soporte BF16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 4,1 GB), requiere `trust_remote_code=True` |
| Capas / anchura | 24 capas, dimensión 2.048 |
| Cabezas de atención | 16 query heads, 4 KV heads (GQA) |
| Dimensión intermedia SwiGLU | 5.888 por experto |
| Vocabulario | 16.384 tokens, embeddings de entrada y salida compartidos |
| Librería | transformers (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only de 24 capas con atención de grupo de consultas (16 cabezas de consulta y 4 de clave-valor) y FFN de tipo SwiGLU con dimensión intermedia de 5.888. La particularidad estructural es el almacenamiento de dos juegos completos de expertos SwiGLU, uno para chino y otro para inglés: en cada inferencia se ejecuta una sola ruta, seleccionada por el router CREST a partir de los primeros 32 tokens no de padding del prompt, y esa elección se mantiene durante toda la generación. El router puede forzarse pasando `expert_id=0` (chino) o `expert_id=1` (inglés). Sobre la salida se aplica un calibrador de logits llamado SPARC, desactivable con `apply_sparc=False`.

El entrenamiento se realizó en una única RTX 5090 con un esquema en dos fases: primero 500 millones de posiciones objetivo en entrenamiento conjunto alternando chino e inglés, y después, con el tronco congelado, 250 millones adicionales por cada experto idiomático, hasta sumar 1.000 millones de posiciones (500 por idioma). El optimizador Muon se usó para las matrices y AdamW para embeddings y parámetros de normalización durante la fase conjunta. El coste total reportado es de 11,601 horas de actualización, 13,004 horas contando evaluación, checkpoints y recuperación, con un pico de memoria asignada de 24,569 GiB. El autor menciona un experimento de control independiente de 20 millones de parámetros en el que una alternativa densa con Muon y almacenamiento compartido obtuvo menor NLL en ambos paneles lingüísticos, lo que acota las conclusiones que pueden extraerse de esta arquitectura.

## Capacidades

- Generación de texto causal bilingüe chino-inglés en modo continuación de prompt.
- Enrutamiento de experto por prompt con selección automática (CREST) o forzada (`expert_id`).
- Selección determinista del experto durante toda la generación, lo que permite experimentos controlados de aislamiento por idioma.
- Evaluación de pérdida condicionada: al pasar `labels` con enrutamiento ciego, solo se calculan los targets posteriores a los primeros 32 tokens válidos.
- Decodificación greedy y por nucleus sampling, con caché KV (`use_cache=True`).
- Inferencia en CPU con pesos en FP32 y en GPU con mezcla BF16/FP32.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No dispone de ajuste por instrucciones ni de alineación por RLHF/DPO.

## Casos de uso

- Reproducción de entrenamiento en una sola GPU: el paquete incluye los módulos Python necesarios y el autor documenta el entorno exacto (PyTorch 2.11.0, Transformers 5.18.0, Tokenizers 0.23.2, Safetensors 0.8.0), lo que permite replicar el pipeline de preentrenamiento en hardware de consumo.
- Investigación sobre aislamiento de expertos: comparar el comportamiento del experto chino frente al inglés con el mismo prompt y medir diferencias de perplejidad, repetición y coherencia entre rutas.
- Evaluación comparativa de mecanismos de enrutamiento: el router CREST puede sustituirse o compararse con enrutamiento forzado por `expert_id`, y el autor publica el panel de aciertos ciegos (64/64 en ambos idiomas en todos los hitos).
- Estudio de calibración de logits: SPARC puede activarse o desactivarse para medir su efecto sobre la distribución de salida y la calidad de la generación sin reentrenar.
- Referencia de línea base para modelos bilingües pequeños: con 2.026 millones de parámetros y contexto de 1.024 tokens, sirve como punto de comparación para arquitecturas MoE o densas de tamaño similar en experimentos académicos.
- Docencia y divulgación técnica: el modelo ilustra de forma compacta conceptos como GQA, SwiGLU, enrutamiento por prompt, embeddings compartidos y calibración de salida, con código de carga mínimo y licencia permisiva.
- Pruebas de robustez y análisis de fallos: los ratios de repetición documentados (70,6 % greedy y 47,1 % nucleus en chino; 82,7 % y 30,2 % en inglés) permiten validar métricas de detección de repetición y estudiar modos de fallo típicos de modelos base pequeños.

## Benchmarks y rendimiento

El autor publica únicamente pérdida (NLL en nat/token objetivo) sobre un panel propio de 64 documentos por idioma, con prefijo de 32 tokens y 97 tokens objetivo por documento. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

| Endpoint de entrenamiento | NLL chino | NLL inglés | Acierto de enrutamiento ciego (zh / en) |
|---|---:|---:|---|
| 250M | 3,79998 | 3,55608 | 64/64 · 64/64 |
| 500M | 3,41512 | 3,23744 | 64/64 · 64/64 |
| 750M | 3,10931 | 3,23744 | 64/64 · 64/64 |
| 1B (publicado) | 3,10931 | 3,03038 | 64/64 · 64/64 |

Métricas de repetición en generación (16 prompts por idioma, hasta 128 tokens nuevos):

| Idioma | Repetición de cuádruplas, greedy | Repetición de cuádruplas, nucleus |
|---|---:|---:|
| Chino | 70,6 % | 47,1 % |
| Inglés | 82,7 % | 30,2 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4,1 GB solo para pesos, más caché KV y activaciones; el repo ocupa 4,1 GB en disco. El pico de memoria reportado durante el entrenamiento fue de 24,569 GiB, no aplicable a inferencia.
- GPU de referencia del autor: RTX 5090 para el entrenamiento completo.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM o más en BF16 se dispone de margen para el contexto de 1.024 tokens; en GPUs de 6 GB puede requerir FP32 parcial o carga por capas.
- CPU: soportada explícitamente; con `dtype=torch.float32` en equipos sin soporte BF16, a costa de mayor uso de memoria y menor throughput.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica la integración directa en esos motores.
- Latencia y throughput: no disponibles. El autor no publica tiempos de generación por token ni cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos por token | Contexto | Idiomas | Licencia | Enrutamiento |
|---|---:|---:|---:|---|---|---|
| TLC-2B (este modelo) | 2.026 M | 1.154 M | 1.024 | zh, en | MIT | CREST por prompt, experto por idioma |
| TinyLlama-1.1B | 1.100 M | 1.100 M | 2.048 | en (multilingüe limitado) | Apache 2.0 | denso |
| Qwen2.5-1.5B | 1.540 M | 1.540 M | 32.768 | multilingüe | Apache 2.0 | denso |
| SmolLM2-1.7B | 1.710 M | 1.710 M | 8.192 | en (multilingüe limitado) | Apache 2.0 | denso |

La comparación es estructural: TLC-2B almacena más parámetros que estos modelos densos de tamaño similar, pero activa menos por token (1.154 M) y ofrece un contexto mucho más corto (1.024 tokens). No hay datos de benchmarks comunes que permitan comparar calidad de forma directa, y los modelos citados cuentan con ajuste por instrucciones mientras que TLC-2B es un base de preentrenamiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional.
- Repetición severa documentada por el autor: 70,6 % de cuádruplas repetidas en greedy y 47,1 % en nucleus para chino; 82,7 % y 30,2 % para inglés.
- Errores factuales y aritméticos reconocidos explícitamente en la model card; el ejemplo citado de comparación de horarios de tren falla.
- Contexto muy limitado: 1.024 tokens en total (prompt más continuación), insuficiente para documentos largos o conversaciones multi-turno.
- Solo dos idiomas (chino e inglés); no hay evidencia de capacidades en castellano ni en otras lenguas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python incluido en el repositorio; conviene auditar los dos módulos antes de desplegarlo.
- El checkpoint corresponde al hito de 1.000 millones de posiciones; hay un continued pretraining de 5,70 mil millones de tokens en curso, por lo que los pesos publicados quedarán desactualizados y las métricas no son representativas de la versión futura.
- El propio autor reporta que un control denso de 20 millones de parámetros con Muon superó a esta arquitectura en NLL en ambos idiomas, lo que limita las conclusiones sobre la eficacia del diseño de expertos por idioma.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; la ausencia de alineación y las tasas de repetición hacen desaconsejable su uso en producción sin evaluación adicional.
- Sin datos publicados de sesgos, toxicidad ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Catmeow233/TLC-Research
- Documento técnico citado en la model card: TECHNICAL_DRAFT.md (incluido en el repositorio, ruta relativa al mismo)
- Licencia MIT: LICENSE (incluida en el repositorio)
- Repositorio de referencia para citas indicado por el autor: Catmeow233/6767-Model (checkpoint TLC-2B Base, 1B-token preview, 2026)
