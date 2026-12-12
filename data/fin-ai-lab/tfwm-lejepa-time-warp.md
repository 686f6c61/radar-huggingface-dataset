# fin-ai-lab/tfwm-lejepa-time-warp

## Resumen

TFWM encoder — LeJEPA Time Warping es un codificador auto-supervisado para series temporales financieras de alta frecuencia, desarrollado por fin-ai-lab. Forma parte de la familia de 18 codificadores comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos ellos con el mismo backbone transformer de aproximadamente 22 millones de parámetros y entrenados durante 12 pasadas sobre los mismos periodos de seis meses, de modo que la única diferencia sustancial entre ellos es el objetivo de entrenamiento. Este checkpoint concreto emplea LeJEPA, una arquitectura predictiva de embeddings conjuntos con regularizador isotrópico-gaussiano (SIGReg), aplicada sobre dos vistas globales y seis locales por muestra.

El modelo resuelve un problema clásico en la modelización de mercados: obtener representaciones latentes útiles de datos de microestructura (cotizaciones, volúmenes, tamaños de libro) sin necesidad de etiquetas supervisadas. Trabaja sobre datos de renta variable estadounidense en sesión regular muestreados a 1 Hz, con 9 canales de mercado más 11 canales de información de vista calculados en tiempo de carga, sumando 20 canales de entrada. El pipeline declarado es `feature-extraction`: no genera texto ni respuestas, sino embeddings que después se consumen en sondas de predicción o en análisis del espacio latente.

Su relevancia actual radica en dos factores. Primero, la evaluación rigurosa: se publica un checkpoint por mes de evaluación, cada uno entrenado exclusivamente con los seis meses inmediatamente anteriores, de forma que nunca ha visto el mes sobre el que se evalúa. Segundo, la reproducibilidad: el código del proyecto permite reentrenar dos de los codificadores desde cero y verificar el resultado contra estos pesos. El repositorio ocupa 0,5 GB e incluye los checkpoints de cinco meses (2019-09, 2020-01, 2020-08, 2020-09 y 2020-12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 12 capas, ancho 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana definida por patch 8 sobre rejilla de 1 Hz; numero de patches no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | other, con nombre de licencia `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |
| Canales de entrada | 20 (9 de mercado + 11 de informacion de vista) |
| Dataset de entrenamiento | fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense (`1Hz_mosaic_mnth/`) |
| Pooling en configuracion | `mean` |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El backbone es un transformer de 12 capas con ancho 384, 6 cabezas de atencion, MLP de 1536 y patch de 8 posiciones sobre la rejilla de 1 Hz, con codificacion posicional sinusoidal, sumando aproximadamente 22 millones de parametros. La innovacion central no esta en el backbone sino en el objetivo: LeJEPA combina una arquitectura predictiva de embeddings conjuntos (JEPA) con el regularizador SIGReg, que empuja las representaciones hacia una distribucion isotropica-gaussiana para evitar el colapso de representaciones, un fallo habitual en el aprendizaje auto-supervisado por comparacion de vistas.

Cada muestra se descompone en dos vistas globales y seis locales, generadas mediante dos deformaciones temporales (time warps) suaves e independientes de una misma ventana. Es decir, el modelo aprende invariancia a reescalados temporales suaves del mismo tramo de mercado, lo que resulta coherente con la naturaleza de los datos financieros, donde el mismo fenomeno puede desarrollarse a velocidades ligeramente distintas. El entrenamiento recorre 12 pasadas sobre el periodo de seis meses, con learning rate base 6e-05, weight decay 0,05 y batch de 256. Los datos proceden de `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, con un registro por ticker-dia sobre la rejilla de 1 Hz completada y barajado dentro de cada mes. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa, lo cual es esperable en un modelo de extraccion de caracteristicas.

## Capacidades

- Extraccion de caracteristicas (embeddings) de ventanas de datos de mercado de renta variable estadounidense a 1 Hz.
- Aprendizaje auto-supervisado sin etiquetas: las representaciones se obtienen sin objetivos supervisados de rentabilidad.
- Invariancia a deformaciones temporales suaves gracias al entrenamiento con time warps.
- Dos modos de lectura: embedding del ultimo patch (`pool="last"`), pensado para sondas de prediccion en el instante de decision, y media sobre patches (`pool="mean"`), pensada para analisis del espacio latente.
- Soporte de multiples checkpoints por mes de evaluacion, cada uno con separacion temporal estricta respecto al mes evaluado.
- Compatibilidad con PyTorch estandar: los pesos son state dicts planos cargables con `torch.load`.
- Integracion con el codigo del proyecto mediante `load_encoder(ckpt, pool=...)`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un codificador de series temporales.

## Casos de uso

- Investigacion en modelizacion de mercados: obtener representaciones latentes de ventanas de microestructura y analizar su estructura geometrica (por ejemplo, clustering de regimenes de mercado) usando el pooling `mean`, que es el que almacena `config.json`.
- Sondas de prediccion supervisadas: congelar el encoder y entrenar una cabeza ligera sobre el embedding del ultimo patch para predecir variables objetivo definidas por el investigador en el instante de decision.
- Validacion temporal rigurosa: usar el checkpoint de 2020-12 (entrenado con 2020-06 a 2020-11) para evaluar un pipeline sin fuga de informacion futura, replicando el protocolo del paper.
- Comparacion de objetivos de entrenamiento: al compartir backbone, datos y numero de pasadas con los otros 17 codificadores de la coleccion TFWM, permite aislar el efecto del objetivo LeJEPA frente a alternativas en igualdad de condiciones.
- Reproducibilidad de resultados: reentrenar los codificadores cubiertos por `examples/` del repositorio de codigo y contrastar los pesos obtenidos con los publicados, como control de integridad del pipeline.
- Extraccion de caracteristicas en pipelines de investigacion cuantitativa: generar embeddings por ticker-dia sobre la rejilla de 1 Hz y alimentar modelos posteriores de riesgo o deteccion de anomalias, siempre dentro del marco de licencia derivada de datos de mercado.
- Analisis de invariancia temporal: estudiar como varian las representaciones bajo reescalados temporales suaves, aprovechando que el modelo fue entrenado explicitamente para ser invariante a ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al trabajo *Towards Financial World Modeling* (TFWM) para la comparacion entre los 18 codificadores, pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~22M parametros en precision completa (fp32) el peso ronda los 88 MB, por lo que la VRAM necesaria es minima y el cuello de botella sera el tamano de lote y la longitud de ventana, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, con amplio margen, incluso en fp32.
- Opciones de despliegue: PyTorch nativo (carga directa del state dict) o el codigo del proyecto `fin-ai-lab/tfwm` mediante `load_encoder`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM LeJEPA Time Warping (este) | ~22M | no disponible | JEPA con SIGReg y time warps | derived-market-data | Hugging Face, 5 checkpoints |
| TFWM TS2Vec (misma coleccion) | ~22M | no disponible | Contraste temporal jerarquico | no disponible en la informacion | Hugging Face, coleccion TFWM |
| TFWM TF-C (misma coleccion) | ~22M | no disponible | Contraste en dominio tiempo-frecuencia | no disponible en la informacion | Hugging Face, coleccion TFWM |
| Otros 15 codificadores TFWM | ~22M | no disponible | Distintos objetivos auto-supervisados | no disponible en la informacion | Hugging Face, coleccion TFWM |

Los 18 codificadores de la coleccion comparten backbone, datos y regimen de entrenamiento, por lo que la comparacion relevante es exclusivamente la del objetivo de aprendizaje. No se dispone de cifras de rendimiento comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a renta variable estadounidense en sesion regular durante 2019-2020, un periodo que incluye el shock de la COVID-19; el comportamiento fuera de ese regimen y de ese mercado no esta validado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de representaciones poco informativas o espurias si se aplica el modelo a datos con distribucion distinta a la de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo linguistico; no procesa texto ni tiene capacidades multilingues. La longitud de contexto no esta especificada en la informacion disponible.
- Restricciones de licencia: la licencia es `other` con nombre `derived-market-data`, lo que sugiere restricciones derivadas de los datos de mercado subyacentes. No se detallan los terminos exactos en la informacion disponible; es imprescindible revisarlos antes de cualquier uso comercial.
- El checkpoint `2019-09/` se entreno con un periodo (2019-03 a 2019-08) anterior al rango cubierto por el dataset publicado (2019-07 a 2020-12), por lo que no puede reentrenarse desde ese dataset.
- El pooling almacenado en `config.json` es `mean` para todos los codificadores auto-supervisados; para obtener la lectura del ultimo patch hay que sobrescribir `.pool = "last"` en cada sub-backbone tras la carga (`backbone`, y tambien `swa_backbone` en TS2Vec o `freq_backbone` en TF-C).
- No se documentan tecnicas de cuantizacion, por lo que el despliegue en entornos con restricciones de memoria debe hacerse en los formatos nativos de PyTorch.
- Uso en produccion: el modelo es un extractor de caracteristicas de investigacion, no un sistema de decision; cualquier aplicacion financiera real requiere validacion independiente y cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-lejepa-time-warp
- Codigo del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Subcarpeta del dataset usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Coleccion de codificadores TFWM: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Trabajo de referencia: *Towards Financial World Modeling* (TFWM), citado en la model card; no se proporciona URL directa en la informacion disponible.
