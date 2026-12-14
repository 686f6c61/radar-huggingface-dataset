# fin-ai-lab/tfwm-lejepa-cross-stock-industry

## Resumen

TFWM encoder — LeJEPA C-S (Same Industry) es un codificador auto-supervisado para datos financieros de alta frecuencia desarrollado por fin-ai-lab. Forma parte de la colección de 18 encoders comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos con el mismo backbone y entrenados durante 12 pasadas sobre los mismos periodos de seis meses, diferenciándose únicamente en el objetivo de entrenamiento.

El modelo aplica LeJEPA (joint-embedding predictive architecture con regularizador isotrópico-gaussiano SIGReg) sobre datos de acciones estadounidenses a 1 Hz en horario regular. Cada muestra genera dos vistas globales y seis locales, tomadas de dos acciones distintas de la misma industria Fama-French 49 en el mismo instante del mismo día. El resultado es un extractor de características de aproximadamente 22 millones de parámetros que produce embeddings de estado de mercado, útil para sondas de predicción y análisis latente.

El repositorio contiene cinco checkpoints, uno por mes de evaluación, cada uno entrenado sobre los seis meses inmediatamente anteriores sin ver el mes evaluado. El checkpoint `2019-09/` se entrenó con datos fuera del conjunto público Market-1T, por lo que no puede reproducirse desde el dataset liberado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch `model.pt`) |
| Idiomas soportados | no aplica (datos de series temporales financieras; la model card no declara idiomas) |
| Licencia | other — `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y tamaño de patch 8, con codificación posicional sinusoidal. La entrada son datos de renta variable estadounidense a 1 Hz en sesión regular: 9 canales de mercado (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), sumando 20 canales en total.

El objetivo de entrenamiento es LeJEPA con el regularizador SIGReg isotrópico-gaussiano. Por cada muestra se generan dos vistas globales y seis locales, extraídas de dos acciones distintas pertenecientes a la misma industria Fama-French 49, en el mismo instante del mismo día. El mapa mensual ticker-a-industria se distribuye con el código (`data/industry_map.parquet`). El entrenamiento usa 12 pasadas sobre el periodo de seis meses, LR base 6e-05, weight decay 0.05 y batch 256. El pooling configurado en `config.json` es `mean`; para sondas de predicción el paper utiliza el embedding del último patch (`pool="last"`).

Los datos de entrenamiento provienen de `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, subcarpeta `1Hz_mosaic_mnth/`, con un ticker-día por registro sobre la rejilla rellena a 1 Hz y mezclado dentro de cada mes.

## Capacidades

- Extracción de características sobre series temporales financieras a 1 Hz (embeddings por ventana).
- Pooling configurable: `mean` sobre patches o `last` (estado en el instante de decisión).
- Representaciones cross-stock dentro de la misma industria, gracias al diseño de vistas de LeJEPA.
- Aprendizaje auto-supervisado sin etiquetas; no requiere objetivos supervisados durante el preentrenamiento.
- Compatible con sondas de predicción posteriores (forecasting probes) y análisis de espacio latente.
- No es un modelo generativo de texto ni un asistente conversacional.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Predicción de retornos a corto plazo: usar el embedding del último patch (`pool="last"`) como características de entrada para un modelo supervisado de predicción de retorno o volatilidad en el siguiente intervalo.
- Detección de anomalías de microestructura: comparar embeddings entre tickers de la misma industria para señalar desviaciones de comportamiento respecto a sus pares.
- Clustering de regímenes de mercado: aplicar `pool="mean"` y agrupar ventanas por similitud en el espacio latente para segmentar sesiones o periodos.
- Construcción de factores cross-sectional: generar representaciones por acción y alimentar modelos de ranking o carteras long-short.
- Análisis de correlación intra-industria: aprovechar que las vistas se construyen entre acciones de la misma industria Fama-French 49 para estudiar dinámicas de contagio o liderazgo.
- Investigación académica en world models financieros: reutilizar el checkpoint como baseline reproducible dentro de la comparativa de 18 encoders de TFWM.
- Señales para sistemas de ejecución: alimentar un módulo de control de ejecución con el estado latente del mercado en tiempo casi real (1 Hz).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~22 millones de parámetros, el checkpoint en FP32 ocupa aproximadamente 88 MB y en FP16 unos 44 MB, más el estado de activaciones para ventanas largas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU consumer de gama media (RTX 3060, 4060) puede ejecutar inferencia sin problemas.
- Cabe en GPU consumer y también en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `model.pt`) o mediante el código del proyecto (`market_jepa.eval.checkpoints.load_encoder`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TFWM LeJEPA C-S (Same Industry) | ~22 M | no disponible | other (`derived-market-data`) | Hugging Face, 5 checkpoints |
| Otros 17 encoders de la colección TFWM | mismo backbone (~22 M) | no disponible | no disponible | colección TFWM en Hugging Face |
| TS2Vec (referenciado en la model card) | no disponible | no disponible | no disponible | referenciado en el código TFWM |
| TF-C (referenciado en la model card) | no disponible | no disponible | no disponible | referenciado en el código TFWM |

La model card indica que los 18 encoders comparten backbone y presupuesto de entrenamiento (12 pasadas sobre los mismos seis meses), diferenciándose en el objetivo. No se aportan cifras comparativas de rendimiento en la información disponible.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: el uso comercial está sujeto a las condiciones de los datos de mercado subyacentes; conviene revisar los términos antes de cualquier despliegue productivo.
- El checkpoint `2019-09/` se entrenó con datos fuera del conjunto público Market-1T (2019-03 a 2019-08), por lo que no es reproducible desde el dataset liberado.
- Cada checkpoint está entrenado sobre una ventana de seis meses concreta y evaluado en el mes siguiente; no hay un checkpoint único "general" documentado.
- El pooling por defecto en `config.json` es `mean`; para sondas de predicción hay que forzar `pool="last"` en todos los sub-backbones tras la carga (`backbone`, `swa_backbone` en TS2Vec, `freq_backbone` en TF-C).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de sobreajuste a las condiciones de mercado de 2019-2020 (incluye el periodo de la COVID-19); la generalización a otros regímenes no está documentada.
- Sesgos potenciales derivados del universo de acciones estadounidenses y del mapa de industrias Fama-French 49, que puede no reflejar cambios sectoriales recientes.
- La documentación no detalla métricas de rendimiento ni límites de longitud de ventana, lo que dificulta estimar el comportamiento fuera de las condiciones de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria pública.

## Enlaces

- Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-lejepa-cross-stock-industry
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Subcarpeta del dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
