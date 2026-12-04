# bhathri/raft-supply-chain-llama3

## Resumen

RAFT Supply-Chain Llama3 es un adaptador LoRA sobre `mlx-community/Meta-Llama-3.1-8B-Instruct-4bit`, entrenado con la metodología Retrieval-Augmented Fine-Tuning (RAFT) para identificar qué empresas de una cadena de suministro de hardware, semiconductores y automoción pueden verse anormalmente afectadas por un evento corporativo divulgado en un formulario SEC 8-K. Lo desarrolla Bhathrinaathan Muthuramalingam Bhanumathi como contribución central de su tesis de máster en Trinity College Dublin (2026).

El modelo recibe como entrada un evento (una presentación 8-K de una empresa principal) y un conjunto de documentos de contexto recuperados de un grafo de conocimiento (vecinos de salto 1 y salto 2), y devuelve una lista ordenada de tickers que predice con retornos anormales en una ventana de cinco días posterior al evento. La etiqueta de entrenamiento se define como un retorno anormal igual o superior a 1,5 veces la volatilidad móvil de 60 días.

Se trata de un adaptador muy específico de dominio, no de un modelo de propósito general: el propio autor documenta que el fine-tuning RAFT mejora la coherencia del razonamiento y la calidad de las citas, pero no mejora uniformemente el recall en la tarea estricta de identificación de empresas. Es relevante ahora como ejemplo reproducible de aplicación de RAFT a dominios financieros con recuperación estructurada, y por liberar junto al adaptador el pipeline de construcción del dataset y el grafo de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA de ~120 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | Base en 4 bits (formato MLX); el adaptador se puede re-fusionar contra el modelo base en precisión completa |
| Idiomas soportados | Inglés |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador LoRA para mlx-lm) |
| Rango LoRA | 8 |
| Alpha LoRA | 16 |
| Dropout LoRA | 0.05 |
| Capas ajustadas | Las 32 capas del transformer |
| Framework de entrenamiento | mlx-lm (Apple Silicon) |
| Tamano del repositorio | 0,1 GB |
| Desarrollador | Bhathrinaathan Muthuramalingam Bhanumathi, Trinity College Dublin |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con 32 capas. El fine-tuning emplea LoRA de rango 8, alpha 16 y dropout 0,05, ajustando las 32 capas del transformer con mlx-lm sobre Apple Silicon. La longitud máxima de secuencia durante el entrenamiento es de 1024 tokens, muy por debajo de la ventana nativa de Llama 3.1, lo que limita la cantidad de contexto recuperado que el modelo puede procesar en una sola pasada.

La metodología RAFT (Zhang et al., 2024) construye cada ejemplo de entrenamiento mezclando documentos *oracle* (los verdaderos vecinos de cadena de suministro de las empresas afectadas) con documentos *distractor* (empresas plausibles pero no relacionadas), y entrena al modelo para razonar sobre ambos y citar únicamente la evidencia oracle. El dataset se generó desde cero: un universo de unas 149 empresas de tecnología hardware, semiconductores y automoción (EE. UU. y ADR europeos), eventos 8-K y resultados entre 2020 y 2025, un grafo de conocimiento con 1388 aristas de jerarquía y partnership procedentes de Wikidata, EDGAR y curación manual, y aproximadamente 1200 ejemplos de entrenamiento en formato RAFT. La partición train/test es temporal, con los eventos de test a partir del 1 de julio de 2024.

## Capacidades

- Generación de texto y razonamiento paso a paso sobre eventos corporativos y contexto de cadena de suministro.
- Identificación y ordenación de tickers potencialmente afectados por un evento 8-K.
- Citación de evidencia: el modelo está entrenado para referenciar únicamente los documentos oracle y descartar los distractores.
- Razonamiento sobre grafos de conocimiento representados como texto (vecinos de salto 1 y salto 2).
- Formato de salida estructurado orientado a listas ordenadas de empresas.
- Capacidades multilingües: limitadas al inglés.
- No dispone de tool calling, function calling, modo thinking explícito, visión ni audio más allá de lo que herede del modelo base Instruct.

## Casos de uso

- Análisis de riesgo de cadena de suministro tras una divulgación 8-K: dado un evento de una empresa principal, el modelo enumera proveedores y socios con probabilidad de retornos anormales en los cinco días siguientes, usando el grafo de conocimiento como contexto.
- Investigación académica sobre RAFT: sirve como referencia reproducible para estudiar el equilibrio entre precisión y recall en tareas de recuperación aumentada con fine-tuning, ya que el autor publica los resultados negativos junto a los positivos.
- Prototipado de asistentes de análisis financiero: integrado en un pipeline que recupere documentos del grafo y los pase al modelo para generar un informe razonado con citas.
- Evaluación de pipelines RAG frente a baselines: el repositorio companion incluye los cinco sistemas de referencia (co-movimiento sectorial, LLM sin recuperación, RAG textual, KG híbrido y RAFT), lo que permite comparar arquitecturas sobre el mismo conjunto de test.
- Docencia y formación en finanzas cuantitativas: el modelo y el dataset permiten construir ejercicios sobre extracción de entidades, construcción de grafos y evaluación con MRR y F1.
- Despliegue local en Apple Silicon para experimentación: al ser un adaptador MLX de 0,1 GB, se puede cargar en un Mac con M-series sin infraestructura GPU dedicada, útil para demos y pruebas de concepto.
- Análisis de impacto en automoción y semiconductores: el grafo cubre explícitamente relaciones de partnership (por ejemplo, integraciones CarPlay) y suministro de componentes, lo que permite consultas específicas del sector.

## Benchmarks y rendimiento

Evaluación sobre 292 eventos del conjunto de test frente a cinco sistemas de referencia. Métricas principales: MRR (rango recíproco medio de la primera empresa correcta) y F1 sobre el conjunto completo de empresas afectadas por evento.

| Sistema | Precision | Recall | F1 | MRR |
|---|---|---|---|---|
| S0: co-movimiento sectorial (baseline) | 0,191 | 0,224 | 0,184 | 0,347 |
| S1: LLM sin recuperación | 0,150 | 0,031 | 0,048 | 0,265 |
| S2: LLM + RAG textual (BM25+BGE) | 0,162 | 0,052 | 0,073 | 0,326 |
| S3: LLM + KG híbrido (sin RAFT) | 0,176 | 0,054 | 0,074 | 0,313 |
| S4: este modelo (KG híbrido + RAFT) | 0,130 | 0,018 | 0,030 | 0,187 |

Evaluación independiente de la calidad de generación del modelo RAFT (coherencia del razonamiento y citas):

| Métrica | Valor |
|---|---|
| Precision | 0,183 |
| Recall | 0,212 |
| F1 | 0,176 |
| MRR | 0,337 |

El autor señala explícitamente que el F1 de S4 en la tarea de identificación completa de empresas es inferior al de S3: el fine-tuning RAFT introduce un intercambio recall-precision bajo la métrica estricta. La evaluación independiente refleja el comportamiento del modelo cuando se puntúa su propio formato de salida estructurado en lugar de compararlo contra una lista fija de empresas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 4,5-5 GB; el adaptador añade unos 120 MB.
- GPU recomendadas: no se especifican en la información disponible; el adaptador está entrenado para Apple Silicon (M-series) con MLX.
- Cabe en GPU de consumo: sí, el modelo base cuantizado a 4 bits es compatible con GPUs con 8 GB o más de VRAM, aunque la ruta de inferencia documentada es MLX en Apple Silicon.
- Para inferencia en GPU estándar (NVIDIA, AMD) es necesario re-fusionar el adaptador contra el modelo base de precisión completa (`meta-llama/Meta-Llama-3.1-8B-Instruct`) usando `peft`, lo que requiere más VRAM durante la fusión.
- Opciones de despliegue: mlx-lm (ruta documentada); tras la fusión, vLLM, TGI o llama.cpp son opciones viables, aunque no están documentadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAFT Supply-Chain Llama3 (este) | 8B (LoRA sobre Llama 3.1 8B) | 1024 tokens en entrenamiento | RAFT + grafo de conocimiento para cadena de suministro | Llama 3.1 Community | Hugging Face, MLX |
| Llama 3.1 8B Instruct (base) | 8B | 128 000 tokens | Asistente generalista | Llama 3.1 Community | Hugging Face, amplia |
| S3: LLM + KG híbrido sin RAFT (baseline del autor) | 8B | No disponible | Recuperación sobre grafo sin fine-tuning RAFT | Depende del base | Repositorio companion |

No se dispone de datos de benchmarks de otros adaptadores RAFT del mismo dominio en la información proporcionada; la comparación más directa es con los baselines del propio autor recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- El propio autor reporta que el F1 en la tarea de identificación completa de empresas (0,030) es inferior al del baseline sin RAFT (0,074): el adaptador no es adecuado como sistema de producción para esa tarea sin trabajo adicional.
- El recall es muy bajo (0,018 en la tarea FF), lo que implica que el modelo omite la mayoría de empresas afectadas.
- Ventana de contexto de entrenamiento de solo 1024 tokens, muy inferior a la nativa de Llama 3.1; el contexto recuperado debe ser breve.
- Entrenado exclusivamente en inglés y sobre un universo de ~149 empresas de tecnología hardware, semiconductores y automoción de EE. UU. y ADR europeos; no generaliza a otros sectores ni mercados.
- Riesgo de alucinación de tickers y de relaciones de cadena de suministro no presentes en el grafo.
- El adaptador está pensado para MLX en Apple Silicon; su uso en GPU requiere re-fusión manual con `peft`.
- Licencia Llama 3.1 Community: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue en producción.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay validación externa independiente.
- No debe usarse como asesoramiento financiero: las predicciones de retornos anormales son el resultado de un experimento académico, no de un sistema validado.

## Enlaces

- Hugging Face: https://huggingface.co/bhathri/raft-supply-chain-llama3
- Código y pipeline: https://github.com/Bhathrinaathan/supply-chain-kg-rag
- Demo en vivo: https://supply-chain-rag-demo.streamlit.app
- Repositorio del grafo de conocimiento: https://github.com/Bhathrinaathan/cars-knowledge-graph
- Modelo base: https://huggingface.co/mlx-community/Meta-Llama-3.1-8B-Instruct-4bit
- Modelo base de precisión completa: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Framework mlx-lm: https://github.com/ml-explore/mlx-examples
