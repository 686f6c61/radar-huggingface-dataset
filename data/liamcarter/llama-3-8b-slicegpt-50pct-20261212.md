# LiamCarter/Llama-3-8B-SliceGPT-50pct-20261212

## Resumen

Llama-3-8B-SliceGPT-50pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se le ha aplicado una poda estructurada del 50 % mediante el método SliceGPT. Lo publica el usuario LiamCarter en Hugging Face, con fecha de poda registrada el 12 de diciembre de 2026 (hora de Pekín) y un tiempo de ejecución de 1792 segundos. El objetivo es reducir el coste computacional y de memoria del modelo base eliminando dimensiones de las matrices de proyección, manteniendo el comportamiento del transformer original tanto como sea posible.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 8B (32 capas, atención con RoPE y GQA), pero con dimensiones recortadas según la configuración de SliceGPT. El checkpoint no es un modelo estándar de Transformers: se distribuye como un state dictionary de SliceGPT junto con un fichero JSON de configuración de corte, y requiere un cargador específico que reconstruya las dimensiones recortadas y los atajos residuales antes de cargar los pesos. El repositorio ocupa 9,2 GB, coherente con pesos en precisión de 16 bits tras la poda.

Su relevancia radica en que sirve como línea base reproducible de poda estructurada al 50 % sobre Llama 3 8B, útil para investigar compresión de modelos, comparar métodos de pruning y evaluar el compromiso entre reducción de parámetros y degradación de calidad. Al estar derivado de Llama 3, hereda la licencia llama3 y sus restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada SliceGPT |
| Parametros totales | No disponible (modelo base: 8B; tras poda nominal del 50 %, la fracción real eliminada no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Llama 3 8B: 8192 tokens, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye como state dictionary de SliceGPT en .pt) |
| Idiomas soportados | No disponibles |
| Licencia | llama3 |
| Formato de pesos | State dictionary de SliceGPT (.pt) + configuración de corte (.json); no es un checkpoint estándar de Transformers |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only con 32 capas, atención multi-cabeza con consultas agrupadas (GQA) y codificación posicional rotatoria (RoPE). Sobre esa base se aplica SliceGPT, un método de poda estructurada que proyecta las representaciones internas en un subespacio de menor dimensión y recorta las matrices de proyección (Q, K, V, O, gate, up, down) de forma consistente, ajustando además los atajos residuales para que la red siga siendo funcional. El resultado es un modelo con dimensiones internas reducidas que puede ejecutarse con menos FLOPs y memoria que el original.

No se ha realizado un entrenamiento adicional tras la poda según la información disponible: el proceso registrado es únicamente el job de poda (inicio 2026-12-12 19:31:14 +08:00, fin 20:01:06 +08:00, 1792 segundos). No se documentan datos de recuperación (fine-tuning de recuperación tras la poda), ni detalles sobre el dataset utilizado, ni si hubo calibración con un conjunto específico. El autor advierte que el 50 % es el ajuste solicitado al método y puede diferir de la fracción real de parámetros eliminados.

## Capacidades

- Generación de texto autoregresiva heredada de Llama 3 8B (capacidad esperada, no verificada en la ficha).
- Razonamiento y respuesta a instrucciones: el modelo base es una versión base (no instruct), por lo que el comportamiento de chat no está garantizado.
- Generación de código y matemáticas: capacidades del base, potencialmente degradadas por la poda.
- Soporte multilingüe: heredado del base, aunque no se documenta en la ficha.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documentan capacidades de visión ni audio.
- Requiere un cargador específico de SliceGPT para reconstruir dimensiones y atajos residuales antes de la inferencia.

## Casos de uso

- Investigación en compresión de modelos: sirve como línea base reproducible de poda estructurada al 50 % sobre Llama 3 8B para comparar con otros métodos (Wanda, SparseGPT, LLM-Pruner) bajo las mismas condiciones.
- Evaluación del compromiso calidad-coste: permite medir la degradación en benchmarks (perplejidad, MMLU, GSM8K) frente al modelo base y decidir si la reducción de recursos justifica el uso en producción.
- Despliegue en entornos con memoria limitada: al reducir dimensiones internas, puede ejecutarse en GPUs con menos VRAM que el 8B original, aunque el formato .pt no estándar exige integrar el cargador de SliceGPT en el pipeline.
- Experimentos de recuperación tras poda: punto de partida para aplicar fine-tuning de recuperación (LoRA o completo) y estudiar cuánta calidad se recupera con pocos tokens.
- Docencia y reproducción de experimentos: el repositorio incluye provenance.json con revisiones y marcas de tiempo, lo que facilita reproducir el flujo de poda en un curso o artículo técnico.
- Benchmarking de infraestructura de inferencia: útil para comparar latencia y throughput de un modelo podado frente al original en motores que soporten SliceGPT (no se documenta compatibilidad con vLLM, llama.cpp u Ollama).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia, Llama 3 8B en FP16 requiere aproximadamente 16 GB de VRAM; con una poda nominal del 50 % cabría esperar una reducción proporcional, pero la fracción real eliminada no se especifica.
- GPU recomendadas: no disponibles. Por tamaño del base, cabría esperar ejecución en GPUs de 24 GB (RTX 4090, A10) o superiores (A100, H100) tras la poda, pero no está confirmado.
- Compatibilidad con GPU de consumo: no confirmada; depende del cargador de SliceGPT y de la fracción real de parámetros.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El checkpoint requiere el cargador de SliceGPT con el .json de configuración y los pesos .pt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-SliceGPT-50pct-20261212 | Base 8B, poda nominal 50 % | No disponible | llama3 | .pt + .json (SliceGPT) | Checkpoint de investigación, requiere cargador específico |
| meta-llama/Meta-Llama-3-8B | 8B | 8192 tokens | llama3 | safetensors | Modelo base original, estándar de Transformers |
| Modelos podados alternativos (p. ej. variantes SparseGPT/Wanda de Llama 3 8B) | Variable | No disponible | llama3 | Variable | No disponibles en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información disponible.

## Limitaciones y advertencias

- La poda estructurada al 50 % degrada la calidad del modelo; no se documenta la magnitud de la degradación ni si se aplicó recuperación posterior.
- El 50 % es el ajuste solicitado al método y puede no coincidir con la fracción real de parámetros eliminados.
- El checkpoint no es estándar de Transformers: no puede cargarse con AutoModelForCausalLM sin el cargador de SliceGPT; esto limita su integración en pipelines habituales.
- Licencia llama3: restricciones de uso comercial y política de uso aceptable heredadas de Meta; es necesario revisar LICENSE, Notice y USE_POLICY.md del repositorio.
- No se documentan idiomas soportados ni sesgos conocidos; al derivar de Llama 3 8B, hereda los sesgos y riesgos de alucinación del base.
- No se documenta el conjunto de calibración usado en la poda, lo que dificulta evaluar la robustez del recorte en dominios distintos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- El modelo es una versión base (no instruct), por lo que no está optimizado para conversación ni para seguir instrucciones sin ajuste adicional.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-SliceGPT-50pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros del repositorio: provenance.json, LICENSE, Notice, USE_POLICY.md (en la raíz del repo de Hugging Face)
