# fin-ai-lab/tfwm-cost

## Resumen

TFWM encoder — CoST es un codificador de series temporales financieras desarrollado por fin-ai-lab dentro del proyecto *Towards Financial World Modeling* (TFWM). No es un modelo generativo de lenguaje, sino un extractor de características (`feature-extraction`) que transforma datos de mercado de alta frecuencia (1 Hz) en representaciones latentes útiles para tareas posteriores de predicción y análisis. Emplea el objetivo auto-supervisado CoST (Woo et al., 2022), basado en aprendizaje contrastivo con desenredo de representaciones de tendencia y estacionalidad.

El modelo forma parte de un conjunto de 18 codificadores comparados en el trabajo TFWM. Todos comparten la misma columna vertebral —un transformer de 12 capas, anchura 384, 6 cabezas y unos 22 millones de parámetros— y se entrenan con 12 pasadas sobre los mismos tramos de seis meses, de modo que las diferencias entre ellos provienen fundamentalmente de la función de pérdida. El repositorio publica cinco checkpoints, uno por mes de evaluación, cada uno entrenado exclusivamente con los seis meses inmediatamente anteriores y sin haber visto nunca el mes de evaluación.

Su relevancia radica en que ofrece pesos preentrenados sobre datos de renta variable estadounidense en horario regular a 1 Hz, un régimen de datos poco cubierto por modelos públicos, y en que sirve como referencia reproducible para comparar objetivos de aprendizaje auto-supervisado en dominios financieros. La licencia es `derived-market-data` (derivada de datos de mercado), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales) |
| Parámetros totales | ~22M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (definida por el patch 8 sobre la rejilla de 1 Hz; no se especifica el número de parches) |
| Tipos de cuantización | no disponible (pesos `model.pt` en precisión nativa de PyTorch) |
| Idiomas soportados | no aplica (modelo numérico sobre series temporales; no procesa texto) |
| Licencia | `derived-market-data` (licencia `other`, derivada de datos de mercado) |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y posiciones sinusoidales, que opera sobre parches de longitud 8. La entrada son datos de renta variable estadounidense en horario regular a 1 Hz: 9 canales de mercado (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), lo que da 20 canales en total.

El objetivo de entrenamiento es CoST: aprendizaje contrastivo que desenreda representaciones estacionales y de tendencia. Cada checkpoint se entrena con 12 pasadas sobre un tramo de seis meses, con LR base 0,001, weight decay 0,05 y batch de 128. Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, en concreto del directorio `1Hz_mosaic_mnth/`, con un ticker-día por registro sobre una rejilla de 1 Hz rellenada y barajado dentro de cada mes. El pooling configurado en entrenamiento es `mean`.

Los cinco checkpoints publicados son: `2019-09` (entrenado 2019-03 a 2019-08; su tramo de entrenamiento queda fuera de los datos liberados, por lo que no es reproducible desde el dataset), `2020-01` (2019-07 a 2019-12), `2020-08` (2020-02 a 2020-07), `2020-09` (2020-03 a 2020-08) y `2020-12` (2020-06 a 2020-11). Cada carpeta incluye `config.json`, `model.pt` y `train_meta.json` con la configuración resuelta, el tramo de entrenamiento y los ajustes de normalización por vista.

## Capacidades

- Extracción de características (embeddings) de series temporales financieras de alta frecuencia a 1 Hz.
- Representación desenredada de componentes de tendencia y estacionalidad gracias al objetivo CoST.
- Dos modos de lectura: embedding del último parche (`pool="last"`), que representa el estado en el instante de decisión, y media sobre parches (`pool="mean"`) para análisis latentes.
- Soporte de sondas de predicción (forecasting probes) aguas abajo sobre los embeddings extraídos.
- Integración con el código del proyecto mediante `load_encoder(ckpt, pool=...)`.
- Carga directa como state dict de PyTorch sin dependencia del código del proyecto.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en representaciones financieras: usar los embeddings como entrada de sondas lineales o no lineales para predecir rendimientos futuros en el mes de evaluación, aprovechando que cada checkpoint nunca vio ese mes.
- Comparación de objetivos auto-supervisados: al compartir backbone y datos con los otros 17 codificadores de TFWM, permite aislar el efecto de la función de pérdida en el rendimiento aguas abajo.
- Detección de regímenes de mercado: los embeddings de ventana pueden alimentar un clasificador de régimen (alta/baja volatilidad, tendencia/rango) entrenado sobre los vectores extraídos.
- Análisis de microestructura: los canales de bid/ask, tamaños y volumen a 1 Hz permiten construir características de liquidez y presión de órdenes para estudios de impacto de mercado.
- Construcción de factores latentes: agregar embeddings medios por ticker-día para generar factores no supervisados que se incorporen a modelos multifactor.
- Reproducción de experimentos: los scripts `examples/` del repositorio reentrenan dos codificadores desde cero y verifican el resultado contra estos pesos, útil para validar pipelines de investigación.
- Prototipado de señales en investigación cuantitativa: extraer características con `pool="last"` en el instante de decisión y evaluar su poder predictivo antes de invertir en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~22M parámetros, los pesos en fp32 ocupan aproximadamente 88 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El cuello de botella será el volumen de datos de entrada, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo (state dict), con el código del proyecto `fin-ai-lab/tfwm`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo SSL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — CoST (este) | ~22M | no disponible | CoST (contrastivo, tendencia/estacionalidad) | `derived-market-data` | Hugging Face, 5 checkpoints |
| Otros 17 encoders TFWM | ~22M (mismo backbone) | no disponible | Varios (p. ej. TS2Vec, TF-C) | `derived-market-data` | Colección TFWM Pre-Trained Encoders |
| Alternativas fuera de TFWM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con los otros 17 codificadores de la misma colección, que comparten backbone, datos y número de pasadas, y difieren solo en el objetivo de entrenamiento. No se dispone de información sobre modelos externos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones y no soporta tool calling ni razonamiento multi-paso.
- Dominio restringido a renta variable estadounidense en horario regular a 1 Hz; no se documenta su validez para otros mercados, clases de activo o frecuencias.
- El checkpoint `2019-09` no puede reentrenarse desde el dataset liberado, ya que su tramo de entrenamiento (2019-03 a 2019-08) queda fuera de la cobertura de Market-1T (2019-07 a 2020-12).
- El pooling almacenado en `config.json` es `mean` para todos los codificadores auto-supervisados; para obtener la lectura del último parche hay que asignar `.pool = "last"` manualmente en cada sub-backbone tras la carga, incluidos `swa_backbone` en TS2Vec y `freq_backbone` en TF-C.
- La licencia `derived-market-data` es una licencia `other` derivada de datos de mercado; no se detallan en la información disponible los términos exactos para uso comercial, por lo que debe revisarse antes de cualquier despliegue productivo.
- Riesgo de sobreajuste a los regímenes de 2019-2020, un periodo que incluye el shock de la COVID-19; el comportamiento fuera de ese rango no está documentado.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden reflejar sesgos y artefactos de los datos de mercado subyacentes (relleno de la rejilla, tickers concretos, horario regular únicamente).
- No se documentan sesgos conocidos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-cost
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Directorio de datos usado: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
