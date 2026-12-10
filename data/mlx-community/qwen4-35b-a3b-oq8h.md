# mlx-community/Qwen4-35B-A3B-oQ8h

## Resumen

Qwen4-35B-A3B-oQ8h es una cuantizacion de 8 bits del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La version que nos ocupa ha sido producida por la comunidad mlx-community para su ejecucion en Apple Silicon mediante la libreria MLX, empleando el formato de cuantizacion mixta oQh de oMLX. El modelo base combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional.

El checkpoint incluye el modelo de lenguaje, un codificador de vision y una tabla de embeddings de n-gramas de 20.000 millones de parametros, sumando un total logico de 55.965 millones de pesos almacenados en aproximadamente 60,1 GB. La cuantizacion oQh aplica codigos uniformes rotados con Hadamard a las capas lineales del decodificador, calibrados contra la matriz de Gram de entrada, alcanzando una media efectiva de 8,596 bits por peso para el checkpoint completo.

Su relevancia actual radica en que permite ejecutar un modelo multimodal MoE de 35B en hardware de consumo Apple con un formato de 8 bits que, segun las pruebas del autor, mantiene una precision comparable a variantes de menor tamano y ofrece una alternativa estandar (oQ8e-mtp) para quienes necesitan el tokenizador nativo de Qwen. La licencia Apache 2.0 facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder (qwen4_moe) |
| Parametros totales | 32.308.946.835 (safetensors); 35.038B en el modelo de lenguaje segun la model card |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 8-bit grupo 128, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, n-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, formato oMLX oQh) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (image-text-to-text). La arquitectura MoE activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones en el modelo de lenguaje, lo que reduce el coste de inferencia manteniendo la capacidad representacional. Incluye un codificador de vision de 0,447B de parametros y una tabla de embeddings de n-gramas de 20,480B que representa el 36,6% del almacenamiento total del checkpoint.

La cuantizacion oQh, desarrollada en oMLX v0.8.5, emplea una calibracion basada en una matriz de importancia obtenida de 1024 muestras de 512 tokens. Las capas lineales del decodificador se almacenan como codigos uniformes rotados con Hadamard, cuantizados contra su matriz de Gram de entrada, mientras que el resto de pesos usa cuantizacion affine en grupos de 128 o 64. El checkpoint no incluye cabeza de prediccion multi-token (MTP). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas (evaluado en MMLU y ARC-Challenge).
- Generacion de codigo (evaluado en HumanEval).
- Razonamiento matematico (evaluado en GSM8K).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision integrado.
- Soporte de tool calling / function calling mediante plantilla de chat Jinja, con la restriccion de que los argumentos deben pasarse como objeto JSON, no como cadena.
- Modo thinking (razonamiento extendido) activable y desactivable, segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el formato MLX y la cuantizacion de 8 bits permiten ejecutar el modelo en Macs con memoria unificada suficiente, gestionando conversaciones multi-turno con contexto amplio y modo thinking opcional.
- Generacion de codigo en pipelines de desarrollo: el modelo obtiene 92,1 en HumanEval y soporta tool calling, por lo que puede integrarse en flujos de autocompletado, revision o generacion de tests dentro de entornos locales.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a instrucciones textuales para extraer informacion estructurada.
- Razonamiento matematico asistido: con 96,4 en GSM8K, es adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos o de analisis financiero.
- Prototipado de agentes multi-paso: el soporte de tool calling y modo thinking permite construir agentes que planifican, invocan funciones y razonan sobre resultados en local, sin depender de APIs externas.
- Evaluacion e investigacion de cuantizacion: al ser un checkpoint oQh, sirve para comparar precision y velocidad frente a variantes oQe, oQ4h u oQ6e en el mismo hardware, como documenta el autor con las pruebas de 1.214 preguntas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite procesar datos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

Resultados segun la model card, evaluados en oMLX v0.8.5 con decodificacion greedy, thinking off y muestras sembradas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas):

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h (este modelo) | 69,2 | 90,7 | 96,4 | 92,1 |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 |

El autor indica que las diferencias pequenas estan dentro del ruido de muestreo. En pruebas de velocidad con MTP desactivado, oQ3h decodifico a 86 tok/s frente a 102 tok/s de oQ3e; oQ4h a 79,7 tok/s frente a 93,1 tok/s de oQ4. No se probo una variante oQe de 8 bits contra este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 60,1 GB de almacenamiento en disco; en memoria unificada se requiere un espacio similar al del checkpoint (56 GiB de pesos) mas overhead de runtime, por lo que se recomienda al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max con 64 GB o superior, M4 Max). No es compatible con GPUs NVIDIA de forma nativa, ya que el formato oQh solo lo carga el runtime oMLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 64 GB o mas; no en GPUs de consumo con VRAM dedicada convencional por el formato MLX.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estandar no pueden cargar el formato oQh. Para el tokenizador nativo de Qwen se requiere la variante oQ8e-mtp con Trust Remote Code.
- Latencia y throughput: el autor reporta valores de referencia para variantes de menor tamano (86-102 tok/s en 3 bits, 79,7-93,1 tok/s en 4 bits); no se proporciona throughput especifico para este checkpoint de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 35B MoE (3B activos) + 20B n-gram | no disponible | 69,2 | 92,1 | Apache 2.0 | MLX (oMLX) |
| Qwen4-35B-A3B-oQ6e-mtp | 35B MoE (3B activos) | no disponible | 72,2 | 89,6 | Apache 2.0 | MLX (mlx-lm) |
| Qwen4-35B-A3B-oQ4h | 35B MoE (3B activos) | no disponible | 72,0 | 90,9 | Apache 2.0 | MLX (oMLX) |

Las tres variantes pertenecen a la misma familia y comparten arquitectura base; difieren en el esquema de cuantizacion, el tamano en disco y el runtime necesario. La variante oQ8e-mtp (62,1 GB) es la alternativa estandar de 8 bits con tokenizador nativo de Qwen.

## Limitaciones y advertencias

- El tokenizador incluido sustituye el tokenizador Python de Qwen por uno plano; el texto con tokens especiales como los marcadores de turno de sistema o asistente se convierte en tokens de control reales, lo que permite inyeccion de turnos si el prompt contiene texto no confiable. Se recomienda usar oQ8e-mtp o filtrar dichos literales.
- La plantilla de chat falla si los argumentos de una tool call se pasan como cadena JSON (formato OpenAI); deben pasarse como objeto ya parseado.
- Los mensajes que empiezan o terminan con espacios pueden tokenizarse de forma ligeramente distinta en los bordes.
- El formato oQh solo es cargable por oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita la portabilidad.
- Segun el autor, oQh no es mas preciso que oQe u oQ al mismo tamano y, en 3 y 4 bits, decodifica aproximadamente un 15% mas lento.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion especifico, idiomas soportados ni limitaciones de contexto en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa 8 bits con tokenizador nativo: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Variante 6 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante 4 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Repositorio oMLX: https://github.com/jundot/omlx
