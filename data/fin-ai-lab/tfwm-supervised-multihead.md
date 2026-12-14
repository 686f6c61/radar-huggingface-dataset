# fin-ai-lab/tfwm-supervised-multihead

## Resumen

TFWM supervised multihead es un codificador (encoder) de series temporales financieras desarrollado por fin-ai-lab, publicado como parte del trabajo *Towards Financial World Modeling* (TFWM). Se trata de un transformer de aproximadamente 22 millones de parámetros que procesa datos de renta variable estadounidense a 1 Hz durante la sesión regular del mercado, con 20 canales de entrada (9 de mercado y 11 de información de vista calculados en carga). No es un modelo generativo de lenguaje: su propósito es extraer representaciones latentes del estado del mercado para alimentar cabezas de predicción posteriores.

La variante "multihead" comparte un único encoder con tres cabezas de predicción (retorno, cambio de volatilidad y cambio de spread, todas a 900 segundos) entrenadas conjuntamente con balanceo por norma de gradiente. Forma parte de una colección de 18 encoders que comparten backbone y régimen de entrenamiento (12 pasadas sobre los mismos tramos de seis meses) y difieren principalmente en el objetivo de entrenamiento, lo que permite comparaciones controladas.

Su relevancia es metodológica: ofrece checkpoints por mes de evaluación, cada uno entrenado sobre los seis meses inmediatamente anteriores y nunca expuesto al mes evaluado, lo que facilita la validación out-of-sample en investigación financiera. La licencia es derivada de datos de mercado, lo que condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas de atencion, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 millones (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de parches configurada; patch de 8 muestras a 1 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | other / derived-market-data |
| Formato de pesos | PyTorch state dicts (`backbone.pt`, `heads.pt`) |
| Canales de entrada | 20 (9 de mercado + 11 de informacion de vista) |
| Frecuencia de datos | 1 Hz, sesion regular de renta variable de EE. UU. |
| Horizonte de prediccion | 900 s |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El backbone es un transformer de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y posiciones sinusoidales. La entrada se tokeniza en parches de 8 muestras (a 1 Hz), y sobre el backbone se montan tres cabezas de predicción —retorno, cambio de volatilidad y cambio de spread, todas a 900 s— entrenadas de forma conjunta con balanceo por norma de gradiente. El pooling usado en entrenamiento es `last` (embedding del último parche, es decir, el estado en el instante de decisión), aunque la lectura con `pool="mean"` se emplea en los análisis latentes del artículo.

Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore`, organizado por día (un día de trading por registro, con todos los tickers y objetivos precalculados), de modo que cada celda de entrenamiento es una sección cruzada del mismo día. El régimen es de 12 pasadas sobre el tramo de seis meses, con LR base 0,0002, weight decay 0,05 y batch efectivo de 256. Se publican cinco checkpoints (`2019-09`, `2020-01`, `2020-08`, `2020-09`, `2020-12`), cada uno entrenado sobre los seis meses previos al mes de evaluación; el de `2019-09` se entrenó sobre un tramo anterior a los datos liberados y no puede reproducirse con ellos. Cada carpeta incluye `train_meta.json` con la configuración resuelta y `xs_ic.json` con el IC transversal de la cabeza sobre el mes evaluado. No se menciona RLHF ni DPO: el entrenamiento es puramente supervisado.

## Capacidades

- Extraccion de caracteristicas (feature extraction) de series temporales de mercado a 1 Hz: el modelo devuelve embeddings por parche o agregados.
- Prediccion multi-tarea a 900 s: retorno, cambio de volatilidad y cambio de spread mediante tres cabezas entrenadas conjuntamente.
- Lectura configurable: `pool="last"` para sondas de prediccion y `pool="mean"` para analisis latentes.
- Procesamiento de secciones cruzadas diarias: cada registro del dataset contiene todos los tickers de un mismo dia.
- Integracion con el codigo del proyecto `fin-ai-lab/tfwm` (`load_encoder`) o carga directa como state dict de PyTorch.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion academica en modelado de mercados: comparar objetivos de entrenamiento (supervisado multi-tarea frente a los otros 17 encoders de la coleccion) manteniendo backbone y datos constantes, lo que aísla el efecto del objetivo.
- Validacion out-of-sample rigurosa: usar los checkpoints por mes para evaluar predicciones sobre el mes siguiente sin fuga de informacion, replicando el protocolo del articulo.
- Generacion de features para modelos de riesgo: extraer embeddings del estado de mercado y alimentar modelos posteriores de volatilidad o spread.
- Analisis de microestructura: estudiar como las representaciones latentes capturan cambios de liquidez (spread) y regimen de volatilidad a escala intradia.
- Senales de trading de alta frecuencia en fase de prototipo: las cabezas predicen retorno a 900 s, utiles como componente de un pipeline de investigacion antes de cualquier despliegue real.
- Reproducibilidad de resultados: los ejemplos del repositorio reentrenan dos encoders desde cero y comparan con estos pesos, sirviendo como banco de pruebas para validar la implementacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `xs_ic.json` (IC transversal de la cabeza sobre el mes de evaluacion) como artefacto por checkpoint, pero no se proporcionan sus valores numericos en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; con ~22 M de parametros en fp32 el peso del backbone ronda los 88 MB, por lo que la huella es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente por tamano; no se especifican modelos concretos.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del modelo; la restriccion real sera el volumen de datos de entrada (1 Hz por ticker y dia).
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `backbone.pt` y `heads.pt`) o mediante `load_encoder` del repositorio `fin-ai-lab/tfwm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM supervised multihead | ~22 M | no disponible | Prediccion multi-tarea de series financieras a 1 Hz | other / derived-market-data | Hugging Face |
| Otros encoders TFWM (17 restantes) | ~22 M (mismo backbone) | no disponible | Distintos objetivos de entrenamiento | other / derived-market-data | Coleccion TFWM en Hugging Face |
| Alternativas externas de series temporales financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con los otros 17 encoders de la coleccion TFWM, que comparten backbone, datos y regimen de entrenamiento y solo difieren en el objetivo; la model card no incluye cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Licencia `derived-market-data`: los pesos derivan de datos de mercado con condiciones propias; el uso comercial esta sujeto a esas restricciones y requiere revision legal.
- El checkpoint `2019-09` se entreno sobre un tramo anterior a los datos liberados y no puede reentrenarse con el dataset publico.
- Los checkpoints estan ligados a meses concretos de 2019-2020; no hay garantia de generalizacion a regimenes de mercado posteriores.
- Modelo especifico de renta variable estadounidense en sesion regular a 1 Hz; no aplica a otros activos, frecuencias o mercados sin reentrenamiento.
- Riesgo de sobreajuste y de senales espurias en datos financieros; el IC reportado por checkpoint debe interpretarse con cautela y validacion out-of-sample adicional.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- La lectura con `pool` requiere atencion: los checkpoints supervisados no tienen `config.json`, y el pool pasado en una config separada se ignora; hay que fijar `.pool = "last"` en cada sub-backbone tras la carga.
- No se documentan sesgos, cuantizaciones ni requisitos de hardware; cualquier uso en produccion exige evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-supervised-multihead
- Repositorio de codigo: https://github.com/fin-ai-lab/tfwm
- Dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore
- Coleccion de encoders preentrenados TFWM: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Articulo *Towards Financial World Modeling* (TFWM): no disponible como enlace directo en la informacion proporcionada
