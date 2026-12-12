# fin-ai-lab/tfwm-cpc

## Resumen

TFWM encoder — CPC es un codificador auto-supervisado para series temporales financieras de alta frecuencia, publicado por fin-ai-lab dentro del proyecto *Towards Financial World Modeling* (TFWM). Aplica Contrastive Predictive Coding (CPC) sobre un backbone Transformer de 12 capas y unos 22 millones de parámetros, entrenado con datos de renta variable estadounidense muestreados a 1 Hz durante la sesión regular. El modelo no genera texto ni responde instrucciones: su función es transformar ventanas de datos de mercado en embeddings útiles para predicción y análisis latente.

El modelo forma parte de una familia de 18 codificadores que comparten exactamente el mismo backbone y el mismo régimen de entrenamiento (12 pasadas sobre ventanas de seis meses), de modo que las diferencias entre ellos se reducen al objetivo de entrenamiento. Esto lo convierte en una pieza de referencia para comparar objetivos auto-supervisados en finanzas cuantitativas, más que en un producto listo para usar.

Su relevancia actual es metodológica: ofrece checkpoints independientes por mes de evaluación, cada uno entrenado exclusivamente con los seis meses anteriores, lo que permite hacer backtesting sin fuga de información temporal. Es un modelo de nicho, con cero descargas en el momento de redactar esta ficha, orientado a investigadores que trabajan con representaciones de mercado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (definida por la ventana de patches de entrada, no documentada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, `model.pt`) |
| Idiomas soportados | no aplica (modelo de series temporales, no lingüístico) |
| Licencia | `other`, con nombre `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` por checkpoint |

## Arquitectura y entrenamiento

El backbone es un Transformer de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y tamaño de patch 8, con codificación posicional sinusoidal. La entrada son 20 canales: 9 canales de mercado a 1 Hz (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana). El objetivo es CPC: un GRU resume los patches pasados y predice los embeddings de patches futuros frente a negativos, siguiendo la formulación de van den Oord et al. (2018).

El entrenamiento usa el dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, en concreto el directorio `1Hz_mosaic_mnth/`, con un registro ticker-día por elemento sobre una rejilla de 1 Hz rellenada y barajada dentro de cada mes. El régimen es de 12 pasadas sobre cada tramo de seis meses, LR base 0,00015, weight decay 0,05 y batch de 2048. El pooling configurado es `mean`. Se publican cinco checkpoints, uno por mes de evaluación (`2019-09`, `2020-01`, `2020-08`, `2020-09`, `2020-12`), cada uno entrenado con los seis meses inmediatamente anteriores y sin ver el mes evaluado; el checkpoint `2019-09` se entrenó con datos fuera del dataset liberado y no puede reproducirse desde él.

## Capacidades

- Extracción de características de series temporales financieras: convierte ventanas de datos de mercado a 1 Hz en embeddings de 384 dimensiones.
- Predicción auto-supervisada de representaciones futuras mediante CPC, útil como preentrenamiento para sondas de forecasting.
- Lectura por pooling configurable: `mean` sobre patches para análisis latente y `last` (último patch, estado en el instante de decisión) para sondas de predicción.
- Soporte de datos multivariados de 20 canales con normalización por vista calculada en carga.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en representaciones de mercado: usar los embeddings como entrada de sondas lineales o no lineales para predecir retornos, volatilidad o dirección a horizontes cortos, aprovechando que el checkpoint de cada mes no ha visto los datos de evaluación.
- Comparación de objetivos auto-supervisados: al compartir backbone y régimen de entrenamiento con los otros 17 encoders de la colección TFWM, permite aislar el efecto del objetivo (CPC frente a JEPA, TS2Vec, TF-C, etc.) en una misma tarea downstream.
- Detección de regímenes de mercado: agrupar embeddings medios por día o por ventana para identificar cambios de comportamiento en microestructura (spreads, volúmenes, profundidad del libro).
- Construcción de factores latentes: alimentar modelos de riesgo o de asignación con representaciones comprimidas de la actividad intradía, reduciendo dimensionalidad frente a usar los 20 canales en bruto.
- Validación de pipelines de datos: al requerir una rejilla de 1 Hz rellenada y normalización por vista, sirve como test de integridad del proceso de carga y alineación temporal en un sistema de datos de mercado.
- Reproducción académica: el repositorio `fin-ai-lab/tfwm` incluye ejemplos que reentrenan dos encoders desde cero y verifican el resultado contra estos pesos, lo que facilita replicar experimentos y auditar el método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~22M parámetros en fp32 el modelo ocupa del orden de 90 MB de pesos, más el estado de activaciones de la ventana de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB, incluidas GTX 1660, RTX 3060, RTX 4090, A100 o H100; el cuello de botella será el preprocesado de datos, no el modelo.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo cargando `model.pt` como state dict; el proyecto `fin-ai-lab/tfwm` ofrece `load_encoder` para cargar con el pooling adecuado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — CPC | ~22M | no disponible | CPC (contrastivo predictivo) | derived-market-data | Hugging Face, 5 checkpoints |
| Otros encoders TFWM (17 restantes) | ~22M (mismo backbone) | no disponible | JEPA, TS2Vec, TF-C y otros | derived-market-data | Colección TFWM en Hugging Face |
| Alternativas externas de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es interna a la colección TFWM, ya que todos los encoders comparten backbone y régimen de entrenamiento. No se dispone de datos para comparar con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Sesgos potenciales derivados del universo de datos: solo renta variable estadounidense en sesión regular durante 2019-2020, un periodo que incluye el shock de la COVID-19; el comportamiento puede no generalizar a otros mercados, horarios o regímenes.
- Riesgo de sobreajuste a la microestructura de ese periodo concreto; los checkpoints están atados a ventanas de seis meses y no se documenta su robustez fuera de ellas.
- El checkpoint `2019-09` no puede reentrenarse desde el dataset liberado, lo que limita la reproducibilidad completa.
- La licencia `derived-market-data` es restrictiva por naturaleza: los pesos derivan de datos de mercado y su uso comercial exige revisar los términos del dataset de origen; la model card no detalla condiciones de redistribución.
- El pooling por defecto es `mean` y se ignora cualquier pool alternativo pasado en una config separada; para obtener la lectura del último patch hay que asignar `.pool = "last"` manualmente en cada sub-backbone tras la carga, un detalle fácil de pasar por alto.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-paso; cualquier uso requiere código propio de preprocesado e integración.
- La longitud de contexto efectiva y el rendimiento en latencia no están documentados, lo que complica el dimensionamiento de sistemas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-cpc
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Directorio de datos usado: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección de encoders TFWM: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Paper de referencia de CPC (van den Oord et al., 2018): no disponible en la información proporcionada
