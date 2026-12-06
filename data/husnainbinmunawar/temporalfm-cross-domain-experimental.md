# husnainbinmunawar/temporalfm-cross-domain-experimental

## Resumen

TemporalFM horizon-weighted cross-domain transfer es un modelo compacto de previsión de series temporales desarrollado por el usuario husnainbinmunawar dentro de un espacio de investigación denominado EXCEPTIONAL_AI_PORTFOLIO_V3_RESEARCH_LAB. Se trata de un predictor de cuantiles basado en una red GRU (gated recurrent unit), inicializado a partir de un checkpoint entrenado con datos NOAA y afinado posteriormente sobre ventanas cronológicas del conjunto ETTh1 de transformadores eléctricos (columna OT), distribuido bajo licencia CC-BY-4.0. El modelo resuelve el problema de la previsión probabilística univariante a varios horizontes temporales, devolviendo cuantiles en lugar de una única estimación puntual.

La relevancia del modelo es acotada y experimental: no es un modelo de propósito general ni un transformer de gran escala. Con solo 3.721 parámetros en formato safetensors, su interés reside en la metodología de transferencia entre dominios con ponderación por horizonte (pesos `[2.0, 1.0, 0.6]`), seleccionada exclusivamente sobre una partición de calibración cronológica. El autor documenta una mejora de MAE mediano de 0,0089 respecto a la versión previamente publicada, con no regresión estricta en cada horizonte.

El modelo se publica como evidencia de investigación acotada a una única serie temporal, y el propio autor advierte que no constituye una garantía universal de previsión energética ni de incertidumbre. No dispone de información sobre idiomas soportados ni de resultados de benchmarks estándar de NLP, ya que su ámbito es exclusivamente la previsión de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (gated recurrent unit) con cabeza de predicción de cuantiles |
| Parametros totales | 3.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de tipo `temporalfm_quantile_forecaster`, orientada a la predicción de cuantiles para previsión probabilística. El modelo se inicializa desde un checkpoint real entrenado con datos NOAA y se afina sobre ventanas cronológicas del conjunto ETTh1 (Electricity Transformer Temperature), en concreto sobre la columna OT, distribuido bajo CC-BY-4.0. El proceso de selección del candidato utiliza pesos de horizonte `[2.0, 1.0, 0.6]` y se realizó únicamente sobre la partición de calibración cronológica, reservando el conjunto de test intacto para la evaluación final.

El entrenamiento no emplea RLHF ni DPO, al no tratarse de un modelo de lenguaje. La innovación metodológica destacable es la ponderación por horizonte en la función de pérdida, que prioriza los horizontes más cercanos durante el ajuste fino, combinada con una transferencia entre dominios desde datos NOAA hacia datos de transformadores eléctricos. El autor verifica la integridad del checkpoint mediante recarga independiente (resultado PASS) con hash `d33fb66109fb29ff62f77b75bffed1df09754a08aae2170becff62044d07bffe`.

## Capacidades

- Previsión probabilística de series temporales univariantes mediante predicción de cuantiles.
- Previsión multi-horizonte (tres horizontes evaluados: `[0.4347, 0.609, 0.7577]` de MAE mediano por horizonte).
- Transferencia entre dominios: inicialización con datos NOAA y ajuste sobre datos de transformadores eléctricos ETTh1.
- Generación de intervalos de incertidumbre a partir de los cuantiles predichos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (modelo numérico).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Previsión de carga en transformadores eléctricos: el modelo predice cuantiles de la serie OT de ETTh1, útil para estimar rangos de carga esperada y planificar mantenimiento con márgenes de incertidumbre.
- Investigación metodológica en transferencia entre dominios: sirve como referencia reproducible para estudiar cómo un checkpoint entrenado con datos NOAA se adapta a un dominio distinto mediante ajuste fino ponderado por horizonte.
- Evaluación de técnicas de ponderación por horizonte: los pesos `[2.0, 1.0, 0.6]` y la comparación de MAE por horizonte permiten analizar el compromiso entre precisión a corto y largo plazo.
- Prototipado de previsión probabilística en series univariantes: al ser un modelo de 3.721 parámetros, se puede ejecutar en CPU y servir como línea base ligera en experimentos de previsión.
- Reproducción de evidencia experimental: el hash de checkpoint y la separación calibración/test permiten replicar la comparación entre la versión candidata y la previamente publicada.
- Docencia y divulgación sobre previsión de cuantiles: su tamaño reducido y su licencia CC-BY-4.0 facilitan su uso en materiales educativos sobre modelos recurrentes y previsión probabilística.

## Benchmarks y rendimiento

| Metrica | Candidato actual | Version previa | Diferencia |
|---|---|---|---|
| MAE mediano global | 0,6004 | 0,6093 | -0,0089 |
| MAE horizonte 1 | 0,4347 | 0,453 | -0,0183 |
| MAE horizonte 2 | 0,609 | 0,6091 | -0,0001 |
| MAE horizonte 3 | 0,7577 | 0,7659 | -0,0082 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 3.721 parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en sistemas embebidos.
- Opciones de despliegue: PyTorch nativo (librería declarada), exportación a ONNX u otros runtimes ligeros; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TemporalFM cross-domain experimental | 3.721 | no disponible | GRU de cuantiles para series temporales | CC-BY-4.0 | Hugging Face |
| Alternativas de previsión de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Evidencia acotada a una única serie temporal (columna OT de ETTh1); el propio autor advierte que no es una previsión energética universal ni una garantía de incertidumbre.
- Riesgo de sobreajuste al dominio de ajuste fino: la transferencia desde NOAA a ETTh1 puede no generalizar a otras series o dominios.
- El conjunto de test se utilizó solo tras la selección por calibración, pero el tamaño muestral y la cobertura estadística no se detallan.
- Sin información sobre sesgos, al no tratarse de un modelo de lenguaje ni de datos demográficos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar los términos de los datos de origen (NOAA y ETTh1) por separado.
- No apto para producción como servicio de previsión general sin validación adicional sobre la serie objetivo.
- Sin soporte documentado de cuantización ni de despliegue en servidores de inferencia estándar de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/temporalfm-cross-domain-experimental
- Dataset: https://huggingface.co/datasets/husnainbinmunawar/temporalfm-etth1-derived
- Demo en vivo: https://huggingface.co/spaces/husnainbinmunawar/temporalfm-cross-domain-demo
