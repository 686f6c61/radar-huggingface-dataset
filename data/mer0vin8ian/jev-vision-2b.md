# Mer0vin8ian/Jev-Vision-2B

## Resumen

Jev-Vision-2B es un modelo multimodal de decision tipada desarrollado por Mer0vin8ian, construido como un ajuste fino de parametros completos sobre Qwen/Qwen3.5-2B. Su proposito no es generar texto libre, sino puntuar decisiones de un solo paso adelante (one-forward decision scoring): dado un estado, una pregunta y entre 2 y 26 opciones, el modelo lee los logits del siguiente token para las letras A, B, C... y normaliza las probabilidades sobre el conjunto declarado de opciones, devolviendo una distribucion calibrada sobre opciones semanticas.

El modelo esta orientado a tareas de decision visual y secuencial: estados de interfaz grafica (GUI), preguntas visuales (VQA), marcos de robotica y video, tareas espaciales, juegos y texto puro. Con 2.213.241.664 parametros y un repositorio de 4,4 GB en safetensors, la relevancia practica reside en su formato de salida: no requiere parseo de respuestas en lenguaje natural, lo que simplifica la integracion en agentes GUI y bucles de control robotico donde la latencia y la fiabilidad de la seleccion importan.

La ficha se publica con el identificador de Hugging Face Mer0vin8ian/Jev-Vision-2B, aunque la model card cita en sus ejemplos de codigo el identificador IntelligenceLab/Jev-Vision-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5, con torre de vision y torre de lenguaje; menciona nucleos Gated DeltaNet de Qwen3.5 |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16/safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | other / mixed-source-research |
| Formato de pesos | safetensors |
| Entrada multimodal | 0 a 4 imagenes (orden cronologico si son varias), estado en JSON, pregunta y 2-26 opciones |
| Tipo de salida | Distribucion de probabilidad sobre letras A-Z mapeadas a opciones semanticas |
| Libreria | transformers (transformers==5.20.1 segun la model card) |

## Arquitectura y entrenamiento

Jev-Vision-2B es un ajuste fino de parametros completos de Qwen/Qwen3.5-2B, incluyendo tanto la torre de lenguaje como la torre de vision, en precision BF16. La model card describe la inferencia mediante `Qwen3_5ForConditionalGeneration` con `attn_implementation="sdpa"` y menciona que los nucleos optimizados de Gated DeltaNet de Qwen3.5 son opcionales: la ruta de referencia en PyTorch es correcta pero mas lenta. El calculo de decision se realiza en un unico paso hacia adelante con `logits_to_keep=1`, extrayendo los logits de las letras candidatas y aplicando softmax con temperatura configurable.

El entrenamiento consistio en una pasada ponderada sobre un inventario fisico de 5,08 millones de registros, muestreado con una mezcla equilibrada por grupos: 30% GUI, 30% VQA, 10% juegos, 10% robotica, 5% espacial y 15% texto. Se realizaron 38.469 pasos de optimizador con lote efectivo de 128, lo que suma 4.924.032 decisiones muestreadas. El conjunto de datos declarado en los metadatos del Hub es DGoettlich/nemotron-dqa. El entrenamiento incluyo formas originales, de dos opciones y de verificacion si/no, ademas de planes GUI multi-imagen de horizonte corto y preguntas filtradas por un profesor Qwen3.5-122B-A10B. No se menciona RLHF ni DPO.

## Capacidades

- Decision tipada de un solo paso sobre imagenes, secuencias de imagenes, estados GUI, marcos de robotica y video, juegos, tareas espaciales y texto puro.
- Soporte de tres tipos de decision entrenados: eleccion entre opciones (choice), si/no (noul) y puntuacion ordenada (ordered score).
- Salida con probabilidades normalizadas sobre las opciones declaradas y una metrica de masa de respuesta (answer mass) que indica cuanto de la distribucion completa cae sobre las letras candidatas.
- Procesamiento de hasta cuatro imagenes por consulta, interpretadas como secuencia cronologica salvo indicacion contraria en el estado.
- Entrada de contexto estructurada como JSON (cadena, objeto o array).
- Modo de razonamiento desactivado de forma obligatoria para el scoring de un paso (la model card usa etiquetas think vacias en la plantilla).
- Capacidad multilingue limitada al ingles.
- No se documentan tool calling, function calling ni capacidades de audio.

## Casos de uso

- Agentes GUI: dado un estado JSON con el objetivo y las acciones previas, mas una captura de pantalla, el modelo devuelve la probabilidad de cada accion candidata. La precisión declarada del 95,54% en la familia GUI y la ausencia de parseo de texto libre lo hacen adecuado para bucles de clic y navegacion automatizada.
- Control de robotica por seleccion de politica: a partir de uno o varios marcos de camara y un estado, el modelo puntua opciones discretas de accion. La familia robotica reporta 92,67% de precision interna.
- Verificacion si/no en pipelines de calidad visual: el tipo de decision `noul` permite plantear preguntas binarias sobre imagenes (por ejemplo, si un elemento esta presente o si una accion se ejecuto) con una probabilidad explicita util para umbralizar.
- Evaluacion de tareas espaciales: comparacion de posiciones, relaciones y orden entre objetos en imagenes, con 91,64% de precision interna en la familia espacial.
- Analisis de partidas y estados de juego: seleccion de la siguiente jugada o deteccion de estado en capturas de juegos, con 85,10% en la familia de juegos.
- Enrutado y clasificacion de texto con opciones restringidas: la familia de texto obtiene 66,57%, por lo que su uso mas razonable es como clasificador de eleccion multiple con opciones bien definidas y no como generador de texto abierto.
- Planificacion GUI multi-paso de horizonte corto: la model card indica que se entrenaron planes multi-imagen, lo que permite encadenar decisiones sobre varias capturas consecutivas.

## Benchmarks y rendimiento

Los datos disponibles son de validacion interna retenida, no de benchmarks publicos independientes, tal como advierte la propia model card.

| Metrica (validacion interna retenida) | Resultado |
|---|---|
| Registros evaluados | 65.989 |
| Precision global | 92,61% |
| Precision macro-familia | 87,36% |
| NLL condicional | 0,1963 |
| ECE (error de calibracion esperado) | 1,14% |
| Masa de respuesta | 99,995% |

| Familia | Precision |
|---|---|
| GUI | 95,54% |
| VQA | 92,62% |
| Robotica | 92,67% |
| Espacial | 91,64% |
| Juegos | 85,10% |
| Texto | 66,57% |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2.213.241.664 parametros en BF16, los pesos ocupan aproximadamente 4,4 GB, coherente con el tamano del repositorio; a ello hay que sumar la cache de activaciones y la memoria de la torre de vision.
- GPU recomendadas: la model card no especifica modelos. El ejemplo oficial usa CUDA con BF16 y `sdpa`, por lo que se requiere una GPU compatible con BF16.
- GPU de consumo: no confirmado. El tamano de pesos sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados de pruebas.
- Opciones de despliegue: el ejemplo oficial usa `transformers==5.20.1` con `AutoProcessor` y `Qwen3_5ForConditionalGeneration`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles. La model card indica que el modelo de 0,8 B de la misma familia tuvo aproximadamente 1,65 veces mayor throughput de entrenamiento, pero no aporta cifras de inferencia para el 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Vision-2B | 2.213.241.664 | no disponible | Decision multimodal tipada, 2-26 opciones | other (mixed-source-research) | Hugging Face, transformers |
| Jev-Vision-0.8B | no disponible | no disponible | Igual enfoque, version reducida | no disponible | Mencionado en la model card del 2B |
| Qwen/Qwen3.5-2B | 2B (base) | no disponible | Modelo base multimodal generativo | no disponible | Hugging Face |
| Qwen3.5-122B-A10B | 122B (10B activos, segun nombre) | no disponible | Profesor usado para filtrar preguntas | no disponible | Mencionado como fuente de datos |

Segun la model card, Jev-Vision-2B supera a Jev-Vision-0.8B en 1,30 puntos porcentuales de precision global y presenta menor NLL y menor error de calibracion, mientras que el 0.8B conserva el 98,6% de alguna metrica no especificada en el texto disponible. No hay comparativas publicadas frente a otros modelos de decision multimodal.

## Limitaciones y advertencias

- Los resultados reportados proceden de validacion interna retenida y no de benchmarks publicos independientes; deben tratarse como indicativos.
- El rendimiento en la familia de texto es notablemente inferior (66,57%) frente al resto de familias, por lo que no es adecuado como modelo de comprension de texto puro.
- Sesgo de posicion de etiquetas: la model card recomienda explicitamente mezclar las opciones antes de renderizar y revertir el mapeo despues, y promediar rotaciones de opciones para reducir el sesgo por posicion de letra.
- Las puntuaciones ordenadas deben mantenerse en orden; alterar el orden invalida la interpretacion del resultado.
- Las etiquetas temporales A-Z deben mapearse de vuelta a identificadores semanticos; la salida no es una respuesta en lenguaje natural.
- El modo de razonamiento debe permanecer desactivado para el scoring de un solo paso.
- Idioma: solo ingles.
- Imagenes: maximo de cuatro por consulta; las multiples imagenes se tratan como cronologicas salvo indicacion contraria.
- Licencia `other` con nombre `mixed-source-research`: las restricciones de uso comercial no estan detalladas en la informacion disponible y deben verificarse antes de cualquier despliegue en produccion, especialmente dado que el modelo base Qwen3.5-2B y el dataset de origen pueden tener condiciones propias.
- Riesgo de alucinacion: las capacidades generativas no estan en el foco del modelo; la salida se restringe a logits de letras, lo que reduce el riesgo en el formato pero no valida la correccion de la decision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria publica de uso en produccion.
- Discrepancia de identificador: la model card usa `IntelligenceLab/Jev-Vision-2B` en el codigo mientras el ID del Hub es `Mer0vin8ian/Jev-Vision-2B`; conviene verificar cual resuelve correctamente.
- Los kernels optimizados de Gated DeltaNet son opcionales; la ruta de referencia en PyTorch es mas lenta, sin cifras publicadas de la diferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mer0vin8ian/Jev-Vision-2B
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset declarado: https://huggingface.co/datasets/DGoettlich/nemotron-dqa
