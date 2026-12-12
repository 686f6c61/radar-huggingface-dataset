# davidheineman/nanogpt-ladder-v3-chat-heavy-64m-30tpp-seed-1337

## Resumen

NanoGPT 64M — Chat heavy — 30 tokens per parameter es un modelo de lenguaje pequeño (64 millones de parámetros) entrenado por davidheineman como parte de una línea de experimentos denominada "nanogpt-ladder", orientada al estudio científico de los datos empleados en aprendizaje por refuerzo (science-of-rl-data). No se trata de un modelo destinado a producción, sino de una pieza de investigación que forma parte de una familia de variantes con distintos tamaños, mezclas de datos y presupuestos de entrenamiento, identificadas mediante el nombre del repositorio (v3, chat-heavy, 30tpp, seed 1337).

El modelo emplea la arquitectura NanoGPT, una implementación minimalista de transformer decoder-only en PyTorch, y se ha preentrenado sobre una mezcla de datos con predominio de conversación ("chat-heavy") durante 30 tokens por parámetro. El repositorio incluye únicamente los pesos finales en formato nativo de PyTorch (`model.pt`) junto con el código de arquitectura (`model.py`), sin publicar información sobre composición exacta del dataset, tokenizador ni proceso de alineación.

Su relevancia es acotada y estrictamente investigadora: sirve como punto de comparación dentro de una escalera de modelos para estudiar cómo afectan la mezcla de datos y el presupuesto de cómputo al comportamiento resultante, especialmente en el contexto de datos usados para RL. No debe confundirse con un asistente conversacional utilizable, ya que su tamaño y la ausencia de documentación sobre entrenamiento y evaluación limitan seriamente su uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT), implementación minimalista en PyTorch |
| Parametros totales | 64 millones (64M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato nativo PyTorch, no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch nativo); código de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, un transformer decoder-only de implementación compacta y autocontenida en PyTorch, pensado para entrenamiento e inferencia sobre una sola GPU y para experimentación reproducible. El nombre del repositorio indica 64M de parámetros y un presupuesto de entrenamiento de 30 tokens por parámetro, lo que equivale aproximadamente a 1.920 millones de tokens procesados, una cifra muy por debajo de los presupuestos habituales en modelos de producción (que suelen situarse entre 20 y varios cientos de tokens por parámetro).

La mezcla de datos se describe como "chat-heavy", es decir, con sobrerrepresentación de datos conversacionales frente a otros tipos de texto, en el marco de una línea de investigación sobre datos para aprendizaje por refuerzo. No se especifica en la información disponible el número exacto de tokens, la composición detallada del dataset, la presencia de fases de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas como decodificación especulativa o atención lineal. La semilla (seed 1337) forma parte del identificador, lo que sugiere que el experimento se replicó con múltiples semillas para medir varianza.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño de 64M de parámetros.
- Capacidad conversacional potencial, derivada de la mezcla de datos "chat-heavy" empleada en el preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se especifican los idiomas cubiertos.
- No se documentan modos especiales (thinking mode, visión, audio) ni capacidades multimodales.
- No se documenta una fase de instrucción o alineación, por lo que el comportamiento como asistente no está garantizado.

## Casos de uso

- Investigación sobre mezclas de datos: el modelo sirve como punto de comparación dentro de la escalera de variantes para medir el efecto de una mezcla "chat-heavy" frente a otras mezclas en el mismo presupuesto de cómputo.
- Estudio de leyes de escalado a pequeña escala: con 64M de parámetros y 30 tokens por parámetro, permite reproducir experimentos de escalado en hardware asequible y comparar curvas de pérdida entre configuraciones.
- Reproducibilidad de experimentos de RL data science: la inclusión de la semilla en el identificador facilita replicar resultados y analizar la varianza entre ejecuciones.
- Baseline para evaluación de técnicas de alineación: al carecer de una fase de instrucción documentada, puede emplearse como referencia previa a RLHF o DPO en experimentos controlados.
- Docencia y formación: su implementación minimalista en `model.py` y sus pesos en `model.pt` lo hacen adecuado para cursos sobre entrenamiento de transformers, donde el alumnado puede inspeccionar la arquitectura completa.
- Pruebas de infraestructura de inferencia: su reducido tamaño permite validar pipelines de carga de pesos, tokenización y generación antes de escalar a modelos mayores.
- Experimentos de generación de texto a pequeña escala en entornos con recursos muy limitados, siempre con expectativas de calidad bajas y sin garantías de utilidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 64M de parámetros ocupan aproximadamente 256 MB; en FP16, unos 128 MB; en cuantización de 8 bits, alrededor de 64 MB. Estas cifras corresponden solo a los pesos y no incluyen memoria para activaciones, caché KV ni el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más de VRAM, e incluso en GPUs integradas o en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer de los últimos años (GTX 1060 en adelante, RTX 20/30/40, Apple Silicon, etc.).
- Opciones de despliegue: al publicarse únicamente en formato PyTorch nativo con código propio en `model.py`, el despliegue requiere cargar los pesos con ese código o portarlos a otro framework. No se proporcionan pesos en GGUF, por lo que llama.cpp u Ollama no son utilizables directamente sin conversión previa. vLLM y TGI no ofrecen soporte nativo para esta arquitectura minimalista sin adaptación.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 64M chat-heavy 30tpp (este modelo) | 64M | No disponible | No disponible | PyTorch (`model.pt`) | Hugging Face, 34 descargas |
| Otras variantes de la escalera nanogpt-ladder del mismo autor | Distintos tamanos, mezclas y presupuestos (segun identificador) | No disponible | No disponible | PyTorch | Hugging Face |
| GPT-2 small (referencia historica de tamano similar) | 124M | 1.024 tokens | MIT | PyTorch, TF, GGUF (comunitario) | Hugging Face, ampliamente extendido |
| Modelos tipo TinyLlama o similares de ~1B | ~1.100M | 2.048 tokens | Apache 2.0 (tipicamente) | PyTorch, GGUF | Hugging Face |

La comparación con GPT-2 small es la más directa por orden de magnitud, aunque este modelo tiene aproximadamente la mitad de parámetros y un presupuesto de entrenamiento declarado muy inferior al de GPT-2. Frente a modelos de ~1B, la diferencia de escala es de más de un orden de magnitud, por lo que no son alternativas intercambiables. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Tamaño muy reducido (64M de parámetros): la calidad de generación será muy inferior a la de modelos de miles de millones de parámetros; no es apto para tareas de producción.
- Presupuesto de entrenamiento limitado (30 tokens por parámetro, unos 1.920 millones de tokens), muy por debajo de lo habitual en modelos con capacidades robustas.
- Ausencia de documentación sobre la composición del dataset, el tokenizador y el proceso de entrenamiento, lo que impide evaluar sesgos y riesgos de forma rigurosa.
- Riesgo elevado de alucinación y de generar texto incoherente o factualmente incorrecto, especialmente en dominios especializados.
- Licencia no disponible: no puede asumirse permiso para uso comercial; es necesario contactar con el autor o consultar el repositorio antes de cualquier uso más allá de la investigación.
- Idiomas soportados no especificados; no hay garantía de un rendimiento aceptable en castellano ni en ningún otro idioma concreto.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia para conversaciones multi-turno.
- No se documenta alineación (RLHF/DPO) ni ajuste de instrucciones, por lo que el modelo puede no seguir instrucciones de forma fiable.
- El formato de pesos es exclusivamente PyTorch nativo con código propio; requiere trabajo adicional para integrarse en stacks de inferencia estándar.
- El nombre del repositorio sugiere un experimento de investigación con semilla fija; los resultados pueden no generalizar a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-64m-30tpp-seed-1337
- Repositorio de NanoGPT (implementación de referencia de Andrej Karpathy): https://github.com/karpathy/nanoGPT
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos específicos de este modelo.
