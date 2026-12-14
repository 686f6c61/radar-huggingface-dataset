# fin-ai-lab/tfwm-timemae

## Resumen

TFWM TimeMAE es un codificador (encoder) de series temporales financieras desarrollado por fin-ai-lab, presentado como parte del trabajo *Towards Financial World Modeling* (TFWM). No es un modelo generativo de lenguaje, sino un extractor de características auto-supervisado entrenado sobre datos de mercado de renta variable estadounidense a 1 Hz (un registro por segundo durante la sesión regular). Su función es transformar ventanas de datos de mercado en representaciones vectoriales útiles para tareas posteriores de predicción y análisis latente.

El modelo emplea el objetivo de entrenamiento TimeMAE (Cheng et al.), que combina reconstrucción de parches enmascarados con alineación de representaciones, enmascarando el 60% de los parches de entrada. Comparte backbone con otros 17 codificadores de la misma familia, todos entrenados con 12 pasadas sobre los mismos periodos de seis meses, de modo que las diferencias entre ellos provienen principalmente del objetivo de entrenamiento y no de la arquitectura o los datos.

Con aproximadamente 22 millones de parámetros, es un modelo compacto orientado a feature extraction y no a generación de texto. Su relevancia radica en que ofrece checkpoints públicos por mes de evaluación con separación temporal estricta (cada checkpoint se entrena solo con los seis meses previos y nunca ve el mes evaluado), lo que permite reproducir experimentos de forecasting sin fuga de información. La licencia es de tipo "derived-market-data", lo que impone restricciones específicas sobre los datos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, parche de 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por ventanas de parches de 8 pasos sobre rejilla de 1 Hz) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other, `license_name: derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |
| Canales de entrada | 20 (9 de mercado + 11 de informacion de vista) |
| Pooling en configuracion | `mean` (configurable a `last` en carga) |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El backbone es un Transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y posiciones sinusoidales, que opera sobre parches de 8 pasos temporales. La entrada tiene 20 canales: 9 canales de mercado (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume y n) y 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de la ventana). El objetivo de entrenamiento es TimeMAE, que combina reconstrucción de parches enmascarados (con un 60% de parches enmascarados) con alineación de representaciones.

El entrenamiento usa el dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, carpeta `1Hz_mosaic_mnth/`, con un ticker-día por registro sobre la rejilla de 1 Hz rellenada y barajado dentro de cada mes. El schedule consiste en 12 pasadas sobre el periodo de seis meses, con learning rate base de 0,001, weight decay de 0,05 y batch de 128. Se publican cinco checkpoints, uno por mes de evaluación, cada uno entrenado con los seis meses inmediatamente anteriores: `2019-09` (entrenado 2019-03 a 2019-08, fuera de los datos liberados, por lo que no es reproducible desde el dataset), `2020-01` (2019-07 a 2019-12), `2020-08` (2020-02 a 2020-07), `2020-09` (2020-03 a 2020-08) y `2020-12` (2020-06 a 2020-11). Cada carpeta incluye `config.json`, `model.pt` y `train_meta.json` con la configuración resuelta, el periodo de entrenamiento y los ajustes de normalización.

## Capacidades

- Extracción de características (feature extraction) de ventanas de datos de mercado a 1 Hz, produciendo embeddings por parche y agregados.
- Dos modos de lectura: pooling `mean` sobre los parches para análisis latente y pooling `last` (embedding del último parche, es decir, el estado en el instante de decisión) para sondas de forecasting.
- Aprendizaje auto-supervisado con reconstrucción de parches enmascarados y alineación de representaciones.
- Procesamiento de 20 canales de entrada, incluyendo libro de órdenes simplificado (bid/ask precio y tamaño), VWAP, máximo, mínimo, volumen y conteo de operaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de retornos a corto plazo: usar el embedding del último parche (`pool="last"`) como entrada a una sonda de forecasting lineal o no lineal para predecir el movimiento del precio en el horizonte de decisión, aprovechando que el checkpoint nunca vio el mes evaluado.
- Investigación de representaciones latentes: aplicar `pool="mean"` y analizar la estructura del espacio de embeddings (clustering de regímenes de mercado, análisis de vecinos) para estudiar qué información captura el objetivo TimeMAE frente a otros objetivos de la familia TFWM.
- Evaluación comparativa de objetivos de auto-supervisión: al compartir backbone y datos con los otros 17 encoders de la colección, sirve como referencia controlada para medir el efecto del objetivo TimeMAE en tareas downstream.
- Detección de anomalías y regímenes: emplear los embeddings como features para modelos de detección de cambios de régimen o comportamientos anómalos en el libro de órdenes a escala de segundos.
- Construcción de pipelines de research reproducible: descargar un mes concreto (`allow_patterns=["2020-12/*"]`) e integrarlo en un pipeline de experimentación con separación temporal estricta, evitando fugas de información.
- Baseline para modelos financieros de mayor tamaño: usar sus ~22M de parámetros como referencia ligera y rápida de entrenar/evaluar antes de escalar a arquitecturas más costosas.
- Extracción de features para modelos de riesgo intraday: alimentar modelos de volatilidad realizada o de liquidez con representaciones aprendidas del estado del mercado en ventanas de segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de forecasting; únicamente referencia el paper *Towards Financial World Modeling* (TFWM) como contexto comparativo de los 18 encoders, sin cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~22M de parámetros en fp32 el modelo ocupa aproximadamente 88 MB, y en fp16 unos 44 MB, más el overhead de activaciones de las ventanas de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para inferencia, y resulta útil solo para entrenamiento o evaluación a gran escala sobre muchos ticker-días.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el proyecto oficial `fin-ai-lab/tfwm` (carga mediante `load_encoder`), o PyTorch nativo cargando el state dict con `torch.load(..., weights_only=True)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM TimeMAE | ~22M | Ventanas de parches de 8 sobre rejilla de 1 Hz, 20 canales | TimeMAE (masked-patch + alineacion) | derived-market-data | Hugging Face, 5 checkpoints |
| Otros encoders TFWM (17 restantes) | ~22M (mismo backbone) | Misma entrada | Distintos objetivos SSL | derived-market-data | Coleccion TFWM Pre-Trained Encoders |
| Modelos de series temporales genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con los otros 17 encoders de la colección TFWM, que comparten backbone, datos y schedule y difieren solo en el objetivo de entrenamiento. No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas externas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta instrucciones, tool calling ni agentes.
- Dominio muy restringido: solo renta variable estadounidense en sesión regular a 1 Hz; no cubre otros mercados, horarios extendidos ni otras frecuencias.
- El checkpoint `2019-09` se entrenó con un periodo fuera de los datos liberados, por lo que no puede reproducirse desde el dataset público.
- Riesgo de sobreajuste al periodo 2019-2020 y a las condiciones de mercado de ese intervalo; el rendimiento fuera de ese régimen no está documentado.
- La licencia `derived-market-data` impone restricciones específicas sobre el uso de los pesos y los datos derivados; debe revisarse antes de cualquier uso comercial.
- La configuración de pooling por defecto es `mean`; usar `pool="last"` requiere modificar el atributo en cada sub-backbone tras la carga, lo que es una fuente potencial de errores en producción.
- No se han publicado métricas de rendimiento ni análisis de sesgos en la información disponible.
- El tamaño del repo (1,0 GB) incluye varios checkpoints; conviene descargar solo el mes necesario con `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-timemae
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Carpeta del dataset usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
