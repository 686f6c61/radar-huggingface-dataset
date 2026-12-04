# davinci-prover/davinci-prover-9B-midtrain

## Resumen

DaVinci-Prover-9B-Midtrain es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por el colectivo davinci-prover. Se obtiene mediante un entrenamiento continuado (mid-training) a partir de Qwen/Qwen3.5-9B-Base, el checkpoint base de la familia Qwen3.5 de Alibaba, y mantiene la licencia Apache 2.0 del modelo original. El resultado es un modelo de aproximadamente 9.650 millones de parametros orientado a tareas conversacionales y de razonamiento sobre entradas de imagen y texto.

La relevancia de esta publicacion reside en que expone un punto intermedio del pipeline de entrenamiento: no es un modelo afinado para instrucciones ni alineado con RLHF, sino un checkpoint base extendido con contexto de 32.768 tokens. Esto lo convierte en material de partida util para quien quiera construir su propio afinado o investigar el efecto del mid-training sobre un modelo Qwen3.5 de 9B.

La informacion publica es escasa: la model card se limita a declarar el modelo base y la longitud de contexto, sin detallar la composicion del dataset de mid-training, el numero de tokens adicionales ni los resultados de evaluacion. Cualquier dato no recogido aqui debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un transformer denso de la familia Qwen3.5 con capacidad multimodal image-text-to-text, y se somete a un entrenamiento continuado de pretraining (mid-training) con una ventana de contexto de 32.768 tokens. No se especifica en la informacion disponible el volumen de tokens adicionales, la mezcla del dataset ni si se aplicaron tecnicas de alineacion como SFT, RLHF o DPO; por el contrario, la denominacion "midtrain" y la ausencia de etapas de alineacion en la model card sugieren que se trata de un checkpoint base sin instrucciones.

Tampoco se detallan innovaciones tecnicas propias del autor: no hay mencion a decodificacion especulativa, atencion lineal ni variantes de atencion eficiente mas alla de las que herede del modelo base Qwen3.5. El repo ocupa 19,3 GB, coherente con pesos en precision bf16/fp16 para ~9,65B parametros mas el codificador visual y los ficheros auxiliares.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del checkpoint base Qwen3.5-9B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite describir, analizar o razonar sobre imagenes combinadas con prompts textuales.
- Conversacion multi-turno dentro de una ventana de 32K tokens.
- Capacidad potencial de generacion de codigo y matematicas, aunque sin garantias de calidad al no estar afinado para instrucciones.
- Soporte de tool calling / function calling: no disponible de forma declarada; al ser un checkpoint base sin alineacion, no se documenta soporte nativo.
- Comportamiento agentico y razonamiento multi-paso: no disponible de forma declarada.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.
- Modo thinking, vision o audio especial: solo se declara vision via el pipeline image-text-to-text; no se menciona modo thinking.

## Casos de uso

- Punto de partida para afinado supervisado (SFT): al ser un checkpoint base sin alineacion, es adecuado para aplicar SFT con datasets propios de dominio e instrucciones, evitando que el modelo herede sesgos de alineacion de terceros.
- Investigacion sobre mid-training: permite estudiar como afecta un entrenamiento continuado con contexto de 32K a las capacidades del modelo base Qwen3.5-9B, comparando checkpoints antes y despues.
- Construccion de asistentes multimodales de dominio: partiendo del modelo, se puede afinar para tareas de inspeccion de imagenes tecnicas (capturas de pantalla, diagramas, documentos escaneados) con contexto largo.
- Generacion de codigo en pipelines internos: tras un afinado especifico, el modelo puede integrarse en flujos de autocompletado o revision de codigo, aprovechando su tamano contenido para despliegue en una sola GPU.
- Procesamiento de documentos largos con imagen y texto: la ventana de 32K permite ingerir paginas escaneadas junto con su transcripcion y hacer preguntas sobre el conjunto.
- Base para destilacion o investigacion de eficiencia: su tamano (~9,65B) y licencia Apache 2.0 lo hacen util como profesor o alumno en experimentos de destilacion y cuantizacion.
- Evaluacion comparativa de checkpoints base: sirve como referencia para medir el impacto del mid-training frente al Qwen3.5-9B-Base original en benchmarks estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto corto y 40-48 GB para contexto cercano a 32K.
- Cuantizacion a 8 bits: ~10-11 GB de pesos; a 4 bits: ~5-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para contexto completo; RTX 4090 24 GB puede ejecutar el modelo en bf16 con contexto limitado o en cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto reducido o cuantizacion; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaVinci-Prover-9B-Midtrain | ~9,65B | 32K | imagen-texto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | ~9B (segun modelo base) | no disponible en esta ficha | imagen-texto | Apache 2.0 (heredada) | Hugging Face |
| Alternativas de ~9B densas (p. ej. Llama 3.1 8B, Gemma 2 9B) | 8-9B | 8K-128K segun modelo | texto (no multimodal en todos) | licencias variables | Hugging Face |

La comparacion cuantitativa con alternativas no puede completarse porque no hay benchmarks publicados para este checkpoint; los datos de Qwen3.5-9B-Base y de modelos de terceros no se recogen en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint de mid-training sin alineacion declarada, es probable que no siga instrucciones de forma fiable ni respete formatos conversacionales sin un afinado posterior.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas de instruccion, propio de modelos base.
- Sesgos conocidos: no documentados; al heredar el corpus de Qwen3.5, puede reproducir sesgos presentes en el modelo original.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingue equilibrado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B-Base y de cualquier dataset de mid-training no documentado.
- No se publican datos de entrenamiento, por lo que no puede auditarse la procedencia del corpus ni posibles contaminaciones.
- No hay versiones cuantizadas oficiales ni garantias de compatibilidad con vLLM, llama.cpp u otros motores mas alla de transformers.
- El modelo tiene muy poca traccion (29 descargas, 0 likes) y no cuenta con validacion externa; su uso en produccion requiere evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davinci-prover/davinci-prover-9B-midtrain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio del autor en Hugging Face: https://huggingface.co/davinci-prover
- Paper, blog o demo del modelo: no disponible
