# fin-ai-lab/tfwm-tfc

## Resumen

TFWM encoder — TF-C es un codificador auto-supervisado para series temporales financieras de alta frecuencia, desarrollado por fin-ai-lab como parte del proyecto *Towards Financial World Modeling* (TFWM). El modelo aplica el objetivo de consistencia tiempo-frecuencia (TF-C, Zhang et al., 2022): dos codificadores paralelos, uno en dominio temporal y otro en dominio frecuencial, se entrenan para producir representaciones coherentes de la misma ventana de datos. El resultado es un extractor de características (`feature-extraction`) que transforma ventanas de datos de mercado en embeddings utilizables para tareas posteriores de predicción, clustering o análisis latente.

El modelo forma parte de una familia de 18 codificadores que comparten exactamente el mismo backbone y el mismo régimen de entrenamiento (12 pasadas sobre tramos de seis meses), de modo que las diferencias de rendimiento entre ellos atribuibles al objetivo de entrenamiento son comparables de forma controlada. El backbone es un transformer de 12 capas, anchura 384, 6 cabezas de atención y parche de 8, con unos 22 millones de parámetros, que opera sobre datos de acciones estadounidenses a 1 Hz en sesión regular con 20 canales de entrada.

Es relevante ahora porque propone un enfoque de representación auto-supervisada para datos de mercado (sin etiquetas de retorno), con checkpoints por mes de evaluación entrenados estrictamente con los seis meses anteriores, lo que permite evaluaciones fuera de muestra limpias. La licencia es `derived-market-data` (no estándar), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales); doble codificador tiempo-frecuencia (TF-C) |
| Parametros totales | ~22 millones (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas definidas por el parcheo de 8 sobre la rejilla de 1 Hz; no se documenta el número de parches) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada numérica de series temporales) |
| Licencia | other / `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con dos ramas: un `backbone` que procesa la señal en el dominio del tiempo y un `freq_backbone` que procesa su representación en el dominio de la frecuencia. El objetivo TF-C fuerza la consistencia entre ambas representaciones, de forma que el espacio latente captura estructura invariante a la transformada. La entrada son 20 canales: 9 canales de mercado (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de la ventana). Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, con un ticker-día por registro sobre una rejilla de 1 Hz rellenada y barajado dentro de cada mes.

El entrenamiento es auto-supervisado, sin etiquetas de retorno: 12 pasadas sobre tramos de seis meses, learning rate base 0,0003, weight decay 0,05 y batch de 128. Se publican cinco checkpoints, cada uno entrenado con los seis meses inmediatamente anteriores a su mes de evaluación (2019-09, 2020-01, 2020-08, 2020-09 y 2020-12), de modo que ninguno vio el mes sobre el que se evalúa. El pooling por defecto en `config.json` es `mean`; para sondas de predicción el paper usa el embedding del último parche (`pool="last"`), que debe fijarse manualmente en cada sub-backbone tras la carga (incluido `freq_backbone` en TF-C).

## Capacidades

- Extracción de características (embeddings) de ventanas de datos de mercado a 1 Hz, con pooling medio o del último parche.
- Representación auto-supervisada sin necesidad de etiquetas de retorno durante el entrenamiento.
- Doble representación tiempo-frecuencia con consistencia forzada entre ambas ramas.
- Soporte de sondas de predicción aguas abajo mediante el estado del último parche (readout en el instante de decisión).
- Análisis latente sobre la media de parches (clustering, similitud entre ventanas, visualización).
- No soporta tool calling, function calling, agentes, generación de texto, visión ni audio.
- No es multilingüe: opera sobre canales numéricos, no sobre texto.

## Casos de uso

- Investigación en modelado de mercados: usar los embeddings como entrada de sondas lineales para predecir retorno o volatilidad en el siguiente horizonte, aprovechando que los checkpoints están entrenados sin ver el mes de evaluación.
- Comparación controlada de objetivos auto-supervisados: al compartir backbone y régimen de entrenamiento con los otros 17 encoders de la colección, permite aislar el efecto del objetivo (TF-C frente a otros) en una misma tarea aguas abajo.
- Detección de regímenes de mercado: agrupar embeddings medios de ventanas diarias o intradía para identificar estados latentes recurrentes (alta volatilidad, baja liquidez, etc.).
- Filtrado y selección de features: usar las representaciones como espacio comprimido de 384 dimensiones para reducir dimensionalidad antes de modelos supervisados con datos tabulares.
- Búsqueda de similitud entre ventanas históricas: indexar embeddings de ticker-día y recuperar ventanas análogas para análisis de eventos o estudios de contagio.
- Validación de pipelines de datos: el codificador sirve como referencia reproducible para verificar que un pipeline de ingesta a 1 Hz produce señales coherentes (el repo incluye ejemplos que reentrenan dos encoders desde cero y comparan con estos pesos).
- Análisis tiempo-frecuencia: usar la rama `freq_backbone` para estudiar qué componentes espectrales dominan la representación en distintos momentos del día.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper *Towards Financial World Modeling* (TFWM) para las comparaciones entre los 18 encoders, pero no incluye cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (~22 M de parámetros). En fp32, los pesos ocupan del orden de 90 MB; con overhead de activaciones para lotes moderados, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo. Una GPU consumer de gama media o incluso CPU es viable para inferencia por lotes.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante, con margen amplio).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo). El uso previsto es PyTorch directo mediante `torch.load` del state dict o la función `load_encoder` del repositorio `fin-ai-lab/tfwm`.
- Latencia y throughput: no disponibles. El tamaño del repo (0,9 GB) incluye cinco checkpoints completos, no un único modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — TF-C | ~22 M | no disponible | Embeddings de series temporales financieras | `derived-market-data` | Hugging Face (fin-ai-lab) |
| Otros 17 encoders de la colección TFWM | mismo backbone (~22 M) | mismo régimen | misma tarea, distinto objetivo SSL | misma licencia | Hugging Face (colección TFWM) |
| Alternativas fuera de la familia TFWM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación natural es interna a la colección TFWM Pre-Trained Encoders, donde los 18 modelos comparten backbone y datos, y solo difieren en el objetivo de entrenamiento; esto es precisamente lo que permite atribuir diferencias de rendimiento al objetivo. No se dispone de datos para comparar con codificadores de series temporales de otros autores.

## Limitaciones y advertencias

- Licencia no estándar (`other`, nombre `derived-market-data`): no es una licencia open source reconocida; el uso comercial requiere revisar los términos específicos del autor.
- El checkpoint `2019-09` se entrenó con un tramo (2019-03 → 2019-08) fuera del dataset publicado (que cubre 2019-07 → 2020-12), por lo que no puede reentrenarse desde los datos liberados.
- El pooling por defecto es `mean`; usar `pool="last"` exige fijarlo manualmente en cada sub-backbone tras la carga, incluido `freq_backbone`. Un error aquí invalida silenciosamente las sondas de predicción.
- Solo cubre acciones estadounidenses en sesión regular a 1 Hz; no está validado para otros mercados, otros horarios ni otras frecuencias.
- Riesgo de sobreajuste a los regímenes de 2019-2020 (incluye el choque de marzo de 2020); la generalización a mercados posteriores no está documentada.
- No es un modelo generativo ni un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- No se documentan sesgos, tasas de alucinación (no aplica en el sentido habitual) ni límites de contexto en la información disponible.
- Los datos de mercado subyacentes pueden estar sujetos a restricciones de redistribución; conviene verificar los términos del dataset antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-tfc
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Subcarpeta de datos usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Paper de referencia del objetivo TF-C: Zhang et al., 2022 (referenciado en la model card; no se proporciona URL)
