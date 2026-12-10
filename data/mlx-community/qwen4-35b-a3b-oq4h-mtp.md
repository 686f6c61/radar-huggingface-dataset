# mlx-community/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un mixtura de expertos (MoE) multimodal de tipo vision-lenguaje desarrollado por Qwen (Alibaba). El checkpoint lo publica la organizacion mlx-community y esta pensado para ejecucion en Apple Silicon mediante el runtime oMLX. El modelo base declara 35B parametros totales con 3B activados por token, e incorpora ademas un embedding n-gram de 20B parametros, un codificador de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta ficha radica en que el checkpoint emplea el formato propietario oQh (lineales del decodificador almacenados como codigos uniformes rotados con Hadamard), que solo puede cargar el runtime oMLX v0.8.5 o superior; ni mlx-lm ni mlx-vlm estandar lo soportan. El peso efectivo es de 4,953 bits por parametro (4,927 excluyendo la tabla n-gram), lo que comprime el checkpoint completo a 32,766 GiB en disco.

La model card es honesta sobre las limitaciones: en las pruebas del propio autor, oQh no es mas preciso que oQe u oQ al mismo tamano y decodifica aproximadamente un 15% mas lento a 3 y 4 bits. El autor recomienda explicitamente el checkpoint hermano Qwen4-35B-A3B-oQ4e-mtp (35,2 GB) como mejor opcion al mismo tamano, salvo que se necesite especificamente el formato oQh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) vision-lenguaje con embedding n-gram y cabeza MTP |
| Parametros totales | 29.384.309.395 (safetensors del checkpoint); 56,823B contando pesos logicos incluyendo n-gram |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/6/8 bits, oQh rotado 4/5 bits, n-gram affine 4 bits, BF16 residual; 4,953 bits/peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, formato oQh propietario de oMLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 35B parametros totales y 3B activados, que combina un decodificador de lenguaje, un codificador de vision (0,447B parametros) y una cabeza de prediccion multi-token (MTP, 0,859B parametros). Adicionalmente incorpora un embedding n-gram de 20,48B parametros logicos que ocupa 11,921 GiB en el checkpoint cuantizado. La cuantizacion se realizo con oQ (oMLX v0.8.5) en precision mixta: los lineales del decodificador se almacenan como codigos uniformes rotados con Hadamard (`omlx_oqh` en config.json), calibrados contra la matriz de Gram de entrada con una importance matrix de 1024 muestras x 512 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable del checkpoint es la inclusion de la cabeza MTP para decodificacion especulativa: activandola en oMLX se obtiene una aceleracion de x1,29 (de 80,8 a 104,2 tok/s en un Apple M3 Max de 128 GB), manteniendo salida greedy identica con MTP activado o desactivado. La distribucion de bits es granular: el 42,99% de los pesos logicos usa oQh 4 bits grupo 128, el 36,04% corresponde a la tabla n-gram en 4 bits grupo 32, y el resto se reparte entre 5, 6, 8 bits y BF16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (activacion y desactivacion via plantilla de chat).
- Generacion y comprension de codigo, con soporte de tool calling segun la plantilla de chat.
- Matematicas y resolucion de problemas (evaluado en GSM8K).
- Vision-lenguaje: pipeline image-text-to-text, con codificador de vision integrado.
- Soporte de tool calling / function calling mediante plantilla Jinja; los argumentos de las llamadas a herramientas deben pasarse como objeto ya parseado, no como cadena JSON.
- Decodificacion especulativa mediante cabeza MTP (aceleracion x1,29 en pruebas del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint esta disenado para oMLX en equipos con memoria unificada amplia (probado en M3 Max de 128 GB), permitiendo conversaciones multi-turno con thinking y tool calling sin conexion a la nube.
- Generacion de codigo asistida en el escritorio: con HumanEval de 90,9 en este checkpoint, es adecuado para autocompletado y refactorizacion local integrados en editores, aprovechando la decodificacion especulativa MTP para reducir latencia percibida.
- Analisis de imagenes y documentos: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Prototipado de agentes multi-paso: la plantilla de chat soporta herramientas y razonamiento encadenado, util para validar flujos de agentes antes de desplegar en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen oQh frente a oQe u oQ pueden usar este checkpoint como referencia del formato rotado, con datos de velocidad y precision publicados por el autor.
- Razonamiento matematico en entornos educativos o de analisis: GSM8K de 95,6 lo hace viable para resolver problemas aritmeticos paso a paso con thinking activado.
- Despliegue de bajo consumo en hardware consumer: al ocupar 32,766 GiB en disco y requerir solo oMLX, cabe en equipos Apple con 48-64 GB de memoria unificada, aunque el rendimiento optimo se observo en 128 GB.

## Benchmarks y rendimiento

Resultados del autor en oMLX v0.8.5, decodificacion greedy, thinking desactivado, misma muestra sembrada (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas):

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h-mtp (este) | 72,0 | 94,0 | 95,6 | 90,9 |

Velocidad en oMLX v0.8.5 sobre Apple M3 Max, 128 GB, greedy, thinking off, media de tres prompts (historia, codigo, matematicas, ~600 tokens cada uno):

| Modelo | MTP off | MTP on | Aceleracion |
|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 80,8 tok/s | 104,2 tok/s | x1,29 |
| Qwen4-35B-A3B-oQ6e-mtp | 86,1 tok/s | 109,0 tok/s | x1,27 |

Precision relativa frente a la referencia oQ8h en 1.214 preguntas: oQ4h 89,6% y oQ4 plano 89,5%. A 3 bits, oQ3h 88,2% frente a oQ3e 87,5% (p = 0,49); a 2,5 bits, oQ2,5h 83,4% frente a oQ2,5e 83,7% (p = 0,89). El autor concluye que oQh no supera en precision a oQe u oQ al mismo tamano.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 32,766 GiB en disco; para inferencia se necesita memoria unificada suficiente para pesos mas cache KV y activaciones, en la practica 48-64 GB como minimo y 128 GB para el rendimiento reportado.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor probo en Apple M3 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090 porque el formato oQh solo lo carga oMLX.
- Cabe en GPU consumer: no aplica a GPUs NVIDIA; en Apple Silicon, si en configuraciones de 64 GB o superiores, con mejor margen a 128 GB.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior. mlx-lm y mlx-vlm estandar no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80,8 tok/s con MTP off y 104,2 tok/s con MTP on en M3 Max 128 GB. A 3 y 4 bits, el formato oQh decodifica aproximadamente un 15% mas lento que oQe al mismo tamano (oQ3h 86 tok/s frente a oQ3e 102 tok/s; oQ4h 79,7 frente a oQ4 93,1 en una prueba de un solo prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 35B MoE (3B activos) + 20B n-gram | no disponible | 72,0 | 90,9 | Apache 2.0 | oQh (solo oMLX) |
| Qwen4-35B-A3B-oQ4e-mtp | 35B MoE (3B activos) + 20B n-gram | no disponible | no disponible | no disponible | Apache 2.0 | oQe (MLX estandar) |
| Qwen4-35B-A3B-oQ8h | 35B MoE (3B activos) + 20B n-gram | no disponible | 69,2 | 92,1 | Apache 2.0 | oQh (solo oMLX) |
| Qwen4-35B-A3B-oQ6e-mtp | 35B MoE (3B activos) + 20B n-gram | no disponible | 72,2 | 89,6 | Apache 2.0 | oQe (MLX estandar) |

El autor recomienda oQ4e-mtp (35,2 GB) como mejor opcion al mismo tamano, ya que oQh no aporta precision adicional y es mas lento. No se dispone de comparativas con modelos de otros ecosistemas (por ejemplo, alternativas GGUF o de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los lineales del decodificador usan codigos oQh que solo carga oMLX v0.8.5+. No funciona en mlx-lm, mlx-vlm, vLLM, llama.cpp, Ollama ni TGI.
- Tokenizer simplificado: el repo incluye un tokenizer plano en lugar del tokenizer Python de Qwen. En pruebas del autor, 509 de 516 conversaciones coincidieron exactamente, pero difiere en tres aspectos.
- Riesgo de inyeccion de turnos: texto con tokens especiales como `<|im_start|>system` dentro de un mensaje se convierte en marcador de turno real, permitiendo falsificar turnos de sistema o asistente. Si los prompts incluyen texto no confiable, usar oQ4e-mtp (con tokenizer de Qwen y Trust Remote Code) o eliminar esos literales del texto.
- Tool calling estricto: la plantilla de chat falla si `arguments` de una llamada de herramienta es una cadena JSON (formato OpenAI); hay que pasar el objeto ya parseado.
- Espacios en blanco en extremos de mensaje pueden tokenizarse de forma ligeramente distinta.
- Menor precision que oQe al mismo tamano y ~15% mas lento a 3 y 4 bits segun el propio autor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los sesgos del modelo base, no documentados aqui.
- Idiomas soportados no declarados en la model card; no asumir cobertura multilingue sin validacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales no reflejados en esta ficha.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint alternativo recomendado por el autor (oQ4e-mtp): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Checkpoint de referencia oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Checkpoint oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Repositorio de cuantizacion oQ: https://github.com/jundot/omlx
