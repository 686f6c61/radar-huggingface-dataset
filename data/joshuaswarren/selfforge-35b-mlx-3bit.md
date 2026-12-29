# joshuaswarren/SelfForge-35B-MLX-3bit

## Resumen
SelfForge-35B-MLX-3bit es una versión cuantizada a 3 bits del modelo SelfForge-35B, desarrollado por el usuario joshuaswarren sobre la base de Qwen/Qwen4-35B-A3B. Se distribuye en formato MLX para su ejecución en Apple Silicon mediante la librería MLX-LM, con soporte explícito para la arquitectura `qwen4_exp`. El modelo resultante fusiona el adaptador Gen-8.2 sobre el modelo base y aplica una cuantización afín de 3 bits con grupos de 64, lo que reduce el peso del repositorio a 49,1 GB.

El interés de esta ficha radica en que se trata de una variante orientada a generación de texto y código en entornos con Apple Silicon, con licencia Apache 2.0 y un modelo base de tipo Qwen4-35B-A3B (lo que sugiere una arquitectura con mezcla de expertos, aunque el dato no se detalla en la información disponible). La versión publicada acumula 236 descargas y 19 likes en Hugging Face desde su creación el 15 de diciembre de 2026.

No obstante, la información disponible es limitada: no se documentan longitudes de contexto, esquemas de entrenamiento, benchmarks ni requisitos de hardware concretos, por lo que varios apartados de esta ficha se completan con "no disponible" de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (`qwen4_exp`), derivada de Qwen/Qwen4-35B-A3B; mezcla de expertos inferida por el nombre pero no confirmada en la documentación |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afín con grupos de 64; formato MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería MLX); repositorio de 49,1 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de 35 mil millones de parámetros cuyo identificador sugiere una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token. Sobre ese modelo base se fusiona el adaptador Gen-8.2 (rama `gen-8.2` del repositorio SelfForge-35B), generando el modelo SelfForge-35B. Posteriormente se aplica una cuantización afín de 3 bits con grupos de 64 parámetros para producir la variante MLX destinada a Apple Silicon.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición de los datos, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades
- Generación de texto en inglés.
- Generación de código: el README incluye un ejemplo con `mlx_lm.generate` para escribir una función en Python que comprueba si una cadena es un palíndromo, y las etiquetas incluyen `code`.
- Conversación multi-turno: las etiquetas indican `conversational`.
- Ejecución local en Apple Silicon mediante MLX-LM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales como modo de pensamiento, visión o audio: no disponible.

## Casos de uso
- Generación de código en local para desarrolladores con Mac: gracias al formato MLX y a la cuantización de 3 bits, el modelo puede ejecutarse mediante MLX-LM en equipos Apple Silicon sin depender de la nube, integrándose en flujos de trabajo de programación asistida.
- Prototipado de asistentes conversacionales en inglés: el modelo está etiquetado como `text-generation` y `conversational`, lo que permite construir chatbots de prueba en local para validar prompts y flujos antes de desplegar en producción.
- Evaluación de calidad de código generado: con licencia Apache 2.0, puede utilizarse como generador de referencia en pipelines internos de evaluación de código Python en inglés.
- Experimentación en investigación sobre cuantización de 3 bits: el modelo es un caso de estudio útil para medir la degradación de calidad al cuantizar un modelo de 35B a 3 bits con grupos de 64 en Apple Silicon.
- Generación de documentación técnica en inglés a partir de fragmentos de código o descripciones breves, aprovechando la doble etiqueta `code` y `text-generation`.
- Inferencia sin conexión en entornos con restricciones de privacidad: al ejecutarse localmente en Apple Silicon, permite procesar texto y código confidencial sin enviar datos a servicios externos.
- Uso como base para ajuste fino posterior (LoRA/QLoRA) en tareas específicas en inglés, gracias a la licencia permisiva Apache 2.0 y a la disponibilidad del modelo base sin cuantizar (SelfForge-35B).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM unificada estimada: no disponible de forma oficial. El repositorio ocupa 49,1 GB en disco; el tamaño de los pesos cuantizados a 3 bits sugiere una huella en memoria del orden de decenas de GB, aunque el dato exacto no se confirma en la información proporcionada.
- GPU recomendadas: Apple Silicon (chips de la serie M) es el entorno objetivo declarado por la etiqueta `apple-silicon` y la librería MLX. GPUs NVIDIA (A100, H100, RTX 4090) no están soportadas por este formato.
- Compatibilidad con GPU de consumo: orientado a equipos Apple Silicon con memoria unificada suficiente; no se especifica el modelo mínimo de chip.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, parámetros activos, rendimiento) suficientes para establecer una comparativa rigurosa con modelos alternativos. La siguiente tabla recoge únicamente los datos disponibles del modelo y de su base:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-MLX-3bit | 35B (no verificado) | no disponible | Apache 2.0 | MLX safetensors (3 bits) | Hugging Face |
| SelfForge-35B (base sin cuantizar) | 35B (no verificado) | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Idioma: el modelo solo declara inglés; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Recuento de parámetros no verificado: el tamaño de 35B procede del identificador del modelo y no ha sido confirmado; no debe usarse para inferir requisitos de VRAM.
- Cuantización agresiva: la cuantización a 3 bits con grupos de 64 puede degradar la calidad respecto al modelo SelfForge-35B sin cuantizar, especialmente en tareas de razonamiento y código complejo.
- Formato específico: los pesos en MLX solo son utilizables en Apple Silicon mediante MLX-LM; no son compatibles directamente con ecosistemas CUDA como vLLM, TGI o llama.cpp.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad; como en cualquier modelo generativo, existe riesgo de alucinación en código y texto.
- Ausencia de benchmarks: no hay métricas públicas que permitan estimar su rendimiento frente a alternativas.
- Soporte de tool calling, agentes y contexto largo: no confirmado en la documentación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit
- Modelo base SelfForge-35B: https://huggingface.co/joshuaswarren/SelfForge-35B
- Adaptador Gen-8.2: https://huggingface.co/joshuaswarren/SelfForge-35B/tree/gen-8.2/gen8.2/mlx
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
