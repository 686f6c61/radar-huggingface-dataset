# brscnasln/Bilge-9B-base-GGUF

## Resumen
Bilge-9B-base-GGUF es un repositorio de cuantizaciones GGUF de tipo comunitario del modelo BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM. Lo publica el usuario brscnasln como conversión independiente, sin vinculación oficial con TÜBİTAK BİLGEM. El modelo base es un transformer de 9.031.693.312 parámetros (aproximadamente 9B) derivado de la familia Qwen3, orientado a generación de texto y con especial atención al turco.

La relevancia de esta conversión reside en dos aspectos técnicos concretos: preserva el pre-tokenizador nativo `bilge` introducido en llama.cpp (PR #34408), lo que garantiza paridad exacta de IDs de token con el tokenizer de Hugging Face en casos límite del turco (apóstrofos y sufijos como `Ankara'da`, `İstanbul'dan`, `2026'da`), y emplea una importance matrix ponderada hacia el turco para las cuantizaciones IQ4_XS y Q4_K_M.

El modelo base es un modelo de completado de texto puro, sin plantilla de chat, por lo que debe usarse con `llama-completion -no-cnv` o mediante el endpoint `/v1/completions` de `llama-server`. El repositorio ocupa 20,1 GB e incluye tres cuantizaciones más la matriz de importancia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags del repositorio) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 4K, 8K y 16K según cuantización |
| Tipos de cuantizacion | IQ4_XS (4,42 BPW), Q4_K_M (4,89 BPW), Q8_0 (8,50 BPW) |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card de esta conversión no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Los tags del repositorio lo etiquetan como `qwen3`, lo que sugiere una arquitectura transformer de la familia Qwen3 con 9B parámetros, pero no se aportan especificaciones adicionales sobre capas, atención o configuración del modelo.

La innovación técnica documentada en esta conversión es doble. Por un lado, se preserva el pre-tokenizador `bilge` nativo de llama.cpp (commit `ead0e29bd`, build `b13243`), verificado con paridad del 100% de IDs de token frente a `AutoTokenizer` en casos límite del turco. Por otro, las cuantizaciones IQ4_XS y Q4_K_M se generaron con una importance matrix de 252 matrices que cubre las 36/36 capas, calculada sobre 100 fragmentos de 512 tokens (aproximadamente 82,6% prosa diversa de Wikipedia en turco y 17,3% prosa técnica y código en inglés). El fichero `imatrix.gguf` se incluye en el repositorio.

## Capacidades
- Generación de texto por completado (modelo base, sin plantilla de chat).
- Completado de texto en turco e inglés, con tokenización precisa de apóstrofos y sufijos turcos.
- Razonamiento y generación de código en la medida en que el modelo base los soporte; no se documentan capacidades específicas.
- Tool calling / function calling: no disponible (modelo base sin formato de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Completado de texto en turco en producción: el modelo puede usarse vía `/v1/completions` de `llama-server` para autocompletar frases, párrafos o campos de formulario en aplicaciones turcohablantes, aprovechando la paridad exacta de tokenización en sufijos y apóstrofos.
- Generación de borradores editoriales en turco: con la cuantización Q4_K_M y 8K de contexto se pueden generar borradores de artículos o descripciones a partir de un prompt inicial, con un throughput medido de 47,15 t/s en una RTX 4060 Ti.
- Procesamiento de documentos largos en turco: la variante IQ4_XS permite desplegar hasta 16K de contexto con caché KV en Q8_0 en una GPU de 8 GB, útil para resumir o continuar textos extensos.
- Prototipado e investigación sobre modelos turcos: investigadores pueden evaluar el comportamiento del modelo base sin depender de infraestructura de gran escala, gracias a las cuantizaciones de 5 GB.
- Fine-tuning ligero o evaluación comparativa: el fichero Q8_0 (9,6 GB) sirve como referencia de alta precisión para comparar el impacto de la cuantización en tareas turcas.
- Integración en pipelines de generación de código o texto técnico en inglés: la importance matrix incluye un 17,3% de prosa técnica y código en inglés, lo que puede favorecer el completado de fragmentos técnicos.

## Benchmarks y rendimiento
La model card incluye mediciones de rendimiento de inferencia en una NVIDIA RTX 4060 Ti de 8 GB (CUDA 13.5), con `llama-completion -no-cnv --temp 0.0` y el prompt "Türkiye'nin başkenti":

| Cuantizacion | Offload y contexto | VRAM pico | Prompt eval | Generacion |
|---|---|---|---|---|
| IQ4_XS | `-ngl 99` (37/37 GPU), `-c 4096 -fa on -ctk q8_0 -ctv q8_0` | 6.090 MiB (5.089 MiB CUDA0) | 114,93 t/s | 52,11 t/s |
| Q4_K_M | `-ngl 99` (37/37 GPU), `-c 4096 -fa on -ctk q8_0 -ctv q8_0` | 6.580 MiB (5.579 MiB CUDA0) | 107,45 t/s | 47,15 t/s |
| Q8_0 | `-ngl 18` (18/37 GPU), `-c 2048` | 5.861 MiB (4.804 MiB CUDA0) | 33,21 t/s | 9,56 t/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: IQ4_XS requiere unos 6,1 GB de VRAM pico con 4K de contexto y caché KV Q8_0; Q4_K_M unos 6,6 GB en las mismas condiciones; Q8_0 con offload parcial (18/37 capas) unos 5,9 GB.
- GPU recomendadas: RTX 4060 Ti de 8 GB validada por el autor; cualquier GPU consumer con 8 GB o más debería poder ejecutar IQ4_XS y Q4_K_M con contexto moderado. Para Q8_0 completo se recomienda 12-16 GB de VRAM.
- Cabe en GPU consumer: sí, en modelos de 8 GB con las cuantizaciones de 4 bits; el contexto máximo práctico es de 16K (IQ4_XS) y 8K (Q4_K_M) según el autor.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), con requisito de una build que incluya el pre-tokenizador `bilge` (commit `5303dd9c7` o posterior). No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: medidos en RTX 4060 Ti 8 GB, entre 47 y 52 t/s de generación con cuantizaciones de 4 bits y 9,56 t/s con Q8_0 y offload parcial.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-base (esta conversion GGUF) | 9,03B | no disponible (ejemplos hasta 16K) | tr, en | bilge-community-1.0 | Hugging Face (comunidad) |
| Qwen3-8B | ~8B | no disponible en esta ficha | multilingüe | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Llama 3.1 8B | 8B | 128K | multilingüe | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Bilge-9B-base frente a estas alternativas; la comparación se limita a parámetros, licencia e idiomas documentados.

## Limitaciones y advertencias
- Es un modelo base de completado de texto: no soporta plantilla de chat ni formato de instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- No se documentan sesgos conocidos, pero al estar entrenado con peso hacia Wikipedia en turco puede reflejar los sesgos de esa fuente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad.
- Cobertura lingüística limitada a turco e inglés según los metadatos; el rendimiento en otros idiomas no está documentado.
- La licencia `bilge-community-1.0` es una licencia comunitaria con posibles restricciones de uso comercial; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un despliegue en producción.
- Esta conversión es comunitaria e independiente: no está respaldada por TÜBİTAK BİLGEM, y el autor original no garantiza su corrección.
- Requiere una build reciente de llama.cpp con el pre-tokenizador `bilge`; versiones anteriores producirán tokenizaciones incorrectas en turco.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/brscnasln/Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Pull request del pre-tokenizador en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
