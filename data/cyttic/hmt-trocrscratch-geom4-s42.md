# cyttic/hmt-trocrscratch-geom4-s42

## Resumen

`cyttic/hmt-trocrscratch-geom4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, handwritten text recognition) desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado htr-metrics-transfer. Se trata de un modelo basado en TrOCR entrenado desde cero ("trocrscratch") con una receta de aumento geométrico (`geom4`) y semilla 42, orientado al reconocimiento de escritura manuscrita en hebreo (`he`).

El modelo se entrenó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de dev, y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,1206 y un WER de 0,5091. Su relevancia es acotada: se trata de un artefacto de investigación para comparar recetas de aumento de datos y métricas de transferencia, no un modelo de producción.

Con 22,4 millones de parámetros y un repositorio de 0,1 GB, el modelo es ligero y está publicado en formato safetensors bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para OCR/HTR, segun el nombre del modelo) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer encoder-decoder diseñado para reconocimiento de texto en imágenes, aquí aplicado a escritura manuscrita (HTR). La model card indica que se entrenó "from scratch" (sin partir de pesos preentrenados de TrOCR), con una configuración de aumento de datos geométrico denominada `geom4` y semilla 42, dentro del estudio `htr-metrics-transfer`.

El entrenamiento utilizó el split de train de `cyttic/hhd-optionb-split` excluyendo los escritores de dev. La evaluación se realizó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que explica el WER relativamente alto (0,5091) frente al CER (0,1206). No se dispone de información sobre el número de tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO (no aplicable en un modelo CTC/seq2seq de OCR). El tag `ctc` sugiere el uso de una función de pérdida Connectionist Temporal Classification en el pipeline de reconocimiento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes (HTR) en hebreo.
- Salida de transcripción a nivel de caracteres y palabras, evaluable mediante CER y WER.
- Decodificación greedy sin modelo de lenguaje (configuración de evaluación reportada).
- No se reportan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo thinking.
- Capacidad multilingüe: limitada al hebreo (`he`) según los metadatos.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo transcribe imágenes de texto manuscrito a texto plano, adecuado para archivos y bibliotecas que necesitan OCR/HTR ligero (22,4 M de parámetros).
- Investigación en aumento de datos para HTR: sirve como punto de comparación reproducible (semilla 42, receta `geom4`) frente a otras recetas del estudio `htr-metrics-transfer`.
- Evaluación de métricas de transferencia: permite medir CER y WER sobre el split HHD Option-B para analizar cómo generaliza el modelo a escritores no vistos.
- Prototipado de pipelines de transcripción: al ser un modelo pequeño (0,1 GB), se puede desplegar en entornos con recursos limitados para pruebas de concepto de HTR en hebreo.
- Generación de líneas base (baselines) en benchmarks de HTR hebreo: aporta una referencia concreta (CER 0,1206, WER 0,5091) para comparar modelos posteriores.
- Análisis de errores por escritor: al haberse entrenado excluyendo los escritores de dev, permite estudiar la degradación por variabilidad de escritura en hebreo.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,1206 | Test HHD Option-B, greedy, sin LM |
| WER | 0,5091 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en FP32 ocupa aproximadamente 90 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al estar en safetensors y ser un modelo TrOCR/HTR, es compatible con frameworks de inferencia basados en transformers; no se reportan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-geom4-s42 | 22,4 M | no disponible | CER 0,1206 / WER 0,5091 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| TrOCR (versiones originales de Microsoft) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | Hugging Face (ciyttic) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas de HTR en hebreo; los modelos comparables serían otras recetas del mismo estudio o variantes de TrOCR, pero sus métricas no están disponibles aquí.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; no apto para producción comercial sin autorización.
- Entrenado exclusivamente en hebreo (`he`); no soporta otros idiomas.
- WER elevado (0,5091) en decodificación greedy sin LM, lo que indica una tasa de error por palabra alta; el CER bajo (0,1206) sugiere errores a nivel de palabra más que de carácter.
- Modelo de investigación con 0 descargas y 0 likes: sin validación externa ni mantenimiento garantizado.
- Riesgo de alucinación/degradación en escrituras no representadas en el conjunto de entrenamiento (los escritores de dev se excluyeron del train).
- No se dispone de información sobre contexto máximo, cuantizaciones soportadas ni comportamiento en dominios fuera del dataset HHD.
- No apto para tareas generales de NLP: es un modelo específico de HTR.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-geom4-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Resultados detallados: `results.json` dentro del repositorio (según la model card)
