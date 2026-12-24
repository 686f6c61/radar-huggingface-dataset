# cyttic/hmt-trocrctc-elastic1-s43

## Resumen

`cyttic/hmt-trocrctc-elastic1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer*. Se trata de una variante del modelo `trocrctc` entrenada con una estrategia de aumentación concreta (`elastic1`) y una semilla fija (43), con el objetivo de medir el impacto de dicha aumentación en las métricas de reconocimiento.

El modelo está especializado en hebreo (`he`) y emplea una arquitectura de tipo TrOCR con cabecera CTC (Connectionist Temporal Classification), lo que permite decodificar secuencias sin necesidad de un modelo de lenguaje externo. Cuenta con aproximadamente 87,3 millones de parámetros en sus pesos y un repositorio de 0,3 GB en formato safetensors.

Su relevancia radica en su carácter experimental: forma parte de una comparativa reproducible de técnicas de aumentación para HTR en hebreo, con resultados documentados en un fichero `results.json` del propio repositorio. No obstante, la licencia CC BY-NC-SA 4.0 restringe el uso comercial, y el modelo no tiene descargas ni valoraciones en el Hub, lo que indica un uso puramente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (no se detalla la variante exacta de encoder/decoder) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia `trocrctc`, una adaptación de TrOCR en la que la decodificación se realiza mediante CTC en lugar de una cabeza generativa autorregresiva. Esto implica que el modelo produce una secuencia de etiquetas a partir de las representaciones visuales sin depender de un modelo de lenguaje, lo que simplifica el despliegue y permite decodificación greedy directa. El nombre del modelo (`elastic1-s43`) indica que se empleó una aumentación de datos de tipo elástica (`elastic1`) y la semilla 43, dentro del estudio *htr-metrics-transfer*.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo (*dev writers*). La evaluación se hizo sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,1122 y un WER de 0,4576. Los detalles completos del experimento se encuentran en el fichero `results.json` del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC sin modelo de lenguaje externo (greedy decoding).
- Salida a nivel de carácter y de palabra, evaluable mediante CER y WER.
- Entrenamiento reproducible con semilla fija (43) y aumentación documentada (`elastic1`).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del hebreo.
- No se documenta modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir páginas escaneadas de documentos históricos o administrativos en hebreo, aprovechando su entrenamiento específico en HTR y su decodificación CTC sin dependencia de un LM.
- Investigación en aumentación de datos para HTR: sirve como punto de comparación reproducible (semilla 43, aumentación `elastic1`) frente a otras variantes del estudio *htr-metrics-transfer* para medir el efecto de la aumentación en CER y WER.
- Evaluación de pipelines de OCR/HTR: al publicarse con métricas concretas (CER 0,1122, WER 0,4576) sobre HHD Option-B, puede usarse como baseline en pruebas de integración de sistemas de transcripción.
- Análisis de sensibilidad a escritores: al haberse entrenado excluyendo los escritores de dev, es adecuado para estudiar generalización a escritores no vistos.
- Prototipado académico de transcripción hebrea: útil en proyectos de humanidades digitales que necesiten un modelo ligero (87,3 M de parámetros, 0,3 GB) para transcripción asistida.
- Reproducción de experimentos: el fichero `results.json` y la configuración de semilla permiten replicar el experimento en entornos de investigación con presupuesto limitado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1122 | HHD Option-B test | Greedy decoding, sin LM |
| WER | 0,4576 | HHD Option-B test | Greedy decoding, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo especializado en HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en safetensors (0,3 GB de repositorio), la inferencia en FP32 rondaría los 0,35 GB de pesos, y en FP16 aproximadamente 0,17 GB, a lo que habría que sumar el coste de activaciones y del encoder visual.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: no disponible; al publicarse solo en safetensors, sería necesario convertirlo a formatos como GGUF u ONNX para despliegue con llama.cpp u Ollama, o cargarlo con PyTorch/Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic1-s43 | 87,3 M | no disponible | CER 0,1122 / WER 0,4576 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (referencia general) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. Las variantes del mismo estudio (`htr-metrics-transfer`) serían las comparaciones más directas, pero sus métricas no están incluidas en la información disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Especializado únicamente en hebreo (`he`); no se documenta soporte para otros idiomas.
- Modelo experimental de un estudio de aumentación; no ha sido validado para producción.
- Sin descargas ni valoraciones en el Hub (0 descargas, 0 likes), lo que sugiere ausencia de validación comunitaria.
- Rendimiento WER relativamente alto (0,4576) frente al CER (0,1122), lo que indica errores frecuentes a nivel de palabra pese a una precisión razonable por carácter.
- Evaluado con decodificación greedy y sin modelo de lenguaje; el rendimiento podría variar con otras estrategias de decodificación.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset concreto (`hhd-optionb-split`) puede heredar los sesgos de escritura y dominio de dicho corpus.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de transcripciones incorrectas en escrituras atípicas o fuera de dominio.
- No se dispone de información sobre cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic1-s43
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Fichero de resultados: `results.json` dentro del repositorio del modelo (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
