# MLXBits/Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx es una cuantizacion de 3 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por MLXBits para su ejecucion en Apple Silicon mediante la libreria MLX y el cuantizador oQ de la herramienta oMLX. El modelo base es una variante del Qwen4-35B-A3B de Alibaba Qwen a la que se le han eliminado los rechazos mediante ablacion direccional, de modo que responde a peticiones que el modelo original declina. Esta build concreta es la mas grande de la familia oQ3.5e: conserva el codificador de vision y la cabeza MTP, y aplica 4 bits a la proyeccion down de cada experto enrutado, lo que deja los expertos en 3,8 bits por peso.

La arquitectura es un transformer de mezcla de expertos (MoE) con capacidades de vision y lenguaje, identificado en la libreria como qwen4_moe. El repositorio declara 56.823.261.843 parametros totales en safetensors (cifra que incluye la tabla de n-gramas y otras componentes auxiliares de la build) y ocupa 31,7 GB, frente a los 113,7 GB del modelo en BF16. El contexto nativo del modelo base no figura en la informacion disponible.

Su relevancia es doble: por un lado, demuestra una tecnica de cuantizacion con matriz de importancia (oQe) que mide la sensibilidad por capa sobre los pesos BF16 y planifica anchos de bit por tensor; por otro, permite ejecutar un modelo MoE de gran tamano en equipos de consumo con memoria unificada, incluyendo un Mac mini de 24 GB gracias al offload de expertos y de la tabla de n-gramas a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje (qwen4_moe en MLX) |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits grupo 64 (expertos enrutados, down projection a 4 bits), 4 bits grupo 32 (tabla n-gram), mixta por capa (atencion, expertos compartidos, routers, norms), 8 bits donde el presupuesto lo permite (embeddings y cabeza de salida), BF16 (codificador de vision), 4 bits (cabeza MTP) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, segun se desprende del desglose de la build (40 layers x 256). Incorpora expertos compartidos, routers, una cabeza de prediccion multitoken (MTP) y un codificador de vision que se mantiene en BF16 sin cuantizar. La build conserva tanto el codificador de vision como la cabeza MTP, lo que habilita la decodificacion especulativa Lightning MTP en oMLX.

La cuantizacion se realizo con oMLX 0.8.5 en modo oQe (nivel oQ3.5), con la opcion de preservar los pesos MTP. La calibracion se ejecuto sobre los pesos BF16 capa a capa, sin sustitutos de menor precision, y la sensibilidad por capa se midio del mismo modo. La matriz de importancia se recogio de 1.024 secuencias de 512 tokens y se aplico a 744 tensores; 3 tensores sin datos de importancia (`lm_head`, `input_mix_weight_down`, `input_mix_weight_up`) se redondearon con el metodo oQ estandar. Doce de los 31.488 slots de experto no recibieron tokens de calibracion. El paso de refinamiento de error de salida se aplico a 722 tensores y redujo su error de salida ponderado un 8,8 % adicional respecto a las capas BF16, segun la medida interna de oMLX. El tokenizador usa los ficheros `tokenizer-compat/` de Qwen (BPE estandar y plantilla Jinja), por lo que no requiere `trust_remote_code`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision en BF16.
- Modo de razonamiento explicito (thinking) activable, con ajustes de muestreo diferenciados.
- Decodificacion especulativa mediante la cabeza MTP (Lightning MTP en oMLX).
- Tabla de n-gramas de 12,8 GB en 4 bits para acelerar la decodificacion mediante lookup.
- Respuestas sin rechazos por ablacion direccional (modelo uncensored/abliterated).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta pensado para ejecutarse con oMLX 0.8.5 en Macs con memoria unificada; en un MacBook Pro de 64 GB con M5 Pro cabe entero en memoria y en un Mac mini de 24 GB funciona con offload de expertos y de la tabla n-gramas.
- Prototipado de asistentes conversacionales sin censura: util para investigacion sobre comportamiento de modelos ablacionados, evaluacion de sesgos y estudio de respuestas a peticiones que el modelo original rechaza.
- Tareas de vision-lenguaje en local: descripcion de imagenes, respuesta a preguntas sobre capturas o documentos escaneados, aprovechando el codificador de vision conservado en BF16.
- Generacion asistida con decodificacion especulativa: activando Lightning MTP se reduce la latencia de decodificacion en equipos Apple, adecuado para aplicaciones interactivas de un solo usuario.
- Despliegue en hardware de consumo con presupuesto de memoria ajustado: las opciones de offload a SSD permiten ejecutar la build en 24 GB, util para demos y entornos de desarrollo sin GPU dedicada.
- Investigacion sobre cuantizacion extrema: el repositorio incluye `oq_imatrix_report.json` con el informe completo de oMLX, lo que permite analizar el impacto de la matriz de importancia y del refinamiento de error de salida en un MoE de este tamano.
- Evaluacion comparativa de builds oQ2.5e, oQ3e y oQ3.5e: los tres repositorios de MLXBits permiten medir el compromiso entre tamano, memoria pico y velocidad en el mismo hardware.

## Benchmarks y rendimiento

La model card incluye el benchmark interno de oMLX 0.8.5 (motor "Auto", una ejecucion por fila, prompt de 1.024 o 4.096 tokens y 128 tokens generados). Los datos publicados en la informacion disponible solo cubren parcialmente la tabla del MacBook Pro de 64 GB con M5 Pro y Lightning MTP activado:

| Build | Prompt | TTFT 1K (ms) | Prompt t/s 1K | Generacion t/s 1K | Generacion t/s 4K |
|---|---|---|---|---|---|
| oQ2.5e | Codigo (Python) | 449 | no disponible | no disponible | no disponible |
| oQ3e | no disponible | no disponible | no disponible | no disponible | no disponible |
| oQ3.5e | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de memoria y velocidad:

| Escenario | Memoria pico | Generacion |
|---|---|---|
| MacBook Pro 64 GB, M5 Pro, en memoria, prompt 4K | 31,2 GB (oQ3.5e) | no disponible |
| Mac mini 24 GB, M4 Pro, con offload de expertos y n-gramas | 12,6 GB | 21-26 t/s (una peticion) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 31,2 GB de pico con prompt de 4.096 tokens y 128 tokens generados, sin offload, para la build oQ3.5e.
- Memoria por build: oQ2.5e 27,5 GB, oQ3e 30,3 GB, oQ3.5e 31,2 GB (pico con prompt 4K).
- GPU recomendadas: Apple Silicon con memoria unificada; probado en MacBook Pro con M5 Pro y 64 GB y en Mac mini con M4 Pro y 24 GB. No se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 32 GB de memoria unificada para ejecucion completa en memoria; con 24 GB es necesario activar MoE Expert Offload y SSD N-gram Offload.
- Opciones de despliegue: oMLX 0.8.5 (libreria MLX). Otras aplicaciones MLX necesitan soporte propio de Qwen4 (qwen4_moe); las builds no se han probado en ellas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21-26 t/s en Mac mini M4 Pro de 24 GB con offload (una peticion); el offload de la tabla n-gramas a SSD ralentiza la decodificacion aproximadamente 2,5x segun la estimacion de oMLX. El resto de cifras de throughput no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria pico (4K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored oQ3.5e (este) | 56,8 B (safetensors) | no disponible | 3,8 bits/peso en expertos | 31,2 GB | apache-2.0 | MLX / oMLX |
| Qwen4-35B-A3B-Uncensored oQ3e | mismo base | no disponible | 3,5 bits/peso en expertos | 30,3 GB | apache-2.0 | MLX / oMLX |
| Qwen4-35B-A3B-Uncensored oQ2.5e | mismo base | no disponible | 2,6 bits/peso en expertos | 27,5 GB | apache-2.0 | MLX / oMLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | mismo base | no disponible | BF16 | 113,7 GB (tamano) | apache-2.0 | MLX / otros |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion direccional elimina los rechazos del modelo original, por lo que puede generar contenido que el modelo base declina. La responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; al tratarse de un modelo ablacionado, los sesgos del base pueden verse alterados de forma no medida.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto nativa no figura en la informacion disponible; las pruebas de memoria usan prompts de 1.024 y 4.096 tokens.
- Cuantizacion agresiva: 3 bits en los expertos enrutados y 4 bits en la tabla n-gramas implican perdida de calidad respecto a BF16; el 8,8 % de reduccion de error de salida es una medida interna de oMLX, no un benchmark de calidad.
- Compatibilidad: solo probado con oMLX 0.8.5; otras aplicaciones MLX requieren soporte de qwen4_moe y no han sido validadas.
- Offload a SSD: la tabla n-gramas en SSD ralentiza la decodificacion aproximadamente 2,5x, lo que puede ser inaceptable en produccion interactiva.
- Licencia: apache-2.0, que permite uso comercial, pero el modelo base uncensored puede estar sujeto a las condiciones de Qwen4-35B-A3B; conviene revisar el enlace de licencia del modelo original.
- Tokens de calibracion incompletos: 12 de 31.488 slots de experto no recibieron datos de importancia, lo que puede afectar a la precision de esos expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build oQ2.5e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx
- Build oQ3e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3e-mlx
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia del modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
