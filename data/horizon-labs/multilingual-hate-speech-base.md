# Horizon-Labs/multilingual-hate-speech-base

## Resumen
Horizon-Labs/multilingual-hate-speech-base es un modelo de clasificación de texto multi-etiqueta especializado en detección de discurso de odio en aproximadamente 50 idiomas. Lo desarrolla Horizon-Labs y se construye sobre jhu-clsp/mmBERT-base, un encoder moderno disponible en safetensors y ONNX. Tiene 307,5 millones de parámetros y una ventana de contexto que no figura en la información proporcionada.

El modelo resuelve un problema concreto de moderación: distinguir el discurso de odio entendido como ataque a grupos protegidos (por raza, religión, origen, género, orientación sexual, identidad, discapacidad o edad) de insultos ordinarios, críticas a ideas, ataques a figuras públicas o empresas, y de la contra-actitud. Para ello devuelve probabilidades independientes con activación sigmoide de las etiquetas `hate` y de siete etiquetas de grupo objetivo: `target_race`, `target_religion`, `target_origin`, `target_gender`, `target_sexuality`, `target_age` y `target_disability`.

Su relevancia actual se apoya en tres aspectos: la cobertura multilingüe amplia, la publicación de una evaluación unificada sobre conjuntos de HateCheck y comentarios reales retenidos, y la disponibilidad de modelos ONNX para ejecución en CPU y en navegador con transformers.js. La licencia es Apache-2.0, lo que permite uso comercial y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (modelo base mmBERT-base) |
| Parametros totales | 307.536.392 (unos 308M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 641 MB, cuantización de embeddings); fp32 en safetensors y ONNX |
| Idiomas soportados | multilingüe, unos 50 idiomas: en, es, fr, de, it, pt, nl, pl, cs, ro, hu, el, bg, sr, hr, uk, ru, sv, da, no, fi, tr, ar, he, fa, ur, hi, bn, ta, te, mr, zh, ja, ko, vi, th, id, ms, tl, sw, am, ha, yo, af |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (modelo cuantizado incluido); compatible con transformers y transformers.js |
| Pipeline | text-classification (clasificación multi-etiqueta) |
| Tamaño del repositorio | 3,1 GB |
| Modelo base | jhu-clsp/mmBERT-base |
| Descargas | 333 |

## Arquitectura y entrenamiento
El modelo emplea un backbone transformer encoder de tipo ModernBERT, concretamente mmBERT-base de jhu-clsp, adaptado a una cabeza de clasificación multi-etiqueta con activaciones sigmoideas independientes por etiqueta. Las etiquetas son `hate` y las siete de grupo objetivo mencionadas. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la aplicación de RLHF o DPO; al tratarse de un encoder clasificador, el ajuste se orienta a clasificación supervisada multi-etiqueta.

La model card indica que los datos de entrenamiento incluyen textos de Measuring Hate Speech y HateXplain, pero excluyendo los elementos de test y sin usar sus etiquetas correspondientes a esos elementos. La evaluación se realizó sobre conjuntos no usados en entrenamiento: Multilingual HateCheck (40.310 casos en 11 idiomas), comentarios reales de Stormfront, ETHOS, OLID-BR y K-MHaS. La cuantización int8 de embeddings en ONNX se valida frente a fp32 con una diferencia media de probabilidades de 0,0012 sobre 448 textos de prueba.

## Capacidades
- Clasificación multi-etiqueta de discurso de odio mediante probabilidades independientes con sigmoide, con umbral recomendado `hate >= 0.5` o ajustable sobre datos propios.
- Identificación del grupo atacado cuando `hate` es alto: raza, religión, origen, género, sexualidad, edad y discapacidad.
- Distinción entre discurso de odio y otras categorías: insultos ordinarios, blasfemias, ataques a políticos, empresas o aficionados deportivos, crítica de ideas y contra-discurso se tratan como no odio.
- Cobertura multilingüe de unos 50 idiomas, incluidos inglés, español, francés, alemán, italiano, portugués, neerlandés, polaco, checo, rumano, húngaro, griego, búlgaro, serbio, croata, ucraniano, ruso, sueco, danés, noruego, finés, turco, árabe, hebreo, persa, urdu, hindi, bengalí, tamil, telugu, maratí, chino, japonés, coreano, vietnamita, tailandés, indonesio, malayo, tagalo, suajili, amárico, hausa, yoruba y afrikáans.
- Ejecución en CPU y en navegador mediante ONNX y transformers.js con cuantización `q8`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador.

## Casos de uso
- Moderación de plataformas UGC: filtrar comentarios en foros, redes o secciones de noticias detectando discurso de odio y el grupo objetivo para enrutar a revisión humana o aplicar acciones automáticas con umbral configurable.
- Enrutado de colas de revisión: usar las etiquetas de grupo objetivo para priorizar casos por sensibilidad (por ejemplo, incitación a la violencia racial frente a insultos no odiosos) y asignar revisores especializados.
- Moderación en tiempo real en el navegador: integrar el modelo cuantizado ONNX con transformers.js para prefiltrar contenido antes de enviarlo al servidor, reduciendo coste y latencia.
- Investigación social y monitorización de discurso: análisis longitudinal de comentarios en varios idiomas (por ejemplo, seguimiento de discurso xenófobo o islamófobo en campañas electorales) usando la etiqueta de grupo objetivo como variable.
- Sistemas de complemento a modelos de toxicidad: combinar este clasificador con un modelo de toxicidad general para separar toxicidad genérica de odio a grupos protegidos y reducir falsos positivos en insultos o críticas.
- Cumplimiento normativo y auditoría de contenidos: generar informes agregados de incidencia de discurso de odio por idioma y grupo protegido en plataformas sujetas a obligaciones de moderación.
- Filtrado previo en pipelines de datos: depurar corpus de entrenamiento o datasets de investigación eliminando contenidos de odio antes de su publicación o uso en modelos de lenguaje.

## Benchmarks y rendimiento
Evaluación según la model card: ROC AUC de la probabilidad de odio y F1 con umbral 0,5. Ningún elemento de test se usó en entrenamiento.

| Modelo | Licencia | HateCheck 11 idiomas: AUC | HateCheck: F1 @ 0,5 | Comentarios reales retenidos, 4 conjuntos: AUC medio | Measuring Hate Speech (EN)¹: AUC | HateXplain (EN)¹: AUC | Nota |
|---|---|---|---|---|---|---|---|
| Este modelo (308M) | Apache-2.0 | 0,866 | 0,805 | 0,841 | 0,757 | 0,847 | multilingüe |
| facebook/roberta-hate-speech-dynabench-r4-target (125M) | no indicada | 0,607 | 0,435 | 0,781 | 0,752 | 0,761 | inglés (Dynabench) |
| cardiffnlp/twitter-roberta-base-hate-latest (125M) | CC-BY-4.0 | 0,541 | 0,167 | 0,713 | 0,863 | 0,731 | tweets en inglés; entrenado en 13 conjuntos de odio, probablemente incluye Measuring Hate Speech |
| Hate-speech-CNERG/dehatebert-mono-english (110M) | Apache-2.0 | 0,569 | 0,309 | 0,687 | 0,737 | 0,722 | inglés |
| pysentimiento/robertuito-hate-speech (109M) | no indicada | 0,574 | 0,174 | 0,683 | 0,680 | 0,569 | tweets en español |
| IMSyPP/hate_speech_multilingual (178M) | MIT | 0,691 | 0,762 | 0,741 | 0,803 | 0,609 | multilingüe; puntuación = 1 - P(aceptable) |
| christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New (560M) | MIT | 0,973 | 0,961 | 0,767 | 0,797 | 0,781 | multilingüe; AUC 1,00 en 8 idiomas de HateCheck, probablemente entrenado sobre HateCheck |

¹ In-domain: Measuring Hate Speech (6.000 comentarios, odio si la puntuación de los autores es > 0,5) y HateXplain test (ofensivo pero no odio cuenta como negativo). Otros textos de estos dos datasets, no los elementos de test ni sus etiquetas, están en los datos de entrenamiento.

## Requisitos de hardware
- VRAM en fp32: unos 1,2 GB solo para pesos (308M parámetros × 4 bytes), más activaciones; con ONNX int8 de embeddings el archivo es de 641 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; también funciona en CPU. No se especifican datos de latencia ni rendimiento (throughput) en la información proporcionada.
- Consumer GPU: cabe con holgura en GPUs de gama media (por ejemplo, RTX 3060, RTX 4060) y en GPUs con 4 GB o más; en CPU es plenamente viable dada la cuantización int8.
- Despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js en navegador con `dtype: "q8"`, y también compatible con Text Embeddings Inference (etiqueta text-embeddings-inference) y endpoints compatibles.
- Formato repo: 3,1 GB en total, con safetensors y ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licensing | HateCheck AUC / F1 | Comentarios reales AUC | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-hate-speech-base | 308M | ~50 | Apache-2.0 | 0,866 / 0,805 | 0,841 | no disponible | HF, ONNX, transformers.js |
| IMSyPP/hate_speech_multilingual | 178M | multilingüe | MIT | 0,691 / 0,762 | 0,741 | no disponible | HF |
| christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New | 560M | multilingüe | MIT | 0,973 / 0,961 (posible fuga con HateCheck) | 0,767 | no disponible | HF |
| facebook/roberta-hate-speech-dynabench-r4-target | 125M | inglés | no indicada | 0,607 / 0,435 | 0,781 | no disponible | HF |
| pysentimiento/robertuito-hate-speech | 109M | español | no indicada | 0,574 / 0,174 | 0,683 | no disponible | HF |

En conjunto, el modelo de Horizon-Labs presenta el mejor equilibrio entre rendimiento en HateCheck multilingüe y generalización a comentarios reales retenidos, superando a los modelos monolingües en Inglés y Español, y a IMSyPP en AUC de HateCheck y comentarios reales. El modelo de XLM-RoBERTa muestra un AUC outstanding en HateCheck, pero la propia model card advierte de una probable contaminación por entrenamiento en HateCheck, lo que hace menos fiable ese dato.

## Limitaciones y advertencias
- Riesgo de alucinación moderado en un clasificador: puede producir falsos positivos y falsos negativos; la model card recomienda ajustar el umbral de `hate` con datos propios.
- La distinción entre insulto ordinario y discurso de odio es sensible al contexto y a la variación lingüística; el umbral por defecto 0,5 puede no ser óptimo en dominios específicos.
- Las etiquetas de grupo objetivo solo son interpretables cuando `hate` es alto; usarlas con valores bajos de `hate` puede ser engañoso.
- Evaluación sesgada hacia determinados dominios (redes sociales, foros, comentarios de noticias) y hacia los idiomas presentes en HateCheck; el rendimiento en idiomas con pocos datos puede ser peor.
- En Measuring Hate Speech (EN), el AUC es 0,757, robusto pero inferior al de algunos modelos monolingües especializados (cardiffnlp 0,863), aunque también en HateXplain (0,847) supera a la mayoría.
- Riesgo de contaminación de datos: algunos modelos de la comparativa pueden haber entrenado sobre HateCheck; el propio modelo declara no haber usado textos de los conjuntos de test, aunque sí otros textos de Measuring Hate Speech y HateXplain.
- Licencia Apache-2.0 permite uso comercial; no se indican restricciones adicionales de uso responsable más allá de las buenas prácticas en trust and safety.
- La información no especifica la longitud máxima de contexto, por lo que en textos largos habrá que truncar o dividir en fragmentos.

## Enlaces
- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo complementario de toxicidad: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Dataset Multilingual HateCheck: https://huggingface.co/datasets/mteb/multi-hatecheck
- Dataset hate_speech18 (Stormfront): https://huggingface.co/datasets/odegiber/hate_speech18
- Dataset ETHOS: https://github.com/intelligence-csd-auth-gr/Ethos-Hate-Speech-Dataset
- Dataset OLID-BR: https://huggingface.co/datasets/dougtrajano/olid-br
- Dataset K-MHaS: https://github.com/adlnlp/K-MHaS
- Dataset Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Dataset HateXplain: https://github.com/hate-alert/HateXplain
- facebook/roberta-hate-speech-dynabench-r4-target: https://huggingface.co/facebook/roberta-hate-speech-dynabench-r4-target
- cardiffnlp/twitter-roberta-base-hate-latest: https://huggingface.co/cardiffnlp/twitter-roberta-base-hate-latest
- Hate-speech-CNERG/dehatebert-mono-english: https://huggingface.co/Hate-speech-CNERG/dehatebert-mono-english
- pysentimiento/robertuito-hate-speech: https://huggingface.co/pysentimiento/robertuito-hate-speech
- IMSyPP/hate_speech_multilingual: https://huggingface.co/IMSyPP/hate_speech_multilingual
- christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New: https://huggingface.co/christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New
