# ambitionmagician/drbrentallenjensen-drone-technology

## Resumen

Drone Technology Specialist es un ajuste fino del modelo base SmolLM3-3B-Base de Hugging Face, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se distribuye como GGUF Q4_K_M (1,9 GB) y está especializado en consultas técnicas sobre tecnología de drones: multirrotores y ala fija, motores, ESCs, hélices, controladoras de vuelo, lazos PID, fusión GPS, autonomía de baterías y cámaras de carga útil. Es un modelo pequeño de 3.075.098.624 parámetros, orientado a generación de texto en inglés y a ejecución completamente local, sin dependencia de la nube.

El modelo resuelve un caso de uso concreto: servir como asistente de estudio y consulta técnica offline para aficionados, estudiantes y operadores que preparan exámenes o preguntas para un piloto certificado. Su relevancia radica en que demuestra una metodología completa y verificable de especialización de un modelo pequeño, con partición de entrenamiento/validación, examen sellado antes del entrenamiento y métrica de fuga de datos.

La ficha se apoya únicamente en la información publicada en Hugging Face; los datos no disponibles se indican explícitamente como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B-Base); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única variante publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

Datos adicionales del Hub: biblioteca `gguf`, pipeline `text-generation`, tamaño del repositorio 1,9 GB, etiquetas `specialist`, `drone-technology`, `llama.cpp`, `quantized`, `offline`, `uav`, `quadcopter`, `flight-controller`, `fpv`, `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base y se obtiene mediante un adaptador específico de dominio («Drone Technology»), fusionado posteriormente en los pesos base y convertido a GGUF Q4_K_M. La model card no describe innovaciones arquitectónicas propias; el trabajo se centra en la especialización del dominio y no en cambios estructurales del transformer.

El entrenamiento utilizó 6.000 pares de preguntas y respuestas de entrenamiento más 320 pares de validación, con 750/750 pasos y una pérdida final de entrenamiento de 0,311. Los datos son Q&A sintéticos variados (no plantillas de ejercicios repetitivas), con fuga verbatim 0/0 y un máximo de Jaccard de 4-gramas de prompt de 0,12. La evaluación se realizó sobre un examen held-out de 160 preguntas de tecnología de drones, sellado y congelado antes del entrenamiento: el F1 de base fue 0,2417 y el F1 ajustado 0,3369, con un delta de +0,0952 en F1 medio por conjuntos de tokens (criterio de aceptación: delta ≥ +0,05; resultado PASS). El autor advierte que ese delta demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia. No se documenta el uso de RLHF, DPO ni otros métodos de alineamiento.

## Capacidades

- Generación de texto técnico en inglés sobre tecnología de drones: diseños de multirrotores y ala fija, selección de motores, ESCs, hélices, controladoras de vuelo y lazos PID.
- Explicaciones de conceptos de navegación y estabilidad: fusión GPS, retención de posición, estabilización por flujo óptico en interiores y comportamiento del controlador ante viento.
- Cálculos y estimaciones de autonomía y resistencia: estimación de tiempo de vuelo a partir de capacidad de batería, peso y consumo del motor.
- Comparación de opciones de componentes y diseño («compara dos opciones»).
- Elaboración de ejemplos trabajados paso a paso y generación de preguntas tipo test para preparación de exámenes.
- Operación 100 % offline, sin cuentas de usuario ni dependencia de la nube.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio, ni modo de razonamiento extendido o etiquetas think.

## Casos de uso

- Preparación de exámenes de piloto o curso de drones: el modelo puede generar preguntas tipo test y explicar respuestas, actuando como compañero de estudio offline en cualquier ubicación sin conexión.
- Consulta técnica durante el diseño de un cuadricóptero: el usuario pregunta por el dimensionamiento de ESC y motor en función del peso y la hélice, y recibe explicaciones concisas en inglés.
- Estimación de autonomía de batería: el modelo calcula tiempo de vuelo aproximado a partir de capacidad, peso y consumo del motor, útil para comparar combinaciones de paquetes de baterías.
- Comparación de estrategias de estabilización: ayuda a entender cuándo conviene retención por GPS frente a flujo óptico en interior, antes de consultar a un operador certificado.
- Formación de aficionados en FPV y controladoras de vuelo: explicación de lazos PID y efectos de ganancias en la respuesta del cuadricóptero.
- Redacción de preguntas para un operador certificado o instructor: el modelo ayuda a articular dudas técnicas con terminología correcta, acelerando la consulta con profesionales.
- Uso en campo sin cobertura: por ser un GGUF pequeño y local, se puede desplegar en un portátil para consultas rápidas lejos de la red.
- Asistencia de estudio en curso académico: repaso de conceptos de fusión sensorial y diseño de UAV antes de exámenes.

## Benchmarks y rendimiento

| Benchmark | Base SmolLM3-3B | Ajuste Drone Technology | Delta |
|---|---|---|---|
| Examen propio de 160 preguntas (F1 medio por conjuntos de tokens) | 0,2417 | 0,3369 | +0,0952 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica publicada es el examen interno sellado antes del entrenamiento descrito por el autor. No se dispone de comparaciones con otros modelos en ese examen.

## Requisitos de hardware

- Peso del archivo GGUF Q4_K_M: 1,9 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño, el archivo cabe holgadamente en GPUs de consumo, pero la cifra exacta no está publicada.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: cabe en tarjetas con al menos unos 4 GB de VRAM libres (estimación basada en el tamaño del archivo Q4_K_M, no confirmada por el autor).
- Despliegue: llama.cpp (`llama-cli -m drone-technology-Q4_K_M.gguf ...`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-drone-technology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput: no disponibles.

Formato de prompt indicado: `### Instruction:` / `### Response:`. Parámetros de ejemplo aportados por el autor: `--n 256 --temp 0.7`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drone Technology Specialist (este modelo) | 3,075 M | No disponible | Tecnología de drones en inglés | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| SmolLM3-3B-Base (base) | Similar | No disponible | Generalista | No disponible | Hugging Face |
| Alternativas de 3B para dominio específico | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es frente a su propio modelo base: el ajuste mejora el F1 en el examen interno de 0,2417 a 0,3369. No hay datos publicados que permitan comparar con otros modelos especializados en tecnología de drones o con otros GGUF de tamaño similar.

## Limitaciones y advertencias

- El autor lo describe como un modelo de demostración pequeño: «puede ser fluido y estar equivocado». Riesgo de alucinación relevante en cualquier dato técnico o cifra de vuelo.
- Solo entrenado y evaluado en inglés; no se documenta soporte multilingüe.
- El delta de aprendizaje se ha demostrado sobre una distribución sintética (6.000 pares Q&A); no prueba dominio real de la materia.
- No es instrucción de vuelo ni asesoramiento legal: el propio autor indica que hay que seguir las normas FAA vigentes, los manuales del fabricante y obtener las autorizaciones necesarias antes de volar.
- Licencia Apache-2.0, permisiva para uso comercial; no obstante, el contenido generado requiere verificación frente a fuentes primarias.
- La model card menciona una versión Pro de pago con un especialista mayor, biblioteca de referencia consultable y ejemplos trabajados; la versión gratuita es la aquí descrita y sus capacidades son limitadas.
- Longitud de contexto no documentada; no debe asumirse ventana larga para conversaciones multi-turno extensas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-drone-technology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-drone-technology
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
