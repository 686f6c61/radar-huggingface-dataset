# fin-ai-lab/tfwm-dino

## Resumen

TFWM encoder — DINO es un codificador auto-supervisado para datos de mercado de alta frecuencia, desarrollado por fin-ai-lab y publicado como parte del trabajo *Towards Financial World Modeling* (TFWM). No es un modelo generativo: es un extractor de características (`feature-extraction`) que transforma ventanas de datos de mercado de 1 Hz en embeddings vectoriales útiles para tareas posteriores de predicción y análisis latente. El modelo aplica autodestilación DINO (Caron et al., 2021) sobre pares positivos construidos mediante dos deformaciones temporales (time warps) de una misma ventana de mercado.

El backbone es un transformer de 12 capas, anchura 384, 6 cabezas de atención, MLP de 1536 y tamaño de parche 8, con posiciones sinusoidales, lo que suma aproximadamente 22 millones de parámetros. La entrada son 20 canales: 9 canales de mercado (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume y n) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de la ventana).

Es relevante porque forma parte de una comparativa controlada de 18 codificadores que comparten backbone y presupuesto de entrenamiento (12 pasadas sobre los mismos tramos de seis meses), de modo que las diferencias de rendimiento se atribuyen principalmente al objetivo de entrenamiento. El repositorio incluye cinco checkpoints, uno por mes de evaluación, cada uno entrenado exclusivamente con los seis meses inmediatamente anteriores, lo que permite evaluaciones fuera de muestra estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (definida por la ventana de entrada en parches de 8 muestras a 1 Hz) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada numerica de series temporales) |
| Licencia | other, con nombre `derived-market-data` (datos de mercado derivados) |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El codificador es un transformer encoder estándar con tokenización por parches de 8 muestras sobre la rejilla regular de 1 Hz, lo que reduce la secuencia de entrada a un token por cada 8 segundos de mercado. Sobre esa representación se aplica el objetivo DINO de autodestilación: un estudiante y un profesor EMA (exponential moving average) procesan dos vistas aumentadas de la misma ventana, donde el aumento es una deformación temporal (time warping), la misma vista empleada por LeJEPA Time Warping. El checkpoint almacena los tres componentes (`student`, `ema`, `center`).

Los datos de entrenamiento provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, concretamente del directorio `1Hz_mosaic_mnth/`, con un registro por ticker-día sobre la rejilla rellena de 1 Hz y barajado dentro de cada mes. El calendario de entrenamiento consiste en 12 pasadas sobre un tramo de seis meses, con learning rate base 0,0005, weight decay 0,05 y batch de 128. El pooling configurado y usado durante el entrenamiento es `mean`. Los cinco checkpoints cubren las ventanas 2019-03→2019-08 (evaluado en 2019-09), 2019-07→2019-12 (2020-01), 2020-02→2020-07 (2020-08), 2020-03→2020-08 (2020-09) y 2020-06→2020-11 (2020-12); el primero queda fuera del rango del dataset publicado y no puede reentrenarse a partir de él.

## Capacidades

- Extracción de embeddings de ventanas de datos de mercado de alta frecuencia (1 Hz) para acciones estadounidenses en sesión regular.
- Representación de estado en el instante de decisión mediante lectura del último parche (`pool="last"`), pensada para sondas de forecasting.
- Representación agregada de la ventana mediante media de parches (`pool="mean"`), pensada para análisis del espacio latente.
- Aprendizaje auto-supervisado sin etiquetas, lo que permite aprovechar datos de mercado sin anotar.
- Invariancia parcial a deformaciones temporales gracias al objetivo DINO con pares de time warping.
- Integración con el código del proyecto `fin-ai-lab/tfwm` mediante `load_encoder(ckpt, pool=...)`.
- Carga directa como state dict de PyTorch sin dependencia del código del proyecto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es exclusivamente un extractor de características numéricas.

## Casos de uso

- Predicción de retorno a corto plazo: usar el embedding del último parche (`pool="last"`) como entrada a una sonda lineal o a un modelo ligero de forecasting para predecir el movimiento del precio en el siguiente intervalo, aprovechando que la lectura captura el estado en el instante de decisión.
- Detección de regímenes de mercado: aplicar `pool="mean"` sobre ventanas y agrupar los embeddings (clustering, PCA) para identificar fases de volatilidad, liquidez o microestructura diferenciadas, sin necesidad de etiquetas.
- Construcción de factores latentes para carteras sistemáticas: emplear los embeddings como features en modelos de ranking cross-sectional de activos, combinándolos con factores clásicos.
- Análisis de microestructura: estudiar cómo varían los embeddings ante cambios en spread, tamaños de bid/ask y volumen, usando los 9 canales de mercado como entrada controlada.
- Evaluación fuera de muestra rigurosa: usar los checkpoints por mes (por ejemplo `2020-12/`, entrenado en 2020-06→2020-11) para validar pipelines de research sin fuga de información temporal.
- Benchmarking de objetivos auto-supervisados: comparar este codificador DINO con los otros 17 del mismo backbone y presupuesto para decidir qué objetivo conviene en una tarea financiera concreta.
- Filtrado y priorización de señales en pipelines de ejecución: calcular embeddings en tiempo casi real para puntuar ventanas recientes y descartar aquellas con patrones ya vistos o anómalos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper *Towards Financial World Modeling* (TFWM) para las comparativas entre los 18 codificadores, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~22 M de parámetros en fp32 los pesos ocupan aproximadamente 88 MB, y el cuello de botella es la longitud de la secuencia de entrada, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o incluso una GPU de gama media es suficiente. A100/H100 solo tendrían sentido para procesar grandes volúmenes en batch.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre para lotes pequeños; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga de `model.pt` como state dict) o el cargador del proyecto `fin-ai-lab/tfwm`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — DINO | ~22 M | no disponible | DINO (autodestilación con time warping) | other (`derived-market-data`) | Hugging Face, 5 checkpoints |
| Otros 17 encoders TFWM | mismo backbone (~22 M) | no disponible | distintos objetivos SSL | misma colección | colección TFWM Pre-Trained Encoders |
| LeJEPA Time Warping | no disponible | no disponible | time warping (referencia del aumento) | no disponible | citado en la model card |

La comparación más directa es con los otros 17 codificadores de la colección TFWM, que comparten backbone, datos y presupuesto de entrenamiento, por lo que aíslan el efecto del objetivo. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes. Cualquier uso conversacional es un error de categoría.
- Sesgos conocidos: entrenado solo con acciones estadounidenses en sesión regular a 1 Hz entre 2019 y 2020, un periodo que incluye el shock de la COVID-19; puede no generalizar a otros mercados, horarios, frecuencias o regímenes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir señales espurias si se usan fuera de la distribución de entrenamiento o con normalizaciones distintas a las de `train_meta.json`.
- Limitaciones de contexto e idioma: la ventana de entrada está acotada por el diseño de parches y por los datos de entrenamiento; no hay soporte multilingüe ni de texto.
- Restricciones de licencia: la licencia `derived-market-data` es de tipo `other` y no es una licencia de código abierto estándar; conviene revisar los términos antes de cualquier uso comercial, especialmente por las obligaciones derivadas de los datos de mercado subyacentes.
- Caveat de producción: el checkpoint `2019-09/` se entrenó con datos fuera del dataset publicado y no puede reproducirse; no debe usarse como referencia de reproducibilidad.
- Caveat técnico: al cargar mediante `from_pretrained` se usa el pooling guardado en `config.json` (`mean`); para obtener la lectura del último parche hay que asignar `.pool = "last"` en cada sub-backbone tras la carga.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamaño total es de 1,2 GB para cinco checkpoints; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-dino
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Directorio de datos usado: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección de los 18 encoders TFWM: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Paper de referencia DINO (Caron et al., 2021): no disponible en la información proporcionada
- Paper *Towards Financial World Modeling*: no disponible enlace directo en la información proporcionada
