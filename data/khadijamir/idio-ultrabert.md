# KhadijaMir/idio-ultrabert

## Resumen

Idio UltraBERT es un adaptador QLoRA sobre el modelo base UltraBERT-150M, un encoder tipo BERT de 150 millones de parámetros desarrollado por el grupo DMIS Lab. El adaptador lo publica Khadija Mir como proyecto final de la asignatura FTEC 6V96 Natural Language Processing de la Universidad de Texas en Dallas, junto a Ashly Caicedo Cortes y Qingyun Tian. Su tarea es concreta: recibe los titulares de prensa de una acción para un día y predice si esa acción lo hará mejor que el S&P 500 al día siguiente (BEAT), peor (LAG) o de forma similar (NEUTRAL).

El modelo resuelve un problema de clasificación de texto financiero en tres clases, donde la etiqueta no es el retorno bruto sino el retorno ajustado al mercado (retorno de la acción menos retorno del S&P 500), cortado en terciles. Esta decisión de diseño lo diferencia de aproximaciones previas como las etiquetas de FinGPT, que usan el cambio de precio bruto; según la model card, ambas etiquetas discrepan en el 32,6 % de los días-acción a un día y en el 30,1 % a cinco días.

Es relevante ahora como ejemplo de adaptación eficiente (solo se entrenan 2,2 millones de 153 millones de parámetros, un 1,4 %) aplicada a una señal financiera débil, con una evaluación honesta que reconoce un margen pequeño pero consistente frente a la línea base trivial. Alimenta la aplicación Idio, un robo-advisor personalizado de resúmenes de noticias alojado en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con adaptador LoRA sobre UltraBERT-150M |
| Parametros totales | 153 millones (base); 2,2 millones entrenados en el adaptador (1,4 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Longitud máxima de entrenamiento de 296 tokens |
| Tipos de cuantizacion | Base en 4 bits NF4 durante el entrenamiento QLoRA; se distribuye adaptador en safetensors y modelo fusionado |
| Idiomas soportados | No disponible (los titulares del dataset son en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT y carpeta `merged/`) |

## Arquitectura y entrenamiento

El modelo base UltraBERT-150M es un encoder transformer de 150 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 8, alpha 16, dropout 0,05, aplicado a todas las capas lineales, con tasa de aprendizaje 2e-4, tamaño de lote 16 y una sola época sobre 20.000 filas de entrenamiento. El entrenamiento usa QLoRA: la base se cuantiza a 4 bits NF4 y solo se actualizan los parámetros del adaptador. La longitud máxima de secuencia es de 296 tokens.

Los datos provienen del dataset `SP_DOW_NASDAQ_stocks__News_Headlines_labeled` del Dr. Firas Obeid (revisión `post_processing`), con precios de Yahoo Finance. Se conservaron 84.045 de 91.851 días-acción; 49 tickers adquiridos o retirados posteriormente no tienen precios, lo que introduce sesgo de supervivencia. Los periodos son: entrenamiento de agosto de 2019 a julio de 2020, validación de julio a septiembre de 2020, separados por huecos de 7 días; el mes de test (julio de 2019) es anterior al entrenamiento y octubre de 2020 es la comprobación fuera de tiempo. El QLoRA se comparó con ajuste fino completo sobre la misma etiqueta y ganó en macro-F1 de validación (0,353 frente a 0,339). Entrenar con las 62.931 filas completas empeoró el resultado (macro-F1 de validación 0,265, por debajo de la línea base trivial y con solo 2 predicciones BEAT), por lo que se mantuvo el adaptador de 20.000 filas.

## Capacidades

- Clasificación de texto financiero en tres clases (LAG, NEUTRAL, BEAT) a partir de titulares de prensa de un día.
- Predicción de retorno ajustado al mercado del día siguiente para acciones del S&P 500, Dow y Nasdaq.
- Procesamiento de lotes de titulares por acción y día con una ventana de hasta 296 tokens.
- Inferencia mediante `transformers` y `peft` (requiere transformers >= 5.20) o con el modelo fusionado de la carpeta `merged/`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingües declaradas, ni visión, ni audio, ni modo de razonamiento.

## Casos de uso

- Clasificación diaria de titulares bursátiles: dado el conjunto de noticias de una acción en un día, el modelo devuelve la probabilidad de que supere, iguale o quede por debajo del S&P 500 al día siguiente, útil como señal auxiliar en un pipeline de análisis cuantitativo.
- Resúmenes personalizados de noticias en una aplicación de asesoramiento: la app Idio lo usa para generar un breve informativo con alertas ajustadas al perfil de riesgo del usuario, leyendo `risk_profiles.json` y `track_record.csv`.
- Filtro previo en estrategias de inversión: puede actuar como capa de descarte que marque titulares con mayor probabilidad de movimiento relativo positivo, antes de aplicar modelos más costosos o reglas de cartera.
- Investigación académica sobre señales débiles: sirve como referencia reproducible para estudiar hasta qué punto los titulares aportan información sobre movimientos relativos al mercado, con una partición temporal estricta.
- Evaluación de sesgo de etiquetado: permite comparar etiquetas de retorno bruto frente a retorno ajustado al mercado en un mismo corpus, gracias a los archivos `label_cuts.json` y `novelty_results.csv`.
- Monitorización de carteras de gran capitalización: al estar entrenado con empresas grandes de EE. UU., encaja en paneles de seguimiento de compañías del S&P 500, el Dow o el Nasdaq con actualización diaria.
- Docencia y prototipado de PEFT: el repositorio incluye cuadernos de Colab y resultados de ablación que lo convierten en un ejemplo práctico de QLoRA aplicado a clasificación.

## Benchmarks y rendimiento

La model card reporta precisión de la clase BEAT (frecuencia con la que una predicción BEAT es correcta) frente al mejor clasificador trivial (Dummy Classifier):

| Periodo | Este adaptador | Mejor dummy | Llamadas BEAT |
|---|---|---|---|
| Validación (jul a sep 2020) | 0,385 | 0,360 | 905 |
| Test (jul 2019) | 0,333 | 0,326 | 1.233 |
| Fuera de tiempo (oct 2020) | 0,402 | 0,382 | 584 |

El margen es pequeño (de 0,7 a 2,5 puntos) pero aparece en los tres periodos. La model card indica que los titulares son una señal débil para movimientos relativos al mercado al día siguiente. También se reporta macro-F1 de validación de 0,353 para QLoRA frente a 0,339 para ajuste fino completo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 150 millones de parámetros; en fp32 ocupa aproximadamente 0,6 GB, en fp16 unos 0,3 GB y en 4 bits alrededor de 0,1 GB, más el adaptador (unos 9 MB en safetensors). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama baja son adecuadas.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `peft`, o cargando la carpeta `merged/` con `AutoModelForSequenceClassification`; también es convertible a ONNX o ejecutable con llama.cpp si se exporta, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idio UltraBERT (este) | 153 M (2,2 M entrenados) | 296 tokens | Clasificación financiera en 3 clases | No disponible | Hugging Face, 0 descargas |
| UltraBERT-150M (base) | 150 M | No disponible | Encoder general | No disponible | Hugging Face (dmis-lab) |
| FinGPT (aproximación de etiquetas) | Variable, modelos generativos | No disponible | Análisis financiero generativo | No disponible | Repositorio abierto |
| Ajuste fino completo de UltraBERT-150M | 150 M | 296 tokens | Misma tarea | No disponible | Referencia interna del proyecto |

La comparación con FinGPT no es directa: FinGPT es una familia de modelos generativos para finanzas, mientras que este adaptador es un clasificador discriminativo. Frente al ajuste fino completo del mismo base, el adaptador QLoRA obtiene mejor macro-F1 de validación (0,353 frente a 0,339) con solo el 1,4 % de parámetros entrenables.

## Limitaciones y advertencias

- Entrenado solo con titulares de grandes empresas estadounidenses (S&P 500, Dow, Nasdaq); puede ser menos fiable para empresas pequeñas, otros sectores u otros mercados.
- Sesgo de supervivencia: 49 tickers retirados o adquiridos no tienen precios y quedaron fuera del entrenamiento.
- Los retornos son antes de costes de transacción; la señal no incorpora comisiones ni deslizamiento.
- El margen frente a la línea base trivial es muy estrecho (0,7 a 2,5 puntos), por lo que no debe usarse como única base para decisiones de inversión.
- Los modelos de lenguaje pueden arrastrar sesgos de sector, tamaño y persona, y pueden ser engañados con texto manipulado, según advierte la propia model card.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- La aplicación del adaptador sobre la base en precisión completa desplaza las probabilidades unos puntos respecto al entrenamiento; para reproducir los resultados del cuaderno hay que usar la carpeta `merged/`.
- El modelo es solo informativo y no constituye asesoramiento financiero ni servicio fiduciario.
- No dispone de capacidades generativas, multilingües ni de razonamiento; su uso queda limitado a clasificación de titulares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhadijaMir/idio-ultrabert
- Modelo base UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
- Aplicación Idio (Space): https://huggingface.co/spaces/KhadijaMir/idio
- Dataset de titulares: https://huggingface.co/datasets/firobeid/SP_DOW_NASDAQ_stocks__News_Headlines_labeled
- Cuaderno de la ejecución final: https://colab.research.google.com/drive/1mcjO9nl-OlutODZQPDECDWMAbM8wXZqe?usp=sharing
- Cuaderno de sesión de trabajo: https://colab.research.google.com/drive/1C5bkmtVFm0_vi6s6zsexJglEwEImjiwR?usp=sharing
- Cuaderno de partida (tarea de Ashly): https://colab.research.google.com/drive/1NZcXaXhMe99uvYvHUekPat_Z1JMdiQ_X?usp=sharing
- Liu et al. (2023), Data-centric FinGPT: https://arxiv.org/abs/2307.10485
- Yang et al. (2023), FinGPT: https://arxiv.org/abs/2306.06031
