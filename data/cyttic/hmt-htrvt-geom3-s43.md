# cyttic/hmt-htrvt-geom3-s43

## Resumen

`cyttic/hmt-htrvt-geom3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado con arquitectura `htrvt` y decodificacion CTC. Lo publica el usuario `cyttic` dentro de un estudio de aumentacion de datos denominado *htr-metrics-transfer*, y corresponde a la variante con aumento `geom3` y semilla 43.

El modelo esta especializado en hebreo (`he`), que es el unico idioma declarado en la model card, y se ha entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de validacion. Sobre el conjunto de test HHD Option-B, con decodificacion voraz y sin modelo de lenguaje, reporta un CER de 0.0627 y un WER de 0.2780.

Su relevancia es acotada pero clara: sirve como punto de referencia reproducible para medir el efecto de una politica concreta de aumento geometrico (`geom3`) en HTR de hebreo, con pesos en safetensors de unos 13,8 millones de parametros y un repositorio de aproximadamente 0,1 GB. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `htrvt` (reconocimiento de texto manuscrito con salida CTC; detalles internos no disponibles) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como `htrvt` dentro del estudio *htr-metrics-transfer*, con la etiqueta `ctc`, lo que indica una cabeza de clasificacion temporal conexionista para alinear secuencias de caracteres sin segmentacion previa. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre si el codificador es puramente convolucional, transformer o hibrido.

El entrenamiento usa el split de train de `cyttic/hhd-optionb-split` con los escritores de desarrollo excluidos, y aplica la politica de aumento `geom3` con semilla 43. No se documentan el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste con datos adicionales. La evaluacion reportada emplea decodificacion voraz sin modelo de lenguaje sobre el test HHD Option-B.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes de linea o documento.
- Decodificacion CTC con salida de secuencia de caracteres.
- Evaluacion reproducible del efecto de una politica de aumento geometrico concreta (`geom3`, semilla 43).
- Generacion de texto libre: no disponible.
- Razonamiento, matematicas y generacion de codigo: no disponibles.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al hebreo segun la model card.
- Vision general (descripcion de imagenes, VQA): no disponible; la unica tarea visual documentada es HTR.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe lineas de texto manuscrito y puede integrarse en un pipeline de OCR/HTR por linea para convertir fondos documentales en texto indexable.
- Estudio comparativo de aumentacion de datos: sirve como una de las semillas y variantes del estudio *htr-metrics-transfer*, permitiendo medir deltas de CER y WER frente a otras politicas de aumento.
- Linea base reproducible en investigacion HTR: al publicar pesos, semilla y metricas sobre HHD Option-B, permite replicar el resultado y comparar futuras mejoras con el mismo protocolo de evaluacion.
- Preprocesado para busqueda documental: las transcripciones pueden alimentar indices de busqueda o sistemas de recuperacion sobre colecciones manuscritas en hebreo.
- Analisis de sensibilidad a la decodificacion: al estar evaluado sin modelo de lenguaje, es un punto de partida para medir cuanto mejora el CER/WER al acoplar un LM o un lexicon externo.
- Verificacion de calidad de digitalizacion: las metricas CER y WER permiten establecer umbrales de revision humana en flujos de transcripcion masiva.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Voraz, sin LM | 0.0627 | 0.2780 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible; no aplican a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 13.821.574 parametros en precision completa (fp32) los pesos ocupan aproximadamente 55 MB, y en fp16/bf16 unos 28 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) es suficiente por tamano de pesos; para procesamiento por lotes de imagenes de linea se recomienda una GPU con al menos 8 GB.
- Cabe en consumer GPU: si, con amplio margen.
- Opciones de despliegue: no se documentan instrucciones especificas; al publicarse en safetensors, es compatible con frameworks de inferencia estandar de PyTorch. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom3-s43 | 13.821.574 | no disponible | CER 0.0627 / WER 0.2780 en HHD Option-B | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes `htrvt` del estudio *htr-metrics-transfer* | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | presumiblemente en el mismo perfil de Hugging Face |
| Modelos HTR generales para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un conjunto concreto de escritores (`hhd-optionb-split` sin los escritores de dev), la generalizacion a otras manos y dominios no esta caracterizada.
- Riesgo de alucinacion: en HTR se manifiesta como sustituciones, omissiones e inserciones de caracteres; el WER de 0.2780 indica que aproximadamente una de cada cuatro palabras presenta algun error, por lo que requiere revision humana en usos sensibles.
- Limitaciones de idioma: el modelo declara unicamente hebreo (`he`); no hay evidencia de soporte para otros idiomas.
- Limitaciones de contexto: no se especifica longitud maxima de secuencia ni resolucion de entrada, por lo que el comportamiento fuera de las condiciones de entrenamiento es desconocido.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia; ademas exige atribucion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no declara pipeline en el Hub y carece de documentacion sobre preprocesado, normalizacion de texto ni tokenizador, factores criticos para reproducir las metricas.
- Las metricas publicadas corresponden a decodificacion voraz sin modelo de lenguaje; en produccion con LM o lexicon los resultados pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom3-s43
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados citado en la model card: `results.json` (en el repositorio del modelo)
- Otros enlaces (papers, blogs, demos, repos): no disponibles
