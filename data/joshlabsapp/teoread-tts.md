# Joshlabsapp/TeoRead-TTS

## Resumen

TeoRead-TTS es un modelo de síntesis de voz (text-to-speech) especializado en teochew (潮州话), una variedad del min nan hablada en la región de Chaoshan (provincia de Guangdong, China) y con importante diáspora en el sudeste asiático. Lo desarrolla Joshlabsapp como fine-tuning de FunAudioLLM/Fun-CosyVoice3-0.5B-2512, el modelo base de código abierto de Alibaba Tongyi, y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema concreto: convierte texto en chino escrito en habla teochew, priorizando en esta primera versión la lectura literaria o formal (文读), el registro empleado al leer en voz alta textos escritos como escrituras, discursos o noticias. Incorpora clonación de voz zero-shot a partir de una muestra de 3 a 10 segundos, y es relevante porque el teochew cuenta con muy pocos recursos de síntesis de voz de calidad y este modelo cubre un registro (el literario) especialmente ausente en las herramientas existentes.

La versión actual es v0.1.1 (diciembre de 2026), con 342 descargas y un repositorio de 7,4 GB que incluye pesos en safetensors y ONNX. El modelo base tiene 0,5B de parámetros y la librería de inferencia es CosyVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de Fun-CosyVoice3-0.5B-2512, familia CosyVoice) |
| Parametros totales | 0,5B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye safetensors y ONNX; el tag del modelo base indica versión cuantizada) |
| Idiomas soportados | Teochew (código `nan`) y chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Libreria de inferencia | CosyVoice |
| Tamano del repositorio | 7,4 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tuning de Fun-CosyVoice3-0.5B-2512, un modelo text-to-speech de 0,5B parámetros de la familia CosyVoice desarrollada por FunAudioLLM (Alibaba Tongyi). La model card no detalla la arquitectura interna del backbone ni los datos de entrenamiento empleados en el ajuste: no se indica el número de tokens, horas de audio, composición del dataset ni si se usaron técnicas de RLHF o DPO.

La innovación técnica documentada en la versión v0.1.1 es la corrección del truncamiento de final de frase: el modelo anterior cortaba las pausas naturales al final de cada segmento de entrenamiento, lo que producía un corte abrupto con artefactos de energía. La nueva versión se reentrenó con datos en los que se restauraron las pausas reales, logrando una atenuación natural del final (la proporción de cola de audio pasó del 0 % al 57 %). El modelo admite clonación de voz zero-shot con una referencia de 3 a 10 segundos y soporta inferencia en CUDA, Apple Silicon (MPS) y CPU.

## Capacidades

- Síntesis de voz a partir de texto en chino escrito, con pronunciación en teochew en registro literario (文读).
- Clonación de voz zero-shot: dado un audio de referencia de 3 a 10 segundos, reproduce el timbre de esa voz.
- Lectura de texto formal: escrituras, discursos, notificaciones y noticias.
- Soporte de inferencia en CUDA, Apple Silicon (MPS) y CPU.
- Corrección de errores de pronunciación de palabras polifónicas mediante contexto (con errores residuales en casos individuales).
- No soporta tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente text-to-speech.

## Casos de uso

- Lectura de textos religiosos: el modelo está entrenado para el registro literario (文读), adecuado para leer en voz alta escrituras y pasajes bíblicos, como demuestran los ejemplos de la model card (Juan 3:16, 1 Corintios 13:4, Salmo 23:1).
- Locución de anuncios y notificaciones: permite generar avisos comunitarios o eclesiásticos en teochew literario, por ejemplo "明天早上八点，大家在教会门口集合", con pronunciación formal y clara.
- Accesibilidad para hablantes de teochew: convierte texto escrito en chino en audio inteligible para personas mayores o con dificultades de lectura que hablan teochew, gracias a la pronunciación estandarizada y sin mezcla de acentos.
- Producción de contenido en medios: generación de locuciones para vídeo, pódcast o radio comunitaria en teochew, con la posibilidad de clonar la voz de un locutor a partir de una muestra corta.
- Preservación lingüística: creación de audiolibros y materiales didácticos en teochew literario, un registro con escasos recursos digitales, para escuelas y asociaciones de la diáspora.
- Integración en aplicaciones de lectura: dado que el modelo corre en CPU y Apple Silicon además de CUDA, puede integrarse en lectores de texto o aplicaciones de escritorio que conviertan documentos en audio sin depender de GPU dedicada.
- Prototipado de asistentes de voz regionales: como base para experimentar con interfaces de voz en teochew, siempre que las respuestas se limiten a texto formal, dado que el registro coloquial (白读) aún no está soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta una métrica interna de reconocimiento de voz en teochew: la tasa de error de transcripción (WER) pasó de 0,400 en v0.1 a 0,334 en v0.1.1, y la proporción de cola de audio al final de frase pasó del 0 % al 57 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 0,5B parámetros, la inferencia en precisión completa ocuparía aproximadamente 1-2 GB de VRAM, pero el repositorio de 7,4 GB incluye pesos en safetensors y ONNX, por lo que el consumo real depende del formato cargado.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CUDA, Apple Silicon (MPS) y CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM dada la escala de 0,5B parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: inferencia mediante el código de CosyVoice (repositorio oficial de FunAudioLLM); el repositorio incluye pesos ONNX, lo que sugiere despliegue con ONNX Runtime, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Clonacion de voz | Disponibilidad |
|---|---|---|---|---|---|
| TeoRead-TTS (este modelo) | 0,5B | Teochew (`nan`), chino (`zh`) | Apache-2.0 | Sí (3-10 s de referencia) | Hugging Face |
| Fun-CosyVoice3-0.5B-2512 (base) | 0,5B | Chino y otros (no detallado) | Apache-2.0 | Sí | Hugging Face |
| Otros TTS para teochew | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre otros modelos TTS específicos para teochew en la documentación proporcionada.

## Limitaciones y advertencias

- Registro limitado: esta versión solo produce lectura literaria (文读); el habla coloquial, los refranes y las expresiones cotidianas se leen también en registro literario, lo que suena artificial en conversación.
- Errores de polifonía: los caracteres con múltiples lecturas se resuelven por contexto, pero la model card reconoce que algunos casos individuales se pronuncian incorrectamente.
- Riesgo de alucinación en pronunciación: no hay datos sobre la fiabilidad en texto fuera del dominio de entrenamiento (textos formales); el rendimiento en texto coloquial o mixto no está documentado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Fun-CosyVoice3-0.5B-2512.
- Sin datos de entrenamiento: no se documenta el volumen ni la composición del dataset, lo que dificulta evaluar sesgos de voz, acento o cobertura léxica.
- Sin benchmarks estándar: la única métrica publicada es la tasa de error de transcripción interna (0,334), no comparable con métricas de otros sistemas.
- Versión en desarrollo: la model card anuncia versiones Lite (para móvil, offline) y de habla coloquial (白读) aún no disponibles; la API y los pesos pueden cambiar.
- Repositorio grande: 7,4 GB para un modelo de 0,5B parámetros, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joshlabsapp/TeoRead-TTS
- Modelo base Fun-CosyVoice3-0.5B-2512: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio de inferencia CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Contacto del autor: hello@joshlabs.app
