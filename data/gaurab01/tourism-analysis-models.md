# gaurab01/tourism-analysis-models

## Resumen

`gaurab01/tourism-analysis-models` no es un unico modelo generativo, sino un conjunto de artefactos entrenados que componen una pipeline de analisis de resenas turisticas sobre Nepal. El repositorio agrupa cuatro etapas encadenadas: identificacion de idioma con FastText, deteccion de sarcasmo con XLM-RoBERTa base, clasificacion multietiqueta de aspectos turisticos con XLM-RoBERTa base y clasificacion de sentimiento por aspecto mediante una CNN-BiLSTM en PyTorch. El autor es gaurab01 y el codigo de orquestacion vive en el repositorio `tourism-analysis-pipeline` de GitHub.

El objetivo es el analisis de sentimiento basado en aspectos (ABSA) aplicado a resenas de Booking.com, TripAdvisor, Facebook y Reddit, con soporte para ingles y nepalí, incluyendo texto en nepalí romanizado y codigo mezclado. Las siete categorias de aspecto cubiertas son alojamiento, transporte, limpieza del destino, hospitalidad, accesibilidad, experiencia cultural y precios.

Es relevante por su enfoque de nicho: combina modelos transformer multilingues con un clasificador BiLSTM ligero para la tarea final de sentimiento, y publica metricas de evaluacion en la etapa de aspectos (F1 micro 0,7457). No obstante, el repositorio no incluye una model card con especificaciones completas de entrenamiento, licencia ni datos de benchmark mas alla de las metricas de la etapa 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 etapas: FastText (lang id), XLM-RoBERTa base (sarcasmo y aspectos), CNN-BiLSTM en PyTorch (sentimiento por aspecto) |
| Parametros totales | no disponible (XLM-RoBERTa base: ~278 M por submodelo; FastText y BiLSTM no cuantificados en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ne (incluye nepalí romanizado y codigo mezclado segun etiquetas del clasificador de idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors (XLM-RoBERTa), `.bin` de FastText (`lang_id_model.bin`), `.pt` de PyTorch (`best_model.pt`) |

## Arquitectura y entrenamiento

La pipeline encadena cuatro componentes. La etapa 1 usa un clasificador FastText para identificar idioma con etiquetas como `EN`, `NE_DEV`, `NE_ROM` y `CODE_MIXED`. Las etapas 4 y 5 emplean `xlm-roberta-base` con cabecera `XLMRobertaForSequenceClassification`: la primera para deteccion binaria de sarcasmo y la segunda para clasificacion multietiqueta de siete aspectos turisticos con umbral ajustado a 0,30. La etapa 6 es una CNN-BiLSTM implementada en PyTorch que clasifica el sentimiento por aspecto en `positive`, `negative` o `neutral`, apoyandose en vocabularios propios.

No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de ajuste fino de los modelos XLM-RoBERTa (hiperparametros, epocas, estrategia de congelacion). La unica metrica publicada es la de la etapa 5 con umbral 0,30: F1 micro 0,7457, F1 macro 0,7231, precision micro 0,6681 y recall micro 0,8436.

## Capacidades

- Identificacion de idioma multietiqueta sobre texto turistico, incluyendo ingles, nepalí en devanagari, nepalí romanizado y codigo mezclado.
- Deteccion binaria de sarcasmo en resenas.
- Clasificacion multietiqueta de siete aspectos turisticos: alojamiento, transporte, limpieza del destino, hospitalidad, accesibilidad, experiencia cultural y precios.
- Clasificacion de sentimiento por aspecto (positivo, negativo, neutro) mediante CNN-BiLSTM.
- Procesamiento de resenas provenientes de multiples plataformas (Booking.com, TripAdvisor, Facebook, Reddit).
- Soporte bilingue ingles-nepalí.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de reputacion hotelera: la pipeline permite descomponer resenas de Booking.com por aspecto (limpieza, hospitalidad, precio) y agregar el sentimiento por aspecto para detectar areas de mejora operativa.
- Monitorizacion de destinos turisticos: al clasificar aspectos como limpieza del destino, accesibilidad o experiencia cultural, una oficina de turismo puede priorizar inversiones a partir del sentimiento agregado en redes como Reddit o Facebook.
- Escucha activa en redes sociales: la deteccion de sarcasmo de la etapa 4 ayuda a evitar falsos positivos en el analisis de sentimiento sobre comentarios ironicos en Facebook y Reddit.
- Analisis de mercado para agencias de viajes: la clasificacion por aspectos y el sentimiento permiten comparar la percepcion de precios y transporte entre distintos destinos nepalies.
- Investigacion academica en PLN de bajos recursos: el repositorio sirve como referencia reproducible para ABSA en nepalí y codigo mezclado, con artefactos descargables por etapa.
- Moderacion y triaje de resenas: la identificacion de idioma y la deteccion de sarcasmo permiten enrutar resenas a equipos humanos o a modelos especificos segun el idioma detectado.
- Integracion en dashboards de BI: las salidas por aspecto y sentimiento pueden alimentar paneles de indicadores turisticos con granularidad por plataforma y por region.

## Benchmarks y rendimiento

| Etapa | Metrica | Valor |
|---|---|---|
| Step 5 (aspectos, umbral 0,30) | F1 micro | 0,7457 |
| Step 5 (aspectos, umbral 0,30) | F1 macro | 0,7231 |
| Step 5 (aspectos, umbral 0,30) | Precision micro | 0,6681 |
| Step 5 (aspectos, umbral 0,30) | Recall micro | 0,8436 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas de las etapas 1, 4 y 6 no estan documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, cada submodelo XLM-RoBERTa base en FP16 requiere aproximadamente 0,6 GB de VRAM; el repositorio completo ocupa 4,7 GB en disco.
- GPU recomendadas: no especificadas por el autor. Para XLM-RoBERTa base bastaria una GPU consumer con 4-8 GB de VRAM; el clasificador FastText y la BiLSTM pueden ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: los submodelos XLM-RoBERTa son compatibles con `transformers` (y por extension con TGI o vLLM para servir el clasificador); FastText requiere la libreria `fasttext`; la BiLSTM requiere PyTorch. La descarga selectiva se hace con `snapshot_download` y `allow_patterns`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gaurab01/tourism-analysis-models | Pipeline ABSA (FastText + XLM-R + BiLSTM) | no disponible (~278 M por submodelo XLM-R) | no disponible | en, ne | no disponible | Hugging Face (4,7 GB) |
| xlm-roberta-base (FacebookAI) | Transformer encoder | ~278 M | 512 tokens | 100 idiomas | MIT | Hugging Face |
| CardiffNLP twitter-xlm-roberta-base-sentiment | Clasificador de sentimiento | ~278 M | 512 tokens | multilingue | no disponible | Hugging Face |
| pyabsa / fastabsa (frameworks) | Frameworks ABSA | variable | variable | multilingue | variable | GitHub / PyPI |

La comparativa directa es limitada porque este repositorio no es un modelo unico sino una pipeline especializada en turismo nepalí. Frente a `xlm-roberta-base` generico, anade tareas especificas (sarcasmo, aspectos turisticos, sentimiento por aspecto) pero carece de documentacion de licencia y de evaluacion publica fuera del dominio.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos estan entrenados para resenas turisticas de Nepal; su rendimiento fuera de ese dominio no esta evaluado.
- Ausencia de licencia explicita: no se indica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido.
- Documentacion incompleta: no se detallan datos de entrenamiento, hiperparametros, ni metricas de las etapas 1, 4 y 6.
- Riesgo de alucinacion: al tratarse de clasificadores y no de modelos generativos, el riesgo se traslada a falsos positivos y negativos en la clasificacion, especialmente en sarcasmo y en texto con codigo mezclado.
- Sesgos potenciales: el corpus se limita a cuatro plataformas y a un pais concreto, por lo que puede sobrerrepresentar opiniones de ciertos perfiles de usuario.
- Limitaciones de contexto: los submodelos XLM-RoBERTa base tienen una ventana de 512 tokens; resenas largas requeririan truncamiento o segmentacion.
- Cobertura linguistica limitada a ingles y nepalí; otras lenguas presentes en plataformas turisticas no estan contempladas.
- El umbral de 0,30 en la etapa de aspectos prioriza recall (0,8436) sobre precision (0,6681), lo que puede generar etiquetas espurias en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gaurab01/tourism-analysis-models
- Repositorio de la pipeline en GitHub: https://github.com/gaurabkhatri61/tourism-analysis-pipeline
- XLM-RoBERTa base (modelo subyacente): https://huggingface.co/FacebookAI/xlm-roberta-base
- Documentacion de FastText: https://fasttext.cc/
- Documentacion de Transformers: https://huggingface.co/docs/transformers
