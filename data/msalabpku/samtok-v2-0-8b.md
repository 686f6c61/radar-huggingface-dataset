# MSALabPKU/SAMTok-v2-0.8B

## Resumen

SAMTok-v2-0.8B es un modelo multimodal de lenguaje y visión (MLLM) de 0,8 mil millones de parámetros desarrollado por el MSALabPKU (Multimedia Semantic Analytics Lab, Peking University). Forma parte de una familia de modelos (0.8B, 2B, 4B, 9B y 27B) construida sobre la base de Qwen3.5 y especializada en segmentación a nivel de píxel, captioning densamente anclado y comprensión de regiones mediante prompts visuales flexibles.

Su innovación principal es la representación de cualquier objeto de la imagen mediante dos tokens discretos de vocabulario, lo que permite que un backbone Qwen sin modificar arquitectónicamente unifique la localización a nivel de píxel y las tareas generales de visión-lenguaje mediante predicción estándar del siguiente token. Esto evita depender de cabezas de segmentación externas y mantiene un único checkpoint autoregresivo.

El modelo se entrena con DenseWorld-v2 (11,2 millones de imágenes de SA-1B con 1.010 millones de máscaras y captions densos frase-a-máscara) y emplea una fase de RL multi-experto con destilación (MOPD) para consolidar especialistas en un único checkpoint sin degradar el rendimiento general de VQA. Es relevante para quienes necesitan segmentación y grounding visual en un modelo pequeño desplegable en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal autoregresivo (backbone Qwen3.5) con tokenizador de objetos RVQ de 2 tokens |
| Parámetros totales | 0,8B (modelo de lenguaje base); tokenizador aparte (SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

SAMTok-v2 se construye sobre Qwen3.5-0.8B como backbone de lenguaje y visión, sin añadir cabezas de segmentación externas. La pieza clave es el tokenizador flexible de prompts (SAMTok-v2-Tokenizer), basado en SAM 2.1 Hiera-Large, que codifica prompts de punto, caja o máscara (o combinaciones) en un código fijo de dos tokens mediante RVQ de 2 × 2.048 entradas, y decodifica esos tokens de vuelta a máscaras de píxel. Así, el backbone Qwen puede generar segmentaciones como predicción estándar del siguiente token.

El entrenamiento incluye una fase de mid-training llamada DenseWorld-v2, que escala la alineación visión-lenguaje anclada a 11,2 millones de imágenes de SA-1B con 1.010 millones de máscaras y captions densos frase-a-máscara. Después se aplica un proceso de RL multi-experto con destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint preservando el rendimiento general de VQA. No se detallan en la información disponible el número exacto de tokens de texto, la composición completa del dataset ni los detalles de RLHF/DPO.

## Capacidades

- Segmentación referida y multi-turno (RES / GRES / MRRS): segmenta objetivos únicos, múltiples o ausentes a partir de expresiones en lenguaje natural, en conversaciones de un turno o varios.
- Captioning densamente anclado (DGC): genera descripciones detalladas de escena con máscaras de objeto en línea asociadas a cada frase mencionada, incluyendo relaciones uno-a-muchos.
- Comprensión de regiones con prompt flexible (REGC): describe regiones indicadas por puntos, cajas, máscaras o combinaciones.
- Comprensión general visión-lenguaje (VQA): mantiene razonamiento multimodal y respuesta a preguntas visuales en el mismo checkpoint.
- Soporte de prompts visuales combinados (punto + caja + máscara).
- Capacidades multilingües en inglés, chino y otros idiomas.
- Interfaz autoregresiva unificada basada en predicción del siguiente token.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y captions densos frase-a-máscara sobre imágenes SA-1B o COCO, reduciendo el coste de etiquetado manual para entrenar otros modelos.
- Edición de imagen asistida por lenguaje: dada una expresión como "la taza roja de la mesa", el modelo produce la máscara del objeto para pipelines de inpainting o sustitución de fondo.
- Análisis de imágenes médicas o satelitales con prompts de caja o punto: el usuario marca una región y el modelo la describe y segmenta, útil en flujos donde no hay expresiones lingüísticas precisas.
- Asistentes de accesibilidad visual: descripción densa de escenas con referencias a objetos concretos y sus ubicaciones, aprovechando el captioning anclado.
- Robótica y manipulación: segmentación referida multi-turno para localizar objetos en escenas cambiantes a partir de instrucciones conversacionales.
- Moderación y análisis de contenido visual: detección y descripción de regiones concretas indicadas por cajas para revisión de imágenes a escala.
- Sistemas de búsqueda visual por región: el usuario selecciona una zona de la imagen y el modelo la describe para indexación o recuperación.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala = parámetros del backbone):

| Método | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---|---|---|---|---|---|---|---|
| SAMTok-v2-0.8B | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| SAMTok-v2-2B | 2B | 77,1 | 83,9 | 79,3 | 80,4 | 62,2 | 60,8 | 73,0 |
| SAMTok-v2-4B | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | no disponible |
| SAMTok (Qwen3-VL-4B) | 4B | 78,7 | 85,4 | 71,3 | 80,6 | 28,4 | 62,3 | 76,6 |
| SAMTok (Qwen3-VL-8B) | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| Sa2VA-4B | 4B | 80,2 | 85,8 | 39,4 | 75,5 | 28,8 | 46,7 | 63,6 |
| Sa2VA-8B | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| HiMTok-8B | 8B | 76,5 | 80,2 | 58,9 | 11,7 | — | 35,3 | 36,4 |
| STAMP-2B | 2B | 80,3 | 87,5 | 36,3 | 11,8 | — | 38,9 | 64,5 |
| Qwen3.5-4B | 4B | — | — | — | — | — | 53,4 | 79,6 |
| Qwen3.5-9B | 9B | — | — | — | — | — | 52,5 | 80,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 0,8B en FP16 ocupa aproximadamente 1,6 GB de pesos; en cuantización de 8 bits, en torno a 0,8 GB, y en 4 bits, alrededor de 0,4 GB. A esto hay que sumar el tokenizador SAMTok-v2-Tokenizer (SAM 2.1 Hiera-Large), que añade varios cientos de MB según precisión.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente para el backbone en FP16; para lotes grandes o el tokenizador en precisión completa se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: transformers (librería indicada en la model card); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RES | DGC | VQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SAMTok-v2-0.8B | 0,8B | no disponible | 75,2 | 59,7 | 63,9 | Apache 2.0 | Hugging Face |
| SAMTok-v2-2B | 2B | no disponible | 77,1 | 62,2 | 73,0 | Apache 2.0 | Hugging Face |
| Sa2VA-4B | 4B | no disponible | 80,2 | 28,8 | 63,6 | no disponible | Hugging Face |
| STAMP-2B | 2B | no disponible | 80,3 | no disponible | 64,5 | no disponible | Hugging Face |
| HiMTok-8B | 8B | no disponible | 76,5 | no disponible | 36,4 | no disponible | Hugging Face |

SAMTok-v2-0.8B destaca en DGC (59,7) frente a Sa2VA-4B (28,8) y en GRES/MRRS frente a Sa2VA y STAMP, aunque queda por debajo en RES y Re-RES respecto a Sa2VA-4B y STAMP-2B. La ventaja principal es el tamaño reducido con licencia Apache 2.0.

## Limitaciones y advertencias

- Modelo de 0,8B: el rendimiento en VQA (63,9) es notablemente inferior al de los backbones Qwen3.5 sin fine-tuning (79,6 en 4B), por lo que no es adecuado como sustituto de un VQA generalista.
- RES y Re-RES quedan por debajo de alternativas de mayor tamaño como Sa2VA-4B y STAMP-2B.
- Riesgo de alucinación en captions densos y descripciones de regiones, especialmente en escenas con muchos objetos o frases ambiguas.
- La información sobre sesgos conocidos no está disponible en la model card.
- Idiomas documentados: inglés y chino; el soporte multilingüe adicional no está detallado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias del modelo base Qwen3.5 y del tokenizador SAM 2.1 (esta última puede tener términos propios).
- El paper enlazado en la model card apunta a un identificador arXiv no publicado (XXXX.XXXXX), por lo que la referencia académica aún no está disponible.
- La model card indica "coming soon" para plantillas de prompt y ejemplos de inferencia, por lo que la integración práctica requiere consultar el repositorio de GitHub.
- No se documenta longitud de contexto ni soporte de tool calling o agentes, lo que limita su uso en flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (identificador no publicado): https://arxiv.org/abs/XXXX.XXXXX
- Colección Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
