# mlx-community/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y empaquetado por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. Se trata de un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token, al que se anade una tabla de embeddings de n-gramas de 20B parametros y una cabeza de prediccion multi-token (MTP). El checkpoint incorpora el modelo de lenguaje, el codificador de vision, la tabla de n-gramas y la cabeza MTP, con un total logico de 56,8B pesos y un almacenamiento de 61 GB.

La relevancia de esta ficha reside en que no es un modelo original sino una distribucion cuantizada lista para produccion en Mac: usa el formato propietario oQh de oMLX (lineales del decodificador almacenados como codigos uniformes rotados con Hadamard), con un promedio efectivo de 8,366 bits por peso excluyendo la tabla de n-gramas, o 8,595 bits por peso para el checkpoint completo. Esto permite ejecutar un modelo multimodal de 35B en equipos con memoria unificada de gama alta (por ejemplo, un M3 Max de 128 GB) sin recurrir a GPUs dedicadas.

El modelo base Qwen4-35B-A3B resuelve tareas de generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes, con soporte de tool calling y modo de razonamiento explicito. La version cuantizada mantiene esa funcionalidad y anade decodificacion especulativa mediante la cabeza MTP, que acelera la generacion sin alterar la salida greedy. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder, n-gram embedding y cabeza MTP (multi-token prediction) |
| Parametros totales | 33.167.571.603 (safetensors); 56,823B pesos logicos incluyendo n-gram embedding, vision y MTP |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQh: affine 8-bit grupo 128, affine 8-bit grupo 64, oQh rotated 8-bit grupo 128, BF16, n-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, formato oQh cargable solo con oMLX >= 0.8.5) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, disenado para tareas multimodales de imagen y texto. La distribucion cuantizada anade tres componentes sobre el modelo de lenguaje: un codificador de vision de 0,447B parametros (0,832 GiB), una tabla de embeddings de n-gramas de 20,480B parametros (21,458 GiB) y una cabeza MTP de 0,859B parametros (0,849 GiB). La cabeza MTP habilita decodificacion especulativa en oMLX: al activarla se acelera la generacion, aunque la salida greedy es identica con la cabeza activada o desactivada.

La cuantizacion oQh conserva la calibracion de oQe (matriz de importancia obtenida de 1024 muestras de 512 tokens) y emplea los mismos bytes en codigos rotados con Hadamard para los lineales del decodificador, cuantizados contra la matriz de Gram de su entrada. El reparto de bits por componente es: 32,212B pesos en oQh rotated 8-bit grupo 128 (56,7% del total), 20,480B en n-gram affine 8-bit grupo 32 (36,0%), 2,325B en affine 8-bit grupo 64 (4,1%), 1,336B en affine 8-bit grupo 128 (2,4%) y 0,470B en BF16 (0,8%). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con modo de pensamiento (etiquetas think) activable y desactivable.
- Generacion y comprension de codigo, con soporte de tool calling segun la plantilla de chat incluida.
- Razonamiento matematico (evaluado en GSM8K).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision integrado.
- Soporte de function calling: la plantilla Jinja espera que los argumentos de las llamadas a herramientas sean un objeto JSON ya parseado, no una cadena.
- Decodificacion especulativa mediante la cabeza MTP, activable en oMLX.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la model card).
- Compatibilidad con tool calling y conversaciones con historial de razonamiento previo, segun las pruebas del autor (509 de 516 conversaciones con los mismos token ids que la implementacion de referencia).

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar, revisar y explicar codigo en un flujo de trabajo integrado en el IDE, aprovechando los 3B parametros activos para mantener latencia baja y la ventana de contexto del modelo base para mantener el contexto del repositorio.
- Atencion al cliente automatizada: la plantilla de chat soporta conversaciones multi-turno con herramientas; conviene sanear el texto de entrada para evitar la inyeccion de tokens especiales (ver limitaciones), lo que permite construir agentes de soporte con llamadas a APIs internas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con instrucciones textuales, util para extraccion de datos en back office.
- Razonamiento matematico asistido: con un 96,4 en GSM8K en la evaluacion del autor, es adecuado para tutoria o verificacion de calculos en entornos educativos o financieros.
- Prototipado de agentes multi-paso en Apple Silicon: la cabeza MTP acelera la decodificacion en oMLX, lo que reduce el coste por paso en bucles de razonamiento y tool calling.
- Despliegue de un asistente privado sin conexion: al ejecutarse en memoria unificada de un Mac de gama alta, permite procesar datos sensibles sin enviarlos a la nube, con licencia Apache 2.0 para uso comercial.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el dano de cuantizacion frente al checkpoint oQ8h de referencia usando la metrica de coincidencia de respuestas del autor.

## Benchmarks y rendimiento

Resultados del autor en oMLX v0.8.5, decodificacion greedy, modo de pensamiento desactivado, misma muestra de preguntas por fila (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164):

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval | Misma respuesta que oQ8h |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este modelo) | 69,2 | 90,7 | 96,4 | 92,1 | referencia |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 | 91,7% |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 | 89,6% |
| Qwen4-35B-A3B-oQ3e-mtp | 74,2 | 92,3 | 94,4 | 90,2 | 87,5% |

Velocidad de decodificacion en oMLX v0.8.5 sobre Apple M3 Max de 128 GB, greedy, pensamiento desactivado, promediada sobre prompts de historia, codigo y matematicas de unos 600 tokens cada uno: el autor indica que la salida es identica con MTP activado y desactivado, pero la tabla de velocidades esta truncada en la informacion disponible y no se pueden citar los tok/s concretos de este checkpoint. Datos parciales del autor sobre otras variantes: oQ3h decodifica a 86 tok/s frente a 102 tok/s de oQ3e con MTP desactivado; oQ4h a 79,7 tok/s frente a 93,1 tok/s de oQ4 en una prueba de un solo prompt; a 2,5 bits ambas variantes rinden igual.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 61,047 GB (56,855 GiB) en disco; para inferencia se necesita memoria unificada suficiente para cargar los pesos mas el contexto, por lo que se recomienda un equipo con 96-128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M3 Max, M4 Max o superiores con 128 GB). No es compatible con GPUs NVIDIA ni con mlx-lm/mlx-vlm estandar.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 96 GB o mas; no en GPUs consumer de 24 GB o menos por el tamano del checkpoint.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior (el formato oQh solo lo carga ese runtime). No es cargable con mlx-lm ni mlx-vlm estandar.
- Latencia y throughput: no disponible de forma completa para este checkpoint; el autor reporta que a 3 y 4 bits las variantes oQh decodifican aproximadamente un 15% mas lento que las oQ equivalentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 35B MoE (3B activos) + 20B n-gram | no disponible | Apache 2.0 | safetensors oQh (solo oMLX) | 61,0 GB, 8,595 bits/peso, con cabeza MTP |
| Qwen4-35B-A3B-oQ8e-mtp | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors oQe | 62,1 GB, formato estandar, requiere Trust Remote Code |
| Qwen4-35B-A3B-oQ6e-mtp | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors oQe | Menor tamano, 91,7% de coincidencia con oQ8h |
| Qwen4-35B-A3B-oQ4h | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors oQh | 89,6% de coincidencia con oQ8h, mas rapido a 4 bits |

## Limitaciones y advertencias

- El tokenizador incluido no es el de Qwen: el texto con tokens especiales dentro de un mensaje (por ejemplo, `<|im_start|>system`) se convierte en un token de control real, lo que permite a un atacante falsificar turnos de sistema o asistente si el prompt contiene texto no confiable. Se recomienda usar la variante oQ8e-mtp o eliminar esos literales del texto de entrada.
- La plantilla de chat falla si los argumentos de una llamada a herramienta se pasan como cadena JSON (formato OpenAI); hay que pasar el objeto ya parseado.
- Los mensajes que empiezan o acaban con espacios pueden tokenizarse de forma ligeramente distinta en los bordes.
- El formato oQh solo lo carga oMLX v0.8.5 o superior; no es portable a mlx-lm, mlx-vlm, llama.cpp, vLLM ni Ollama.
- El autor indica que oQh no es mas preciso que oQe u oQ al mismo tamano y que a 3 y 4 bits decodifica aproximadamente un 15% mas lento.
- Las puntuaciones de benchmarks proceden de muestras pequenas (164-500 preguntas) y el propio autor senala que las diferencias pequenas estan dentro del ruido de muestreo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales no reflejados en esta ficha; conviene revisar la model card de Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Variante oQ3e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
