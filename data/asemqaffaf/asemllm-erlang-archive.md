# asemqaffaf/AsemLLM-erlang-archive

## Resumen

AsemLLM-erlang-archive es un repositorio de modelos de lenguaje a nivel de palabra escritos, entrenados y servidos íntegramente en Erlang, sin utilizar ningún framework de aprendizaje profundo. Lo desarrolla asemqaffaf como proyecto educativo y experimental. El repositorio contiene dos variantes: un perceptrón multicapa de estilo Bengio con 152.903 parámetros y una ventana de 5 tokens, y un transformer decoder de estilo GPT con 279.007 parámetros y una ventana de 32 tokens. Ambos comparten un vocabulario de 1.631 tokens a nivel de palabra.

El modelo resuelve un problema fundamentalmente pedagógico: demostrar que es posible implementar el ciclo completo de entrenamiento e inferencia de un modelo de lenguaje (cálculo de gradientes en paralelo mediante procesos supervisados, servidor con API JSON, sesiones de chat con caché KV) en un lenguaje funcional sin ecosistema de machine learning. Es relevante ahora como registro histórico y como referencia de implementación, no como herramienta de producción.

El repositorio fue archivado y marcado como obsoleto el 23 de noviembre de 2026. El proyecto activo del autor es una reimplementación en Common Lisp con modelos de hasta 97,6 millones de parámetros. Los pesos aquí incluidos son de tipo juguete: aprenden el estilo del texto de entrenamiento pero no comprenden preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (embedding -> capa oculta tanh -> softmax, estilo Bengio) y transformer decoder estilo GPT en `transformer/` |
| Parametros totales | 152.903 (MLP); 279.007 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5 tokens (MLP); 32 tokens (transformer) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La variante MLP sigue el esquema de Bengio: una tabla de embeddings de 1.631 entradas se proyecta a una capa oculta con activación tanh y se decodifica con softmax sobre el vocabulario para predecir el siguiente token. La variante transformer es un decoder estilo GPT con atención, limitado a una ventana de 32 tokens. Ambas comparten el mismo tokenizador a nivel de palabra: palabras con su espacio inicial, signos de puntuación y saltos de línea; el vocabulario de 1.631 tokens recoge los tokens vistos al menos dos veces, con `<unk>` como id 0.

El entrenamiento se realizó íntegramente en Erlang mediante procesos trabajadores supervisados que calculan gradientes en paralelo. Los datos de entrenamiento consisten en aproximadamente 34.904 tokens (138 KB) de conversaciones sintéticas cortas con formato `User:` / `Assistant:` sobre temas cotidianos (cocina, jardinería, viajes, estudio, aficiones), generadas por un modelo de instrucción local de 4.000 millones de parámetros. No se menciona el uso de RLHF ni DPO. La implementación de referencia en Python (`asemllm.py`) reproduce los logits del código Erlang con una precisión de aproximadamente 1e-7.

## Capacidades

- Generación de texto a nivel de palabra en inglés, imitando el estilo de diálogos cortos `User:` / `Assistant:`.
- Producción de inglés con apariencia fluida en frases cortas dentro del dominio de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe nula: solo inglés, y limitada al vocabulario de 1.631 tokens.
- No dispone de modo de razonamiento, visión ni audio.
- No comprende preguntas: las respuestas suelen ser irrelevantes respecto a la pregunta formulada.

## Casos de uso

- Estudio de implementaciones de entrenamiento sin framework: sirve para examinar cómo se calculan gradientes y se organizan procesos trabajadores paralelos en Erlang, con una implementación de referencia en Python verificada contra los logits originales.
- Docencia sobre arquitecturas de lenguaje: el MLP estilo Bengio y el transformer mínimo permiten ilustrar la diferencia entre un modelo de contexto fijo y uno con atención en un tamaño manejable (152.903 y 279.007 parámetros).
- Referencia de tokenización a nivel de palabra: el `vocab.json` de 1.631 tokens y la regla de construcción (tokens vistos al menos dos veces, `<unk>` como id 0) sirven como ejemplo concreto de diseño de vocabulario.
- Prueba de servidores de inferencia ligeros: el servidor Erlang con API JSON y sesiones de chat con caché KV puede estudiarse como patrón de servicio de un modelo pequeño con procesos supervisados por conversación.
- Validación de portes entre lenguajes: la coincidencia de logits a ~1e-7 entre Erlang y la implementación numpy permite usar el repositorio como caso de prueba de portabilidad numérica.
- Reproducción de experimentos educativos: los archivos bajo `tinyllm/` y `tinyllm-local-20261117/` documentan el flujo de trabajo local del autor, incluidos archivos nunca confirmados en el repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una tabla de validación del componente `tinyllm_tuner` sobre un modelo ajeno (Qwen3.5-4B con MLX 4-bit y LoRA), con pérdidas de entropía cruzada en conjuntos de retención y de sondeo; esos datos no miden el rendimiento de AsemLLM-erlang-archive.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para ambos modelos (152.903 y 279.007 parámetros en float32, aproximadamente 0,6 MB y 1,1 MB respectivamente).
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU mediante la implementación de referencia en Python o el servidor Erlang.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos relevantes de memoria.
- Opciones de despliegue: exclusivamente la implementación de referencia `asemllm.py` (numpy + safetensors) o el servidor Erlang del proyecto. No carga en transformers, llama.cpp, Ollama ni LM Studio debido a sus arquitecturas personalizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AsemLLM-erlang-archive (MLP) | 152.903 | 5 tokens | Apache 2.0 | Hugging Face, archivado |
| AsemLLM-erlang-archive (transformer) | 279.007 | 32 tokens | Apache 2.0 | Hugging Face, archivado |
| AsemLLM (Common Lisp, proyecto activo) | hasta 97,6 M | no disponible | no disponible | Hugging Face, activo |
| Modelos de juguete tipo nanoGPT | variable (típicamente 0,1-10 M) | variable | variable | pública |

La comparación con modelos de producción de tamaño similar no es significativa: AsemLLM-erlang-archive es un ejercicio educativo con vocabulario de 1.631 tokens y ventanas de 5 y 32 tokens, sin datos publicados de rendimiento en tareas estándar.

## Limitaciones y advertencias

- Modelos de juguete: no comprenden preguntas y sus respuestas suelen ser irrelevantes respecto a lo preguntado.
- Pueden afirmar cosas falsas con seguridad; no deben usarse para nada que requiera respuestas correctas.
- Ventana de contexto extremadamente corta (5 y 32 tokens), insuficiente para cualquier tarea práctica.
- Vocabulario de solo 1.631 tokens a nivel de palabra, con `<unk>` para términos no vistos, lo que degrada la generación fuera del dominio de entrenamiento.
- Solo inglés; sin capacidades multilingües.
- Repositorio archivado y obsoleto desde el 23 de noviembre de 2026; no recibe desarrollo ni mantenimiento.
- Sesgos conocidos: no documentados, pero el corpus sintético de 34.904 tokens sobre temas cotidianos limita y sesga el estilo generado.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable cualquier aplicación en producción.
- No es compatible con herramientas estándar de inferencia (transformers, llama.cpp, Ollama, LM Studio), lo que restringe su integración.
- El código fuente Erlang del proyecto no es público; el repositorio incluye solo pesos, vocabulario y el cargador de referencia en Python.

## Enlaces

- Hugging Face: https://huggingface.co/asemqaffaf/AsemLLM-erlang-archive
- Proyecto activo (Common Lisp): https://huggingface.co/asemqaffaf/AsemLLM
- Registros de ejecución del proyecto activo: https://huggingface.co/asemqaffaf/AsemLLM-runs
