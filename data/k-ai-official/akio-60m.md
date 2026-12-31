# K-Ai-Official/AKIO-60M

## Resumen
AKIO-60M es un modelo de lenguaje causal de tipo decoder-only desarrollado por K-Ai (Kortex AI), presentado como el mayor de la familia AKIO tras AKIO-10M y AKIO-30M. Cuenta con 58.638.848 parámetros (58,64M) verificados de forma programática y fue entrenado desde inicialización aleatoria, sin pesos preentrenados de otros modelos, sobre texto en indonesio, inglés y japonés.

El modelo emplea una arquitectura Transformer con pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados y sin sesgos, con 16 capas, dimensión oculta de 512, 8 cabezas de atención y FFN de 1536. Su tokenizador es un SentencePiece BPE de 8000 piezas con byte-fallback reutilizado de AKIO-10M, y su ventana de contexto es de 512 tokens.

Se publica como modelo base para investigación y educación, no como asistente conversacional ni para producción. La relevancia de esta ficha radica en documentar un checkpoint entrenado desde cero con un presupuesto muy corto (49.152.000 tokens vistos, aproximadamente 0,8 tokens por parámetro frente a la regla habitual de unas 20), lo que permite ilustrar los límites prácticos de un entrenamiento insuficiente en modelos pequeños multilingües.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados y sin sesgos |
| Parametros totales | 58.638.848 (58,64M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en fp16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors) con archivo config.json y módulo akio_model.py propio |

## Arquitectura y entrenamiento
La arquitectura es un Transformer causal decoder-only con dimensión oculta de 512, 16 capas, 8 cabezas de atención y dimensión intermedia FFN de 1536. Usa RMSNorm en configuración pre-norm, RoPE como codificación posicional, activación SwiGLU, embeddings de entrada y salida atados y ausencia de términos de sesgo en las capas lineales. El tokenizador es SentencePiece BPE con 8000 piezas y byte-fallback, reutilizado del modelo K-Ai-Official/AKIO-10M.

El entrenamiento optimiza cross-entropy de siguiente token con AdamW, calentamiento más decaimiento coseno y recorte de gradiente, en precisión mixta torch.float16 sobre una Tesla T4. Se ejecutaron 3000 pasos de optimización con batch de 16 por 2 acumulaciones y 512 tokens, sobre un corpus de 47.473.648 tokens y 49.152.000 tokens vistos en total. Los datos provienen de Wikimedia Wikipedia en id, en y ja, TinyStories (inglés) y GSM8K (inglés), sin datos privados. La evaluación se realizó con MMMLU (ID_ID y JA_JP), cais/mmlu y GSM8K, aunque el autor no publicó puntuaciones de esos conjuntos más allá de la pérdida.

Cabe destacar que se trata de una ejecución corta: 0,8 tokens por parámetro, lejos de la regla orientativa de unas 20, por lo que el checkpoint está infratentrenado. El propio autor indica que usó el mismo presupuesto de tokens y los mismos datos que AKIO-10M y AKIO-30M, de modo que las diferencias entre los tres modelos reflejan principalmente el tamaño.

## Capacidades
- Generación de texto autorregresiva en indonesio, inglés y japonés, con dominio conversacional limitado a continuaciones de tipo base LM.
- Razonamiento aritmético básico: GSM8K se incluyó en el entrenamiento y se usa también en evaluación, si bien no se han publicado métricas de exactitud.
- Modelado de lenguaje de dominio general y educativo a partir de Wikipedia en tres idiomas.
- Capacidad multilingüe restringida a id, en y ja, con un vocabulario compartido de 8000 piezas.
- No dispone de tool calling, function calling, modo de razonamiento explícito (etiquetas think), visión, audio ni capacidades de agente.
- No está ajustado para seguir instrucciones: es un modelo base, no un chat.
- Requiere código propio de inferencia (akio_model.py); no es compatible con el AutoModel de transformers.

## Casos de uso
- Investigación educativa sobre entrenamiento desde cero: el checkpoint, junto a AKIO-10M y AKIO-30M, permite estudiar el efecto del tamaño del modelo con un presupuesto de tokens idéntico, útil en asignaturas de aprendizaje profundo y en laboratorios de formación.
- Análisis de scaling en modelos diminutos: sirve para reproducir curvas de pérdida y perplejidad en el rango 10M-60M parámetros en tres idiomas, con datos públicos y trazables.
- Evaluación de tokenizadores multilingües: con un vocabulario SentencePiece de 8000 piezas y byte-fallback en id, en y ja, permite comparar eficiencia de compresión y pérdida por token frente a otros vocabularios en el mismo corpus.
- Desarrollo de pipelines de formación: el proyecto incluye config.json, dataset_manifest.json, license_report.md y evaluation_report.json, lo que facilita la auditoría de licencias de los conjuntos de datos y la reproducibilidad del experimento.
- Prototipado de continuaciones de bajo coste en CPU o GPU consumer: al ocupar 0,2 GB en el repositorio y 58,64M parámetros, es viable ejecutarlo en equipos modestos para pruebas de humo de infraestructura o de carga de safetensors.
- Punto de partida para ajuste fino exploratorio: aunque infratentrenado, puede servir como base inicial en experimentos de LoRA o ajuste completo sobre corpus pequeños para medir aprendizaje en contextos de recursos mínimos.
- Referencia de licenciamiento y atribución: el modelo y sus datos tienen licencias cc-by-sa-4.0, GFDL, cdla-sharing-1.0 y MIT según el componente, por lo que es útil como caso de estudio de obligaciones de compartición en modelos abiertos.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 2,890 |
| Perplejidad de validación (por token) | 17,993 |
| Pérdida en texto de GSM8K-test (held-out) | 1,898 |

Mediciones sobre ventanas de 512 tokens con pérdida media de siguiente token. El autor advierte de que la perplejidad por token depende del tokenizador y no debe compararse con modelos que usen otro tokenizador. No se publicaron resultados de accuracy en MMLU, MMMLU, GSM8K, HumanEval ni de seguimiento de instrucciones; la información disponible no incluye resultados de benchmarks estándar más allá de las tres métricas anteriores.

## Requisitos de hardware
- Inferencia en fp16 con 58,64M parámetros: suelen bastar menos de 1 GB de memoria (unos 117 MB solo en pesos, más activaciones y caché KV para 512 tokens).
- GPU recomendadas: se entrenó en Tesla T4; para inferencia sirve cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) o incluso CPU.
- Cabe en GPU consumer sin problema por tamaño; la limitación práctica es la compatibilidad de software, no la memoria.
- Opciones de despliegue: no es compatible con vLLM, TGI ni transformers al uso, porque la arquitectura es personalizada. La vía indicada es cargar el repo con huggingface_hub.snapshot_download, importar akio_model.py, construir AkioModel con AkioConfig y cargar model.safetensors con safetensors.torch. Ollama y llama.cpp no tienen soporte publicado de esta arquitectura; no se documenta conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| AKIO-60M | 58,64M | 512 | id, en, ja | cc-by-sa-4.0 | Hugging Face (K-Ai-Official) | Arquitectura propia, 49,15M tokens vistos |
| AKIO-30M | no disponible en esta ficha | no disponible | id, en, ja | cc-by-sa-4.0 | Hugging Face (K-Ai-Official) | Mismo presupuesto y datos que AKIO-60M |
| AKIO-10M | no disponible en esta ficha | no disponible | id, en, ja | cc-by-sa-4.0 | Hugging Face (K-Ai-Official) | Origen del tokenizador reutilizado |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No se han facilitado comparables externos |

La comparación externa con modelos de contexto similar no está disponible en la información suministrada; la única referencia directa son los dos modelos anteriores de la propia familia AKIO, de los que no se indican parámetros ni métricas en esta ficha.

## Limitaciones y advertencias
- Checkpoint infratentrenado: 49,15M tokens vistos equivalen a unos 0,8 tokens por parámetro, muy por debajo de las orientaciones habituales (unas 20), lo que produce texto fluido pero factualmente incorrecto.
- Alucinación y repetición: las generaciones de ejemplo del autor incluyen hechos falsos (por ejemplo, una capital de Francia incorrecta) y bucles repetitivos.
- No es un asistente conversacional ni está listo para producción; el propio autor lo etiqueta como modelo base para investigación y educación.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos o diálogos extensos.
- Cobertura idiomática restringida a indonesio, inglés y japonés; no se ha evaluado su comportamiento en castellano.
- Sin evaluación publicada de seguimiento de instrucciones, comprensión lectora ni generación de código.
- Licencia cc-by-sa-4.0 en el modelo y licencias heterogéneas en los datos (cc-by-sa-3.0 y gfdl para Wikipedia, cdla-sharing-1.0 para TinyStories, MIT para GSM8K), con posibles obligaciones de atribución y compartición igual que pueden afectar al uso o redistribución.
- Arquitectura personalizada: no funciona con AutoModel de transformers ni con servidores estándar de inferencia; requiere el script akio_model.py y un entorno con sentencepiece 0.2.3, safetensors 0.8.0, datasets 5.0.1, PyTorch 2.14.1+cu130 y Python 3.13.18.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-60M
- Modelo AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Modelo AKIO-30M: https://huggingface.co/K-Ai-Official/AKIO-30M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MMMLU: https://huggingface.co/datasets/openai/MMMLU
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
