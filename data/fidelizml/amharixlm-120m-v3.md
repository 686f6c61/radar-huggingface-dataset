# fidelizML/AmhariXLM-120M-v3

## Resumen

AmhariXLM-120M-v3 es un modelo de lenguaje de 121 millones de parámetros desarrollado por fidelizML (equipo de Fideliz AI) y entrenado desde cero para tareas educativas en amárico e inglés. Se presenta como el hermano compacto de AmhariXLM-0.5B-v2: comparte tokenizador, formato de razonamiento con etiquetas think y pipeline de entrenamiento, pero es 4,7 veces más pequeño y ocupa 462 MB en disco. Su objetivo es ofrecer inferencia rápida y de bajo consumo de memoria en entornos con recursos limitados, sacrificando recall factual frente a su versión mayor.

Arquitectura de tipo LLaMA con 8 capas, hidden size de 1024, tamaño intermedio de 3072 y atención con 8 cabezas y 2 cabezas KV (GQA). El vocabulario es de 24.000 tokens con tokenizador SentencePiece Unigram. La ventana de contexto declarada es de 1024 tokens, aunque el propio autor advierte que la atención fiable se limita a los primeros 400 tokens aproximadamente.

Es relevante por su propuesta de razonamiento estructurado (bloques think inspeccionables) a escala muy pequeña y por su velocidad en CPU (34,4 tokens/s medidos en Kaggle), lo que lo hace apto para despliegues locales y educativos. Su licencia Apache 2.0 facilita la integración comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaMA-style (entrenada desde cero) |
| Parámetros totales | 121.082.880 (~121M) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (atención fiable ~400 tokens) |
| Tipos de cuantización | bf16 (entrenamiento), fp16, fp32; no se documentan GGUF ni otras |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 8 |
| Hidden size | 1024 |
| Tamaño intermedio | 3072 |
| Cabezas de atención | 8 (2 cabezas KV, GQA) |
| Vocabulario | 24.000 (SentencePiece Unigram) |
| Tokens especiales | bos=1, eos=2, pad=3, unk=0 |
| Formato de prompt | Completion: `{question}\n` |
| Tamaño en disco | 462 MB (repo 0.5 GB) |

## Arquitectura y entrenamiento

Transformer decoder-only de estilo LLaMA entrenado desde cero, con 8 capas, hidden size de 1024, FFN de 3072 y atención con grouped-query attention (8 cabezas de consulta, 2 cabezas KV). Usa tokenizador SentencePiece Unigram de 24.000 tokens, idéntico al de AmhariXLM-0.5B-v2, lo que permite reutilizar pipelines entre ambos modelos.

El modelo se ha afinado con SFT (supervised fine-tuning) sobre shards educativos en amárico e inglés, con un formato de razonamiento explícito en bloques think. El autor indica que los shards de SFT contenían pocos ejemplos de más de ~200 tokens, lo que explica la limitación real de contexto pese a la ventana configurada de 1024. No se documentan detalles sobre número total de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento estructurado con etiquetas think inspeccionables (61 de 63 salidas limpias en la suite interna, 0 degeneradas).
- Conocimiento científico a pequeña escala: unidades del SI, símbolos químicos, leyes de Newton, velocidad de la luz, fotosíntesis, isótopos y biología humana (12/12 en la suite interna).
- Traducción de vocabulario común amárico-inglés en ambos sentidos (9/10).
- Aritmética de grados 2 a 5: sumas y restas de dos dígitos, multiplicación, división, decimales, porcentajes, áreas y perímetros, redondeo (20/24).
- Álgebra de uno y dos pasos con derivaciones completas de 5 pasos (5/6).
- Seguimiento de instrucciones básico, con debilidades en restricciones estrictas (3/5).
- Capacidades multilingües limitadas a amárico e inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Tutor educativo local de ciencias y matemáticas: el modelo resuelve ejercicios de grados 2 a 5 y álgebra básica con trazas de razonamiento inspeccionables, lo que permite al estudiante ver el proceso y no solo la respuesta. Adecuado por su bajo consumo (2,1 GB en CPU fp32) y velocidad de 34,4 tok/s en CPU.
- Traducción de vocabulario amárico-inglés en aplicaciones de aprendizaje de idiomas: útil para pares de palabras comunes (agua/ውሃ, escuela/ትምህርት ቤት, libro/መጽሐፍ), con la ventaja de que el modelo cabe en dispositivos modestos.
- Despliegue en entornos sin GPU: con 462 MB en disco y ~500 MB de VRAM en GPU o 2,1 GB en CPU, puede ejecutarse en portátiles, Raspberry Pi de gama alta o contenedores ligeros para demos y prototipos.
- Asistente de refuerzo escolar offline: al no requerir conexión ni infraestructura cloud, sirve para escuelas rurales o zonas con conectividad limitada donde el amárico es la lengua principal.
- Generación de material didáctico de ciencias a escala: el modelo produce explicaciones correctas de conceptos básicos (unidades, símbolos, leyes) en inglés y amárico, aprovechable para borradores de fichas y cuestionarios que luego revise un humano.
- Investigación sobre razonamiento en modelos pequeños: su formato think consistente y la ausencia de salidas degeneradas lo convierten en un banco de pruebas para estudiar cómo emerge el chain-of-thought a 121M parámetros.
- Filtro o clasificador educativo ligero: integrable en pipelines de generación de preguntas y respuestas de nivel primaria, con verificación posterior por un modelo mayor.

## Benchmarks y rendimiento

Resultados de la suite interna de 63 preguntas del autor (decodificación greedy, `repetition_penalty=1.05`):

| Categoría | Resultado |
|---|---|
| Ciencia (bio/física/química) | 12/12 (100%) |
| Vocabulario amárico-inglés | 9/10 (90%) |
| Matemáticas grado 3 | 6/6 (100%) |
| Matemáticas grado 2 | 5/6 (83%) |
| Matemáticas grado 5 | 5/6 (83%) |
| Álgebra (uno/dos pasos) | 5/6 (83%) |
| Matemáticas grado 4 | 4/6 (67%) |
| Matemáticas grado 1 | 4/6 (67%) |
| Seguimiento de instrucciones | 3/5 (60%) |
| Global | 53/63 (84,1%) |
| Formato limpio | 61/63 |
| Salidas degeneradas | 0/63 |
| Velocidad (CPU, fp16) | 34,4 tok/s |
| Memoria pico (CPU, fp32) | 2,1 GB |
| Memoria pico (GPU) | ~500 MB |

No se han publicado resultados en benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~500 MB en GPU en fp16; 2,1 GB de memoria pico en CPU con caché de activaciones en fp32.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 1 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también A100/H100 para despliegues por lotes, aunque el modelo está sobredimensionado para ellas.
- Cabe holgadamente en GPU consumer y en CPU. En Kaggle CPU se midieron 34,4 tok/s en fp16; el autor estima 100-250 tok/s en GPU.
- Opciones de despliegue: transformers con PyTorch y SentencePiece (documentado); llama.cpp, Ollama, vLLM o TGI no están documentados oficialmente para este modelo, aunque al ser safetensors de arquitectura LLaMA podrían requerir conversión previa.
- Latencia: baja para su tamaño; apto para respuestas interactivas en local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AmhariXLM-120M-v3 | 121M | 1024 (fiable ~400) | am, en | Apache 2.0 | Razonamiento think, 84,1% suite interna, 34,4 tok/s CPU |
| AmhariXLM-0.5B-v2 | 564M | no disponible | am, en | Apache 2.0 (según repo) | Mismo tokenizador y formato; mayor recall factual, 2,15 GB en disco |
| Otros modelos pequeños amáricos | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- Aritmética de un dígito (grado 1) sorprendentemente débil (4/6): la traza think es correcta pero el dígito emitido deriva (por ejemplo, 9-5 → 3).
- Aritmética de varios dígitos con acarreo falla (2.456 + 3.789; 8.000 - 3.475).
- Problemas verbales de varios pasos que requieren recordar fórmula y calcular fallan con frecuencia.
- Seguimiento de instrucciones limitado (60%): restricciones como "responde solo con el número" se ignoran parcialmente.
- Contexto real: aunque acepta 1024 tokens, no atiende de forma fiable más allá de ~400; el autor lo atribuye a la escasez de ejemplos largos en el SFT.
- Riesgo de alucinación factual fuera del dominio educativo entrenado; el propio autor recomienda usar la versión de 564M para trabajo factual de alta precisión.
- Idiomas limitados a amárico e inglés; no hay soporte documentado de español.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no hay garantías de exactitud en producción.
- Sin datos de sesgos publicados; al entrenarse desde cero con datos educativos, se desconoce la composición y posibles sesgos culturales o de género.
- No se documentan mecanismos de tool calling ni de seguridad (filtros, moderación), por lo que requiere capas adicionales en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fidelizML/AmhariXLM-120M-v3
- Modelo hermano mayor: https://huggingface.co/fidelizML/AmhariXLM-0.5B-v2
