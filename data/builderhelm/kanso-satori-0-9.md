# BuilderHelm/Kanso-Satori-0.9

## Resumen

Kanso Satori 0.9 es un modelo de 4B parámetros especializado en el postprocesado de texto dictado. Lo desarrolla BuilderHelm AI (antes ZenVoice) y parte de un ajuste fino LoRA sobre Qwen3-4B-Instruct-2507, fusionado después en formato MLX de 4 bits. Su función es tomar la salida cruda de un motor de reconocimiento automático del habla (ASR) —sin puntuación, sin mayúsculas, con muletillas y números escritos con letras— y devolver un texto limpio y formateado.

El modelo resuelve un problema muy concreto del pipeline de dictado: los motores ASR transcriben razonablemente bien el contenido léxico, pero pierden la estructura. Kanso Satori restaura puntuación, mayúsculas, eliminación de muletillas y reinicios, normalización inversa de números, fechas, horas, porcentajes y cantidades monetarias. Está pensado para ejecutarse íntegramente en local sobre Apple Silicon mediante MLX, sin enviar datos a ningún servicio externo.

Es relevante como ejemplo de modelo pequeño y muy especializado: con 4.022 millones de parámetros y 2,1 GB de pesos en 4 bits, compite en su tarea específica con el Qwen3-4B sin ajustar y con variantes más pequeñas del mismo autor. La model card lo marca como retirado y redirige a Kanso Koi 1.0 o Kanso Satori 1.0, por lo que debe considerarse una versión histórica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA rango 16 fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | inglés (enfoque principal); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (4-bit), 2,1 GB |

## Arquitectura y entrenamiento

La base es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parámetros. Sobre él se aplicó un ajuste fino LoRA de rango 16 con aproximadamente 25.000 pares, y el resultado se fusionó y cuantizó a 4 bits en MLX. El entrenamiento usa prompt en formato ChatML con el modo de razonamiento desactivado.

El pipeline de datos, documentado en el repositorio de ZenVoice bajo `training/`, incluye generación de pares con modelo profesor (`build_pairs_v31.py`), una rama específica de intensidad de muletillas y reinicios, casos difíciles de normalización inversa de texto (ITN), un noisificador, constructores de pares sintéticos y reales de ASR, conjuntos de evaluación congelados y una puerta de no regresión sobre WER. La evaluación se realizó sobre 234 filas con control de fuga: siete categorías de habla, exclusión de filas presentes en cualquier mezcla de entrenamiento y valores ITN disjuntos de las plantillas de entrenamiento, con decodificación greedy.

## Capacidades

- Restauración de puntuación en texto dictado sin puntuar.
- Corrección de mayúsculas y detección de inicio de frase.
- Eliminación de muletillas, reinicios y repeticiones del habla espontánea.
- Normalización inversa (ITN): números hablados a cifras, fechas, horas de reloj, porcentajes y cantidades monetarias.
- Limpieza de texto en inglés orientada a dictado.
- Formato ChatML con etiquetas think desactivadas.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles; el alcance declarado es inglés.

## Casos de uso

- Dictado en macOS: integración en la app ZenVoice para que el texto transcrito por el motor ASR se entregue ya puntuado y con mayúsculas, sin salir del dispositivo. El tamaño de 2,1 GB en 4 bits permite ejecución local en Apple Silicon.
- Procesado por lotes de transcripciones: limpiar actas de reuniones o notas de voz generadas por ASR antes de archivarlas, corrigiendo muletillas y reinicios que dificultan la lectura.
- Normalización de cifras en informes: convertir expresiones habladas como cantidades monetarias, fechas y horas a su forma escrita correcta en documentos generados a partir de dictado.
- Preprocesado para pipelines de NLP: entregar texto puntuado y con mayúsculas a etapas posteriores (resumen, extracción de entidades, búsqueda) que rinden peor con transcripciones crudas.
- Subtitulado y transcripción de contenido: mejorar la legibilidad de subtítulos automáticos aplicando puntuación y capitalización consistentes.
- Evaluación comparativa de motores ASR: usar el modelo como capa de postproceso fija para medir la calidad real del ASR subyacente con y sin formateo, apoyándose en las métricas WER y F1 de puntuación publicadas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de 234 filas del autor, decodificación greedy:

| Métrica | Satori 0.9 (4B) | Koi 0.8 (1.7B) | Qwen3-4B sin ajustar | Suelo de entrada cruda |
|---|---|---|---|---|
| WER | 17,2 % | 30,5 % | 24,4 % | 40,4 % |
| Exact match | 41,0 % | 23,1 % | 33,3 % | 0,0 % |
| F1 de puntuación | 0,750 | 0,649 | 0,745 | 0,000 |
| Tasa de contenido nuevo (alucinación) | 10,8 % | 23,0 % | 17,1 % | 32,5 % |
| Precisión de mayúsculas | 95,6 % | 92,4 % | 95,4 % | 76,5 % |
| Precisión de inicio de frase | 80,7 % | 62,1 % | 73,9 % | 0,9 % |

Desglose de WER por categoría (v3 frente a v2): números, fechas y dinero ITN 13,8 % frente a 37,3 %; habla con muletillas y reinicios densos 31,8 % frente a 78,6 %; habla continua sin pausas 14,4 % frente a 14,6 %; preguntas 4,9 % frente a 0,6 %.

## Requisitos de hardware

- Pesos en 4 bits de 2,1 GB; el modelo completo en safetensors MLX ocupa 2,3 GB de repositorio.
- VRAM/unified memory estimada para inferencia: en torno a 3-4 GB considerando pesos y caché KV, aunque el valor exacto no está publicado.
- Diseñado para Apple Silicon con MLX; requiere Mac con chip de la serie M.
- GPU NVIDIA no soportadas de forma nativa por el formato MLX; no se documenta conversión a GGUF.
- Despliegue mediante la librería `mlx` y el ecosistema `mlx-lm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Satori 0.9 | 4B | no disponible | 17,2 % | Apache-2.0 | Retirado; sigue en HF |
| Kanso Koi 0.8 | 1,7B | no disponible | 30,5 % | no disponible | Histórico |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 24,4 % | Apache-2.0 | Disponible |
| Kanso Satori 1.0 / Koi 1.0 | no disponible | no disponible | no disponible | no disponible | Recomendados por el autor |

## Limitaciones y advertencias

- Modelo retirado por el autor: se mantiene solo para builds anteriores y se recomienda migrar a Kanso Koi 1.0 o Kanso Satori 1.0.
- Enfoque exclusivamente en inglés; no se documenta soporte de otros idiomas.
- Tasa de contenido nuevo del 10,8 %: el modelo puede introducir texto no presente en la entrada, lo que exige validación en producción.
- Sobrelimpieza en fragmentos de 1 a 5 palabras.
- La eliminación de muletillas en habla muy densa mejora respecto a versiones previas pero no está resuelta.
- No debe usarse para reescribir significado: su alcance es formateo y limpieza.
- Sin datos publicados de sesgos específicos.
- Licencia Apache-2.0 heredada de Qwen3-4B, permite uso comercial; conviene revisar los términos del modelo base.
- Dependencia del ecosistema MLX y de hardware Apple Silicon, lo que limita el despliegue en servidores convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Satori-0.9
- Organización BuilderHelm: https://huggingface.co/BuilderHelm
- Modelo recomendado Kanso Koi 1.0: https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Modelo recomendado Kanso Satori 1.0: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
