# MSALabPKU/SAMTok-v2-9B

## Resumen

SAMTok-v2-9B es un modelo de lenguaje multimodal (MLLM) de nivel de píxel desarrollado por MSALabPKU que representa cualquier objeto de una imagen mediante dos tokens discretos del vocabulario, lo que permite unificar la segmentación a nivel de píxel y las tareas generales de visión-lenguaje dentro de un backbone Qwen sin modificar. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B, con 9.000 millones de parámetros y licencia Apache 2.0, orientado a tareas de segmentación referida, captioning denso con grounding y comprensión de regiones con prompts flexibles.

La familia SAMTok-v2 se apoya en tres piezas: un tokenizador flexible de prompts (SAMTok-v2-Tokenizer) que codifica puntos, cajas o máscaras en un código fijo de 2 tokens (2 × 2.048 RVQ) y los decodifica de vuelta a máscaras de píxeles; un mid-training denso (DenseWorld-v2) sobre 11,2 millones de imágenes SA-1B con 1.010 millones de máscaras; y una fase de RL multi-experto con destilación (MOPD) que consolida expertos especializados en un único checkpoint preservando el rendimiento general de VQA.

El modelo es relevante porque evita añadir cabezas de segmentación externas: toda la tarea de grounding a nivel de píxel se resuelve mediante predicción de siguiente token estándar sobre un vocabulario ampliado, lo que simplifica el despliegue y permite reutilizar la infraestructura de inferencia de Qwen. Está disponible en cinco escalas (0,8B, 2B, 4B, 9B y 27B) y se publica junto con los datasets DenseWorld-v2, Re-RES y DGC-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM) sobre backbone Qwen3.5, con tokenizador discreto de objetos basado en RVQ |
| Parametros totales | 9B (modelo de lenguaje base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SAMTok-v2 se construye sobre Qwen3.5-9B y mantiene intacto el backbone autorregresivo: la innovación consiste en representar cada objeto de la imagen como dos tokens discretos del vocabulario (código de 2 × 2.048 generado por un tokenizador RVQ). El tokenizador flexible SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large, acepta prompts de punto, caja o máscara (o combinaciones) y los codifica en ese código fijo de dos tokens, que el modelo puede generar y decodificar de vuelta a máscaras de píxeles. Así, la segmentación se resuelve con predicción de siguiente token estándar, sin cabezas externas.

El entrenamiento combina un mid-training denso (DenseWorld-v2) sobre 11,2 millones de imágenes SA-1B con 1.010 millones de máscaras y captions densos frase-a-máscara, seguido de una fase de RL multi-experto con destilación (MOPD) que consolida varios expertos especializados por tarea en un único checkpoint preservando el rendimiento general de VQA. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de DenseWorld-v2.

## Capacidades

- Segmentación referida y multi-ronda (RES / GRES / MRRS): segmenta objetivos únicos, múltiples o ausentes a partir de expresiones en lenguaje natural, en conversaciones de un turno y multi-turno.
- Captioning denso con grounding (DGC): genera descripciones detalladas de escena con máscaras de objeto en línea emparejadas a cada frase mencionada, incluyendo frases uno-a-muchos.
- Comprensión de regiones con prompt flexible (REGC): describe regiones indicadas por puntos, cajas, máscaras o combinaciones de ellos.
- VQA general: mantiene razonamiento multimodal y respuesta a preguntas visuales en el mismo checkpoint unificado.
- Representación de objetos como tokens discretos: permite generar y decodificar máscaras de píxeles mediante next-token prediction.
- Soporte multilingüe: inglés, chino y otros idiomas (multilingual).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo puede generar máscaras de píxeles a partir de expresiones en lenguaje natural (RES), lo que permite pre-anotar imágenes y reducir el coste de etiquetado manual en pipelines de datos.
- Generación de captions densos con grounding para motores de búsqueda visual: DGC produce descripciones con máscaras emparejadas a cada frase, útil para indexar imágenes por regiones y permitir búsquedas a nivel de objeto.
- Edición y retoque de imágenes asistido por lenguaje: la segmentación referida multi-ronda permite seleccionar y refinar objetos de forma conversacional, idónea para herramientas de edición que necesitan máscaras precisas.
- Análisis de imágenes médicas o de satélite con prompts de región: REGC permite describir regiones indicadas por cajas o puntos, adecuado para flujos donde el usuario marca un área de interés y necesita una descripción detallada.
- Asistentes visuales conversacionales: la combinación de VQA general y segmentación multi-turno permite construir asistentes que responden preguntas sobre una imagen y, además, señalan los objetos implicados con máscaras.
- Robótica y percepción: la representación de objetos como tokens discretos y la segmentación referida facilitan la localización de objetos indicados por instrucciones de lenguaje en tareas de manipulación o navegación.
- Moderación y análisis de contenido visual: el captioning denso con grounding permite detectar y localizar objetos o regiones concretas en imágenes a gran escala.

## Benchmarks y rendimiento

Resultados publicados en la model card (columnas: RES, Re-RES, GRES, MRRS, DGC, REGC, VQA):

| Metodo | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SAMTok (Qwen3-VL-4B) | 4B | 78,7 | 85,4 | 71,3 | 80,6 | 28,4 | 62,3 | 76,6 |
| SAMTok (Qwen3-VL-8B) | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| Sa2VA | 4B | 80,2 | 85,8 | 39,4 | 75,5 | 28,8 | 46,7 | 63,6 |
| Sa2VA | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| HiMTok | 8B | 76,5 | 80,2 | 58,9 | 11,7 | — | 35,3 | 36,4 |
| STAMP | 2B | 80,3 | 87,5 | 36,3 | 11,8 | — | 38,9 | 64,5 |
| Qwen3.5 | 4B | — | — | — | — | — | 53,4 | 79,6 |
| Qwen3.5 | 9B | — | — | — | — | — | 52,5 | 80,8 |
| SAMTok-v2 | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| SAMTok-v2 | 2B | 77,1 | 83,9 | 79,3 | 80,4 | 62,2 | 60,8 | 73,0 |
| SAMTok-v2 | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | (truncado en la información disponible) |

No se han publicado en la información disponible los resultados específicos de la variante de 9B (la tabla de la model card aparece truncada en la fila de 4B).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B en transformers, en fp16 se requieren del orden de 18 GB de VRAM solo para los pesos, más memoria para el tokenizador visual y las activaciones; en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A100, H100) para fp16, pero no se confirma.
- Cabe en GPU de consumo: probablemente en GPUs de 24 GB en cuantización, pero no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RES | GRES | DGC | REGC | VQA | Licencia |
|---|---:|---|---:|---:|---:|---:|---:|---|
| SAMTok-v2-9B | 9B | no disponible | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |
| SAMTok (Qwen3-VL-8B) | 8B | no disponible | 79,5 | 72,0 | 31,7 | 63,2 | 76,6 | no disponible |
| Sa2VA-8B | 8B | no disponible | 80,9 | 39,0 | 26,5 | 42,6 | 71,9 | no disponible |
| HiMTok-8B | 8B | no disponible | 76,5 | 58,9 | — | 35,3 | 36,4 | no disponible |
| Qwen3.5-9B (base) | 9B | no disponible | — | — | — | 52,5 | 80,8 | no disponible |

La comparativa se limita a los datos publicados en la model card; los resultados de la variante de 9B no aparecen completos en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks de la variante de 9B no están completos en la información disponible (la tabla aparece truncada), por lo que no se puede verificar su rendimiento frente a las variantes menores.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar despliegues con documentos o conversaciones largas.
- El modelo está especializado en segmentación y grounding; su VQA general (63,9 en la variante 0,8B, 73,0 en 2B) queda por debajo del Qwen3.5 base (80,8 en 9B), por lo que puede degradar el rendimiento en tareas generales de razonamiento visual.
- Riesgo de alucinación en captions densos y descripciones de regiones: las máscaras generadas pueden no corresponder exactamente a los objetos mencionados, especialmente en escenas complejas.
- Idiomas: la model card declara en, zh y multilingual, pero no se especifica el grado de cobertura del resto de idiomas; el castellano no está confirmado explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y del tokenizador SAM 2.1 Hiera-Large, que pueden tener condiciones adicionales.
- No se publican plantillas de prompt ni ejemplos de inferencia definitivos (marcados como "coming soon" en la model card), lo que puede complicar la integración inicial.
- No hay cuantizaciones oficiales publicadas ni soporte confirmado en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MSALabPKU/SAMTok-v2-9B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/XXXX.XXXXX (enlace placeholder en la model card)
- Colección Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
- Variantes: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B, https://huggingface.co/MSALabPKU/SAMTok-v2-2B, https://huggingface.co/MSALabPKU/SAMTok-v2-4B, https://huggingface.co/MSALabPKU/SAMTok-v2-27B
