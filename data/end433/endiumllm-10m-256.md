# end433/EndiumLLM-10M-256

## Resumen

EndiumLLM-10M-256 es un modelo de lenguaje causal de tipo GPT, entrenado desde cero por el desarrollador independiente end433. Con aproximadamente 10 millones de parámetros (10.371.904 según los pesos en safetensors, 9.978.688 según la model card), se trata de un modelo experimental de escala muy reducida, orientado a la investigación y al aprendizaje más que a un uso productivo real. Emplea una arquitectura transformer de estilo GPT con una longitud de contexto de solo 256 tokens y un vocabulario de 8192 entradas.

El modelo se ha entrenado sobre WikiText-103 y, según la actualización v0.2 de la model card, ha pasado por una fase de preentrenamiento seguida de un ajuste supervisado (SFT) con datos de databricks/databricks-dolly-15k. Todo el entrenamiento se realizó en una GTX 1050 de 3 GB, lo que da una idea clara de su escala y de sus objetivos: demostrar un pipeline completo de entrenamiento desde cero en hardware de consumo.

Su relevancia es fundamentalmente didáctica y de nicho: sirve como referencia para quienes quieren entender el ciclo completo de entrenamiento de un transformer pequeño, y como base para experimentos de bajo coste. No está pensado para competición con modelos de gran escala ni para despliegues en producción con requisitos reales de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT |
| Parametros totales | 10.371.904 (safetensors); 9.978.688 segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) |
| Vocabulario | 8192 tokens |
| Datasets de entrenamiento | Salesforce/wikitext (WikiText-103), databricks/databricks-dolly-15k |
| Version | 0.2 (preentrenamiento + SFT) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de estilo GPT, con embeddings de tokens, bloques de atención y feed-forward apilados y una cabeza de lenguaje para predicción del siguiente token. La model card no detalla el número de capas, dimensiones ocultas ni cabezas de atención, por lo que esos hiperparámetros no están disponibles. El vocabulario es de 8192 tokens y la ventana de contexto de 256 tokens, valores coherentes con un modelo de escala muy pequeña.

El entrenamiento se realizó en dos fases según la actualización v0.2: un preentrenamiento sobre WikiText-103 (36000 pasos) y un ajuste supervisado posterior con databricks/databricks-dolly-15k (21400 pasos). Todo el cómputo se llevó a cabo en una GTX 1050 de 3 GB (1.784 TFLOPS en FP32), lo que confirma que se trata de un proyecto de entrenamiento desde cero en hardware de consumo. No se documentan técnicas de alineación como RLHF o DPO, ni innovaciones arquitectónicas como atención lineal o decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en inglés, a partir de un prompt.
- Predicción del siguiente token con una ventana de contexto muy limitada (256 tokens).
- Ajuste supervisado sobre instrucciones de dolly-15k, lo que le da una capacidad incipiente de seguir instrucciones simples.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa: sirve para reproducir un pipeline completo de preentrenamiento y SFT desde cero en una GPU de consumo, estudiando cómo evoluciona la pérdida y la calidad de generación con el número de pasos.
- Pruebas de infraestructura de inferencia: al ser tan pequeño (0,1 GB de pesos), permite validar despliegues con PyTorch, llama.cpp u otras herramientas sin consumir recursos significativos.
- Generación de texto de relleno o completado de frases cortas en entornos de demostración, donde la calidad no es crítica y el contexto es inferior a 256 tokens.
- Base para fine-tuning de juguete: se puede ajustar sobre un corpus pequeño propio para estudiar el efecto del SFT en modelos de muy baja escala.
- Investigación sobre tokenizadores: su vocabulario de 8192 tokens permite experimentar con decisiones de tokenización y su impacto en un modelo pequeño.
- Docencia y talleres: ejemplo práctico de arquitectura GPT, atención causal y entrenamiento por pasos para cursos introductorios de aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (los pesos ocupan aproximadamente 40 MB), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU CUDA compatible; la model card indica que se recomienda GPU y que también se soporta inferencia en CPU.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos 1 GB de VRAM (por ejemplo, GTX 1050, GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: PyTorch (referencia principal), y potencialmente herramientas compatibles con safetensors; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EndiumLLM-10M-256 | ~10 M | 256 | other | Hugging Face |
| Modelos GPT-2 small | 124 M | 1024 | MIT | Hugging Face |
| Modelos tipo TinyStories | ~1-30 M | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia. EndiumLLM-10M-256 es aproximadamente doce veces más pequeño que GPT-2 small y con un contexto cuatro veces menor, lo que lo sitúa en la categoría de modelos de juguete o educativos.

## Limitaciones y advertencias

- Escala muy reducida: con ~10 M de parámetros, la calidad de generación será limitada y propensa a incoherencias y repeticiones.
- Contexto de solo 256 tokens: no apto para conversaciones multi-turno largas ni documentos extensos.
- Entrenado únicamente en inglés: no se espera un rendimiento aceptable en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto.
- Sesgos potenciales heredados de WikiText-103 y dolly-15k, no documentados ni mitigados.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- Proyecto experimental sin garantías de mantenimiento ni soporte.
- No se documentan técnicas de alineación ni filtros de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/end433/EndiumLLM-10M-256
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
