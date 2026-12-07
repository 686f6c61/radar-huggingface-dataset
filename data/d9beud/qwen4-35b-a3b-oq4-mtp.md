# d9beuD/Qwen4-35B-A3B-oQ4-mtp

## Resumen

Qwen4-35B-A3B-oQ4-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, desarrollado por Alibaba Qwen, con arquitectura multimodal image-text-to-text y un cabezal de prediccion multi-token (MTP) para decodificacion especulativa. Esta version reduce el peso del checkpoint original a unos 35 GB mediante cuantizacion oQ de nivel 4, con un tamano efectivo de aproximadamente 4,96 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada, algo imposible con el checkpoint bf16 completo en equipos de 128 GB. La cuantizacion preserva el codificador de vision, la tabla de embeddings N-gram y el cabezal MTP, de modo que las capacidades multimodales y la decodificacion especulativa se mantienen intactas.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y requiere el runtime oMLX v0.8.5 o superior, ya que las librerias estandar mlx-lm y mlx-vlm todavia no soportan la arquitectura qwen4_moe. El tokenizador es el oficial de Qwen4 (codificacion de chat propia) y debe cargarse con trust_remote_code=True.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal, image-text-to-text) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 4, precision mixta: 94,9% en 4 bits, 4,2% en 8 bits, 0,9% en 6 bits; group size 64 (algunos modulos 32 o 128); ~4,96 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (entrada de imagen y texto), segun indican los tags image-text-to-text y qwen4_moe. Esta version cuantizada conserva el codificador de vision, la tabla de embeddings N-gram y un cabezal de prediccion multi-token (MTP) con mtp_num_hidden_layers: 1, que habilita decodificacion especulativa en el runtime oMLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion se realizo con la herramienta oQ (oMLX v0.8.5) mediante precision mixta guiada por un mapa de sensibilidad por capas. Ese mapa se midio sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibracion code_multilingual) en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. El resultado asigna 8 bits al 4,2% de los parametros y 6 bits al 0,9%, manteniendo el resto en 4 bits. Existe tambien una variante con rotacion de Hadamard (oQh) publicada por el mismo autor.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), gracias al codificador de vision incluido.
- Decodificacion especulativa mediante el cabezal de prediccion multi-token (MTP) preservado, que acelera la generacion en oMLX.
- Tokenizador oficial de Qwen4 con plantilla de chat Jinja y tokenizador rapido incluidos en tokenizer-compat/ para herramientas que no ejecutan el codificador Python.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales adicionales (audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo ocupa unos 35 GB, por lo que puede ejecutarse en equipos Apple Silicon de 48 GB o mas, permitiendo trabajar con un MoE multimodal de gran tamano sin GPU dedicada.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados en local.
- Generacion de codigo asistida en estaciones de trabajo Apple: el conjunto de calibracion code_multilingual sugiere un sesgo hacia codigo multilingue, adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo locales.
- Evaluacion de tecnicas de cuantizacion: al publicarse junto a la variante oQh con rotacion de Hadamard y al checkpoint oQ4e usado para el mapa de sensibilidad, permite comparar el impacto de distintas estrategias de cuantizacion sobre el mismo modelo base.
- Decodificacion especulativa en produccion local: el cabezal MTP preservado permite medir la ganancia de throughput de la decodificacion especulativa en oMLX frente a decodificacion autoregresiva estandar.
- Investigacion sobre MoE multimodal cuantizado: util para estudiar como afecta la precision mixta (4/6/8 bits) al rendimiento de un MoE con codificador de vision en tareas de razonamiento y comprension visual.
- Despliegue de chat con contexto de conversacion: el tokenizador de chat oficial de Qwen4 y la plantilla Jinja facilitan integrar el modelo en interfaces conversacionales multi-turno dentro de oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 35 GB solo para los pesos; se recomienda un Mac con memoria unificada superior a esa cifra, por ejemplo 48 GB.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon. No hay datos de ejecucion en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible para GPU NVIDIA/AMD; en Apple Silicon requiere al menos 48 GB de memoria unificada.
- Opciones de despliegue: oMLX v0.8.5 o superior (unico runtime compatible con qwen4_moe, incluye texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura todavia. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4-mtp (este) | ~56,8 mil millones | no disponible | MLX safetensors, ~4,96 bits/peso | Apache 2.0 | Cuantizacion oQ nivel 4, MTP y vision incluidos, requiere oMLX |
| Qwen4-35B-A3B-oQ4h-mtp | no disponible | no disponible | MLX safetensors | Apache 2.0 | Variante con rotacion de Hadamard del mismo autor, mismo tamano |
| Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors | Apache 2.0 | Checkpoint usado para medir el mapa de sensibilidad |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones | no disponible | safetensors bf16 | Apache 2.0 | Checkpoint original sin cuantizar; no cabe en un Mac de 128 GB |

## Limitaciones y advertencias

- El mapa de sensibilidad de la cuantizacion se midio sobre otro checkpoint cuantizado (oQ4e-mtp) y no sobre el modelo bf16 completo, lo que puede introducir desviaciones respecto a una calibracion ideal.
- La cuantizacion a ~4,96 bits por peso implica una perdida de precision frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Requiere oMLX v0.8.5 o superior y trust_remote_code=True para cargar el tokenizador; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita la portabilidad.
- El modelo esta atado al ecosistema Apple Silicon (MLX); no hay versiones GGUF ni soporte para GPUs NVIDIA o AMD indicados.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idiomas: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del modelo base y las condiciones del runtime oMLX.
- El autor advierte que el contenido de la model card es referencia y que el modelo tiene solo 73 descargas y 0 likes, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con rotacion de Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4h-mtp
- Checkpoint de calibracion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp/blob/main/LICENSE
