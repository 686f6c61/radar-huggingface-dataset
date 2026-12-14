# FinText/Synthetic_BERT_FLS

## Resumen

BERTsyn-FLS es un clasificador basado en BERT para la deteccion a nivel de frase de declaraciones prospectivas (*forward-looking statements*, FLS) en texto financiero. Lo desarrolla el equipo FinText inicializando el modelo `google-bert/bert-base-uncased` y afinandolo sobre una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso, cubriendo tres categorias: FLS no especificas, no FLS y FLS especificas.

El modelo aborda la escasez de etiquetas en analisis de texto financiero mediante el marco generate-tag-consensus presentado en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). Es relevante porque automatiza una tarea de extraccion de informacion clave para el analisis de riesgo, la deteccion de guias de resultados y el procesamiento de informes corporativos (10-K, 10-Q, notas de prensa), donde la supervision manual es costosa.

Se distribuye con licencia Apache 2.0, en formato de pesos de `transformers` (repo de 1,3 GB), con soporte para `text-classification` y despliegue mediante text-embeddings-inference. El modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, `bert-base-uncased`) |
| Parametros totales | 110 millones (arquitectura base BERT; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximo de `bert-base-uncased`; no se explicita en la model card) |
| Tipos de cuantizacion | No disponible (pesos estandar de `transformers`; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de `transformers` (safetensors/PyTorch; repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (`bert-base-uncased`) afinado para clasificacion de secuencias a nivel de frase. La cabeza de clasificacion produce tres etiquetas: `LABEL_0` (FLS no especifica), `LABEL_1` (no FLS) y `LABEL_2` (FLS especifica).

El entrenamiento se realiza sobre una muestra equilibrada de frases financieras sinteticas generadas y etiquetadas mediante un marco de generate-tag-consensus, que construye supervision sintetica cuando las etiquetas reales son escasas. No se detallan en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de RLHF/DPO (poco habituales en un clasificador BERT).

## Capacidades

- Clasificacion de texto a nivel de frase en tres categorias: FLS no especifica, no FLS y FLS especifica.
- Deteccion de declaraciones prospectivas en texto financiero en ingles (guias de resultados, previsiones, expectativas).
- Integracion directa con el pipeline `text-classification` de `transformers`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de informes 10-K y 10-Q: extraer y clasificar frases prospectivas para medir la proporcion de guias especificas frente a no especificas en la seccion de discusion y analisis de la gerencia, lo que ayuda a evaluar la transparencia de las previsiones.
- Deteccion de guias de resultados en notas de prensa: procesar comunicados trimestrales y separar afirmaciones sobre el futuro de hechos historicos, alimentando alertas para analistas.
- Investigacion academica en finanzas: construir variables de intensidad de FLS especificas por empresa y periodo para estudios de volatilidad, coste de capital o comportamiento de analistas.
- Monitorizacion de riesgo regulatorio: identificar declaraciones prospectivas que puedan requerir *safe harbor* en comunicaciones corporativas y revisar su formulacion.
- Enriquecimiento de pipelines de NLP financiero: clasificar frases antes de tareas posteriores de extraccion de entidades o analisis de sentimiento, filtrando el ruido de frases no prospectivas.
- Procesamiento por lotes de grandes volumenes de documentos: al ser un BERT base de 110 millones de parametros, permite inferencia rapida y economica sobre corpus extensos en GPU de consumo o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1,5 GB en precision completa (FP32) y menos de 0,5 GB en FP16 o int8, dado el tamano de BERT base (110 millones de parametros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU para cargas moderadas.
- Cabe en GPU de consumo sin problemas, incluidas GPUs integradas con suficiente memoria o incluso CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference, endpoints compatibles; tambien es viable exportarlo a ONNX o cuantizarlo para llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera inferencia de milisegundos por frase en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERTsyn-FLS (FinText) | 110 M (BERT base) | 512 tokens | Clasificacion FLS en 3 clases | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI/finbert) | 110 M | 512 tokens | Sentimiento financiero | Apache 2.0 | Hugging Face |
| Modelos LLM generativos (p. ej. Llama, Mistral) | 7 B+ | 4k-128k tokens | Clasificacion zero-shot mediante prompting | Variable | Hugging Face |

No se dispone de comparativas de rendimiento publicadas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con frases sinteticas etiquetadas por consenso; puede presentar sesgos derivados del generador y del esquema de etiquetado sintetico, y su generalizacion a texto financiero real no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido generativo, pero si riesgo de clasificacion erronea en frases ambiguas o con lenguaje figurado.
- Solo soporta ingles; no se ha validado en otros idiomas.
- Contexto limitado a 512 tokens (maximo de BERT base), por lo que frases o parrafos largos deben truncarse o dividirse.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base y del articulo asociado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion en produccion.
- No se han publicado metricas de evaluacion (F1, precision, recall) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_FLS
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Articulo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
