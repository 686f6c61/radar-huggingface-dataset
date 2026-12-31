# JARC97-CL/JARC-1

## Resumen

JARC-1 es un modelo de lenguaje causal denso de 98.064.704 parámetros (~98 M) entrenado desde cero en un entorno denominado Minigolfo por el autor JARC97-CL. El modelo se presenta como una variante experimental de la familia Qwen3.5 con optimizador Muon, con semilla 101 y una ventana de contexto de 1.000 tokens. Se publica en Hugging Face con pesos en formato safetensors convertidos desde los checkpoints originales de entrenamiento.

Su relevancia es limitada y de caracter experimental: se trata de un modelo de escala muy pequena (menos de 100 M de parámetros), con contexto corto (1.000 tokens), sin licencia declarada ni idiomas especificados, y con cero descargas y cero likes en el momento de la consulta. No obstante, resulta interesante como ejemplo de entrenamiento reproducible desde cero con registro de métricas por checkpoint (BPB ponderado) y como banco de pruebas de bajo coste para arquitecturas causales densas y optimizadores alternativos como Muon.

La model card documenta la evolución del BPB ponderado a lo largo de cinco cortes de entrenamiento (ck_010 a ck_100), lo que permite trazar la curva de aprendizaje del modelo. No se proporcionan datos sobre composición del dataset, número de tokens de entrenamiento, pipeline de evaluación estándar ni resultados en benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (según model card: "modelo causal denso") |
| Parametros totales | 98.064.704 (~98 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (convertidos desde los checkpoints originales) |
| Semilla de entrenamiento | 101 |
| Entorno de entrenamiento | Minigolfo |
| Optimizador | Muon (según el título "Qwen3.5 Muon") |
| Checkpoints publicados | ck_010, ck_025, ck_050, ck_075, ck_100 |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

La model card describe JARC-1 como un modelo causal denso entrenado desde cero en Minigolfo, con 98.064.704 parámetros, semilla 101 y ventana de 1.000 tokens. El título de la ficha ("Qwen3.5 Muon") sugiere que el entrenamiento emplea el optimizador Muon, aunque no se detallan hiperparámetros, número de tokens vistos ni composición del corpus. Tampoco se especifica si la arquitectura replica exactamente un bloque Qwen3.5 o si se trata de una implementación propia inspirada en ella.

El único dato cuantitativo de entrenamiento disponible es la evolución del BPB ponderado (bits per byte) medida con el "examen BPB v1.2 de Parámetro Golfo":

| Corte | BPB ponderado |
|---|---:|
| ck_010 | 1,461019 |
| ck_025 | 1,289248 |
| ck_050 | 1,207691 |
| ck_075 | 1,169264 |
| ck_100 | 1,142321 |

La curva muestra una mejora monotónica del BPB a lo largo del entrenamiento, con la mayor caída entre ck_010 y ck_025 y una convergencia progresiva hasta ck_100. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal. La inferencia implementada en el código personalizado es causal y, según la model card, no utiliza caché KV.

## Capacidades

- Generación de texto causal autoregresiva en ventanas de hasta 1.000 tokens.
- No se documentan capacidades de razonamiento avanzado, matemáticas, código ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documenta modo de razonamiento con etiquetas think, ni capacidades de audio o visión.
- Inferencia sin caché KV, lo que implica recomputar el contexto en cada paso de generación.

## Casos de uso

- Experimentación académica con modelos de escala reducida: JARC-1 puede utilizarse como banco de pruebas para estudiar el efecto del optimizador Muon en modelos de ~100 M de parámetros, comparando curvas de BPB entre checkpoints (ck_010 a ck_100) y configuraciones alternativas.
- Reproducción de pipelines de entrenamiento desde cero: el repositorio incluye configuración, tokenizador y código de inferencia, lo que permite reproducir el flujo de conversión de checkpoints a safetensors y validar la reproducibilidad con la semilla 101.
- Evaluación de métricas BPB: el modelo sirve para validar implementaciones del examen BPB v1.2 de Parámetro Golfo sobre un modelo de referencia con valores publicados por checkpoint.
- Pruebas de integración con Hugging Face Transformers: útil para desarrolladores que quieran probar el flujo `snapshot_download` + `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` con código personalizado y verificar el comportamiento de la carga de pesos safetensors.
- Docencia y formación en NLP: por su tamaño (~98 M) y su ventana corta (1.000 tokens), el modelo es adecuado para demostrar conceptos de modelado causal, tokenización e inferencia sin caché KV en entornos de laboratorio.
- Benchmarking de infraestructura ligera: al caber en CPU y en GPUs de gama baja, puede emplearse para medir latencia y throughput de frameworks de inferencia en modelos pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento documentado es el BPB ponderado por checkpoint, recogido en la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~98 M de parámetros en safetensors, el peso en precisión nativa (probablemente fp32 o bf16) ocuparía del orden de 0,2-0,4 GB, aunque el repositorio completo ocupa 2,0 GB por incluir cinco checkpoints y el tokenizador.
- GPU recomendadas: no se especifican; por tamaño, el modelo debería ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se han publicado mediciones.
- Opciones de despliegue: la model card solo documenta el flujo con Hugging Face Transformers y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles. La inferencia sin caché KV penaliza la generación de secuencias largas, ya que recomputa el contexto en cada paso.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar JARC-1 con alternativas de la misma categoría, ya que no se han publicado benchmarks convencionales, licencia ni idiomas. A modo orientativo, se compara únicamente en parámetros y contexto con modelos pequeños de referencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JARC-1 | ~98 M | 1.000 tokens | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Apache 2.0 (según modelo original) | Hugging Face |
| SmolLM2-135M | ~135 M | 8.192 tokens | Apache 2.0 (según modelo original) | Hugging Face |
| GPT-2 small | ~124 M | 1.024 tokens | MIT (según modelo original) | Hugging Face |

La comparativa es meramente estructural: no existen datos de rendimiento de JARC-1 en benchmarks estándar que permitan una comparación de calidad.

## Limitaciones y advertencias

- Tamaño muy reducido (~98 M de parámetros): la calidad esperada en tareas abiertas de generación, razonamiento o código es limitada.
- Ventana de contexto de solo 1.000 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de análisis documental.
- Inferencia sin caché KV: la generación es costosa en tiempo para secuencias largas dentro de la ventana.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no especificados: no se garantiza un comportamiento multilingüe ni siquiera en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, sesgos ni seguridad; en un modelo de este tamaño y sin alineación documentada, el riesgo de alucinación es alto.
- Código personalizado: la model card advierte explícitamente de que el código personalizado requiere revisión antes de usar `trust_remote_code=True`, lo que introduce un riesgo de seguridad en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación y actualización registradas en 2026-12-31: conviene verificar la vigencia y el mantenimiento del repositorio.
- No se documentan técnicas de alineación (RLHF, DPO) ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/JARC97-CL/JARC-1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
