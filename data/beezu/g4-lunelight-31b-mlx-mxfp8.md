# beezu/G4-LuneLight-31B-mlx-mxfp8

## Resumen

G4-LuneLight-31B-mlx-mxfp8 es una conversión al formato MLX (Apple Silicon) del modelo zerofata/G4-LuneLight-31B, un modelo de generación de texto de aproximadamente 30.700 millones de parámetros. La conversión la ha realizado el usuario beezu utilizando mlx-lm 0.32.2, y se distribuye en cuantización de 8 bits en formato mxfp8, lo que reduce el peso del repositorio hasta unos 31,7 GB frente a los ~61 GB que ocuparía en precisión completa.

El modelo base pertenece a la familia Gemma 4 (según las etiquetas de Hugging Face), lo que lo sitúa en la estirpe de modelos abiertos de Google. Se trata de un modelo de propósito general orientado a generación de texto y conversación, con licencia Apache 2.0, lo que facilita su uso comercial sin las restricciones adicionales que suelen acompañar a otras licencias de modelos abiertos.

La relevancia de esta ficha concreta radica en su formato: al estar convertido a MLX y cuantizado a 8 bits, permite ejecutar un modelo de 31B en hardware Apple Silicon con memoria unificada, un escenario que hasta hace poco quedaba reservado a modelos de menor tamaño o a cuantizaciones más agresivas con pérdida de calidad. La información publicada por el autor es escasa: no hay model card propia más allá de la conversión, ni datos de benchmarks, idiomas o composición del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parámetros totales | 30.697.345.280 (~30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (mxfp8) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base zerofata/G4-LuneLight-31B. Las etiquetas de Hugging Face lo asocian a la familia Gemma 4, lo que sugiere una arquitectura transformer decoder-only, pero la model card original no aporta datos sobre número de capas, dimensión oculta, mecanismo de atención ni innovaciones técnicas concretas. Tampoco se documenta el proceso de entrenamiento: no hay información sobre volumen de tokens, composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

Lo único verificable es el proceso de conversión: el autor beezu transformó los pesos del modelo base al formato MLX con mlx-lm 0.32.2 y aplicó una cuantización de 8 bits en el esquema mxfp8 (microscaling floating point de 8 bits), un formato que mantiene una precisión razonablemente alta reduciendo el espacio en disco y la memoria necesaria para inferencia. El repositorio resultante ocupa 31,7 GB, coherente con ~30,7B parámetros a 8 bits más metadatos.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Generación de texto de propósito general (`text-generation`), sin capacidades específicas documentadas más allá de eso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta explícitamente capacidad multilingüe; el campo de idiomas aparece vacío.
- No se documenta visión, audio ni modo de razonamiento extendido (thinking mode).
- Ejecución nativa en Apple Silicon mediante MLX, con aceleración en GPU y memoria unificada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con mlx-lm en un Mac con memoria unificada suficiente (32 GB o más) para mantener conversaciones multi-turno sin conexión a servicios externos, algo útil para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que trabajan en macOS pueden integrar el modelo en scripts Python con mlx-lm para generar borradores, resúmenes o respuestas sin depender de APIs de terceros.
- Generación de contenido editorial asistida: redacción de borradores, variaciones de copy o expansión de esquemas en flujos de trabajo donde el coste por token de una API sería prohibitivo a escala.
- Experimentación académica con modelos de ~31B: investigadores que necesitan un modelo abierto de tamaño medio-alto para comparar comportamientos, medir latencia en hardware de consumo o estudiar efectos de la cuantización a 8 bits frente a precisión completa.
- Fine-tuning ligero y adaptación: al estar bajo Apache 2.0 y en formato MLX, puede servir de base para LoRA o adaptaciones posteriores en hardware Apple, aunque la herramienta de entrenamiento en MLX es más limitada que en CUDA.
- Chatbot interno para equipos pequeños: despliegue en una estación de trabajo Mac Studio como servicio local para consultas internas de documentación o soporte básico, con la ventaja de no exponer datos a la nube.
- Evaluación de la calidad de la cuantización mxfp8: caso de uso meta, comparar las salidas de esta versión 8 bits con el modelo base en bf16 para medir la degradación introducida por la cuantización en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: en torno a 31-33 GB para los pesos en 8 bits, más el espacio para el contexto KV cache (variable según longitud de contexto y batch). En la práctica, se recomienda un mínimo de 48 GB de memoria unificada para trabajar con comodidad.
- Hardware objetivo: Apple Silicon exclusivamente (MLX no se ejecuta en CUDA ni en CPU x86 de forma práctica). Mac Studio con M2 Ultra o M3 Ultra (64-192 GB) es el escenario natural; MacBook Pro con M3/M4 Max de 48-128 GB también puede ejecutarlo.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en este formato MLX; para CUDA habría que buscar una conversión GGUF con cuantización menor (Q4) y usar llama.cpp.
- Opciones de despliegue: mlx-lm (librería nativa), mlx-community y servidores compatibles con MLX como mlx-lm.server para exponer una API compatible con OpenAI. No es compatible con vLLM, TGI ni Ollama en este formato.
- Latencia y throughput: no disponibles; dependerán del chip concreto (banda de memoria del M-series) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| G4-LuneLight-31B-mlx-mxfp8 | ~30,7B | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | safetensors, GGUF | Hugging Face, Kaggle |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | safetensors, GGUF, MLX | Hugging Face |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | safetensors, GGUF, MLX | Hugging Face |

La comparación con Gemma 2 27B es la más cercana por familia, aunque la licencia de Gemma no es Apache 2.0 y la de este modelo sí. Qwen2.5 32B ofrece contexto mucho mayor y una comunidad más amplia de conversiones MLX, lo que lo convierte en una alternativa más madura para el mismo hardware. La ventaja específica de este repositorio es ser una conversión lista para MLX de un modelo de 31B bajo Apache 2.0, algo poco frecuente en ese rango de tamaño.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación no cuantificado: al no haber evaluaciones publicadas, no se puede estimar la fiabilidad factual del modelo.
- Sesgos desconocidos: sin documentación sobre datos de entrenamiento, no es posible anticipar sesgos de género, raza, idioma o dominio.
- Cobertura idiomática incierta: el campo de idiomas está vacío; el rendimiento en castellano no está verificado.
- Cuantización a 8 bits: aunque mxfp8 preserva mejor la precisión que esquemas de 4 bits, sigue existiendo una degradación respecto al modelo base en bf16, especialmente en tareas de razonamiento matemático o código.
- Exclusivo para Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86; limita el despliegue en servidores tradicionales.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base zerofata/G4-LuneLight-31B cumple también con esa licencia y que no arrastra restricciones de la familia Gemma original.
- Repositorio con muy poca tracción (26 descargas, 0 likes): no hay validación comunitaria ni issues que permitan detectar problemas de la conversión.
- Fecha de creación futura (2026-12-01): dato anómalo que conviene tratar con cautela a la hora de citar el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-31B-mlx-mxfp8
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-31B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://ml-explore.github.io/mlx/
