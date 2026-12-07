# d9beuD/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion MLX de 4 bits del modelo multimodal Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen y publicado originalmente con licencia Apache 2.0. La version aqui descrita ha sido generada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5), que aplica cuantizacion de precision mixta ponderada por matriz de importancia (imatrix) para preservar las capas y expertos mas sensibles al degradado numerico.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada limitada: los pesos originales en bfloat16 se comprimen a aproximadamente 4,96 bits efectivos por peso, reduciendo el repositorio a 35,2 GB. Conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, el codificador de vision y la tabla de embeddings N-gram del modelo base, lo que permite inferencia de texto e imagen con aceleracion por MTP.

Es relevante ahora porque demuestra la viabilidad de cuantizar MoE multimodales con cobertura casi total de expertos (99,96 % activados durante la calibracion) manteniendo la funcionalidad de decodificacion especulativa, algo que las herramientas estandar de cuantizacion MLX no abordan de forma nativa. La contrapartida es la dependencia de un runtime especifico (oMLX) y de codigo de tokenizador con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo `qwen4_moe`), con cabecera MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits con precision mixta: 94,9 % de parametros a 4 bits, 4,2 % a 8 bits, 0,9 % a 6 bits; ~4,96 bits efectivos por peso; group size 64 (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible (el set de calibracion se denomina `oqe_code_multilingual`, pero no se listan idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, segun el pipeline declarado (`image-text-to-text`). Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, pensada para decodificacion especulativa, y una tabla de embeddings N-gram. El repositorio cuantizado conserva tanto el codificador de vision como estos componentes auxiliares.

El proceso de cuantizacion oQe se realizo con oMLX v0.8.5. La matriz de importancia se construyo con el conjunto de calibracion `oqe_code_multilingual` (1.024 muestras de 512 tokens, con esquema adaptativo de 128 a 1.024 muestras en 8 rondas), transmitiendo una capa decodificadora a la vez directamente desde el checkpoint bf16, sin modelo proxy. El mapa de sensibilidad por capa se midio igualmente sobre el checkpoint bf16 original. La cobertura de expertos enrutados alcanzo 31.476 de 31.488 (99,96 %); los 12 expertos sin tokens de calibracion recibieron cuantizacion oQ estandar. No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: el set de calibracion orientado a codigo multilingue sugiere preservacion de capacidades de programacion, aunque no se documentan evaluaciones.
- Decodificacion especulativa mediante la cabeza MTP conservada, que acelera la generacion en el runtime oMLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el tokenizador es el oficial de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: el modelo permite procesar imagenes y texto en equipos Apple Silicon con 48 GB o mas de memoria unificada, sin depender de GPUs dedicadas ni de servicios en la nube.
- Asistencia de programacion en local: con 35 GB de pesos y calibracion orientada a codigo multilingue, es adecuado para autocompletado, explicacion y refactorizacion de codigo en un entorno de desarrollo integrado sobre macOS.
- Prototipado de pipelines de vision-lenguaje: al conservar el codificador de vision, sirve para experimentar con descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para comparar oQ, oQe y oQh (variante con rotacion de Hadamard) sobre el mismo modelo base y tamano.
- Generacion acelerada por MTP: escenarios donde la latencia de decodificacion importa y se aprovecha la cabeza de prediccion multi-token del runtime oMLX para generar varios tokens por paso.
- Despliegue de demostraciones offline: al ser un paquete autocontenido de 35 GB con licencia Apache 2.0, permite montar demos sin conexion en portatiles o estaciones de trabajo Apple de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 35 GB solo para pesos; se recomienda un Mac con mas de 35 GB de memoria unificada (por ejemplo, 48 GB) para dejar margen al contexto y al codificador de vision.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y posteriores con memoria unificada suficiente).
- Compatibilidad con GPU de consumidor (NVIDIA/AMD): no disponible; el repositorio es especifico de MLX.
- Opciones de despliegue: oMLX v0.8.5 o superior, que sirve la arquitectura `qwen4_moe` mediante su motor Qwen4 (texto, entrada de imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8 mil millones totales | no disponible | MLX 4 bits mixta (~4,96 bits efectivos) | Apache 2.0 | oMLX >= 0.8.5 |
| d9beuD/Qwen4-35B-A3B-oQ4-mtp | 56,8 mil millones totales (mismo base) | no disponible | MLX 4 bits oQ estandar | Apache 2.0 | oMLX >= 0.8.5 |
| d9beuD/Qwen4-35B-A3B-oQ4h-mtp | 56,8 mil millones totales (mismo base) | no disponible | MLX 4 bits con rotacion de Hadamard | Apache 2.0 | oMLX >= 0.8.5 |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones totales | no disponible | bfloat16 sin cuantizar | Apache 2.0 | ecosistema Qwen4 |

Las tres variantes cuantizadas comparten tamano y modelo base; la diferencia radica en la tecnica de cuantizacion (oQ estandar, oQe con imatrix o oQh con rotacion de Hadamard). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: solo funciona en oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial de Qwen4, lo que implica ejecutar codigo Python del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- La cuantizacion a ~4,96 bits efectivos puede introducir degradacion en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esa perdida frente al modelo bf16.
- Doce expertos enrutados no recibieron tokens de calibracion y usan cuantizacion oQ estandar, lo que podria afectar de forma desigual a ciertos dominios.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de un modelo entrenado por terceros, hereda los sesgos de su dataset de preentrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de este tamano.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no se documentan en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y atribucion correspondientes al modelo base y a los pesos derivados.
- El autor del repositorio (d9beuD) no es el desarrollador original; la calidad y el mantenimiento de la cuantizacion dependen de un tercero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4-mtp
- Variante oQh (Hadamard): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/oq_imatrix_report.json
- Documentacion del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp/blob/main/LICENSE
