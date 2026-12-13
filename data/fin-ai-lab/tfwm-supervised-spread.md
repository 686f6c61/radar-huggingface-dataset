# fin-ai-lab/tfwm-supervised-spread

## Resumen

TFWM encoder — Supervised (spread) es un codificador de series temporales financieras desarrollado por fin-ai-lab. Forma parte del conjunto de 18 encoders comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos ellos con el mismo backbone transformer y entrenados durante 12 pasadas sobre los mismos seis meses de datos, de modo que la única diferencia sustancial entre ellos es el objetivo de entrenamiento. En este caso, el encoder se entrena de extremo a extremo con una cabeza MLP para ordenar la sección cruzada de acciones según el cambio en el spread cotizado en los siguientes 900 segundos, mediante una pérdida de ranking por pares.

El modelo trabaja sobre datos de renta variable estadounidense a 1 Hz en horario regular, con 9 canales de mercado (precios bid/ask, vwap, máximo, mínimo, tamaños, volumen y número de operaciones) más 11 canales de información de vista calculados al cargar los datos, hasta un total de 20 canales de entrada. El backbone es un transformer de 12 capas, anchura 384, 6 cabezas de atención, MLP de 1536 y parches de 8 muestras con posiciones sinusoidales, lo que suma aproximadamente 22 millones de parámetros.

Su relevancia es metodológica: no es un modelo generativo ni un chatbot, sino un extractor de características (pipeline `feature-extraction`) pensado para investigación cuantitativa. Se distribuye como cinco checkpoints, uno por mes de evaluación, cada uno entrenado con los seis meses inmediatamente anteriores y sin haber visto nunca el mes evaluado, lo que permite medir generalización temporal de forma limpia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, parche 8, posiciones sinusoidales |
| Parametros totales | ~22 M (backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana definida por parches de 8 muestras a 1 Hz; el numero de parches por celda no se explicita) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre series temporales numericas, no texto) |
| Licencia | other, con nombre `derived-market-data` |
| Formato de pesos | PyTorch state dicts (`backbone.pt`, `head.pt`); no safetensors ni GGUF |
| Canales de entrada | 20 (9 de mercado + 11 de informacion de vista) |
| Frecuencia de datos | 1 Hz, horario regular de renta variable estadounidense |
| Tamano del repo | 0.5 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

El backbone es un transformer encoder de 12 capas con anchura 384, 6 cabezas de atención y MLP de 1536, que tokeniza la serie a 1 Hz en parches de 8 muestras y añade codificación posicional sinusoidal. Sobre la representación del backbone se coloca una cabeza MLP entrenada con una pérdida de ranking por pares para ordenar las acciones de una misma sección cruzada según el cambio de spread cotizado en los 900 segundos siguientes. Cada celda de entrenamiento corresponde a un par (día, ancla de 5 minutos) con 16 acciones extraídas de la misma sección cruzada, y el objetivo se calcula exclusivamente con datos posteriores al ancla, evitando fuga de información.

Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore`, en formato day-major (un día de negociación por registro, con todos los tickers y los objetivos precalculados), de modo que cada celda de entrenamiento es una sección cruzada del mismo día. El calendario de entrenamiento consiste en 12 pasadas sobre el tramo de seis meses, con learning rate base 0.0002, weight decay 0.05 y batch efectivo de 256. El pooling usado en configuración y entrenamiento es `last`, es decir, el estado en el instante de decisión. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo coherente con un modelo de extracción de características y no generativo.

## Capacidades

- Extracción de representaciones latentes de series temporales financieras a 1 Hz sobre 20 canales de entrada.
- Ranking de sección cruzada de acciones según el cambio esperado de spread cotizado a 900 segundos.
- Lectura por último parche (`pool="last"`) para sondas de forecasting y lectura por media de parches (`pool="mean"`) para análisis latentes.
- Adaptación a nuevas tareas mediante sondas de forecasting sobre los embeddings congelados.
- Entrenamiento supervisado de extremo a extremo con cabeza específica de ranking por pares.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Investigación en microestructura de mercado: usar los embeddings del checkpoint `2020-12` para estudiar qué regímenes de liquidez anticipan ensanchamientos del spread en la sección cruzada, aprovechando que el modelo fue entrenado sin ver el mes evaluado.
- Señal de coste de ejecución en sistemas de trading: integrar la puntuación de ranking del spread a 900 segundos como filtro previo a la ejecución de órdenes, penalizando nombres con alta probabilidad de deterioro de liquidez.
- Construcción de factores cuantitativos: extraer embeddings con `pool="mean"` y alimentar modelos lineales o de gradient boosting para construir factores de liquidez, evitando entrenar representaciones desde cero.
- Validación de pipelines de datos: comparar los resultados del encoder con los de los otros 17 encoders de la colección TFWM sobre el mismo dataset para aislar el efecto del objetivo de entrenamiento frente al del backbone.
- Reproducibilidad académica: los ejemplos del repositorio reentrenan dos encoders desde cero y comparan el resultado con estos pesos, lo que permite auditar el pipeline completo de entrenamiento.
- Detección de anomalías de liquidez: monitorizar desviaciones entre la predicción de spread y el spread observado como señal de estrés en un valor concreto.
- Investigación sobre representaciones financieras: analizar la geometría latente del espacio de embeddings por sector o por régimen de volatilidad, usando la lectura por media de parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada checkpoint incluye un fichero `xs_ic.json` con el IC transversal de la cabeza sobre el mes de evaluación, pero los valores numéricos no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, en torno a 1-2 GB para el backbone de ~22 M de parámetros en fp32 con batch moderado; no se especifica en la información disponible.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 quedan sobredimensionadas para inferencia y solo tienen sentido para reentrenar los 18 encoders.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: PyTorch nativo cargando los state dicts con `torch.load`; el repositorio `fin-ai-lab/tfwm` ofrece `load_encoder` para cargar backbone y cabeza. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM supervised-spread | ~22 M | no disponible | Ranking de spread a 900 s | other (`derived-market-data`) | Hugging Face, 5 checkpoints |
| TFWM (otros 17 encoders) | ~22 M | no disponible | Distintos objetivos de entrenamiento | other (`derived-market-data`) | Hugging Face, colección TFWM |
| Alternativas de series temporales financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con los otros 17 encoders de la colección TFWM Pre-Trained Encoders, que comparten backbone y datos y solo difieren en el objetivo. No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El checkpoint `2019-09` se entrenó con datos de 2019-03 a 2019-08, fuera del dataset publicado (que cubre 2019-07 a 2020-12), por lo que no puede reentrenarse desde los datos liberados.
- Licencia `other` con nombre `derived-market-data`: las condiciones exactas de uso comercial no se detallan en la información disponible y deben consultarse antes de cualquier despliegue en producción.
- Los datos subyacentes son datos de mercado derivados, con posibles restricciones de redistribución y de uso derivadas de los proveedores originales.
- Riesgo de sobreajuste al régimen de mercado del periodo 2019-2020, que incluye el shock de volatilidad de marzo de 2020; la generalización a otros regímenes no está documentada.
- El objetivo es un cambio de spread a 900 segundos en una sección cruzada de 16 acciones; el modelo no está pensado para horizontes distintos ni para predicción absoluta de precios.
- Solo cubre renta variable estadounidense en horario regular; no hay soporte para otros mercados, cripto ni horarios extendidos.
- Los checkpoints supervisados no incluyen `config.json`, por lo que la carga mediante `from_pretrained` no aplica y hay que fijar manualmente `.pool` en cada sub-backbone.
- No se han publicado métricas de rendimiento en la información disponible, lo que impide evaluar su calidad frente a alternativas sin ejecutar los propios experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-supervised-spread
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Dataset Market-1T-1Hz-2019H2-2020-daystore: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore
- Datos 1 Hz (daystore): https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore/tree/main/1Hz_daystore
