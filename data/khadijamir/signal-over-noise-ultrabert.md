# KhadijaMir/signal-over-noise-ultrabert

## Resumen

Signal-over-noise-ultrabert es un adaptador QLoRA sobre el modelo base UltraBERT-150M, desarrollado por Khadija Mir (junto con Ashly Caicedo Cortes y Qingyun Tian) como proyecto final del curso FTEC 6V96 Natural Language Processing de la Universidad de Texas en Dallas. El adaptador resuelve una tarea concreta de clasificación de texto financiero: leer los titulares de prensa de una accion en un dia y predecir si esa accion tendra un rendimiento mejor, peor o similar al del indice S&P 500 en la siguiente sesion bursatil. Las clases resultantes son BEAT (mejor que el indice), LAG (peor) y NEUTRAL (similar), calculadas a partir del retorno ajustado por mercado.

El modelo es relevante no por su tamano, sino por su enfoque metodologico: demuestra que un adaptador de apenas 2,2 millones de parametros entrenables (un 1,4% de los 153 millones del modelo base) puede superar ligeramente a un ajuste fino completo en macro-F1 de validacion, y que la senal extraible de los titulares es debil pero consistente. La ficha se centra en un adaptador de clasificacion, no en un modelo generativo: no produce texto libre, sino una etiqueta de tres clases por cada par (ticker, dia).

El proyecto se apoya en el dataset de titulares etiquetados de Firas Obeid y en precios de Yahoo Finance, y alimenta la aplicacion Idio, un breve informativo de noticias tipo robo-advisor. La licencia no esta declarada y los idiomas soportados no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-150M) con adaptador LoRA; clasificacion de secuencias de 3 clases |
| Parametros totales | 153 M (modelo base); adaptador LoRA entrenable de 2,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 296 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | Base en 4-bit NF4 durante entrenamiento (QLoRA); pesos merged en el subfolder `merged/`; el adaptador se aplica sobre base de precision completa |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo merged en subfolder `merged/` |
| Libreria | peft (transformers >= 5.20 para carga del adaptador) |
| Modelo base | dmis-lab/UltraBERT-150M |
| Dataset de entrenamiento | firobeid/SP_DOW_NASDAQ_stocks__News_Headlines_labeled (revision `post_processing`) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre UltraBERT-150M, un transformer encoder de 153 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 8, alpha 16 y dropout 0,05 en todas las capas lineales, con un total de 2,2 millones de parametros entrenables. El entrenamiento emplea QLoRA: el modelo base se cuantiza a 4-bit NF4 y se entrena con learning rate 2e-4, batch de 16, una sola epoca y 20.000 filas de entrenamiento, con longitud maxima de 296 tokens. La cabeza de clasificacion tiene tres salidas (LAG=0, NEUTRAL=1, BEAT=2).

Los datos provienen del dataset de titulares etiquetados de Firas Obeid, con precios de Yahoo Finance. De 91.851 dias-accion se conservaron 84.045 (49 tickers posteriores o excluidos de cotizacion no tienen precios, lo que introduce sesgo de supervivencia). Los periodos son: entrenamiento de agosto de 2019 a julio de 2020, validacion de julio a septiembre de 2020, con separaciones de 7 dias. El mes de test (julio de 2019) es anterior al entrenamiento, y octubre de 2020 se usa como comprobacion fuera de tiempo. Las etiquetas se definen por el retorno del dia siguiente ajustado por mercado, cortado en terciles: LAG por debajo de -0,61%, NEUTRAL entre medias, BEAT por encima de +0,55%. El autor senala que las etiquetas brutas y las ajustadas por mercado discrepan en un 32,6% de los dias-accion a un dia y un 30,1% a cinco dias, lo que justifica el ajuste.

Una innovacion metodologica destacable es la comparacion controlada entre QLoRA y ajuste fino completo sobre la misma etiqueta: QLoRA gano en macro-F1 de validacion (0,353 frente a 0,339). Tambien se documenta que ampliar a las 62.931 filas completas empeoro el resultado (macro-F1 de validacion 0,265, por debajo del baseline dummy, con solo 2 llamadas BEAT), por lo que se mantuvo el adaptador de 20.000 filas. Todas las decisiones se tomaron unicamente sobre validacion.

## Capacidades

- Clasificacion de texto financiero en tres clases (BEAT, NEUTRAL, LAG) a partir de titulares de una accion en un dia.
- Prediccion de retorno relativo al S&P 500 del dia siguiente (ajustado por mercado, no retorno bruto).
- Procesamiento de lotes de titulares por par (ticker, dia) con longitud de hasta 296 tokens.
- Integracion en la aplicacion Idio como generador de informes de noticias personalizados.
- Carga via PEFT sobre el modelo base o via modelo merged para reproducir las puntuaciones del notebook.
- Archivos auxiliares de soporte: `risk_profiles.json` (barras de alerta por perfil de riesgo, derivadas de PyMC sobre validacion) y `track_record.csv` (registro de cada llamada de octubre de 2020).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Senal de alerta en un panel de noticias financieras: el modelo clasifica los titulares del dia de un valor del S&P 500, Dow o Nasdaq y emite una etiqueta BEAT/NEUTRAL/LAG que puede mostrarse como indicador complementario, no como recomendacion, en un dashboard de seguimiento.
- Generacion de briefs personalizados: integrado en la app Idio, el adaptador alimenta un resumen de noticias adaptado al perfil de riesgo del usuario, usando `risk_profiles.json` para calibrar los umbrales de alerta.
- Investigacion academica sobre senal en titulares: sirve como referencia reproducible para estudiar cuanto poder predictivo tienen los titulares sobre retornos ajustados por mercado, con particiones temporales documentadas y comparacion contra baseline dummy.
- Filtrado de ruido en pipelines de datos alternativos: el modelo puede descartar dias-accion con senal debil (NEUTRAL) y priorizar la revision manual de los casos BEAT/LAG en un flujo de analisis.
- Evaluacion de estrategias de etiquetado: el proyecto compara etiquetas brutas frente a ajustadas por mercado (discrepancia del 32,6% a un dia), util para equipos que disenan sus propios pipelines de etiquetado financiero.
- Prototipado rapido con recursos limitados: al ser un adaptador de 2,2 M de parametros sobre un base de 153 M, puede desplegarse en una sola GPU de consumo para experimentos de clasificacion de titulares sin infraestructura pesada.
- Docencia y formacion: sirve como ejemplo completo de QLoRA aplicado a finanzas, con notebooks, ablaciones y comparacion contra ajuste fino completo publicados.

## Benchmarks y rendimiento

Los unicos resultados publicados son la precision de la clase BEAT frente al mejor clasificador dummy, en tres periodos:

| Periodo | Este adaptador (precision BEAT) | Mejor dummy | Llamadas BEAT |
|---|---|---|---|
| Validacion (jul-sep 2020) | 0,385 | 0,360 | 905 |
| Test (jul 2019) | 0,333 | 0,326 | 1.233 |
| Fuera de tiempo (oct 2020) | 0,402 | 0,382 | 584 |

La ventaja es pequena (entre 0,7 y 2,5 puntos) pero aparece en los tres periodos. En macro-F1 de validacion, QLoRA obtiene 0,353 frente a 0,339 del ajuste fino completo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 153 M de parametros; en precision completa (fp32) ocupa aproximadamente 0,6 GB y en fp16 unos 0,3 GB, mas el adaptador (2,2 M de parametros, despreciable). El repo completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers + peft (recomendado por el autor), o carga del modelo merged con `AutoModelForSequenceClassification.from_pretrained(repo, subfolder="merged")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signal-over-noise-ultrabert (este) | 153 M base + 2,2 M adaptador | 296 tokens | Clasificacion financiera 3 clases | No disponible | Hugging Face (20 descargas) |
| UltraBERT-150M (base) | 153 M | No disponible | Modelo encoder general | No disponible | Hugging Face |
| FinGPT (referencia del paper) | No disponible | No disponible | LLM financiero generativo | No disponible | Hugging Face / GitHub |

La comparacion con FinGPT es conceptual: FinGPT etiqueta noticias por cambio de precio bruto, mientras que este adaptador usa retorno ajustado por mercado, lo que produce discrepancias del 32,6% en las etiquetas a un dia. No se dispone de comparativas numericas directas con otros clasificadores financieros en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo con titulares de grandes empresas estadounidenses (S&P 500, Dow, Nasdaq); puede ser menos fiable para empresas pequenas, otros sectores u otros mercados.
- Sesgo de supervivencia: 49 tickers posteriores o excluidos de cotizacion no tienen precios y quedaron fuera del dataset.
- Los retornos son antes de costes de transaccion, por lo que la senal no es directamente explotable como estrategia de inversion.
- La ventaja sobre el baseline dummy es muy pequena (0,7 a 2,5 puntos), lo que limita su valor practico como predictor autonomo.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Los modelos de lenguaje pueden arrastrar sesgos de sector, tamano y persona, y pueden ser enganados por texto manipulado (el autor cita material del curso sobre este punto).
- La licencia no esta declarada, por lo que el uso comercial no esta claramente autorizado; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no especificados; el dataset es en ingles financiero estadounidense.
- El adaptador aplicado sobre la base de precision completa desplaza las probabilidades unos puntos respecto al entrenamiento (que uso base 4-bit); para reproducir el notebook debe usarse el modelo merged.
- No es asesoramiento financiero ni servicio fiduciario, segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhadijaMir/signal-over-noise-ultrabert
- Modelo base UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
- Dataset de titulares etiquetados: https://huggingface.co/datasets/firobeid/SP_DOW_NASDAQ_stocks__News_Headlines_labeled
- Aplicacion Idio (Space): https://huggingface.co/spaces/KhadijaMir/idio
- Notebook de ejecucion final: https://colab.research.google.com/drive/1mcjO9nl-OlutODZQPDECDWMAbM8wXZqe?usp=sharing
- Notebook de sesion de trabajo: https://colab.research.google.com/drive/1C5bkmtVFm0_vi6s6zsexJglEwEImjiwR?usp=sharing
- Punto de partida (homework de Ashly): https://colab.research.google.com/drive/1NZcXaXhMe99uvYvHUekPat_Z1JMdiQ_X?usp=sharing
- Paper Data-centric FinGPT (arXiv:2307.10485): https://arxiv.org/abs/2307.10485
- Paper FinGPT (arXiv:2306.06031): https://arxiv.org/abs/2306.06031
