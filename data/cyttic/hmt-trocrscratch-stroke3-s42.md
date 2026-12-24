# cyttic/hmt-trocrscratch-stroke3-s42

## Resumen

`cyttic/hmt-trocrscratch-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el autor `cyttic` como parte de un estudio de *data augmentation* denominado `htr-metrics-transfer`. Se basa en la arquitectura TrOCR (encoder de visión más decoder Transformer) entrenado desde cero, con decodificación CTC, y utiliza la variante de aumento de datos `stroke3` con semilla 42.

El modelo está especializado en hebreo (`he`) y se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento menos los escritores de desarrollo), evaluándose sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje adicional, obteniendo un CER de 0,3561 y un WER de 0,9556. Con 22,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero orientado a experimentación académica más que a producción.

Su relevancia es metodológica: sirve como punto de comparación dentro de un estudio sistemático sobre cómo afectan distintas estrategias de aumento de datos al rendimiento en HTR de hebreo. El rendimiento reportado (CER superior al 35 %) indica que es un modelo de investigación en fase exploratoria, no un sistema listo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de vision + decoder Transformer) con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TrOCR: un encoder visual que procesa la imagen de la línea de texto manuscrito y un decoder Transformer que genera la secuencia de caracteres, con decodificación CTC en lugar de decodificación autorregresiva con LM externo. El nombre `trocrscratch` indica que se entrenó desde cero (sin inicializar desde un checkpoint preentrenado de TrOCR), y `stroke3` hace referencia a la estrategia de aumento de datos aplicada sobre los trazos de la escritura.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo para evitar fuga de información entre splits. No se documenta el número de tokens de imagen, la composición detallada del dataset, ni el uso de RLHF o DPO (no aplicable en un modelo CTC de reconocimiento). La evaluación se hizo con decodificación greedy y sin modelo de lenguaje, lo que explica en parte el WER elevado (0,9556): sin corrección léxica, los errores a nivel de carácter se propagan directamente a nivel de palabra.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de líneas de texto.
- Decodificación CTC greedy, sin necesidad de modelo de lenguaje externo.
- Entrenado específicamente para el dominio de escritura manuscrita hebrea del corpus HHD.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente hebreo (`he`).
- No incluye modo *thinking*, audio ni otras modalidades.

## Casos de uso

- Investigación en aumento de datos para HTR: el modelo actúa como una de las condiciones experimentales (`stroke3`, semilla 42) dentro del estudio `htr-metrics-transfer`, permitiendo comparar el efecto de distintas estrategias de aumento sobre CER y WER.
- Reproducción de experimentos académicos: al estar publicados los pesos y la configuración (semilla 42, split concreto), sirve para replicar resultados y validar metodologías de evaluación en HTR hebreo.
- Línea base para modelos de HTR en hebreo: con CER 0,3561 y WER 0,9556 sobre HHD Option-B, puede usarse como referencia inferior frente a la que medir mejoras en arquitectura, aumento de datos o decodificación con LM.
- Digitalización de manuscritos hebreos en contexto de archivo: puede aplicarse a líneas segmentadas de documentos históricos, aunque el error actual exige revisión humana posterior.
- Extracción de texto para pipelines de OCR histórico: integrado como etapa de reconocimiento tras la segmentación de líneas, con posterior corrección manual o con un modelo de lenguaje externo que reduzca el WER.
- Estudio de transferencia de métricas: al evaluarse sin LM y con decodificación greedy, permite analizar cómo se transfieren las métricas entre configuraciones de entrenamiento sin el sesgo que introduce un LM.
- Prototipado de sistemas de transcripción asistida: útil para desarrolladores que quieran validar la viabilidad de TrOCR desde cero en un alfabeto no latino antes de invertir en un entrenamiento a mayor escala.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,3561 |
| WER | 0,9556 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numéricas con modelos alternativos dentro de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 90 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.), así como en CPU para volúmenes moderados.
- Opciones de despliegue: al estar en safetensors con arquitectura TrOCR/CTC, es desplegable con PyTorch o con librerías de OCR que soporten TrOCR; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no son adecuadas para un modelo CTC de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-stroke3-s42 | 22,4 M | no disponible | CER 0,3561 / WER 0,9556 (HHD Option-B, greedy, sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos del estudio `htr-metrics-transfer` (otras aumentaciones y semillas) | no disponible | no disponible | no disponible en esta ficha | presumiblemente la misma | presumiblemente Hugging Face |
| TrOCR preentrenado (Microsoft) | cientos de millones | no disponible | no entrenado en hebreo | licencia del proyecto TrOCR | Hugging Face |

No se dispone de datos numéricos de los modelos comparables en la información proporcionada; la comparativa se limita a señalar la existencia de alternativas dentro del mismo estudio y de la familia TrOCR.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,3561 y WER 0,9556 implican que más de un tercio de los caracteres y casi todas las palabras se reconocen con error; no es apto para producción sin revisión humana o un LM corrector.
- Evaluación sin modelo de lenguaje y con decodificación greedy: los resultados no reflejan lo que se obtendría con decodificación con LM o con beam search, por lo que la comparación con sistemas que sí usan LM no es directa.
- Especialización estrecha: solo hebreo y solo el dominio de escritura manuscrita del corpus HHD; no generaliza a otros idiomas ni a texto impreso.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse con un conjunto limitado de escritores, puede degradarse con estilos de escritura no representados.
- Riesgo de alucinación: propio de modelos secuencia-a-secuencia; en CTC el riesgo es menor, pero puede producir sustituciones y omisiones sistemáticas de caracteres.
- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; cualquier producto comercial requiere negociar otra licencia con el autor.
- Metadatos incompletos: no se documentan longitud de contexto, cuantizaciones, pipeline ni detalles del dataset de entrenamiento, lo que dificulta la reproducibilidad completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- Fecha de creación (2026-11-05) y actualización (2026-12-17) recientes: el modelo puede seguir en evolución y los resultados reportados podrían cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-stroke3-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Fichero de resultados citado: `results.json` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Estudio de referencia: `htr-metrics-transfer` (nombre citado en la model card; no se proporciona URL directa en la información disponible)
