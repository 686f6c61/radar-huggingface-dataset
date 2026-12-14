# mlx-community/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35.038B parametros en el modelo de lenguaje y 3B parametros activos por token. Lo publica la organizacion mlx-community y esta pensado para ejecutarse en Apple Silicon mediante el runtime oMLX, no en mlx-lm ni mlx-vlm estandar.

El checkpoint incluye cuatro componentes: el modelo de lenguaje (35.038B), una tabla de embeddings n-gram de 20.480B parametros, el codificador de vision (0.447B) y una cabeza de prediccion multi-token (MTP, 0.859B) que permite decodificacion especulativa. El total logico es de 56.823B parametros almacenados en 61.047 GB (56.855 GiB), con un promedio efectivo de 8.595 bits por peso en el checkpoint completo y 8.366 bits por peso excluyendo la tabla n-gram.

Su relevancia practica es doble: por un lado ofrece una via para ejecutar un MoE multimodal de 35B en hardware Apple con cuantizacion de 8 bits de alta calidad; por otro, emplea el formato propietario oQh v1 de oMLX (lineales del decoder almacenadas como codigos uniformes rotados con Hadamard), lo que lo hace incompatible con el ecosistema MLX estandar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (lenguaje + vision) con cabeza MTP y embedding n-gram |
| Parametros totales | 56.823B logicos en el checkpoint (35.038B en el modelo de lenguaje; 20.480B en el embedding n-gram; 0.447B vision; 0.859B cabeza MTP) |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQh v1: affine 8-bit grupo 128 (1.336B pesos), affine 8-bit grupo 64 (2.325B), oQh rotado 8-bit grupo 128 (32.212B), BF16 (0.470B), n-gram affine 8-bit grupo 32 (20.480B). Promedio efectivo 8.595 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX oQh v1, requiere oMLX >= 0.8.5) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B parametros totales y 3B activos, disenado para tareas de imagen-texto-a-texto. Este checkpoint anade sobre el modelo de lenguaje una tabla de embeddings n-gram de 20.480B parametros (cuantizada a 8 bits con grupo 32) y una cabeza de prediccion multi-token (MTP) de 0.859B parametros que, activada en oMLX, se usa para decodificacion especulativa sin alterar la salida greedy.

La cuantizacion se realizo con oMLX v0.8.5 en formato oQh v1. Mantiene la calibracion de oQe (matriz de importancia obtenida con 1024 muestras de 512 tokens) y aplica codigos uniformes rotados con Hadamard a las lineales del decoder, cuantizados contra su matriz de Gram de entrada. El resultado es un checkpoint de 61.047 GB con 8.595 bits/peso efectivos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Generacion de codigo y resolucion de problemas matematicos (los benchmarks incluidos cubren HumanEval y GSM8K).
- Soporte de tool calling y function calling a traves de la plantilla de chat Jinja incluida; los argumentos de las llamadas a herramienta deben pasarse como objeto JSON, no como cadena.
- Modo de razonamiento con etiquetas think activable y desactivable.
- Decodificacion especulativa mediante la cabeza MTP (requiere activarla en oMLX).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el checkpoint cabe en equipos con memoria unificada alta (61 GB de pesos) y permite conversaciones multi-turno con tool calling usando la plantilla Jinja incluida, sin necesidad de Trust Remote Code.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Generacion de codigo asistida: con HumanEval en 92.1 en esta cuantizacion, es adecuado para autocompletado, explicacion de codigo y generacion de tests en entornos de desarrollo con privacidad de datos.
- Razonamiento matematico y resolucion de problemas: GSM8K en 96.4 lo hace util para tutoria automatica o verificacion de calculos paso a paso en modo thinking.
- Agentes con llamadas a herramientas: el soporte de function calling y el modo de razonamiento permiten construir flujos multi-paso (consulta a API, interpretacion del resultado, respuesta final) ejecutados localmente.
- Prototipado e investigacion de cuantizacion: la tabla de distribucion de bits y las evaluaciones comparativas con oQe, oQ y oQh a distintos anchos lo convierten en referencia para estudiar el impacto de la cuantizacion en MoE multimodales.
- Despliegue con decodificacion especulativa: activando la cabeza MTP en oMLX se acelera la generacion manteniendo la misma salida greedy, util en aplicaciones interactivas sensibles a la latencia.

## Benchmarks y rendimiento

Evaluado en oMLX v0.8.5 con decodificacion greedy, thinking desactivado y la misma muestra sembrada por fila (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas). La ultima columna indica la coincidencia de respuesta con oQ8h, la referencia mas cercana a precision completa.

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval | Coincidencia con oQ8h |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este modelo) | 69.2 | 90.7 | 96.4 | 92.1 | referencia |
| Qwen4-35B-A3B-oQ6e-mtp | 72.2 | 90.7 | 95.6 | 89.6 | 91.7% |
| Qwen4-35B-A3B-oQ4h | 72.0 | 94.0 | 95.6 | 90.9 | 89.6% |

Datos adicionales de la model card sobre variantes del mismo modelo (porcentaje de respuestas identicas a oQ8h en 1.214 preguntas): oQ3h 88.2%, oQ3e 87.5% (p = 0.49), oQ4h 89.6%, oQ4 89.5%, oQ2.5h 83.4%, oQ2.5e 83.7% (p = 0.89).

Rendimiento de decodificacion medido con MTP desactivado: oQ3h 86 tok/s frente a oQ3e 102 tok/s; en una prueba con un prompt, oQ4h 79.7 tok/s frente a oQ4 93.1 tok/s; a 2.5 bits ambas variantes rinden igual.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 61.047 GB (56.855 GiB) en disco y debe cargarse completo en memoria; no se ha publicado una estimacion de memoria de inferencia adicional.
- GPU recomendadas: no disponible. El formato oQh v1 solo se carga con oMLX (v0.8.5 o posterior), orientado a Apple Silicon con memoria unificada.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere un Mac con al menos 64 GB de memoria unificada (no confirmado por el autor).
- Opciones de despliegue: exclusivamente oMLX >= 0.8.5. mlx-lm y mlx-vlm estandar no pueden cargarlo. Para otros runtimes, la alternativa es Qwen4-35B-A3B-oQ8e-mtp (62.1 GB, formato estandar, requiere Trust Remote Code).
- Latencia y throughput: solo se conocen cifras comparativas de variantes de 3 y 4 bits (86-102 tok/s y 79.7-93.1 tok/s respectivamente, con MTP desactivado); no hay datos publicados para este checkpoint de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 56.823B en checkpoint (35B LM, 3B activos) | no disponible | Apache 2.0 | oQh v1 / oMLX >= 0.8.5 | Incluye MTP; 61.047 GB; 8.595 bits/peso |
| Qwen4-35B-A3B-oQ8e-mtp | mismo modelo base | no disponible | Apache 2.0 | MLX estandar / requiere Trust Remote Code | 62.1 GB; tokenizador Python de Qwen, sin el riesgo de suplantacion de turnos |
| Qwen4-35B-A3B-oQ6e-mtp | mismo modelo base | no disponible | Apache 2.0 | oQe / oMLX | MMLU 72.2, HumanEval 89.6; 91.7% de coincidencia con oQ8h |
| Qwen4-35B-A3B-oQ4h | mismo modelo base | no disponible | Apache 2.0 | oQh v1 / oMLX | MMLU 72.0, ARC 94.0; 89.6% de coincidencia con oQ8h |

## Limitaciones y advertencias

- Incompatibilidad de runtime: el formato oQh v1 solo lo carga oMLX >= 0.8.5; mlx-lm y mlx-vlm no funcionan. oQh v2 (trellis) es un formato distinto y no se puede cargar con esta version.
- Riesgo de seguridad del tokenizador: el repositorio incluye un tokenizador plano en lugar del tokenizador Python de Qwen. El texto con tokens especiales dentro de un mensaje (por ejemplo, marcas de turno del tipo im_start o im_end) se convierte en tokens de control reales, de modo que cualquiera que controle el texto de un prompt puede falsificar turnos de sistema o de asistente. Si los prompts incorporan texto no confiable, hay que usar oQ8e-mtp o eliminar esos tokens especiales antes de construir el prompt.
- Tool calling: la plantilla de chat falla si los argumentos de una llamada a herramienta se pasan como cadena JSON (formato OpenAI); hay que pasar el objeto ya parseado.
- Tokenizacion en bordes: los mensajes que empiezan o terminan con espacios pueden dividirse en tokens de forma ligeramente distinta en los extremos.
- Calidad de cuantizacion: el autor indica que oQh v1 no es mas preciso que oQe u oQ al mismo tamano y que a 3 y 4 bits decodifica aproximadamente un 15% mas lento. MMLU de este checkpoint (69.2) es inferior al de oQ6e (72.2) y oQ4h (72.0), aunque las diferencias pequenas estan dentro del ruido de muestreo.
- Sin datos de sesgos, idiomas soportados ni longitud de contexto en la informacion proporcionada; el riesgo de alucinacion no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el tokenizador tienen sus propias condiciones que conviene revisar.
- Requiere 61 GB de almacenamiento y memoria; no es viable en equipos con menos de 64 GB de memoria unificada.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa formato estandar: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Runtime oMLX: https://github.com/jundot/omlx
- Coleccion oQh v2 (trellis): https://huggingface.co/collections/Jundot/omlx-oqh-high-quality-trellis-quants
