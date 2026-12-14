# fin-ai-lab/tfwm-byol

## Resumen

TFWM encoder — BYOL es un codificador auto-supervisado para series temporales financieras de alta frecuencia, publicado por fin-ai-lab como parte del proyecto *Towards Financial World Modeling* (TFWM). No es un modelo generativo de lenguaje: es un extractor de características (`pipeline_tag: feature-extraction`) que transforma ventanas de datos de mercado a 1 Hz en representaciones vectoriales densas, pensadas para alimentar sondas de forecasting o análisis de espacio latente.

El modelo emplea un backbone Transformer de 12 capas, anchura 384, 6 cabezas de atención, MLP de 1536 y tamaño de parche 8, con posiciones sinusoidales, sumando aproximadamente 22 millones de parámetros. Se entrena con el objetivo BYOL (Bootstrap Your Own Latent, Grill et al., 2020), donde el par positivo son dos deformaciones temporales (time warps) de una misma ventana, la misma vista que usa LeJEPA Time Warping.

Es relevante porque forma parte de una comparación controlada de 18 codificadores que comparten backbone y presupuesto de entrenamiento (12 pasadas sobre los mismos tramos de seis meses), de modo que las diferencias de rendimiento se atribuyen al objetivo de entrenamiento y no a la escala. El repositorio distribuye cinco checkpoints, uno por mes de evaluación, cada uno entrenado sobre los seis meses inmediatamente anteriores y sin haber visto nunca el mes evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de parches de 8 muestras a 1 Hz; longitud exacta no especificada) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en `model.pt`) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | `other`, nombre `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |
| Canales de entrada | 20 (9 de mercado + 11 de informacion de vista) |
| Pooling por defecto | `mean` (configurable a `last` para sondas de forecasting) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El backbone es un Transformer encoder estándar de 12 capas con anchura 384, 6 cabezas de atención y MLP de 1536, que tokeniza la serie temporal en parches de 8 muestras y añade codificación posicional sinusoidal. La entrada son 20 canales: 9 canales de mercado a 1 Hz de sesión regular de renta variable estadounidense (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de la ventana).

El entrenamiento es auto-supervisado con BYOL: dos vistas aumentadas de la misma ventana (deformaciones temporales) se codifican con una red online y una red target con media móvil, y se aprende a predecir la representación de una desde la otra. El régimen es de 12 pasadas sobre un tramo de seis meses, con LR base 0,0005, weight decay 0,05 y batch 128. Los datos provienen de `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, carpeta `1Hz_mosaic_mnth/`, con un registro por ticker-día sobre una rejilla de 1 Hz rellenada y barajado dentro de cada mes. El pooling usado en entrenamiento y almacenado en `config.json` es `mean`.

## Capacidades

- Extracción de embeddings de ventanas de datos de mercado a 1 Hz (representaciones latentes de 384 dimensiones por parche).
- Lectura con pooling `mean` (análisis de espacio latente) o `last` (estado en el instante de decisión, para sondas de forecasting).
- Sondas de forecasting lineales sobre las representaciones congeladas.
- Análisis de similitud y estructura del espacio latente entre ventanas de mercado.
- Procesamiento de datos con estructura de libro de órdenes (bid/ask, tamaños, volumen, VWAP, high/low).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un codificador de características.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en representación de series financieras: usar los embeddings como entrada a sondas lineales para predecir retornos o volatilidad futura, aprovechando que el checkpoint no ha visto el mes de evaluación y evita fuga de información.
- Comparación de objetivos de aprendizaje auto-supervisado: al compartir backbone y presupuesto con los otros 17 codificadores de la colección TFWM, permite aislar el efecto de BYOL frente a LeJEPA, TS2Vec, TF-C y otros.
- Detección de regímenes de mercado: agrupar embeddings de ventanas con pooling `mean` y analizar la estructura del espacio latente para identificar cambios de régimen.
- Feature engineering para modelos supervisados: sustituir indicadores técnicos manuales por representaciones aprendidas de 20 canales de microestructura.
- Análisis de microestructura del libro de órdenes: los canales de bid/ask y tamaños permiten estudiar presión de compra/venta y liquidez a resolución de un segundo.
- Validación de pipelines de datos de mercado: el código del proyecto descarga y entrena los meses necesarios, y los `examples/` reentrenan dos codificadores desde cero y verifican el resultado contra estos pesos, lo que sirve como test de integridad del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper *Towards Financial World Modeling* (TFWM) para la comparación de los 18 codificadores, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para un modelo de ~22 M de parámetros en fp32; no se especifica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `model.pt`), o mediante el código del proyecto (`market_jepa.eval.checkpoints.load_encoder`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo SSL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — BYOL | ~22 M | no disponible | BYOL (time warping) | derived-market-data | Hugging Face, 5 checkpoints |
| Otros 17 codificadores TFWM | mismo backbone (~22 M) | no disponible | LeJEPA, TS2Vec, TF-C y otros | misma coleccion | Hugging Face (coleccion TFWM) |
| Alternativas fuera de TFWM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con los otros 17 codificadores de la colección *TFWM Pre-Trained Encoders*, que comparten arquitectura, datos y presupuesto de entrenamiento, y difieren únicamente en el objetivo. No se dispone de datos de benchmarks para comparar numéricamente con alternativas externas.

## Limitaciones y advertencias

- Licencia `derived-market-data`: restringe el uso por derivar de datos de mercado; conviene revisar los términos antes de cualquier uso comercial.
- El checkpoint `2019-09/` se entrenó sobre un tramo (2019-03 a 2019-08) fuera del dataset publicado (Market-1T cubre 2019-07 a 2020-12), por lo que no puede reentrenarse desde los datos liberados.
- Solo cubre renta variable estadounidense en sesión regular a 1 Hz; no está validado para otros mercados, otros activos ni otras frecuencias.
- El pooling por defecto es `mean`; para sondas de forecasting hay que forzar `.pool = "last"` en cada sub-backbone tras cargar (incluidos `swa_backbone` en TS2Vec y `freq_backbone` en TF-C), lo que es una fuente habitual de error.
- Riesgo de sobreajuste a los regímenes de mercado de 2019-2020; el periodo incluye la crisis de marzo de 2020, lo que puede sesgar las representaciones hacia condiciones de alta volatilidad.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones; cualquier expectativa de ese tipo es un mal uso.
- Sin datos publicados de benchmarks ni de latencia, la evaluación de su calidad relativa requiere consultar el paper TFWM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-byol
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset Market-1T-1Hz-2019H2-2020-dense: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Carpeta de datos 1Hz_mosaic_mnth: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
