# Gabriel/bert-base-cased-swe-historical-ner-onnx

## Resumen

`Gabriel/bert-base-cased-swe-historical-ner-onnx` es una exportación a ONNX de un modelo BERT para reconocimiento de entidades nombradas (NER) en sueco histórico. Lo publica el usuario Gabriel y deriva de `Riksarkivet/bert-base-cased-swe-historical` (MIT), que a su vez ha sido entrenado de forma adicional sobre el corpus SWENER-1800 de Riksarkivet y Språkbanken (Universidad de Uppsala), con licencia CC BY 4.0.

El modelo resuelve la extracción de seis tipos de entidad en textos históricos suecos del siglo XIX: persona, lugar, fecha, ocupación, organización y cantidad de dinero. Está pensado para integrarse en RA-ATR, la herramienta de etiquetado asistido de Riksarkivet, de modo que el modelo proponga etiquetas que después revisan personas expertas.

Es relevante ahora porque el paquete redistribuye los pesos en formato ONNX con cuantización de 8 bits (136 MB) y un vocabulario y tokenizador explícitos, lo que reduce la huella del repositorio a 0,1 GB y facilita la inferencia en CPU con ONNX Runtime sin depender de PyTorch. Su ventana máxima es de 512 tokens, aunque el entrenamiento se hizo con textos de hasta 120 palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, token classification) |
| Parametros totales | no disponible (modelo base `bert-base-cased`, tamano nominal de 110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos en inferencia; entrenado con textos de hasta 120 palabras |
| Tipos de cuantizacion | pesos de 8 bits en ONNX (fichero `tagger.onnx`, 136 MB) |
| Idiomas soportados | sueco (`sv`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`tagger.onnx`); vocabulario en `vocab.txt` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un BERT encoder ajustado para etiquetado de tokens en BIO. La cabeza produce `out` de forma `[batch, length, 18]`: para cada una de las seis clases (persona, lugar, fecha, ocupación, organización y dinero) emite tres logits correspondientes a "sin entidad", "inicio de entidad" y "continuación de entidad"; se toma el mayor de los tres. Los tokens de entrada son `ids` y `mask` de tipo int64 con forma `[batch, length]`, admitiendo `[CLS]` y `[SEP]`, y la salida es float32.

El ajuste se realizó sobre el dataset `Riksarkivet/swener_1800` a partir de los pesos de `Riksarkivet/bert-base-cased-swe-historical`. Los pesos publicados corresponden a la época que mejor rindió sobre una décima parte de los textos de entrenamiento reservados como validación. Un detalle de implementación importante es que solo se entrenó el primer subtoken de cada palabra, de modo que la predicción debe leerse en esa posición; una misma palabra puede recibir varias clases a la vez. No se informa del número total de tokens de entrenamiento ni de si hubo fases de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas en sueco histórico en seis categorías: persona, lugar, fecha, ocupación, organización y suma de dinero.
- Clasificación multi-etiqueta a nivel de palabra: una misma palabra puede pertenecer a varias categorías simultáneamente.
- Robustez parcial frente a errores de transcripción: con un 8 % de letras alteradas aleatoriamente, el F1 "touching" se mantiene en 0,93 para persona, 0,87 para lugar y 0,87 para fecha.
- Sugerencia de etiquetas para flujos de transcripción asistida (caso de uso declarado en RA-ATR).
- Inferencia en CPU mediante ONNX Runtime; no requiere GPU ni PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking.

## Casos de uso

- Etiquetado asistido de actas parroquiales y documentos del siglo XIX: el modelo propone entidades de persona, lugar y fecha sobre transcripciones para que un archivero las valide, reduciendo el trabajo manual de anotación en RA-ATR.
- Extracción de nombres propios en corpus históricos para investigación lingüística: permite construir índices onomásticos y estudios de frecuencia de nombres y topónimos sobre grandes volúmenes de texto sueco antiguo.
- Indexación y búsqueda en archivos digitalizados: al detectar personas y lugares de forma automática, se pueden generar metadatos enriquecidos que habilitan búsquedas por entidad en portales de archivo.
- Normalización de fechas históricas: la clase "date" permite localizar y extraer expresiones temporales para convertir documentos en fichas cronológicas estructuradas.
- Extracción de ocupaciones y actividades profesionales: útil para estudios de estructura social y movilidad ocupacional a partir de registros históricos.
- Detección de organizaciones y cantidades monetarias en documentos contables: facilita la conciliación de registros económicos antiguos y la extracción de importes para análisis estadístico.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 136 MB con pesos de 8 bits, cabe en servidores modestos o máquinas sin GPU para lotes offline de digitalización.

## Benchmarks y rendimiento

Evaluación sobre las 170 entidades de texto del split de evaluación. "Exact" exige que el límite de la entidad coincida con la anotación de referencia; "touching" requiere compartir al menos una palabra con alguna entidad anotada.

| Tipo de entidad | F1 exact | F1 touching |
|---|---|---|
| Persona | 0.82 | 0.97 |
| Lugar | 0.70 | 0.90 |
| Fecha | 0.73 | 0.89 |
| Ocupación | 0.84 | 0.89 |
| Organización | 0.63 | 0.75 |
| Dinero | 0.76 | 0.96 |

Con un 8 % de letras alteradas aleatoriamente para simular errores de lectura, el F1 touching baja a 0,93 en persona, 0,87 en lugar y 0,87 en fecha. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,5 y 1 GB para inferencia en lote pequeño, dado que los pesos en 8 bits ocupan 136 MB y el contexto máximo es de 512 tokens; en CPU el consumo de memoria es de ese mismo orden.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el modelo no está pensado para aceleradores de gran exposición. Una RTX 3060, RTX 4090, A10, L4 o incluso GPUs integradas con ONNX Runtime son suficientes.
- Cabe en GPU de consumo en todos los casos por su tamaño, pero el diseño está claramente orientado a ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (principal, por el formato `onnx`), y conversión a llama.cpp u Ollama no aplica por ser un modelo de clasificación de tokens, no generativo; servidores de inferencia genéricos que soporten ONNX runtime también son válidos.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks frente a otros modelos de NER histórico sueco en la información proporcionada. Como referencia estructural, el modelo base `Riksarkivet/bert-base-cased-swe-historical` comparte arquitectura y licencia MIT y sirve como punto de partida para el ajuste; este repositorio se diferencia en la cuantización a 8 bits y en el formato ONNX, que no documenta el modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark publicado |
|---|---|---|---|---|---|
| Gabriel/bert-base-cased-swe-historical-ner-onnx | no disponible (base BERT-base) | 512 tokens | MIT | ONNX cuantizado | Tabla NER propia (F1 exact/touching por clase) |
| Riksarkivet/bert-base-cased-swe-historical | base BERT-base | no disponible | MIT | PyTorch (no indicado) | no disponible |
| Otros modelos de NER histórico sueco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha medido el rendimiento en otros idiomas, en sueco moderno ni sobre la salida de un modelo real de transcripción; el rango de validez se limita al sueco histórico de SWENER-1800.
- Los títulos forman parte del nombre de la entidad persona, tal como en los datos de entrenamiento, lo que puede diferir de las convenciones de otros esquemas de anotación.
- Un nombre contenido dentro de otro de la misma clase se descarta, lo que puede perder entidades anidadas.
- Los F1 exactos son moderados en organización (0,63) y lugar (0,70); en aplicación productiva conviene revisión humana.
- El modelo asigna entidades al primer subtoken de cada palabra, no al conjunto de subtokens: una integración mal hecha lee predicciones en posiciones incorrectas.
- La cuantización a 8 bits está presente en el paquete ONNX y no se documenta el impacto concreto de esa cuantización en la calidad, aunque la evaluación reportada corresponde a los pesos seleccionados por validación.
- La licencia MIT del modelo permite uso comercial, pero los datos de entrenamiento SWENER-1800 son CC BY 4.0 de Riksarkivet y Språkbanken (Universidad de Uppsala); conviene revisar las obligaciones de atribución si se redistribuye el modelo derivado.
- Riesgo de alucinación de entidades y de falsos positivos en bordes de token; el propio autor recomienda que una persona revise los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/bert-base-cased-swe-historical-ner-onnx
- Modelo base: https://huggingface.co/Riksarkivet/bert-base-cased-swe-historical
- Dataset SWENER-1800: https://huggingface.co/datasets/Riksarkivet/swener_1800
- Herramienta RA-ATR: https://github.com/AI-Riksarkivet/ra-atr
