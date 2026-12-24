# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura manuscrita hebrea histórica, desarrollado por el usuario `cyttic` en el marco de los experimentos "Pinkas" (exp42, run `crnn_f1k12p_p3pre_aug`). No es un modelo de lenguaje generativo: es un lector CRNN con decodificación CTC entrenado desde cero sobre el conjunto sintético `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`, generado a partir del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo resuelve la transcripción de líneas manuscritas en páginas de registros comunitarios judíos históricos (*pinkas*), un dominio con caligrafía cursiva hebrea, degradaciones de digitalización y variabilidad entre escribas. Se entrena con aumento de datos a nivel de línea (rotaciones, entre otras transformaciones del módulo `exp42_pinkas/pinkas_augment.py`) y se evalúa con métricas de CER y WER sobre páginas retenidas.

Es relevante como pieza reproducible de una línea de experimentos abierta (semilla fija 42, conjunto sintético publicado, páginas de test explícitas y artefactos de predicción incluidos), aunque su rendimiento actual (CER 0,2769 y WER 0,7933 en el conjunto de desarrollo) indica que se trata de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos de pesos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles en metadatos; el dominio de entrenamiento es hebreo manuscrito historico |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con cabeza CTC: extractores convolucionales para características de imagen de línea, capas recurrentes para modelar la secuencia y una salida CTC que permite alinear transcripciones sin segmentación por carácter. El run se denomina `crnn_f1k12p_p3pre_aug`, con preentrenamiento "from scratch" y semilla 42.

El entrenamiento usa el conjunto sintético `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`, derivado del *Pinkas Dataset* (Zenodo 2019, CC-BY-4.0), e incorpora aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, incluyendo una variante de rotación ("A1 rotation fold 1"). Las páginas retenidas para evaluación son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. No se documenta el número de tokens, la composición detallada del dataset ni el uso de RLHF o DPO, datos que no aplican a un modelo OCR de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imágenes de líneas de documentos históricos (*pinkas*).
- Transcripción de línea completa con decodificación CTC voraz (greedy), según la evaluación publicada.
- Robustez parcial ante variaciones de escritura y digitalización gracias al aumento de datos con rotaciones.
- No incluye generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, function calling, agentes ni modo "thinking".
- Multilingüismo: no documentado; el dominio es exclusivamente hebreo histórico.
- Capacidad especial: lectura de escritura cursiva hebrea de archivo, un nicho escasamente cubierto por modelos OCR generalistas.

## Casos de uso

- Digitalización de archivos comunitarios judíos: aplicar el CRNN línea a línea sobre páginas escaneadas de *pinkas* para obtener transcripciones preliminares que después se revisan manualmente; el CER de 0,2769 orienta el esfuerzo de corrección humana necesario.
- Investigación en OCR histórico: usar el checkpoint como línea base reproducible (semilla 42, páginas de test fijas) para comparar técnicas de aumento de datos o arquitecturas CRNN alternativas.
- Generación de datos de entrenamiento: emplear las predicciones del modelo sobre páginas no anotadas para preetiquetar y acelerar la anotación de nuevos corpus manuscritos.
- Búsqueda y recuperación documental: indexar transcripciones aproximadas de registros históricos para localizar nombres, fechas o localidades mediante búsqueda por texto, tolerando los errores de reconocimiento.
- Estudio filológico y onomástico: extraer nombres propios y fórmulas recurrentes de registros comunitarios para análisis estadísticos, siempre con validación humana dado el WER elevado.
- Prototipado de pipelines OCR completos: integrar el modelo en un flujo de segmentación de página, detección de líneas y transcripción, usando los artefactos `dev_predictions.tsv` y el log de entrenamiento para depurar cada etapa.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2769 | Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) |
| WER | 0,7933 | Dev (3 paginas, 108 lineas, contraste estirado, decodificacion greedy) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre el conjunto de test completo del Pinkas Dataset) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 millones de parámetros); el cuello de botella real es la memoria de las activaciones de imagen, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es sobrada; también funciona en CPU para volúmenes moderados de páginas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: PyTorch con los pesos safetensors; no se documentan exportaciones a ONNX, TorchScript, llama.cpp, Ollama, vLLM ni TGI (estas últimas no aplican a un CRNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph | 5,3 M | no aplica | CER 0,2769 / WER 0,7933 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos OCR generalistas (p. ej. Tesseract, Kraken) | no disponible | no aplica | no disponible en esta ficha | varía | público |
| Modelos de visión-lenguaje para OCR (p. ej. Qwen-VL, Llama 3.2 Vision) | miles de millones | miles de tokens | no disponible en esta ficha | varía | Hugging Face |

No se dispone de comparativas numéricas publicadas entre este checkpoint y alternativas sobre el mismo conjunto de desarrollo; los modelos generalistas citados no están documentados en la información proporcionada y se listan solo como categorías de referencia.

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,2769 y un WER de 0,7933 sobre apenas 3 páginas (108 líneas) indican que la transcripción requiere corrección humana sustancial; el WER elevado sugiere especial dificultad con la segmentación de palabras.
- Evaluación reducida: el conjunto de desarrollo es pequeño y está procesado con estirado de contraste; no hay resultados sobre el test completo del Pinkas Dataset.
- Licencia no comercial: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir igual; además, el dataset Pinkas subyacente es CC-BY-4.0, por lo que se deben respetar ambas condiciones de atribución.
- Dominio muy restringido: entrenado solo con hebreo manuscrito histórico sintético; no se espera buen rendimiento en hebreo impreso, hebreo moderno ni otros idiomas.
- Posible sobreajuste al conjunto sintético: el modelo se entrenó con datos generados y aumentados, lo que puede degradar la generalización a escaneos reales con artefactos no representados.
- Sesgos: no hay análisis de sesgos publicado; el modelo puede fallar sistemáticamente en escribas o estilos poco representados en la síntesis.
- Riesgo de alucinación de caracteres: la decodificación CTC voraz sin modelo de lenguaje puede producir inserciones, omisiones y sustituciones sistemáticas, especialmente en trazos ambiguos.
- No es un modelo de lenguaje: no soporta chat, tool calling ni instrucciones; cualquier integración debe tratarlo como componente OCR dentro de un pipeline mayor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Conjunto sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): disponible en Zenodo (referencia citada en la model card; no se proporciona URL directa en la información disponible).
