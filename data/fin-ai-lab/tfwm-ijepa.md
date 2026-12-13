# fin-ai-lab/tfwm-ijepa

## Resumen

TFWM encoder — I-JEPA es un codificador auto-supervisado para series temporales financieras de alta frecuencia, desarrollado por fin-ai-lab. Forma parte de un estudio comparativo más amplio, *Towards Financial World Modeling* (TFWM), en el que se entrenan 18 codificadores con el mismo backbone y los mismos datos, variando únicamente el objetivo de entrenamiento, con el fin de aislar el efecto de cada estrategia de aprendizaje auto-supervisado en la calidad de las representaciones del mercado.

El modelo aplica I-JEPA (Assran et al., 2023) al dominio financiero: un predictor regresa las embeddings de bloques de parches enmascarados, generadas por un target con media móvil exponencial (EMA), a partir de un bloque de contexto, usando pérdida smooth-L1. La entrada es datos de acciones estadounidenses en sesión regular a 1 Hz, con 9 canales de mercado y 11 canales de información de vista calculados en carga.

Es relevante porque ofrece un codificador de extracción de características (feature extraction) listo para usar en tareas posteriores de forecasting y análisis latente, con checkpoints por mes de evaluación entrenados estrictamente con los seis meses previos, lo que permite evaluaciones sin fuga temporal. El backbone es pequeño (~22M parámetros), lo que facilita el despliegue y la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, ancho 384, 6 cabezas, MLP 1536, parche 8, posiciones sinusoidales |
| Parametros totales | ~22M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (definida por la geometría de ventana en los canales de vista) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | other (license_name: derived-market-data) |
| Formato de pesos | PyTorch state dict (`model.pt` con `backbone`, `ema`, `predictor`); sin `config.json`, se reconstruye desde `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y parches de tamaño 8 con codificación posicional sinusoidal, sumando aproximadamente 22M parámetros. La entrada tiene 20 canales: 9 canales de mercado a 1 Hz (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana).

El objetivo de entrenamiento es I-JEPA: un predictor regresa las embeddings de bloques de parches enmascarados producidas por un target EMA, condicionado a un bloque de contexto, con pérdida smooth-L1. Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, carpeta `1Hz_mosaic_mnth/`, con un ticker-día por registro sobre una rejilla de 1 Hz completada y barajado dentro de cada mes. El schedule consiste en 12 pasadas sobre el tramo de seis meses, learning rate base 0,0001, weight decay 0,05 y batch de 2048. El pooling configurado en entrenamiento es `mean`.

Se publican cinco checkpoints, uno por mes de evaluación, cada uno entrenado con los seis meses inmediatamente anteriores y sin haber visto el mes evaluado: `2019-09` (entrenado 2019-03 a 2019-08, fuera de los datos liberados, por lo que no es reproducible desde el dataset), `2020-01` (2019-07 a 2019-12), `2020-08` (2020-02 a 2020-07), `2020-09` (2020-03 a 2020-08) y `2020-12` (2020-06 a 2020-11).

## Capacidades

- Extracción de características (feature extraction) de series temporales financieras a 1 Hz.
- Generación de embeddings por parche y agregadas, con dos modos de lectura: `pool="last"` (embedding del último parche, estado en el instante de decisión) y `pool="mean"` (media sobre parches).
- Soporte de forecasting mediante probes sobre las embeddings extraídas.
- Análisis latente del mercado (comparación de representaciones entre objetivos de entrenamiento).
- Auto-supervisión sin etiquetas: no requiere targets para producir representaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un codificador numérico, no un modelo generativo de texto.

## Casos de uso

- Investigación en representaciones financieras: usar los cinco checkpoints para comparar I-JEPA frente a los otros 17 objetivos del estudio TFWM sobre los mismos tramos temporales, aislando el efecto del objetivo de entrenamiento.
- Probes de forecasting: extraer la embedding del último parche (`pool="last"`) en el instante de decisión y entrenar un cabezal ligero para predecir retornos o volatilidad a horizontes cortos.
- Análisis latente de régimen de mercado: aplicar `pool="mean"` y agrupar embeddings para detectar cambios de régimen o similitudes entre ticker-días.
- Detección de anomalías en microestructura: comparar embeddings de ventanas frente a la distribución de referencia para señalar comportamientos atípicos en liquidez o spreads.
- Construcción de features para modelos downstream: incorporar las embeddings como variables de entrada en modelos de riesgo, ejecución o asignación, aprovechando la representación auto-supervisada de 20 canales.
- Validación de pipelines de datos: usar los ejemplos del repositorio que reentrenan dos codificadores desde cero y comparan el resultado con estos pesos para verificar la reproducibilidad del pipeline.
- Evaluación sin fuga temporal: emplear el checkpoint correspondiente a un mes concreto para backtesting, ya que cada uno solo vio los seis meses previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~22M parámetros en precisión completa el peso ronda los 90 MB, por lo que la VRAM necesaria es muy baja y dominada por el tamaño de batch y la longitud de ventana.
- GPU recomendadas: cualquier GPU moderna con suficiente memoria para el batch; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido tamaño del backbone (~22M parámetros), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` del state dict y el código del proyecto (`market_jepa.eval.checkpoints.load_encoder`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — I-JEPA | ~22M | no disponible | I-JEPA (predicción de embeddings enmascaradas con target EMA) | other (derived-market-data) | Hugging Face, 5 checkpoints |
| Otros 17 encoders TFWM | mismo backbone (~22M) | no disponible | otros objetivos auto-supervisados | misma colección | colección TFWM Pre-Trained Encoders |
| Alternativas externas de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con los otros 17 codificadores de la misma colección, que comparten backbone y datos y difieren solo en el objetivo de entrenamiento.

## Limitaciones y advertencias

- Dominio restringido: solo datos de acciones estadounidenses en sesión regular a 1 Hz; no está pensado para otros mercados, frecuencias ni activos sin reentrenamiento.
- Cobertura temporal limitada: los datos liberados cubren 2019-07 a 2020-12; el checkpoint `2019-09` se entrenó con datos fuera de ese rango y no puede reentrenarse desde el dataset publicado.
- Licencia restrictiva: `other` con nombre `derived-market-data`, lo que impone condiciones específicas sobre datos de mercado derivados; es necesario revisar los términos antes de cualquier uso comercial.
- Sin `config.json`: los checkpoints deben reconstruirse desde `train_meta.json`, lo que añade pasos manuales y riesgo de configuración incorrecta.
- El pooling almacenado en `config.json` es `mean`; para obtener la lectura del último parche hay que fijar `.pool = "last"` manualmente en cada sub-backbone tras la carga, incluidos `swa_backbone` y `freq_backbone` en los casos que apliquen.
- Riesgo de sobreajuste a un periodo concreto: cada checkpoint está entrenado con seis meses y evaluado en el mes siguiente; el rendimiento fuera de ese régimen no está garantizado.
- No es un modelo generativo: no produce texto ni respuestas; cualquier uso como asistente o chatbot queda fuera de su alcance.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, por lo que la evaluación comparativa debe realizarse por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-ijepa
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Carpeta de datos `1Hz_mosaic_mnth/`: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
