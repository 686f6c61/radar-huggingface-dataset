# FinText/Synthetic_FinBERT_Sentiment

## Resumen

FinBERTsyn-Sentiment es un clasificador de sentimiento a nivel de frase para texto financiero en inglés, desarrollado por FinText. Se inicializa a partir de `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre corpus financiero, y se ajusta finamente sobre una muestra equilibrada de 1.500 frases financieras sintéticas etiquetadas por consenso, con 500 observaciones en cada una de las tres clases: Negative, Neutral y Positive. El modelo recibe una frase del dominio financiero y devuelve una de esas tres categorías.

La relevancia del modelo reside en su método de supervisión: las etiquetas se construyen mediante el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026), lo que permite entrenar un clasificador financiero cuando las etiquetas reales son escasas. El repositorio ocupa 1,3 GB y se distribuye con la librería `transformers`, con pipeline `text-classification` y compatibilidad con Text Embeddings Inference y endpoints.

Se trata de un modelo encoder-only de tamaño base (arquitectura BERT), con idioma declarado inglés y sin licencia especificada en la información disponible. Su uso previsto es la clasificación de sentimiento en titulares, comunicados, informes y otros textos financieros cortos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (encoder transformer), inicializado desde yiyanghkust/finbert-pretrain |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch / safetensors vía transformers (formato exacto no disponible) |

## Arquitectura y entrenamiento

El modelo es un clasificador BERT para secuencias de texto, derivado del checkpoint `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre un corpus financiero. Sobre esa base se realiza un ajuste fino para clasificación de sentimiento con tres etiquetas (Negative, Neutral, Positive), sin información disponible sobre hiperparámetros, número de épocas, longitud máxima de secuencia ni detalles de la cabeza de clasificación.

El entrenamiento se apoya en supervisión sintética: se generan frases financieras, se etiquetan y se aplica un esquema de consenso (generate–tag–consensus) para obtener la etiqueta final. El conjunto de ajuste es una muestra equilibrada de 1.500 frases, con 500 por clase. No se indica en la información disponible si hubo fases adicionales de RLHF, DPO u otras técnicas de alineación, ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación de sentimiento a nivel de frase en texto financiero en inglés, con tres clases: Negative, Neutral y Positive.
- Procesamiento de titulares, comunicados de resultados, informes y fragmentos breves de texto financiero.
- Integración sencilla con `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles, según las etiquetas del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de sentimiento de titulares financieros: el modelo clasifica titulares de prensa económica en Negative, Neutral o Positive, lo que permite construir series temporales de sentimiento por empresa o sector para investigación cuantitativa.
- Monitorización de comunicados de resultados: se pueden procesar frases de notas de prensa y presentaciones para detectar tono negativo o positivo en segmentos concretos, con salida directa por frase.
- Señales de riesgo en informes: clasificar fragmentos de informes anuales o llamadas de resultados para marcar pasajes con sentimiento negativo que requieran revisión humana.
- Enriquecimiento de datasets financieros: etiquetar automáticamente corpus de noticias para alimentar modelos posteriores de predicción o sistemas de alertas, aprovechando la supervisión sintética con la que fue entrenado.
- Filtrado previo en pipelines de análisis de mercado: usar el clasificador como primera etapa para descartar o priorizar documentos antes de aplicar modelos más costosos.
- Investigación académica en NLP financiero: servir como línea base reproducible para comparar métodos de etiquetado sintético frente a etiquetado manual, dado que el modelo y el artículo asociado documentan el marco generate–tag–consensus.
- Integración en servicios de API: al ser compatible con Text Embeddings Inference y endpoints, puede desplegarse como servicio de clasificación de sentimiento para aplicaciones internas de análisis financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,3 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo con cuantización o incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no disponible; por el tamaño del repositorio, es plausible su ejecución en GPUs de consumo tipo RTX 3060/4090 y en GPUs de centro de datos (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se especifican requisitos exactos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinBERTsyn-Sentiment (FinText) | no disponible (BERT base) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 22 descargas |
| yiyanghkust/finbert-pretrain | no disponible (BERT base) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| FinBERT (ProsusAI) | no disponible (BERT base) | no disponible | no disponible | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable; la tabla recoge únicamente la relación de dependencia con el checkpoint base y una alternativa conocida de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datos sintéticos, el modelo puede heredar sesgos del generador y del esquema de consenso.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas erróneas en frases ambiguas o con sentimiento mixto.
- Limitaciones de contexto o idioma: solo inglés; la longitud máxima de contexto no está especificada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para producción: el ajuste se realizó sobre solo 1.500 frases sintéticas equilibradas, lo que puede limitar la generalización a distribuciones reales desbalanceadas; se recomienda validar con datos propios antes de desplegar.
- El mapeo de etiquetas es LABEL_0: Negative, LABEL_1: Neutral, LABEL_2: Positive, y debe respetarse en la integración.
- El repositorio tiene pocas descargas (22) y ningún like, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Sentiment
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Artículo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
