# AZH04/unified-training-multitask-staged-124m

## Resumen

El modelo `AZH04/unified-training-multitask-staged-124m` es un checkpoint de investigación de 124 millones de parámetros publicado como material de respaldo (rebuttal) del artículo *Training Foundation Models with a Single Algorithm* (arXiv 2610.40564). No es un modelo de propósito general, sino el brazo "staged" (por etapas) de una comparación controlada entre entrenamiento por etapas y entrenamiento unificado sobre dos tareas de resolución de puzles de restricciones. El autor, AZH04, lo deriva del modelo preentrenado de 124M del mismo artículo, alojado en el repositorio `sfanm/unified-training`.

La arquitectura es un transformer decoder-only estilo Llama (`LlamaForCausalLM`) con 12 capas, dimensión oculta 768, 12 cabezas de atención, MLP de 2.048 y embeddings atados, con RoPE y una ventana de contexto de 2.048 tokens. Usa el tokenizador de GPT-2 con vocabulario ampliado a 50.304 entradas. El proceso de entrenamiento consta de dos fases: un pase de SFT sobre trazas de solución estáticas de ambas tareas (1,832 millones de ejemplos en total, unos 1.000 millones de tokens) y después 8.000 actualizaciones de RL sobre prompts de ambas tareas, sin mezclar trazas estáticas.

Su relevancia es estrictamente metodológica: sirve para reproducir y auditar los resultados del artículo sobre entrenamiento multi-tarea con un único algoritmo, no para aplicaciones de producción. El repositorio incluye varios checkpoints (SFT inicial y dos semillas de RL a 8.000 y 16.000 actualizaciones), lo que permite estudiar la estabilidad del RL y la degradación observada al prolongar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`), 12 capas, hidden 768, 12 cabezas, MLP 2.048, RoPE, embeddings atados |
| Parametros totales | 124 millones (aproximado, según denominación del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 y fp32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (las tareas son puzles en inglés; no se declara cobertura multilingüe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16 para el SFT, fp32 para los checkpoints de RL) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con normalización pre-RoPE, 12 capas y 12 cabezas de atención, dimensión de feed-forward de 2.048 y embeddings de entrada y salida atados. El tokenizador es el de GPT-2, con el vocabulario rellenado hasta 50.304 entradas; el token 50.256 actúa simultáneamente como BOS, EOS y padding. El preentrenamiento se realizó sobre los corpus ClimbMix y Dolmino sin datos de puzles, según la model card del repositorio de origen.

El entrenamiento posterior se divide en dos etapas. La primera es un SFT de un solo pase sobre el conjunto estático `eqex_916000`, con 916.000 ejemplos por tarea (1.832.000 en total, unos 1.000 millones de tokens contados con el tokenizador de GPT-2), mezclados en un único fichero con semilla 0. Se usó AdamW (β = 0,9 / 0,95), weight decay 0,01, clipping de gradiente 1,0, batch de 32 ejemplos, secuencias truncadas a 2.048 tokens, pérdida solo sobre tokens de respuesta y EOS, learning rate máximo 2e-4 con warmup lineal del 5 % y decaimiento coseno, precisión fp32 con autocast bf16, y una sola GPU durante 3,5 horas hasta una pérdida final de 0,0061. La segunda etapa aplica 8.000 actualizaciones de RL sobre 28.570 prompts de la tarea `nl_tower` y 20.000 de `nl_assignment`, partiendo del checkpoint SFT, con learning rate 1e-5 y sin trazas estáticas mezcladas. Se publican dos semillas (1234 y 4321) y una extensión a 16.000 actualizaciones por semilla que reanuda el estado del optimizador y del muestreador de prompts.

## Capacidades

- Generación de texto autoregresiva con deducción paso a paso sobre puzles de restricciones (torre de pisos y asignación de números).
- Resolución de dos tareas concretas: `nl_tower` (8-9 personas en pisos con relaciones de amistad y pistas aritméticas) y `nl_assignment` (9 personas eligen números distintos con pistas de suma, diferencia y orden).
- Salida estructurada en formato `\boxed{Name=NUMBER, Name=NUMBER, ...}` seguida de EOS.
- Razonamiento multi-paso dentro de una única respuesta (cadena de deducción explícita).
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-turno con herramientas.
- No se declaran capacidades multilingües; el prompt debe ir en el formato crudo `<question>\n\nAnswer: ` sin plantilla de chat ni system prompt.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Reproducción de experimentos del artículo: cargar los checkpoints `staged/seed1234/update_08000` y `staged/seed4321/update_08000` para replicar las puntuaciones del brazo staged y compararlas con el brazo unificado (no incluido en este repositorio).
- Estudio de estabilidad del RL: comparar los checkpoints a 8.000 y 16.000 actualizaciones de cada semilla para analizar la degradación documentada por el autor al prolongar el entrenamiento.
- Investigación sobre SFT frente a RL: usar `staged/sft_init` como línea base y medir la ganancia atribuible a las 8.000 actualizaciones de RL sobre las mismas tareas.
- Auditoría de datos de entrenamiento: el repositorio incluye `settings/static_set_manifest.json` con recuentos y SHA-256 del conjunto estático, lo que permite verificar la reproducibilidad del pipeline.
- Generación de trazas de solución sintéticas para los dos puzles: el modelo produce deducciones paso a paso terminadas en `\boxed{...}`, útiles como datos de destilación o como generador de candidatos en un sistema de verificación.
- Docencia e investigación en entrenamiento multi-tarea: el tamaño de 124M y el contexto de 2.048 tokens permiten ejecutarlo en una sola GPU de consumo para experimentos controlados de bajo coste.
- Validación de pipelines de inferencia: al ser compatible con `transformers` y con vLLM (descargando previamente una carpeta concreta), sirve para probar flujos de despliegue con checkpoints pequeños antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona puntuaciones a 8.000 y 16.000 actualizaciones para las dos tareas, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 124M de parámetros ocupan aproximadamente 250 MB de pesos, más overhead de activaciones y caché KV para 2.048 tokens; en la práctica cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o RL se recomienda al menos una A100 o similar, aunque el autor reporta que el SFT se completó en 1 GPU en 3,5 horas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM.from_pretrained` indicando el subfolder), vLLM (descargando previamente una carpeta con `hf download`), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AZH04/unified-training-multitask-staged-124m` | 124M | 2.048 | Puzles de restricciones (2 tareas) | No disponible | Hugging Face |
| `sfanm/unified-training` (pretrain-only) | 124M | No disponible | Preentrenamiento base | No disponible | Hugging Face |
| GPT-2 124M | 124M | 1.024 | Generación de texto general | MIT (original) | Amplia |
| Modelos de razonamiento pequeños tipo Qwen2.5-0.5B | 500M | 32.768 | Propósito general | Apache 2.0 (típicamente) | Amplia |

La comparación con GPT-2 y con modelos pequeños de propósito general es solo orientativa por tamaño: este checkpoint está especializado en dos puzles y no compite en capacidades generales. El brazo unificado del mismo artículo no está incluido en este repositorio, por lo que no se puede comparar directamente aquí.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado para uso en producción ni para tareas distintas de los dos puzles entrenados.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Contexto muy limitado (2.048 tokens) y tokenizador GPT-2, inadecuado para documentos largos o conversaciones multi-turno.
- Sin plantilla de chat efectiva: el autor indica que debe usarse el prompt crudo `<question>\n\nAnswer: `; el `chat_template.jinja` incluido solo une contenidos de mensajes.
- Riesgo alto de alucinación fuera de distribución: el modelo solo ha visto los formatos de los dos puzles y probablemente genere salidas degeneradas con otras entradas.
- Idiomas no declarados: las tareas están en inglés y no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- Degradación documentada: las puntuaciones a 16.000 actualizaciones son inferiores a las de 8.000 en ambas semillas, según el autor; los checkpoints a 8.000 son el resultado principal.
- Sin datos de sesgos publicados; al ser un modelo pequeño entrenado con datos sintéticos de puzles, los sesgos sociales típicos no están caracterizados.
- No soporta tool calling, agentes ni razonamiento multi-turno con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZH04/unified-training-multitask-staged-124m
- Modelo base preentrenado: https://huggingface.co/sfanm/unified-training
- Dataset de SFT: https://huggingface.co/datasets/AZH04/unified-training-multitask-sft-data
- Dataset de midtraining de asignación: https://huggingface.co/datasets/sfanm/nl-assignment-midtraining
- Artículo de referencia: *Training Foundation Models with a Single Algorithm*, arXiv 2610.40564 (no se proporciona URL directa en la información disponible)
