# fin-ai-lab/tfwm-ts2vec

## Resumen

TFWM encoder — TS2Vec es un codificador de series temporales financieras entrenado con aprendizaje autosupervisado (SSL) mediante el método TS2Vec (Yue et al., 2022), basado en aprendizaje contrastivo jerárquico sobre timestamps e instancias. Lo desarrolla fin-ai-lab y forma parte de un conjunto de 18 codificadores comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos con el mismo backbone y entrenados durante 12 pasadas sobre los mismos periodos de seis meses, diferenciándose únicamente en el objetivo de entrenamiento.

El modelo procesa datos de acciones estadounidenses a 1 Hz en horario regular: 9 canales de mercado (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume, n) más 11 canales de información de vista calculados en tiempo de carga, para un total de 20 canales de entrada. El backbone es un Transformer de 12 capas, anchura 384, 6 cabezas, MLP de 1536 y patch de 8, con unos 22 millones de parámetros.

Su relevancia radica en que proporciona representaciones (embeddings) de mercado listas para sondas de forecasting y análisis latente, con checkpoints por mes de evaluación entrenados siempre sobre los seis meses inmediatamente anteriores, lo que evita fuga de información temporal en la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana definida por patch 8 y numero de patches; no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | other / derived-market-data |
| Formato de pesos | PyTorch state dict (`model.pt`), configuracion en `config.json` |

## Arquitectura y entrenamiento

El backbone es un Transformer de 12 capas con anchura 384, 6 cabezas de atencion, MLP de 1536, patch de 8 y codificacion posicional sinusoidal, con aproximadamente 22 millones de parametros. La entrada son 20 canales: 9 canales de mercado a 1 Hz (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume, n) y 11 canales de informacion de vista (estadisticas de normalizacion por vista y geometria de ventana) calculados en tiempo de carga.

El objetivo de entrenamiento es TS2Vec (Yue et al., 2022): aprendizaje contrastivo jerárquico sobre timestamps e instancias. Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense` (carpeta `1Hz_mosaic_mnth/`), con un ticker-dia por registro sobre una rejilla de 1 Hz rellenada y mezclado dentro de cada mes. El calendario de entrenamiento son 12 pasadas sobre el periodo de seis meses, con LR base 0.001, weight decay 0.05 y batch 128. El pooling configurado en entrenamiento es `mean`.

Se publican cinco checkpoints, uno por mes de evaluacion, cada uno entrenado sobre los seis meses inmediatamente anteriores: `2019-09/` (entrenado 2019-03 a 2019-08, fuera de los datos liberados), `2020-01/` (2019-07 a 2019-12), `2020-08/` (2020-02 a 2020-07), `2020-09/` (2020-03 a 2020-08) y `2020-12/` (2020-06 a 2020-11). Cada carpeta contiene `config.json`, `model.pt` (con `backbone` y `swa_backbone`) y `train_meta.json` con la configuracion resuelta, el periodo de entrenamiento y los ajustes de normalizacion de vistas.

## Capacidades

- Extraccion de caracteristicas (embeddings) de series temporales financieras a 1 Hz mediante el pipeline `feature-extraction`.
- Aprendizaje autosupervisado contrastivo jerarquico (TS2Vec) sobre timestamps e instancias.
- Dos modos de lectura: `pool="last"` (embedding del ultimo patch, estado en el momento de decision) para sondas de forecasting, y `pool="mean"` (media sobre patches) para analisis latente.
- Procesamiento de 20 canales de entrada (9 de mercado y 11 de informacion de vista).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente: es un codificador de representaciones, no un modelo generativo.
- Soporte multilingue: no aplica.

## Casos de uso

- Sondas de forecasting financiero: usar el embedding del ultimo patch (`pool="last"`) como estado en el momento de decision para entrenar clasificadores o regresores ligeros que predigan movimientos de precio a corto plazo, aprovechando que cada checkpoint se entrena solo con los seis meses previos al mes evaluado.
- Analisis latente de regimenes de mercado: con `pool="mean"`, calcular la media de embeddings sobre ventanas de patch para agrupar dias o tickers por comportamiento y detectar cambios de regimen.
- Comparativa de objetivos de entrenamiento: al compartir backbone y datos con los otros 17 codificadores de la coleccion TFWM, permite aislar el efecto del objetivo SSL (TS2Vec frente a otros) en tareas downstream.
- Seleccion de features para modelos de trading: sustituir features tecnicas hechas a mano por embeddings de 384 dimensiones extraidos del encoder en pipelines de senales.
- Deteccion de anomalias en microestructura: comparar embeddings de ventanas de 1 Hz frente a la distribucion de referencia para identificar dias o intervalos atipicos en liquidez o volatilidad.
- Investigacion academica reproducible: el repositorio `fin-ai-lab/tfwm` permite reentrenar dos de los encoders desde cero y verificar el resultado frente a los pesos publicados, util para validar metodologia en estudios de world modeling financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~22M parametros en precision completa (fp32) el peso ronda los 88 MB, y el repositorio completo ocupa 0.9 GB (cinco checkpoints).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para inferencia.
- Cabe en GPU consumer: si, con amplio margen dado el tamano del modelo.
- Opciones de despliegue: PyTorch (`torch.load` con `weights_only=True`) y el codigo del proyecto `fin-ai-lab/tfwm` (`load_encoder`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fin-ai-lab/tfwm-ts2vec | ~22M | no disponible | Feature extraction de series temporales financieras 1 Hz | other / derived-market-data | Hugging Face |
| Otros 17 encoders de la coleccion TFWM | ~22M (mismo backbone) | no disponible | Misma tarea, distinto objetivo SSL | other / derived-market-data | Coleccion TFWM en Hugging Face |
| TS2Vec original (Yue et al., 2022) | no disponible | no disponible | Representaciones de series temporales genericas | no disponible | Codigo publico del paper |

La comparativa con modelos externos de la misma categoria no esta disponible en la informacion proporcionada; la comparacion mas directa es con los otros 17 encoders de la coleccion TFWM, que comparten backbone, datos y calendario de entrenamiento y difieren solo en el objetivo.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: los pesos derivan de datos de mercado y pueden estar sujetos a restricciones de uso comercial; hay que revisar los terminos antes de cualquier uso en produccion.
- El checkpoint `2019-09/` se entreno con datos (2019-03 a 2019-08) fuera del dataset liberado `Market-1T` (2019-07 a 2020-12), por lo que no puede reentrenarse desde los datos publicos.
- El pooling por defecto en `config.json` es `mean` para todos los encoders autosupervisados; para obtener la lectura del ultimo patch hay que fijar `.pool = "last"` en cada sub-backbone despues de cargar (`backbone` y tambien `swa_backbone` en TS2Vec), lo que es una fuente facil de error.
- Modelo especializado en acciones estadounidenses en horario regular a 1 Hz; no se documenta su comportamiento en otros mercados, frecuencias o clases de activos.
- No es un modelo generativo: no produce texto ni predicciones directas, solo embeddings; cualquier tarea downstream requiere entrenar una sonda.
- Riesgo de sobreajuste a los periodos de entrenamiento (seis meses por checkpoint) y de deriva si se aplica a regimenes de mercado distintos a 2019-2020.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible, por lo que no hay evidencia cuantitativa publicada de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-ts2vec
- Repositorio de codigo: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Carpeta de datos usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Coleccion TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
