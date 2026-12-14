# fin-ai-lab/tfwm-mae

## Resumen

TFWM encoder — MAE es un codificador auto-supervisado para datos de mercado de alta frecuencia, desarrollado por fin-ai-lab. Forma parte de la familia de 18 codificadores comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos ellos con la misma arquitectura de referencia y entrenados sobre los mismos periodos de seis meses, de modo que la única variable que cambia entre ellos es el objetivo de entrenamiento. Este checkpoint concreto se entrena con un enmascarado de autoencoder (MAE, He et al., 2022) en el que se oculta el 75 % de los parches de la serie temporal.

El modelo no es un generador de texto ni un LLM: es un extractor de características (`feature-extraction`) que transforma series temporales financieras de 1 Hz en representaciones latentes. La entrada son 20 canales (9 de mercado y 11 de información de vista calculados en tiempo de carga) sobre acciones estadounidenses en sesión regular, con parches de 8 muestras. El backbone es un transformer de 12 capas, anchura 384, 6 cabezas y MLP de 1536, con unos 22 millones de parámetros.

Su relevancia es metodológica: proporciona checkpoints independientes por mes de evaluación, cada uno entrenado exclusivamente con los seis meses inmediatamente anteriores, lo que permite evaluar de forma honesta la capacidad de generalización temporal sin fuga de información. Se distribuye con el código de entrenamiento y evaluación en GitHub y con el dataset asociado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, parche de 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de entrada; parche de 8 muestras a 1 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre series temporales, no textual) |
| Licencia | `derived-market-data` (licencia `other`; pesos derivados de datos de mercado) |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer estándar de 12 capas con anchura 384, 6 cabezas de atención y MLP de 1536, con codificación posicional sinusoidal y parches de 8 muestras temporales. La entrada combina 9 canales de mercado (precio de compra, VWAP agregado, máximo, mínimo, precio de venta, tamaño de compra, tamaño de venta, volumen y número de operaciones) con 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de la ventana), sumando 20 canales en total. El pooling configurado en entrenamiento es la media sobre parches.

El preentrenamiento es auto-supervisado con el objetivo MAE: se enmascara el 75 % de los parches y se reconstruyen. El régimen es de 12 pasadas sobre un periodo de seis meses, con LR base de 0,0005, weight decay de 0,05 y tamaño de lote de 2048. Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, en la partición `1Hz_mosaic_mnth/`, con un registro por ticker-día sobre una rejilla de 1 Hz rellenada y mezclado dentro de cada mes. No se documenta RLHF, DPO ni ajuste supervisado sobre este checkpoint.

Una particularidad relevante es la estrategia de checkpoints por mes: cada carpeta contiene un modelo entrenado sobre los seis meses previos a su mes de evaluación y que nunca vio ese mes. El checkpoint `2019-09` se entrenó con datos anteriores a la ventana liberada del dataset (2019-07 a 2020-12), por lo que no puede reproducirse a partir de los datos públicos.

## Capacidades

- Extracción de representaciones latentes de series temporales financieras de 1 Hz con 20 canales de entrada.
- Lectura por parche final (`pool="last"`), orientada a sondas de predicción en el instante de decisión.
- Lectura por media de parches (`pool="mean"`), orientada a análisis del espacio latente.
- Reconstrucción de parches enmascarados, útil como señal auxiliar o para diagnóstico del preentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: checkpoints independientes por mes para evaluación sin fuga temporal; compatibilidad con el código de entrenamiento y evaluación del proyecto TFWM.

## Casos de uso

- Investigación en modelado del mundo financiero: el codificador sirve como componente de referencia en el benchmark TFWM, permitiendo comparar objetivos auto-supervisados bajo un protocolo idéntico de datos y cómputo.
- Sondas de predicción a corto plazo: usando `pool="last"` se obtiene el estado latente en el instante de decisión, que puede alimentar un clasificador o regresor ligero para predecir movimientos futuros de precio o volatilidad.
- Análisis del espacio latente: con `pool="mean"` se pueden estudiar clustering de regímenes de mercado, detección de anomalías o similitud entre ticker-días sobre las representaciones aprendidas.
- Detección de cambios de régimen: la representación agregada de ventanas de 1 Hz permite construir indicadores de deriva o ruptura estructural en series de alta frecuencia.
- Evaluación honesta de generalización temporal: los checkpoints por mes permiten medir degradación fuera de muestra sin contaminación, un requisito habitual en validación de estrategias cuantitativas.
- Reproducibilidad de experimentos: el repositorio de código descarga los meses necesarios y permite reentrenar dos de los codificadores desde cero y contrastarlos con los pesos publicados.
- Extracción de características para pipelines de research: las representaciones pueden servir como entrada a modelos posteriores (árboles, regresiones regularizadas) en lugar de ingeniería manual de features sobre datos de alta frecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño del modelo (~22 M de parámetros, repo de 0,5 GB con cinco checkpoints). Con pesos en fp32, el modelo ocupa del orden de decenas de MB; el grueso del espacio corresponde a los cinco checkpoints.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de inferencia; una RTX 4090, A100 o H100 están sobradamente dimensionadas para este modelo. También es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con varios GB de VRAM.
- Opciones de despliegue: PyTorch nativo (state dict plano), o el cargador `load_encoder` del proyecto `fin-ai-lab/tfwm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo SSL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM encoder — MAE (este) | ~22 M | no disponible | MAE, 75 % de parches enmascarados | `derived-market-data` | Hugging Face + GitHub |
| TFWM encoder — TS2Vec | ~22 M (mismo backbone) | no disponible | contraste temporal (TS2Vec) | `derived-market-data` | misma colección TFWM |
| TFWM encoder — TF-C | ~22 M (mismo backbone) | no disponible | contraste tiempo-frecuencia (TF-C) | `derived-market-data` | misma colección TFWM |

Los 18 codificadores de la colección TFWM comparten backbone, datos y presupuesto de entrenamiento, por lo que la comparación entre ellos aísla el efecto del objetivo auto-supervisado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no produce texto, código ni respuestas conversacionales; cualquier expectativa en ese sentido es un error de uso.
- Dominio restringido: solo acciones estadounidenses en sesión regular, datos de 1 Hz y el periodo 2019-2020. La extrapolación a otros mercados, frecuencias o épocas no está validada.
- Riesgo de sobreajuste a regímenes concretos: aunque los checkpoints evitan fuga temporal en su mes de evaluación, el periodo cubierto es corto y muy condicionado por eventos macroeconómicos específicos.
- El checkpoint `2019-09` no puede reentrenarse con los datos públicos liberados, lo que limita la reproducibilidad completa de ese punto.
- Licencia `derived-market-data`: los pesos derivan de datos de mercado y pueden estar sujetos a restricciones adicionales para uso comercial. Es necesario revisar los términos antes de cualquier despliegue productivo.
- El readout por defecto es `mean`; obtener `pool="last"` requiere modificar el atributo `.pool` en cada sub-backbone tras la carga (incluidos `swa_backbone` y `freq_backbone` en otros codificadores de la familia), lo que es una fuente habitual de errores.
- No se documentan sesgos, métricas de calibración ni evaluaciones de robustez ante datos faltantes o ruidosos.
- Los datos de mercado tienen limitaciones de calidad y disponibilidad; el dataset usa una rejilla de 1 Hz rellenada, lo que puede introducir artefactos en periodos de baja liquidez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-mae
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Partición de datos usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección de codificadores TFWM: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Paper de referencia del objetivo MAE (He et al., 2022): no disponible en la información proporcionada
- Paper *Towards Financial World Modeling* (TFWM): no disponible enlace directo en la información proporcionada
