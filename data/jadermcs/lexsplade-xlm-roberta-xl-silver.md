# jadermcs/lexsplade-xlm-roberta-xl-silver

## Resumen

LexSPLADE (xlm-roberta-xl, silver) es un codificador léxico disperso y contextual desarrollado por el usuario jadermcs. A diferencia de los modelos de embeddings de frases habituales, este modelo recibe una oración con una palabra marcada mediante las etiquetas `<t>` … `</t>` y devuelve un vector disperso sobre el vocabulario de 250.004 tokens de XLM-R que describe esa palabra en ese contexto concreto. Es, por tanto, un embedding de palabra en contexto y no de oración.

El modelo se construye sobre facebook/xlm-roberta-xl, un transformer de 3.500 millones de parámetros, y se afina con LoRA de rango 16 más el entrenamiento completo de los embeddings de marcador y la cabeza MLM. La innovación clave es el pooling sobre el span marcado: la cabeza MLM se aplica únicamente a los tokens marcados y se centran los logits, lo que evita materializar un tensor de logits de tamaño [batch, seq, 250k] y permite leer el vector resultante directamente como una lista de palabras.

Su relevancia práctica está en tareas de desambiguación léxica (word-sense disambiguation) y semántica léxica: obtiene 97,85 de average precision en el test de MCL-WiC en inglés, el mejor checkpoint de la familia LexSPLADE en esa prueba. Está entrenado solo con datos en inglés, por lo que su rendimiento multilingüe es notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa XL) con cabeza MLM y pooling de span marcado (SPLADE) |
| Parametros totales | 3.480.498.324 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por `max_seq_length` de XLM-R; los marcadores deben quedar dentro) |
| Tipos de cuantizacion | no disponible (pesos en bf16 en el repo; compatible con cuantizacion estándar de transformers, no verificada) |
| Idiomas soportados | en (entrenado solo en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/xlm-roberta-xl, un transformer encoder de 3.500 millones de parámetros con vocabulario de 250.004 tokens. El ajuste fino se realizó con LoRA de rango 16 y learning rate 2e-4 manteniendo la base en bf16; los embeddings de marcador y la cabeza MLM se entrenaron de forma completa y los adaptadores se fusionaron en el checkpoint final. El módulo de pooling personalizado (`modeling_lexsplade.py`) aplica la cabeza MLM solo a los tokens del span marcado y centra los logits con z = 2,5 (resta de la media y suma de 2,5 veces la desviación típica antes de la ReLU).

El entrenamiento usó 31.914 pares de palabra en contexto con la misma lema, combinando datos silver verificados por LLM y el conjunto de entrenamiento de MCL-WiC. La función de pérdida combina AnglE loss sobre los vectores dispersos de la palabra objetivo, un regularizador de FLOPS de SPLADE (1e-3) y un término de Barlow Twins sobre la representación densa del span. Se enmascaran tokens especiales, stop words y tokens sin letra ni dígito. Semilla 42. El resultado es un vector con una media de 432 dimensiones no nulas de 250.004 por uso en el test de MCL-WiC.

## Capacidades

- Generación de embeddings de palabra en contexto: devuelve un vector disperso sobre el vocabulario que describe la palabra marcada en su oración.
- Lectura directa del vector como palabras: las dimensiones son entradas del vocabulario, por lo que se pueden inspeccionar los tokens de mayor peso.
- Desambiguación léxica (word-sense disambiguation): distingue sentidos de una misma palabra según el contexto.
- Similitud semántica a nivel de palabra: comparación mediante similitud coseno entre vectores de uso.
- Extracción de características (pipeline `feature-extraction`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas: entrenado solo en inglés.

## Casos de uso

- Desambiguación léxica en pipelines de PLN: marcar una palabra polisémica y comparar su vector de uso con vectores de referencia de cada sentido para asignar el sentido correcto, aprovechando los 97,85 AP en MCL-WiC test.
- Construcción de diccionarios y tesauros computacionales: agrupar usos de una palabra por similitud de sus vectores dispersos para generar clústeres de sentidos de forma no supervisada.
- Búsqueda léxica expandida: usar las dimensiones activas del vector (palabras asociadas) como términos de expansión en un motor de búsqueda tipo SPLADE.
- Análisis de corpus lingüísticos: extraer representaciones de uso de palabras concretas en miles de oraciones para estudios de semántica distribucional.
- Sistemas de preguntas y respuestas léxicas: comparar el vector de una palabra de la consulta con el de candidatos del corpus para resolver ambigüedades antes del ranking.
- Evaluación y anotación asistida de datasets de WiC: generar puntuaciones de similitud entre pares de usos para priorizar revisiones humanas.
- Filtrado de términos en clasificación de textos: representar términos clave en contexto y usar las dimensiones activas como características léxicas interpretables.

## Benchmarks y rendimiento

| Conjunto | AP |
|---|---|
| MCL-WiC test (en) | 97,85 |
| MCL-WiC dev (en) | 96,80 |
| crosslemma dev | 95,63 |
| MCL-WiC cross-lingual (en-ar / en-fr / en-ru / en-zh), media de 3 semillas | 87,35 ± 2,75 |
| MCL-WiC cross-lingual, esta semilla | 85,43 |

Sobre tres semillas (42, 43, 44) la misma receta da 97,55 ± 0,35 AP en MCL-WiC test; este checkpoint es el mejor de las tres. Media de dimensiones no nulas por uso en MCL-WiC test: 432 de 250.004.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB en bf16 (3,5B parámetros); en fp32 serían unos 14 GB.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; suficiente una RTX 4090 (24 GB) o RTX A6000 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-10 GB en bf16; en cuantización de 8 bits o inferior podría caber en 6 GB, aunque no está verificada.
- Opciones de despliegue: sentence-transformers con `SparseEncoder` y `trust_remote_code=True`; el módulo personalizado de pooling requiere cargar `modeling_lexsplade.py` del repo. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de memoria: los vectores son de 250.004 dimensiones; conviene mantenerlos dispersos o densificar pocos a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MCL-WiC test (en) AP | Licencia | Notas |
|---|---|---|---|---|---|
| jadermcs/lexsplade-xlm-roberta-xl-silver | 3,5B | no disponible | 97,85 | apache-2.0 | Solo inglés; mejor checkpoint de la familia |
| jadermcs/lexsplade-xlm-roberta-xl-silver-xllexeme | 3,5B | no disponible | 97,58 ± 0,12 | apache-2.0 | Continuado en multilingüe; 93,28 ± 0,65 cross-lingual |
| jadermcs/lexsplade-xlm-roberta-large-silver | no disponible (XLM-R large) | no disponible | no disponible | apache-2.0 | Misma receta y datos, base menor |
| jadermcs/lexsplade-roberta-large-silver-wic-wnbags | no disponible (RoBERTa large) | no disponible | no disponible | apache-2.0 | Base RoBERTa-large |
| jadermcs/lexsplade-bert-large-silver | no disponible (BERT large) | no disponible | no disponible | apache-2.0 | Base BERT-large |

## Limitaciones y advertencias

- Entrenado solo con datos en inglés: el rendimiento cross-lingual cae a 85,43 AP en esta semilla, el más bajo de las tres evaluadas. Para texto no inglés se recomienda la variante xllexeme.
- Si los marcadores `<t>` … `</t>` quedan fuera de `max_seq_length` por truncamiento, el pooling recurre a la oración completa y devuelve un embedding de oración en lugar de uno de palabra, lo que produce resultados silenciosamente incorrectos.
- Requiere `trust_remote_code=True` y ejecutar código personalizado del repo (`modeling_lexsplade.py`); conviene auditar ese código antes de usarlo en producción.
- Los vectores de 250.004 dimensiones pueden consumir mucha memoria si se densifican en lote; hay que gestionarlos como dispersos.
- Riesgo de alucinación no aplica directamente (no es un modelo generativo), pero la calidad depende de la verificación silver de los datos de entrenamiento.
- Las métricas de accuracy se omiten en la model card por estar ajustadas sobre el split evaluado; solo se reporta average precision.
- Licencia apache-2.0 permite uso comercial, pero el modelo base facebook/xlm-roberta-xl debe verificarse por separado.
- No se documentan sesgos específicos; al ser un encoder léxico entrenado con datos silver verificados por LLM, puede heredar sesgos de ese proceso de anotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver
- Variante multilingüe: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver-xllexeme
- Variante con vocabulario Longman: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver-ldv
- Variante XLM-R large: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-large-silver
- Variante RoBERTa large: https://huggingface.co/jadermcs/lexsplade-roberta-large-silver-wic-wnbags
- Variante BERT large: https://huggingface.co/jadermcs/lexsplade-bert-large-silver
- Modelo base: https://huggingface.co/facebook/xlm-roberta-xl
