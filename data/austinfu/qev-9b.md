# AustinFu/Qev-9B

## Resumen

Qev-9B es un adaptador LoRA sobre Qwen/Qwen3.5-9B-Base desarrollado por AustinFu (repositorio QiqianFu/Qev) que convierte el modelo base en un "modelo de decisión": recibe un estado de contexto, una pregunta y un conjunto de opciones candidatas, y devuelve una decisión junto con una probabilidad por candidato. No es un generador de texto libre, sino un cabezal de clasificación sobre representaciones del backbone que soporta tres formatos de tarea: Choice (elección entre opciones), Noul (sí/no) y Score (valoraciones ordenadas).

La versión publicada es v0.3.0, con 4.096 tokens de contexto máximo en la ruta completa y un paquete de inferencia de aproximadamente 690 MiB. Combina un backbone Qwen3.5-9B en BF16 con un cabezal de decisión en FP32 y una puerta de interacción entre candidatos en la última capa de atención completa. Se distribuye con licencia Apache 2.0 y soporta inglés y chino.

Su relevancia radica en que propone una interfaz estandarizada para tareas de decisión con calibración probabilística, algo poco común en modelos de 9B, y sirve como modelo profesor para entrenar la variante Qev-4B v0.1.0. El checkpoint seleccionado corresponde al paso 2658 de un entrenamiento de dos épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con adaptador LoRA y cabezal de decisión dedicado |
| Parametros totales | No disponible (base Qwen3.5-9B; adaptador LoRA de rango 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (ruta completa); estado 4.096, pregunta 512, candidato 256 |
| Tipos de cuantizacion | No disponible (backbone en BF16, cabezal y tensores del adaptador en FP32) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA + cabezal de decisión; requiere cargar el backbone Qwen por separado) |

## Arquitectura y entrenamiento

Qev-9B parte de Qwen/Qwen3.5-9B-Base y aplica un adaptador LoRA de rango 64 con alpha 128, junto con un cabezal de decisión aprendido y una puerta de interacción ("interaction gate"). El cabezal consta de una proyección compartida de 4096 a 256 dimensiones, dos capas Transformer de 4 cabezas y un scorer escalar. La interacción entre el backbone y los candidatos se realiza en la última capa de atención completa ("last-full-attention"). El backbone se ejecuta en BF16 mientras que el cabezal de decisión y las reducciones clave se calculan en FP32; los tensores del adaptador se almacenan en FP32.

El entrenamiento se organiza en dos particiones: una principal de 38.198 registros (incluyendo 2.230 juicios de tipo Principle y 1.422 registros de acciones web) y una tardía de 2.883 registros (1.419 de alineamiento, 364 de reglas documentales, 600 de frontera y 500 de reglas/razonamiento adicionales). La mezcla tardía comienza a mitad del entrenamiento principal y sus ejemplos se repiten tres veces. El esquema es de dos épocas con batch global de 32 y semilla 17. Las dos particiones comparten intencionalmente 249 registros de replay. El dataset público Qev-train publica 2.442 ejemplos sintéticos de alineamiento, cumplimiento de reglas, conocimiento del mundo y frontera derivados de HelpSteer3; el corpus mixto completo no se distribuye.

## Capacidades

- Decisión entre opciones candidatas (formato Choice) con probabilidades por opción.
- Decisión binaria sí/no (formato Noul).
- Valoraciones ordenadas (formato Score) para rankings o escalas.
- Juicios de tipo Principle (reglas y principios) y cumplimiento de reglas documentales.
- Acciones web (web-action) entrenadas específicamente.
- Razonamiento multi-paso implícito en la selección de candidatos.
- Soporte bilingüe inglés y chino.
- Interfaz Python (`qev.Qev`) y CLI JSONL (`python -m qev.predict`).
- Caché de prefijo compartido por defecto para acelerar inferencia con contexto repetido.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de usuario y un conjunto de departamentos (billing, shipping, etc.), el modelo devuelve el departamento más probable y las probabilidades de cada uno, permitiendo umbrales de confianza para escalado humano. Es adecuado porque el formato Choice está entrenado específicamente para esta tarea y el contexto de 4.096 tokens cubre conversaciones multi-turno.
- Moderación y clasificación de contenido: con el formato Noul (sí/no) se puede evaluar si un texto cumple una política concreta; las probabilidades permiten fijar umbrales ajustables por política.
- Evaluación de calidad de respuestas (LLM-as-judge): el formato Score permite asignar valoraciones ordenadas a respuestas generadas, útil en pipelines de evaluación automática.
- Cumplimiento normativo y reglas documentales: el entrenamiento incluye 364 ejemplos de reglas documentales y juicios Principle, por lo que puede verificar si una acción propuesta respeta una política interna dada como contexto.
- Selección de acciones en agentes web: con los 1.422 registros de web-action, el modelo puede elegir la siguiente acción entre un conjunto de candidatos en un entorno de navegación automatizada.
- Triage en atención al cliente con contexto largo: el estado de 4.096 tokens permite incluir historial de conversación e información del cliente antes de decidir la acción o departamento.
- Clasificación de intenciones en asistentes conversacionales: dado un turno del usuario y una lista de intenciones candidatas, devuelve la intención más probable con distribución de probabilidad para desambiguación.

## Benchmarks y rendimiento

| Benchmark | Jev (referencia) | Qwen3.5-9B-Base | Qev-9B | Kev-9B |
|---|---:|---:|---:|---:|
| JevBench public · 231 | 85.71 | 75.76 | 80.95 | 75.76 |
| Decision development · clean | 84.49 | 77.69 | 87.58 | 87.18 |
| Transfer development · clean | 85.67 | 74.39 | 83.69 | 82.16 |
| MMLU-Pro · 1.000 | 83.50 | 50.40 | 56.50 | 51.10 |
| SemIf · 144 handwritten | 96.53 | 90.28 | 93.75 | 90.97 |
| scienthoon · 873 | 75.26 | 68.84 | 74.80 | 75.49 |
| WANLI · 256 | 75.78 | 67.97 | 75.00 | 70.31 |
| GSM8K · multiple choice | 79.87 | 55.53 | 61.75 | 46.36 |
| ChessBench | 17.22 | 13.22 | 10.34 | 11.76 |
| BPoMP · variant mean | 90.92 | 59.39 | 81.03 | 66.93 |

Puntuaciones en porcentaje. Las filas de GSM8K, ChessBench y BPoMP usan Decision Index raw scores; las filas originales usan accuracy. La comparación en negrita es entre Qev-9B y Kev-9B. Qev-9B usa backbone en BF16 y Kev-9B en FP32. Los resultados corresponden a una única semilla y los benchmarks públicos se observaron durante la iteración de investigación; las comparaciones no aíslan ganancias de arquitectura.

## Requisitos de hardware

- VRAM estimada: el backbone Qwen3.5-9B en BF16 requiere aproximadamente 18 GB de VRAM; el paquete de inferencia (adaptador + cabezal) ocupa unos 690 MiB adicionales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto completo.
- En consumer GPU: cabe en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB sería necesario cuantizar el backbone, aunque la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: el modelo se carga mediante la librería `qev` (Python 3.12, PyTorch 2.8.0) o la CLI JSONL `python -m qev.predict`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que la arquitectura con cabezal de decisión y puerta de interacción no es compatible con los runners estándar de LLM.
- Latencia y throughput: no disponibles en la información proporcionada. La ejecución por defecto usa caché de prefijo compartido para reducir el coste con contexto repetido.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qev-9B | Qwen3.5-9B-Base | 4.096 | Apache 2.0 | Modelo de decisión con probabilidades |
| Kev-9B | Qwen3.5-9B-Base | No disponible | No disponible | Variante con backbone en FP32 |
| Qwen3.5-9B-Base | — | No disponible | No disponible | LLM generativo generalista |
| Jev (referencia) | No disponible | No disponible | No disponible | Modelo de decisión de referencia |

Qev-9B supera a Qwen3.5-9B-Base en todos los benchmarks de decisión (Decision development 87.58 frente a 77.69; BPoMP 81.03 frente a 59.39) y en MMLU-Pro (56.50 frente a 50.40), pero queda por debajo de la referencia Jev en JevBench (80.95 frente a 85.71) y en ChessBench (10.34 frente a 17.22). Frente a Kev-9B, Qev-9B gana en la mayoría de benchmarks salvo scienthoon (74.80 frente a 75.49) y ChessBench (10.34 frente a 11.76).

## Limitaciones y advertencias

- Riesgo de alucinación en las probabilidades: aunque el modelo devuelve distribuciones de probabilidad, no se documenta calibración formal ni evaluación de fiabilidad de las mismas.
- Contexto limitado a 4.096 tokens en la ruta completa, con sub-límites de 512 tokens para la pregunta y 256 para cada candidato; no apto para documentos extensos.
- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano.
- El modelo no genera texto libre: es un clasificador de decisiones, por lo que no puede usarse como chatbot ni para generación.
- Los benchmarks públicos se observaron durante la iteración de investigación y los resultados provienen de una única semilla; no hay validación independiente.
- El corpus de entrenamiento completo no se distribuye (solo 2.442 ejemplos en Qev-train), lo que limita la reproducibilidad.
- Requiere cargar el backbone Qwen3.5-9B por separado; el paquete de 690 MiB no es autónomo.
- No se documentan cuantizaciones oficiales, lo que complica el despliegue en hardware con menos de 18 GB de VRAM.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base Qwen3.5-9B-Base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinFu/Qev-9B
- Repositorio de código y documentación: https://github.com/QiqianFu/Qev
- Documentación en chino: https://github.com/QiqianFu/Qev/blob/main/README.zh-CN.md
- Dataset de entrenamiento: https://huggingface.co/datasets/AustinFu/Qev-train
- Guía de entrenamiento: https://github.com/QiqianFu/Qev/blob/main/docs/training.md
- Receta de datos: https://github.com/QiqianFu/Qev/blob/main/docs/data.md
- Evaluación y reproducción: https://github.com/QiqianFu/Qev/blob/main/docs/evaluation.md
- Decision Index: https://github.com/QiqianFu/Qev/blob/main/docs/decision-index.md
- Ejemplos de peticiones JSONL: https://github.com/QiqianFu/Qev/blob/main/examples/requests.jsonl
- Checkpoint anterior v0.2.0: https://huggingface.co/AustinFu/Qev-9B/tree/v0.2.0
- Checkpoint original v0.1.0: https://huggingface.co/AustinFu/Qev-9B/tree/v0.1.0
