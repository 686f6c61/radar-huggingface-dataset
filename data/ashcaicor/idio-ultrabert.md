# AshCaiCor/idio-ultrabert

## Resumen

Idio UltraBERT es un adaptador QLoRA sobre el modelo base dmis-lab/UltraBERT-150M, un encoder tipo BERT de 150 millones de parametros especializado en el dominio financiero. Lo desarrolla el equipo formado por Ashly Caicedo Cortes, Khadija Mir y Qingyun Tian en el marco del proyecto final de la asignatura FTEC 6V96 Natural Language Processing de la Universidad de Texas en Dallas (UT Dallas), impartida por el Dr. Firas Obeid. El adaptador resuelve una tarea muy concreta: dado el conjunto de titulares de prensa de una accion para un dia, predecir si esa accion lo hara mejor que el S&P 500 en la siguiente sesion bursatil (BEAT), peor (LAG) o de forma similar (NEUTRAL).

La relevancia del modelo es doble. Por un lado, es un ejemplo de clasificacion de texto financiero con etiquetas ajustadas al mercado, en lugar de usar el cambio de precio bruto como hacen aproximaciones previas como FinGPT; los autores documentan que ambas etiquetas discrepan en el 32,6 % de los dias-accion a un dia y el 30,1 % a cinco dias. Por otro, sirve de motor para la aplicacion Idio, un robo-advisor personalizado que genera un resumen de noticias con alertas por perfil de riesgo.

El modelo solo entrena 2,2 millones de parametros sobre los 153 millones del modelo base (un 1,4 %), lo que lo convierte en un adaptador ligero y facil de desplegar. La ventana de contexto efectiva es de 296 tokens, suficiente para concatenar los titulares de un dia de una accion concreta. El repo ocupa 0,3 GB e incluye tanto el adaptador LoRA como una version fusionada (`merged/`) que es la que ejecuta la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con adaptador LoRA de rango 8 |
| Parametros totales | 153 millones (modelo base UltraBERT-150M) |
| Parametros activos | 2,2 millones entrenados (1,4 % del total) |
| Longitud de contexto | 296 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); adaptador en safetensors de precision completa; version fusionada disponible |
| Idiomas soportados | No disponible (el modelo base UltraBERT es predominantemente ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA y carpeta `merged/`) |
| Libreria | peft (requiere transformers >= 5.20) |
| Tarea | Clasificacion de texto multietiqueta (3 clases: LAG, NEUTRAL, BEAT) |
| Dataset de entrenamiento | firobeid/SP_DOW_NASDAQ_stocks__News_Headlines_labeled (revision `post_processing`) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo base es UltraBERT-150M, un encoder transformer de la familia BERT con 150 millones de parametros, ajustado al dominio financiero por dmis-lab. Sobre el se aplica un adaptador LoRA de rango 8, alpha 16, dropout 0,05, insertado en todas las capas lineales, con un cabezal de clasificacion de 3 etiquetas. El entrenamiento se hace con QLoRA: el modelo base se carga cuantizado en 4-bit NF4 y solo se actualizan los pesos del adaptador, lo que reduce drasticamente los requisitos de memoria frente al fine-tuning completo.

Los datos provienen del dataset de titulares de noticias de acciones del S&P 500, Dow y Nasdaq etiquetado por el Dr. Obeid, cruzado con precios de Yahoo Finance. Se conservan 84.045 de 91.851 dias-accion; 49 tickers posteriormente adquiridos o retirados de cotizacion no tienen precios, lo que introduce sesgo de supervivencia. La etiqueta es el retorno ajustado al mercado del dia siguiente, cortado en terciles: LAG por debajo de -0,61 %, NEUTRAL en el rango intermedio y BEAT por encima de +0,55 %. El periodo de entrenamiento va de agosto de 2019 a julio de 2020, la validacion de julio a septiembre de 2020 (con huecos de 7 dias) y el test corresponde a julio de 2019, anterior al entrenamiento, con octubre de 2020 como comprobacion fuera de tiempo. Se entrenan 20.000 filas durante una epoca, con batch 16 y learning rate 2e-4.

Una innovacion metodologica destacable es la seleccion del enfoque: los autores comparan QLoRA con el fine-tuning completo sobre la misma etiqueta y el adaptador gana en macro-F1 de validacion (0,353 frente a 0,339). Tambien documentan que ampliar el entrenamiento a las 62.931 filas completas degrada el rendimiento (macro-F1 de 0,265, por debajo del baseline dummy y con solo 2 llamadas BEAT), por lo que mantienen el adaptador de 20.000 filas.

## Capacidades

- Clasificacion de titulares financieros en tres clases (BEAT, LAG, NEUTRAL) a partir del conjunto de noticias de un dia para una accion.
- Prediccion de retorno relativo ajustado al mercado a un dia, no solo direccion absoluta del precio.
- Procesamiento de texto en ingles financiero (titulares de prensa economica de grandes companias estadounidenses).
- Generacion de alertas por perfil de riesgo mediante los umbrales calibrados con PyMC sobre validacion (`risk_profiles.json`).
- Produccion de un registro de seguimiento de llamadas (`track_record.csv`) para auditoria de predicciones.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No soporta vision ni audio.
- Capacidades multilingues: no disponibles; el modelo base esta orientado a ingles.

## Casos de uso

- Resumen diario de noticias para inversionistas minoristas: la aplicacion Idio usa el adaptador para etiquetar los titulares del dia de cada accion en cartera y generar un breve con alertas BEAT/LAG/NEUTRAL ajustadas al perfil de riesgo del usuario.
- Senal auxiliar en estrategias cuantitativas de muy corto plazo: el modelo puede integrarse como una feature mas en un pipeline que combine senales de precio, volumen y noticias, dado que su ventaja sobre un baseline dummy es pequena (0,7 a 2,5 puntos) y conviene usarla como un input entre varios.
- Monitorizacion de carteras personalizadas: al procesar los titulares de cada posicion, el modelo permite priorizar que noticias revisar manualmente, usando la probabilidad BEAT como criterio de triaje.
- Investigacion academica sobre senal de noticias: el repo incluye resultados de ablacion, comparacion de metodos y analisis de novedad (`ablation_results.csv`, `method_comparison.csv`, `novelty_results.csv`) que sirven de base para replicar o extender el estudio.
- Filtrado previo en sistemas de alertas: el adaptador puede descartar titulares con baja probabilidad de mover el precio relativo, reduciendo el ruido antes de pasar el texto a un modelo generativo mas costoso.
- Educacion y prototipado en NLP financiero: al ser un adaptador ligero (2,2 M de parametros entrenados, 0,3 GB de repo) y con notebooks publicos, es util para ensenar tecnicas de QLoRA y etiquetado ajustado al mercado en cursos de NLP.
- Auditoria de decisiones asistidas por IA: el `track_record.csv` con todas las llamadas de octubre de 2020 permite revisar a posteriori el comportamiento del modelo en un periodo fuera de tiempo.

## Benchmarks y rendimiento

Los unicos resultados publicados son la precision de la clase BEAT frente al mejor clasificador dummy, en tres periodos:

| Periodo | Adaptador Idio | Mejor dummy | Llamadas BEAT |
|---|---|---|---|
| Validacion (jul-sep 2020) | 0,385 | 0,360 | 905 |
| Test (jul 2019) | 0,333 | 0,326 | 1.233 |
| Fuera de tiempo (oct 2020) | 0,402 | 0,382 | 584 |

La ventaja es de 0,7 a 2,5 puntos porcentuales y se mantiene en los tres periodos. En macro-F1 de validacion, el adaptador obtiene 0,353 frente a 0,339 del fine-tuning completo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit ocupa aproximadamente 0,1 GB de pesos; en fp16, alrededor de 0,3 GB. La inferencia completa cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para volumentes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (requiere transformers >= 5.20), la version fusionada en `merged/` con `AutoModelForSequenceClassification`, y exportacion a ONNX para servir via Triton o similar. No se recomienda vLLM ni TGI porque estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 150 M de parametros con entradas de 296 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idio UltraBERT (este) | 153 M (2,2 M entrenados) | 296 tokens | Clasificacion de titulares financieros con retorno ajustado al mercado | No disponible | Hugging Face |
| dmis-lab/UltraBERT-150M | 150 M | No disponible | Encoder financiero generico | No disponible | Hugging Face |
| FinGPT (aproximaciones de etiquetado) | Variable (modelos generativos) | Variable | Analisis de sentimiento financiero con etiquetas de precio bruto | Open source | Repositorios FinGPT |
| Modelos BERT financieros (FinBERT y similares) | ~110-340 M | 512 tokens | Sentimiento financiero (positivo/negativo/neutro) | Generalmente abierta | Hugging Face |

La diferencia clave frente a FinBERT y otros clasificadores de sentimiento es que Idio UltraBERT no predice sentimiento subjetivo sino retorno relativo ajustado al mercado, y que la etiqueta se construye con terciles sobre datos de entrenamiento, lo que hace las clases equilibradas por diseno. Frente a FinGPT, la diferencia esta en el etiquetado: FinGPT usa cambio de precio bruto, mientras que este adaptador resta el retorno del S&P 500.

## Limitaciones y advertencias

- Entrenado solo con titulares de grandes companias estadounidenses (S&P 500, Dow, Nasdaq); puede ser menos fiable para empresas pequenas, otros sectores u otros mercados.
- Sesgo de supervivencia: 49 tickers retirados o adquiridos no tienen precios y quedan fuera del dataset.
- Los retornos son brutos, antes de costes de transaccion, comisiones y slippage.
- La ventaja sobre el baseline dummy es muy pequena (0,7 a 2,5 puntos); no debe interpretarse como una senal de trading robusta.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de sobreconfianza en las probabilidades: la version que aplica el adaptador sobre el modelo base en precision completa desplaza las probabilidades unos puntos respecto al entrenamiento en 4-bit; para reproducir los resultados del notebook hay que usar la carpeta `merged/`.
- Los modelos de lenguaje pueden arrastrar sesgos de sector, tamano y persona, y ser enganados por texto manipulado, segun advierte la propia model card.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El modelo es solo informativo; la model card indica explicitamente que no constituye asesoramiento financiero ni servicio fiduciario.
- Requiere transformers >= 5.20 para cargar el adaptador con peft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AshCaiCor/idio-ultrabert
- Modelo base UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
- Dataset de titulares etiquetados: https://huggingface.co/datasets/firobeid/SP_DOW_NASDAQ_stocks__News_Headlines_labeled
- Aplicacion Idio (Space): https://huggingface.co/spaces/KhadijaMir/idio
- Notebook del run final: https://colab.research.google.com/drive/1mcjO9nl-OlutODZQPDECDWMAbM8wXZqe?usp=sharing
- Notebook de sesion de trabajo: https://colab.research.google.com/drive/1C5bkmtVFm0_vi6s6zsexJglEwEImjiwR?usp=sharing
- Notebook de punto de partida (homework de Ashly): https://colab.research.google.com/drive/1NZcXaXhMe99uvYvHUekPat_Z1JMdiQ_X?usp=sharing
- Paper Data-centric FinGPT (arXiv:2307.10485): https://arxiv.org/abs/2307.10485
- Paper FinGPT (arXiv:2306.06031): https://arxiv.org/abs/2306.06031
