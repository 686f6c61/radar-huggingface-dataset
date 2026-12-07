# keras/pythia_70m_en

## Resumen

`keras/pythia_70m_en` es un modelo de generación de texto causal (CausalLM) publicado por el equipo de Keras en Hugging Face bajo la librería KerasHub. Se trata de una implementación del backbone GPT-NeoX con 6 capas, 8 cabezas de atención y una dimensión oculta de 512, lo que da un modelo de aproximadamente 70 millones de parámetros, coherente con la nomenclatura "70m" del identificador. El modelo se distribuye como pesos entrenables en formato Keras (bfloat16) y puede ejecutarse indistintamente sobre los backends JAX, TensorFlow y PyTorch gracias a la abstracción multi-backend de Keras 3.

El modelo resuelve el caso de uso de generación de texto autoregresiva a pequeña escala, y su interés principal es práctico y educativo: sirve como referencia canónica de la arquitectura GPT-NeoX dentro del ecosistema KerasHub, para experimentación, fine-tuning ligero y validación de pipelines de inferencia en los tres backends. No es un modelo de propósito general competitivo con LLM modernos, sino una pieza de infraestructura para desarrolladores que trabajan con Keras.

La model card es automática y muy escasa: no declara licencia, idiomas, datos de entrenamiento ni procedencia de los pesos. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta. La longitud máxima de secuencia configurada es de 2048 tokens y el vocabulario es de 50.304 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-NeoX (causal LM) |
| Parametros totales | ~70 M (estimado a partir de la configuración: 6 capas, hidden 512, vocab 50.304) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_sequence_length`) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repositorio no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el sufijo `_en` sugiere inglés, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | Keras (configuración `DTypePolicy` bfloat16); compatible con backends JAX, TensorFlow y PyTorch vía KerasHub |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atención causal, siguiendo el diseño GPT-NeoX: activación GELU, `tie_word_embeddings: False`, layer norm con epsilon 1e-5, dropout 0.0 y atención rotatoria parcial (`rotary_percentage: 0.25`, `rotary_max_wavelength: 10000`), lo que implica que solo el 25 % de las dimensiones de cada cabeza reciben codificación posicional rotatoria. El vocabulario de 50.304 tokens coincide con el tokenizador GPT-NeoX estándar (basado en GPT-2 con padding). La dimensión intermedia del FFN es 2048, es decir, 4× la dimensión oculta.

No hay información pública sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron fases de RLHF, DPO o instrucción. La model card indica explícitamente que fue generada automáticamente y que debe completarla el autor, y el campo `trainable: True` sugiere que los pesos se exportaron desde un modelo entrenable de KerasHub más que desde un checkpoint de producción. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva causal en inglés (presumiblemente, por el sufijo `_en`), con contexto de hasta 2048 tokens.
- Ejecución multi-backend: el mismo modelo corre en JAX, TensorFlow y PyTorch a través de KerasHub.
- Fine-tuning: al estar marcado como entrenable, admite ajuste fino con las APIs de Keras 3.
- Compatibilidad con el pipeline `text-generation` de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no declaradas; el vocabulario GPT-NeoX cubre principalmente inglés y fragmentos de otros idiomas, pero sin garantías.

## Casos de uso

- Prototipado de pipelines de generación de texto en Keras: permite validar de extremo a extremo un flujo de tokenización, inferencia y decodificación usando la API de KerasHub antes de escalar a modelos mayores.
- Pruebas de compatibilidad multi-backend: útil para verificar que el mismo código funciona en JAX, TensorFlow y PyTorch, dado que el modelo se distribuye en formato Keras nativo.
- Fine-tuning ligero en dominios acotados: con 70 M de parámetros, se puede ajustar en una sola GPU consumer para tareas de clasificación de texto disfrazada de generación, generación de plantillas o completado de campos.
- Educación e investigación: sirve como ejemplo reproducible de la arquitectura GPT-NeoX para cursos, tutoriales y comparativas de arquitecturas.
- Generación de texto en entornos con recursos muy limitados: cabe en CPU y en GPUs de gama baja, lo que permite desplegarlo en dispositivos edge o en CI para tests de integración.
- Benchmarking de infraestructura: al ser pequeño y determinista en su configuración, es adecuado para medir latencia y throughput de frameworks (KerasHub, ONNX, etc.) sin que el tamaño del modelo domine la medición.
- Base para experimentos de destilación o inicialización: puede servir como modelo alumno o como punto de partida en investigaciones sobre eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos ocupan aproximadamente 140 MB (70 M × 2 bytes); con overhead de activaciones y KV cache para 2048 tokens, el consumo real es de unos 0,3–0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe holgadamente en GPU consumer, incluidas integradas con memoria compartida.
- Opciones de despliegue: KerasHub (JAX/TensorFlow/PyTorch); no se publican pesos GGUF, por lo que llama.cpp y Ollama no son compatibles de forma directa sin conversión. vLLM y TGI no soportan este formato de forma nativa.
- Latencia y throughput: no disponibles; por el tamaño, se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| keras/pythia_70m_en | ~70 M | 2048 | no disponible | Keras (bfloat16) | Hugging Face, KerasHub |
| EleutherAI/pythia-70m | 70 M | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, transformers |
| GPT-2 small | 124 M | 1024 | MIT | safetensors, GGUF | Hugging Face, transformers |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, transformers |

La comparativa directa más cercana es `EleutherAI/pythia-70m`, del que probablemente deriva la arquitectura, pero con licencia declarada y pesos en safetensors. La diferencia clave de `keras/pythia_70m_en` es su integración nativa con KerasHub y su ejecución multi-backend, a costa de una licencia y unos datos de entrenamiento no documentados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Sin información sobre datos de entrenamiento: no se pueden evaluar sesgos, contaminación de benchmarks ni cobertura idiomática.
- Riesgo alto de alucinación y de generar texto incoherente más allá de frases cortas, dado el tamaño de 70 M de parámetros.
- Contexto limitado a 2048 tokens; no apto para documentos largos ni conversaciones multi-turno extensas.
- Idiomas no garantizados: el sufijo `_en` sugiere inglés, pero no hay declaración oficial; el rendimiento en castellano será previsiblemente bajo.
- Model card automática e incompleta: el autor no ha documentado el proceso de entrenamiento ni las métricas.
- Sin soporte nativo en llama.cpp, Ollama, vLLM o TGI; requiere conversión manual para esos ecosistemas.
- No recomendado para tareas de razonamiento, código o matemáticas de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/pythia_70m_en
- Documentación de GPT-NeoX en KerasHub: https://keras.io/api/keras_hub/models/gpt_neo_x
- Keras (sitio oficial): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Documentación de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
- Keras en Wikipedia: https://en.wikipedia.org/wiki/Keras
