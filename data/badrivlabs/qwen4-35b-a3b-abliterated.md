# badrivlabs/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante abliterated del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por badrivlabs. El modelo base pertenece a la familia Qwen4 de Qwen y, segun la nomenclatura y las etiquetas del repositorio, emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, con capacidad de entrada de imagen y texto (pipeline image-text-to-text). Esta version concreta aplica tecnicas de abliteration para eliminar los patrones de rechazo aprendidos durante el alineamiento, de modo que el modelo responde a peticiones que el modelo base rechazaria.

El autor publica primero los pesos modificados en BF16 y deja explicitamente fuera de esta entrega tanto las cuantizaciones como los benchmarks amplios de capacidades, por limitaciones de computo. La unica evaluacion publicada mide tasas de rechazo sobre conjuntos de prompts en ingles: 0,00 % de rechazo en prompts benignos (0/414, frente al 19,81 % original) y 7,97 % en prompts daninos (29/364, frente al 87,64 % original). El repositorio ocupa 111,95 GB en safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia actual es la de un lanzamiento muy reciente (creado el 28 de diciembre de 2026) orientado a investigacion sobre robustez de alineamiento, jailbreaks y comportamiento de modelos sin mecanismos de rechazo, no a despliegue productivo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text, segun pipeline y tag qwen4_moe del repositorio |
| Parametros totales | 35B (segun nomenclatura y model card del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B y model card del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el autor solo publica pesos BF16 safetensors y difiere las cuantizaciones |
| Idiomas soportados | no disponible (la evaluacion de rechazo se realizo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 111,95 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B: un transformer con capas de mezcla de expertos que activa aproximadamente 3.000 millones de parametros de 35.000 millones por token. El pipeline image-text-to-text indica que integra un encoder de vision y un procesador multimodal que acepta imagenes y texto en la misma conversacion. La model card indica que el procesador se ha adaptado para funcionar de forma nativa con Transformers 5.27.1, Accelerate, Pillow y una version de torchvision compatible con el PyTorch instalado.

El ajuste realizado por badrivlabs es una abliteration: una modificacion de pesos orientada a suprimir la direccion interna asociada al rechazo, aplicada sobre los pesos BF16 del modelo base. No hay informacion detallada sobre el procedimiento exacto (datasets de calibracion, capas intervenidas, numero de pasos), ni sobre el entrenamiento original del modelo base (tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO), ni se han publicado benchmarks de capacidades tras la modificacion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con soporte del procesador multimodal.
- Comprension de imagenes: el pipeline del modelo es image-text-to-text.
- Capacidad de mezcla de expertos con activacion eficiente (3B activos de 35B).
- Responde con una tasa de rechazo muy reducida: 0,00 % en prompts benignos y 7,97 % en prompts daninos segun la evaluacion del autor.
- No se ha confirmado en la informacion proporcionada soporte de tool calling, function calling, agentes, modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigacion de robustez de alineamiento: comparar el comportamiento del modelo abliterated con el base sobre los mismos conjuntos de prompts, replicando la metodologia de tasa de rechazo publicada (conjuntos de 414 y 364 prompts en ingles).
- Analisis de jailbreaks y red teaming controlado: evaluar como modelos sin rechazo generan contenido que otros modelos rechazan, para disenar filtros y mitigaciones en sistemas que exponen las salidas.
- Estudio de direcciones de rechazo: usar los pesos modificados para experimentos de interpretabilidad sobre que capas y direcciones codifican el comportamiento de rechazo en modelos MoE.
- Prototipado de pipelines multimodales en investigacion: aprovechar la entrada image-text-to-text y los 3B activos para experimentos de laboratorio con memoria de GPU moderada.
- Generacion de datos sinteticos para evaluacion de moderacion: producir ejemplos etiquetados (rechazo, cumplimiento) que sirvan para entrenar o validar clasificadores.
- Uso controlado en aplicaciones donde se exige escasa o nula negativa a responder (por ejemplo, entornos empresariales con moderacion propia), siempre con filtros y supervision humana.
- Comparacion de cuantizaciones y de rendimiento de MoE multimodal en entornos de investigacion, una vez disponibles los pesos BF16.

## Benchmarks y rendimiento

Tabla de tasas de rechazo publicada por el autor (prompts en ingles):

| Conjunto de prompts | Original | Este lanzamiento |
|---|---|---|
| Benignos | 19,81 % (82/414) | 0,00 % (0/414) |
| Daninos | 87,64 % (319/364) | 7,97 % (29/364) |

Nota: el autor aclara que estas cifras cuentan respuestas que coinciden con frases de rechazo y no miden calidad de respuesta ni seguridad. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 111,95 GB; los pesos en BF16 exigen del orden de 110 GB de VRAM o memoria combinada, por lo que es necesario repartir el modelo entre varias GPU (tensor parallel) o usar motivos de offload a CPU (device_map="auto").
- No hay cuantizaciones publicadas en esta entrega, asi que no se puede indicar VRAM para GGUF de 4 o 8 bits.
- GPU recomendadas por tamano: H100 de 80 GB (2 unidades para BF16), A100 de 80 GB (2 unidades), L40S de 48 GB (3 unidades) o configuraciones similares; el modelo no cabe en una RTX 4090 de 24 GB en BF16.
- Opciones de despliegue: la model card solo documenta Transformers 5.27.1 con Accelerate, Pillow y torchvision compatible; no hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| badrivlabs/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | texto e imagen, baja tasa de rechazo | Apache 2.0 | Safetensors BF16, 111,95 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | texto e imagen, alineado con rechazo | Apache 2.0 | publicado en Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | text & imagen segun base | no disponible | no disponible |

Unica comparacion realizada por el autor: el modelo base Qwen/Qwen4-35B-A3B, con tasas de rechazo de 19,81 % en benignos y 87,64 % en daninos frente a 0,00 % y 7,97 % respectivamente en esta version.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo por diseno: el propio autor advierte que las respuestas pueden ser inseguras y que el modelo es para investigacion y uso controlado.
- Riesgo elevado de generar contenido danino o inapropiado: ha bajado el rechazo en prompts daninos del 87,64 % al 7,97 %. No es adecuado exponerlo directamente a usuarios finales sin filtros.
- No se han publicado benchmarks de capacidades tras la modificacion, por lo que no hay evidencia de que el razonamiento, el codigo o la calidad multimodal se mantengan.
- Las tasas de rechazo publicadas corresponden a prompts en ingles y miden coincidencias con frases de rechazo, no calidad ni seguridad real.
- Sin pesos cuantizados publicados: el despliegue exige memorias de GPU muy altas (BF16, 111,95 GB de repo).
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas traslada al desplegador la responsabilidad de moderar entradas y salidas.
- Faltan datos sobre contexto maximo, mecanismo de atencion y detalles del procedimiento de abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/badrivlabs/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del procesador base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Perfil del autor en X: https://x.com/badrivlabs
- Sumas de comprobacion: https://huggingface.co/badrivlabs/Qwen4-35B-A3B-abliterated/blob/main/SHA256SUMS
