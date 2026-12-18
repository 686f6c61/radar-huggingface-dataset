# Joshlabsapp/TeoRead-TTS

## Resumen

TeoRead-TTS es un modelo de síntesis de voz (text-to-speech) especializado en teochew (chaozhou, 潮州话), una variedad del min nan hablada en la región de Chaoshan (Guangdong, China) y en comunidades de la diáspora. Lo desarrolla Joshua (Joshlabsapp) y se construye como un ajuste fino del modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512 de Alibaba Tongyi. Su propósito es convertir texto en chino en audio hablado en teochew, cubriendo tanto el registro literario (文读, lectura formal carácter a carácter) como el registro coloquial (白读, habla cotidiana).

La relevancia del modelo radica en la escasez de recursos TTS para lenguas minoritarias con diglosia interna como el teochew, donde un mismo carácter tiene lecturas literarias y coloquiales diferenciadas. TeoRead incorpora un front-end textual (TN) para normalizar números, fechas y cantidades antes de la síntesis, clonación de voz a partir de 3-10 segundos de audio de referencia y un modo coloquial que sustituye expresiones comunes del mandarín por sus equivalentes en teochew. El repositorio ocupa 12,6 GB e incluye pesos en safetensors y ONNX, además de los modelos del normalizador textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice (basada en Fun-CosyVoice3-0.5B-2512); detalles internos no disponibles |
| Parametros totales | 0,5B (heredados del modelo base; no se detalla el ajuste fino) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | teochew (nan), chino (zh) |
| Licencia | teoread-license-1.0 (versiones v0.1.3 y anteriores: Apache-2.0) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

TeoRead-TTS se apoya en la arquitectura de CosyVoice de FunAudioLLM, un sistema TTS neuronal que en su versión 3 emplea un modelo de 0,5B parámetros. El autor no publica detalles sobre la arquitectura interna del ajuste fino ni sobre el volumen exacto de datos de entrenamiento utilizados. Sí se documenta que uno de los conjuntos de datos empleados es Teochew-Wild (Pan et al., ICME 2025, licencia CC BY-NC 4.0), orientado a teochew.

El desarrollo se ha centrado en problemas específicos de la síntesis en teochew: la calidad del cierre de frase (v0.1.1 y v0.1.3 corrigieron truncamientos y cortes abruptos al final de las oraciones), la normalización textual de números y fechas mediante WeText (v0.1.2) y la incorporación del registro coloquial (v0.2). En v0.2 se reporta una reducción de la tasa de error de transcripción en frases coloquiales del 33,8% al 19,8% respecto a la generación interna anterior, y una disminución de artefactos de cola de frase de 62 a 9 casos en 177 oraciones no vistas durante el entrenamiento. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz a partir de texto en chino, con salida en teochew en dos registros: literario (文读, por defecto) y coloquial (白读, mediante la opción `--kou`).
- Clonación de voz zero-shot: con 3-10 segundos de audio de referencia se genera la misma locución con esa voz.
- Normalización textual (TN) de números, fechas y cantidades mediante WeText, con modelos locales incluidos en el repositorio (13 MB).
- Modo coloquial con tabla de sustitución (`kou_words.json`) que convierte expresiones comunes del mandarín a sus equivalentes en teochew (por ejemplo, 吃药→食药, 喝茶→食茶).
- Segmentación automática de textos largos y reintento de oraciones que resultan excesivamente largas.
- Ejecución en CUDA, Apple Silicon (MPS) y CPU.
- No se documentan capacidades de reconocimiento de voz, traducción, tool calling ni razonamiento multimodal.

## Casos de uso

- Lectura de textos religiosos en teochew: el modelo está optimizado para la lectura de pasajes bíblicos y textos formales en registro literario, con muestras publicadas de Juan 3:16, 1 Corintios 13:4 y Salmo 23:1, lo que lo hace adecuado para iglesias y comunidades cristianas de habla teochew.
- Locución de avisos y comunicados: frases como "明天早上八点，大家在教会门口集合" se sintetizan con normalización correcta de fechas y horas, útil para anuncios comunitarios.
- Producción de audiolibros y material didáctico en teochew: la segmentación automática de textos largos y la clonación de voz permiten generar narraciones extensas con una voz consistente.
- Conservación y documentación lingüística: permite generar audio de referencia en registro literario y coloquial para materiales de aprendizaje o archivo de la lengua.
- Aplicaciones de accesibilidad: conversión de texto a voz para personas con discapacidad visual en comunidades teochew, con ejecución en CPU o Apple Silicon para despliegue local.
- Prototipado de asistentes de voz en teochew: aunque el modelo no incluye ASR ni diálogo, puede integrarse como módulo de salida de voz en pipelines conversacionales.
- Generación de contenido educativo bilingüe: combinado con un front-end que traduzca o adapte texto, permite producir material de lectura en voz alta para escuelas de lengua teochew.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta métricas internas de calidad:

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de error de transcripción (frases coloquiales) | 19,8% | v0.2, frente al 33,8% de la generación interna anterior |
| Tasa de error de transcripción (lectura de escrituras) | 33,7% | v0.2; referencia humana con el mismo transcriptor: 25,9% |
| Cierre de frase normal | 149/177 | v0.1.3, frente a 104/177 en v0.1.1 |
| Corte abrupto al final de frase | 6/177 | v0.1.3, frente a 31/177 en v0.1.1 |
| Artefactos de cola de frase | 9/177 | v0.2, frente a 62/177 en la generación interna anterior |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,5B parámetros en safetensors, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM más el overhead de CosyVoice, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060 o superior es suficiente por tamaño); también funciona en Apple Silicon vía MPS y en CPU.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: el repositorio usa el código de inferencia de CosyVoice (`infer.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeoRead-TTS | 0,5B (base CosyVoice3) | no disponible | teochew, zh | teoread-license-1.0 (no comercial) | Hugging Face, 6064 descargas |
| Fun-CosyVoice3-0.5B-2512 | 0,5B | no disponible | chino y otros | Apache-2.0 | Hugging Face (modelo base) |
| CosyVoice (versiones previas) | 0,3B-0,5B | no disponible | chino, inglés, etc. | Apache-2.0 | GitHub y Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La diferencia principal de TeoRead-TTS frente al modelo base es la especialización en teochew (registros literario y coloquial) y la restricción de licencia, que impide el uso comercial.

## Limitaciones y advertencias

- Licencia restrictiva: TeoRead License 1.0 prohíbe el uso comercial y el uso en religiones populares tradicionales; el uso religioso queda limitado a iglesias cristianas. Requiere atribución obligatoria. Las versiones v0.1.3 y anteriores eran Apache-2.0.
- Ocasionalmente el modelo añade palabras extra al final de la frase; `infer.py` reintenta oraciones demasiado largas, pero no lo elimina por completo.
- Los caracteres poco frecuentes, nombres propios y topónimos se pronuncian mal con relativa facilidad.
- Los caracteres polifónicos se resuelven por contexto, con errores puntuales.
- La tasa de error de transcripción en lectura de escrituras (33,7%) es superior a la de un lector humano evaluado con el mismo transcriptor (25,9%), lo que indica margen de mejora en precisión.
- Si `wetext` no está instalado, CosyVoice degrada silenciosamente y los números y fechas se pronuncian incorrectamente; es necesario verificar el mensaje `[TN]` al arrancar.
- El modo coloquial depende de una tabla de sustituciones limitada (`kou_words.json`); fuera de esa lista, el texto debe escribirse directamente en teochew coloquial para obtener buenos resultados.
- El modelo está orientado exclusivamente a la síntesis de voz en teochew y chino; no cubre otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Joshlabsapp/TeoRead-TTS
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- WeText (front-end textual): https://github.com/wenet-e2e/WeText
- Sitio del autor: https://www.askbible.me
- Contacto: hello@joshlabs.app
- Licencia (LICENSE.md en el repositorio de Hugging Face): https://huggingface.co/Joshlabsapp/TeoRead-TTS/blob/main/LICENSE.md
- Muestras de audio: https://huggingface.co/Joshlabsapp/TeoRead-TTS/tree/main/samples
