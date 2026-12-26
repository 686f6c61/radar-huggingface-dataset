# hardkazakh/kazakh-ai-text-detector

## Resumen

El kazakh-ai-text-detector es un clasificador de texto en kazajo desarrollado por hardkazakh que distingue entre tres clases: texto escrito por humanos, texto generado por IA y texto ofuscado por IA (reescrito o parafraseado por un modelo). Está construido mediante ajuste fino del preset de KerasHub `deberta_v3_base_multi`, derivado de microsoft/mdeberta-v3-base, y se distribuye como modelo de Keras, no como modelo de Transformers.

El modelo aborda un problema poco cubierto en lenguas de bajos recursos: la detección de texto sintético en kazajo. Se entrenó sobre el conjunto hardkazakh/kazakh-ai-text-detection, con 4.198 textos de entrenamiento y una longitud máxima de 256 tokens. En un conjunto de prueba de 900 textos alcanza una precisión del 0,896 y un F1 macro de 0,901, con F1 por clase de 0,886 (humano), 0,894 (generado por IA) y 0,924 (ofuscado por IA).

Su relevancia radica en que es uno de los pocos detectores publicados específicos para kazajo y en que documenta explícitamente sus límites de generalización: fue entrenado con texto de una sola familia de modelos (Qwen2.5) y, según el estudio asociado, detecta menos de la mitad (47,5 %) de los textos generados por un modelo distinto como Mistral-7B. Aun así, funciona como filtro preliminar en procesos de revisión, moderación o auditoría de contenidos en kazajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 multi, vía preset `deberta_v3_base_multi` de KerasHub) |
| Parametros totales | No disponible (base: microsoft/mdeberta-v3-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (los textos más largos se truncan) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kazajo (kk) |
| Licencia | MIT |
| Formato de pesos | Formato Keras/KerasHub (repo de 1,1 GB); no compatible con el `pipeline` de Transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de un encoder DeBERTa-v3 multilingüe sobre la librería KerasHub (`deberta_v3_base_multi`), configurado como clasificador de texto con tres etiquetas: 0 = Human, 1 = AI-Generated y 2 = AI-Obfuscated. La cabeza de clasificación produce logits que deben convertirse a probabilidades mediante softmax.

El entrenamiento se realizó sobre 4.198 textos del dataset hardkazakh/kazakh-ai-text-detection, con tasa de aprendizaje 2e-05, optimizador AdamW con decaimiento de pesos 0,01, tamaño de lote 16 y hasta 5 épocas con parada temprana. La longitud máxima de secuencia es de 256 tokens, por lo que cualquier texto más largo se recorta durante la inferencia. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto en kazajo en tres categorías: escrito por humano, generado por IA y ofuscado por IA (parafraseado o reescrito por un modelo).
- Devuelve puntuaciones por clase (logits y, tras softmax, probabilidades) explotables para umbrales de decisión personalizados.
- Uso directo con Keras y KerasHub mediante `TextClassifier.from_preset("hf://hardkazakh/kazakh-ai-text-detector")`.
- Inferencia por lotes de textos cortos (hasta 256 tokens por muestra).
- No dispone de generación de texto, razonamiento multi-paso, vision, audio ni tool calling; es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenidos en plataformas kazajo-parlantes: el modelo puede puntuar textos entrantes y marcar automáticamente aquellos con alta probabilidad de ser generados o reescritos por IA, con un umbral ajustable sobre la probabilidad de cada clase.
- Auditoría de trabajos académicos como señal auxiliar: sirve como primer filtro en procesos de revisión, combinado con revisión humana, teniendo presente que el propio autor desaconseja usarlo como única evidencia.
- Limpieza de corpus para entrenamiento de modelos en kazajo: filtrar textos sintéticos o parafraseados de un dataset antes de usarlo para ajuste fino o evaluación.
- Monitorización de medios y agregadores de noticias: detectar contenido redactado o reescrito automáticamente en kazajo para etiquetar flujos informativos.
- Detección de spam y contenido reescrito en foros y comentarios: el modelo clasifica textos cortos, aunque con menor fiabilidad en longitudes pequeñas, como advierte la model card.
- Investigación en procesamiento de lenguas de bajos recursos: línea base reproducible (licencia MIT, código en GitHub) para comparar detectores multilingües en kazajo.

## Benchmarks y rendimiento

Conjunto de prueba de 900 textos, semilla 42, modelo individual:

| Metrica | Valor |
|---|---|
| Accuracy | 0,896 |
| Macro F1 | 0,901 |

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Human | 0,843 | 0,933 | 0,886 |
| AI-Generated | 0,924 | 0,867 | 0,894 |
| AI-Obfuscated | 0,964 | 0,887 | 0,924 |

La model card indica que estos resultados corresponden a un único modelo (semilla 42) y que el paper asociado reporta cifras distintas al combinar varios modelos. No se han publicado en la información disponible otros benchmarks comparativos (por ejemplo, MMLU, HumanEval o GSM8K), lógicamente no aplicables a un clasificador de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,1 GB y el modelo base es mDeBERTa-v3-base, manejable en GPU de consumo, pero no se documenta el peso final tras el ajuste.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, cabría en GPU de consumo tipo RTX 3060/4060 o superiores, sin confirmación del autor.
- Opciones de despliegue: únicamente Keras/KerasHub, según la model card; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, y se advierte explícitamente de que no carga con el `pipeline` de Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hardkazakh/kazakh-ai-text-detector | Base mDeBERTa-v3 (no disponible) | 256 tokens | Accuracy 0,896; Macro F1 0,901 en 900 textos | MIT | Hugging Face, KerasHub |
| Detectores multilingües de texto IA (genéricos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detectores específicos para kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye resultados comparativos frente a otras alternativas; el propio autor señala que el paper asocia las cifras a una combinación de varios modelos, no a este modelo individual.

## Limitaciones y advertencias

- El autor prohíbe explícitamente usar el modelo como única evidencia de que alguien ha empleado IA, por ejemplo en casos de mala conducta académica.
- Sesgo de familia de modelos: entrenado con texto de Qwen2.5; según el estudio, este tipo de detector solo detectó el 47,5 % de los textos escritos por Mistral-7B.
- En el estudio, la mayoría de las nuevas paráfrasis generadas por IA se etiquetaron como AI-Generated en lugar de AI-Obfuscated, lo que indica confusión entre ambas clases ante material no visto.
- Resultados menos fiables en textos cortos.
- Longitud máxima de 256 tokens: los textos más largos se truncan, con pérdida de contexto.
- Soportado solo en kazajo (kk).
- Licencia MIT, por lo que permite uso comercial y modificación, siempre que se conserve la atribución; no obstante, no se documentan condiciones adicionales del dataset subyacente.
- Incompatibilidad con el `pipeline` de Transformers: obliga a usar Keras/KerasHub, lo que condiciona la integración en producción.
- Sin datos públicos de cuantización, latencia ni despliegue en servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardkazakh/kazakh-ai-text-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/hardkazakh/kazakh-ai-text-detection
- Código y resultados completos: https://github.com/hardkazakh/kazakh-ai-text-detection
- Modelo base: microsoft/mdeberta-v3-base
- Paper asociado: "Detecting AI-Generated and AI-Obfuscated Text in Kazakh: A Low-Resource Language Benchmark of Multilingual Transformers"
