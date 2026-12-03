# abooka8/Qwen3-8B-BitSurgeon-GGUF

## Resumen

Qwen3-8B-BitSurgeon-GGUF es una cuantización GGUF de precisión mixta del modelo denso Qwen3-8B de Alibaba Qwen, publicada por el usuario abooka8 bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de una receta de cuantización sub-4-bit orientada a preservar la calidad del original manteniendo un presupuesto de bytes equivalente al de una cuantización estándar IQ3_S. El autor denomina a la técnica "BitSurgeon" y la presenta como una alternativa de "equal-byte" con calibración mediante imatrix.

La relevancia de esta publicación es metodológica: el autor documenta explícitamente el protocolo de evaluación (KLD sobre ventanas de Wikitext-2 con referencia FP16, test TOST de equivalencia sobre BFCL v4) y publica artefactos de verificación (manifiesto, pasaporte de certificación, hashes SHA-256). Esto permite auditar la afirmación de que la cuantización no degrada la capacidad de decisión de tool calling más allá de un margen de ±2 puntos porcentuales.

El modelo base Qwen3-8B tiene 8.190.735.360 parámetros, es de tipo denso (transformer) y soporta contexto largo, tool calling y modo de razonamiento. Esta ficha describe la variante GGUF publicada, cuyas capacidades heredan las del modelo base; los datos específicos de la cuantización provienen de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en el ejemplo de ejecución de la model card; el modelo base soporta contextos mayores, valor exacto no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta sub-4-bit ("BitSurgeon", formato por tensor en `recipe.yaml`); candidato principal `bs-2opt-equal-ffn.gguf` con presupuesto de bytes equivalente a IQ3_S; KV cache q8_0 en el ejemplo |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo fichero, 3.788.584.064 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3 con 8.190.735.360 parámetros. La model card menciona también variantes MoE de Qwen3 con atención 3D fusionada, pero el candidato publicado corresponde a la variante densa. No se ha realizado entrenamiento adicional: la publicación consiste en una receta de cuantización aplicada sobre los pesos originales de Qwen/Qwen3-8B.

La innovación técnica es el proceso "BitSurgeon": una asignación de precisión por tensor (mixed-precision) calibrada con una imatrix concreta (SHA-256 `aa352a61...`) y sujeta a un contrato de presupuesto de bytes. El candidato `bs-2opt-equal-ffn.gguf` ocupa 1.081.344 bytes menos que el baseline IQ3_S con la misma imatrix, es decir, es estrictamente menor en tamaño. La evaluación de degradación usa KLD (divergencia KL) sobre ventanas held-out de Wikitext-2 con `llama-perplexity -c 512 --chunks 8` y logits de referencia en FP16: KLD media 0.094604 frente a 0.098711 del stock, y p99.9 de 1.847103 frente a 1.943436. Ambos valores favorecen ligeramente al candidato. No se documentan datos de entrenamiento propios ni fases de RLHF/DPO adicionales, ya que se heredan del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y modo de pensamiento heredados de Qwen3 (etiquetas think del modelo base).
- Tool calling / function calling, con evidencia BFCL v4 publicada en `passport/bfcl_summary.json`.
- Decisión de "cuándo llamar" a una herramienta, certificada mediante test de equivalencia TOST con margen ±2 puntos porcentuales frente al baseline.
- Generación de código y matemáticas (capacidades del modelo base Qwen3-8B; sin benchmarks propios en esta publicación).
- Capacidades multilingües del modelo base; lista exacta de idiomas no disponible.
- Inferencia compatible con endpoints (`endpoints_compatible`) y con llama.cpp `ggml >= 1.0.0`.

## Casos de uso

- Agentes con tool calling en producción: la certificación BFCL v4 con TOST ±2 p.p. permite sustituir un IQ3_S por este candidato en pipelines de agentes sin degradar de forma medible la tasa de decisión de llamada a herramienta, con un fichero algo más pequeño.
- Despliegue en servidores con VRAM limitada: al ser un GGUF sub-4-bit de 3,8 GB, cabe en GPUs de consumo de 8 GB o más y permite servir un modelo de 8B con KV cache q8_0 y contexto de 8.192 tokens.
- Prototipado local con llama.cpp u Ollama: el fichero único y el comando `llama-server` documentado facilitan arrancar un endpoint compatible con OpenAI en estaciones de trabajo sin infraestructura dedicada.
- Evaluación de técnicas de cuantización: los artefactos `recipe.yaml`, `release_manifest.json` y el pasaporte de certificación permiten reproducir el protocolo KLD y comparar recetas de precisión mixta en igualdad de presupuesto de bytes.
- Asistentes conversacionales de contexto medio: 8.192 tokens cubren diálogos multi-turno y resúmenes de documentos moderados; útil para chat interno o atención al cliente con historial acotado.
- Generación de código asistida en entornos con GPU modesta: el modelo base Qwen3-8B tiene buen rendimiento en código, y esta cuantización reduce el coste de memoria a cambio de una degradación KLD documentada y baja.
- Investigación en eficiencia de inferencia: sirve como punto de comparación controlado (mismo imatrix, mismo presupuesto de bytes) para estudiar el impacto de la asignación por tensor en la calidad.

## Benchmarks y rendimiento

Los únicos datos publicados son de divergencia KL y de equivalencia en BFCL v4. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Metrica | Candidato BitSurgeon | Baseline IQ3_S (misma imatrix) |
|---|---|---|
| Tamano de fichero (bytes) | 3.788.584.064 | 3.789.665.408 (delta -1.081.344 B) |
| KLD media (Wikitext-2, FP16 ref.) | 0.094604 | 0.098711 |
| KLD p99.9 | 1.847103 | 1.943436 |
| BFCL v4 "whether-to-call" | certificado TOST ±2 p.p. | referencia |
| Throughput (V100) | ver `passport/bench.json`; valor no incluido en la informacion proporcionada | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB solo para pesos (3,8 GB de fichero); con KV cache q8_0 y contexto de 8.192 tokens, el consumo total se sitúa típicamente en 5-6 GB, dependiendo de la implementación.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el autor cita pruebas en V100. Para mayor throughput, A100 o H100 con `-ngl 99`.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070/4070 y superiores).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-perplexity`), y por extensión Ollama u otros frontends que consuman GGUF estándar. El autor declara compatibilidad con `ggml >= 1.0.0` y excluye `ik_llama`, GGUF fragmentado y AutoRound en la versión 1.0.
- Latencia y throughput: no disponibles en la información proporcionada; se remite a `passport/bench.json`, cuyo contenido no se incluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-BitSurgeon-GGUF (este) | 8,19 B | 8.192 en el ejemplo documentado | GGUF sub-4-bit mixto, 3,8 GB | Apache 2.0 | KLD media 0.0946; BFCL certificado ±2 p.p. |
| Qwen/Qwen3-8B (original) | 8,19 B | contexto nativo del modelo base | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere ~16 GB en BF16 |
| IQ3_S estándar de Qwen3-8B con misma imatrix | 8,19 B | según configuración | GGUF ~3,79 GB | Apache 2.0 | Baseline directo; KLD media 0.0987 |
| Otras cuantizaciones GGUF de Qwen3-8B (Q4_K_M, Q5_K_M) | 8,19 B | según configuración | GGUF 4-5 bits | Apache 2.0 | Mayor tamaño; datos de KLD no disponibles aquí |

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y riesgos de alucinación de Qwen3-8B, que no se documentan en esta publicación.
- La certificación BFCL cubre únicamente la decisión "whether-to-call" con margen ±2 p.p.; no certifica la calidad de los argumentos ni el resultado de tareas multi-paso.
- El protocolo KLD usa ventanas de 512 tokens y 8 chunks sobre Wikitext-2; es una evaluación acotada que puede no reflejar el comportamiento en dominios reales.
- La model card excluye explícitamente de la versión 1.0 la calibración con más de 2.000 trazas de dominio real, MoE no fusionado, SSM/MTP y GGUF fragmentado.
- Contexto documentado de 8.192 tokens en el ejemplo; no se garantiza en esta receta el contexto largo completo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen3-8B y las obligaciones de atribución.
- Publicación con muy poca tracción (184 descargas, 0 likes) y un único autor; conviene validar el fichero contra el SHA-256 publicado antes de desplegarlo.
- Idiomas soportados no declarados en la model card; no asumir cobertura multilingüe sin probarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abooka8/Qwen3-8B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Artefactos de la publicación: `recipe.yaml`, `release_manifest.json`, `passport/bfcl_summary.json`, `passport/certification.json`, `passport/bench.json` (dentro del repositorio de Hugging Face)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
