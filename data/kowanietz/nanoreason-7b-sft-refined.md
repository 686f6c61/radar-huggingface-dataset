# kowanietz/NanoReason-7B-SFT-Refined

## Resumen

NanoReason-7B-SFT-Refined es un checkpoint de investigacion derivado de NanoReason-7B-SFT, un ajuste fino supervisado del modelo OLMo 3 7B de Ai2. Lo desarrolla el autor independiente kowanietz y su proposito es explorar hasta que punto el entrenamiento por repeticion sobre un conjunto pequeno y seleccionado de ejemplos de razonamiento puede mejorar las capacidades de razonamiento de un modelo de 7B parametros. La etapa "Refined" anade 16 epocas de repeticion sobre 3.200 ejemplos seleccionados de Dolci-Think-SFT-7B partiendo del checkpoint SFT previo.

El modelo emplea la arquitectura transformer densa de OLMo 3 7B, con 7.298.011.136 parametros totales y licencia Apache 2.0. El tokenizador y la plantilla de chat provienen de OLMo 3 Think-SFT. Se entreno en un solo nodo de 4 GPU NVIDIA A100 de 40 GB, con unas 48 GPU-horas para esta etapa y 141 GPU-horas acumuladas en toda la serie.

Su relevancia es fundamentalmente metodologica: demuestra que un regimen de repeticion sobre pocos datos cuidadosamente elegidos produce ganancias notables en benchmarks de razonamiento matematico y cientifico (por ejemplo, GPQA Main pasa de 32,37 a 42,63 y AIME 2024 de 30,21 a 45,83 respecto al checkpoint SFT), aunque el propio autor advierte que estas mejoras no implican ganancias generales de proposito general. Es un modelo orientado a investigacion, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (OLMo 3 7B) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en evaluacion; entrenamiento con secuencias de 16.384 tokens empaquetadas |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se puede cuantizar con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7B parametros heredado de OLMo 3 7B de Ai2, con tokenizador y plantilla de chat de OLMo 3 Think-SFT. La etapa "Refined" parte del checkpoint NanoReason-7B-SFT y aplica 16 epocas de repeticion sobre 3.200 ejemplos seleccionados del dataset allenai/Dolci-Think-SFT-7B, con un total de 2.784 pasos de optimizador, tasa de aprendizaje de 2e-6 y secuencias de 16.384 tokens empaquetadas. El entrenamiento se ejecuto en 4 GPU NVIDIA A100 de 40 GB en un solo nodo, con aproximadamente 48 GPU-horas para esta etapa y 141 GPU-horas acumuladas en la serie completa.

El autor realizo una auditoria del pool de origen del SFT y encontro cero coincidencias exactas normalizadas con prompts de benchmark sobre 100.000 ejemplos (104.528 turnos de usuario), y el pipeline RLVR incorpora comprobaciones de exclusion de benchmarks. No obstante, se advierte que las comprobaciones de coincidencia exacta no descartan parafrasis ni solapamiento con datos de preentrenamiento. No se documenta en la informacion disponible el uso de RLHF o DPO en esta etapa concreta.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento matematico y cientifico de multiples pasos, con especial enfasis en problemas tipo competicion (AIME, MATH-500).
- Razonamiento de sentido comun y tareas de composicion (BBH).
- Seguimiento de instrucciones (IFEval).
- Generacion de cadenas de razonamiento extensas (hasta 4.096 tokens nuevos en el ejemplo de uso de la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso con herramientas: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponible; el modelo forma parte de una serie que incluye un checkpoint "Think", pero esta ficha cubre la variante SFT-Refined.

## Casos de uso

- Investigacion sobre entrenamiento por repeticion: utilizar el checkpoint para reproducir y analizar el efecto de 16 epocas sobre 3.200 ejemplos, comparando con los checkpoints SFT y Think de la misma serie. El repositorio NanoReason incluye codigo, configuraciones y detalles de evaluacion para ello.
- Evaluacion de razonamiento matematico en entornos academicos: el modelo es adecuado para experimentos sobre problemas tipo AIME y MATH-500, donde muestra mejoras medibles frente al checkpoint SFT (AIME 2024 de 30,21 a 45,83).
- Estudio de sobreajuste y generalizacion: al entrenarse con repeticion sobre un dataset pequeno, sirve para analizar la relacion entre mejoras en benchmarks y degradacion potencial en tareas fuera de dominio.
- Generacion de soluciones razonadas como material de sintesis: puede producir cadenas de razonamiento largas en ingles que sirvan como datos de partida para experimentos de destilacion o filtrado, siempre con revision humana.
- Baseline en comparativas de ajuste fino: util como punto de referencia intermedio en estudios que comparen SFT simple, repeticion y etapas posteriores de RLVR.
- Prototipado de asistentes de resolucion de problemas cientificos en ingles: para demos y validacion interna donde la licencia Apache 2.0 y el acceso a pesos completos sean requisitos, asumiendo las limitaciones de un checkpoint de investigacion.

## Benchmarks y rendimiento

Resultados en porcentaje, evaluados con OLMES/vLLM en BF16 y contexto de 32.768 tokens. GPQA Main es exact match (448 preguntas), MATH-500 flexible exact match, AIME media pass@1 (30 problemas por ano, 32 muestras cada uno), BBH micro exact match e IFEval prompt-level loose accuracy.

| Benchmark | Base | SFT | Refined | Think |
|---|---:|---:|---:|---:|
| GPQA Main | 28,79 | 32,37 | 42,63 | 41,74 |
| MATH-500 | 63,00 | 88,40 | 91,00 | 91,00 |
| AIME 2024 | 12,08 | 30,21 | 45,83 | 45,31 |
| AIME 2025 | 14,17 | 26,35 | 33,33 | 33,33 |
| BBH | no disponible | 60,34 | 67,61 | 69,19 |
| IFEval | 34,57 | 63,77 | 72,64 | 72,64 |

La puntuacion BBH del modelo Base no se completo. La comparacion con Base usa el tokenizador y la plantilla de chat de Think-SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 14,6 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40 GB u 80 GB, H100, o GPUs consumer de gama alta con 24 GB o mas (por ejemplo RTX 3090, RTX 4090) usando cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion a 8 bits o 4 bits en GPUs de 24 GB; en BF16 requiere GPU profesional o configuraciones multi-GPU.
- Opciones de despliegue: transformers (requiere `transformers>=5.19.0`, `torch` y `accelerate`), vLLM (usado en la evaluacion oficial); llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible. El entrenamiento consumio unas 48 GPU-horas en 4xA100 40 GB, dato que no permite inferir rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NanoReason-7B-SFT-Refined | 7,30B | 32.768 tokens (evaluacion) | Apache 2.0 | Checkpoint de investigacion con repeticion sobre 3.200 ejemplos |
| NanoReason-7B-SFT | 7,30B | 32.768 tokens (evaluacion) | Apache 2.0 | Etapa previa de la misma serie; peor en GPQA, AIME, MATH-500, BBH e IFEval |
| NanoReason-7B-Think | 7,30B | 32.768 tokens (evaluacion) | Apache 2.0 | Etapa posterior de la serie; mejor en BBH (69,19) y similar en el resto |
| OLMo 3 7B (base de Ai2) | 7B | no disponible en la informacion | Apache 2.0 | Modelo de partida; puntuaciones Base de la tabla de benchmarks |

## Limitaciones y advertencias

- El propio autor advierte que las mejoras en benchmarks no establecen ganancias de proposito general: el entrenamiento por repeticion sobre un dataset pequeno puede sobreajustar a los dominios evaluados.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 7B ajustado para razonamiento; no se documentan mitigaciones especificas.
- La auditoria de contaminacion encontro cero coincidencias exactas normalizadas, pero no descarta parafrasis ni solapamiento con datos de preentrenamiento.
- Es un checkpoint de investigacion, no un modelo validado para produccion; no hay informacion sobre tool calling, agentes ni robustez en entornos reales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no esta afiliado a Ai2 y no ofrece garantias; conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- Requiere `transformers>=5.19.0`, version muy reciente, lo que puede complicar el despliegue en stacks existentes.
- El modelo Base de comparacion no tiene BBH completado, lo que limita la interpretacion de esa fila.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/NanoReason-7B-SFT-Refined
- Checkpoint SFT previo: https://huggingface.co/kowanietz/NanoReason-7B-SFT
- Checkpoint Think de la serie: https://huggingface.co/kowanietz/NanoReason-7B-Think
- Modelo base OLMo 3 7B: https://huggingface.co/allenai/Olmo-3-1025-7B
- Tokenizador y plantilla de chat (OLMo 3 Think-SFT): https://huggingface.co/allenai/Olmo-3-7B-Think-SFT
- Dataset Dolci-Think-SFT-7B: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Repositorio NanoReason (codigo, configuraciones, evaluacion): https://github.com/kowanietz/nanoreason
- Resultados y ajustes de evaluacion: https://github.com/kowanietz/nanoreason/tree/main/results
- Configuracion de entrenamiento: https://github.com/kowanietz/nanoreason/blob/main/configs/sft/repetition-3k2.yaml
- Licencia: https://huggingface.co/kowanietz/NanoReason-7B-SFT-Refined/blob/main/LICENSE
- NOTICE: https://huggingface.co/kowanietz/NanoReason-7B-SFT-Refined/blob/main/NOTICE
- John von Neumann Institute for Computing: https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre: https://www.fz-juelich.de/en/jsc
