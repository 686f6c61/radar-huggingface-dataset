# Horizon-Labs/multilingual-hate-speech-base

## Resumen

Multilingual Hate Speech Detector (base, 308M) es un modelo de clasificación de texto desarrollado por Horizon-Labs para detectar discurso de odio en inglés y alrededor de 50 idiomas adicionales. El modelo no se limita a una etiqueta binaria: devuelve probabilidades sigmoideas independientes para la presencia de odio (`hate`) y para el grupo protegido atacado (raza, religión, origen, género, sexualidad, edad, discapacidad), lo que permite moderar contenido con granularidad y trazabilidad.

Se construye sobre `jhu-clsp/mmBERT-base`, un transformer encoder de tipo ModernBERT adaptado a multilingüismo, con 307.536.392 parámetros totales (aproximadamente 308M). La licencia Apache-2.0 y la inclusión de pesos ONNX (incluida una variante int8 de 641 MB) lo hacen desplegable tanto en servidores con GPU como en CPU y en el navegador mediante transformers.js.

Su relevancia actual reside en la combinación de cobertura lingüística amplia, evaluación contra conjuntos de prueba funcionales adversariales (Multilingual HateCheck) y comentarios reales retenidos (Stormfront, ETHOS, OLID-BR, K-MHaS), y una distinción explícita entre discurso de odio e insultos, blasfemias o contra-discurso, que son tratados como negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT) |
| Parametros totales | 307.536.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX `model_quantized.onnx`); fp32 en safetensors; q8 en transformers.js |
| Idiomas soportados | multilingüe; en, es, fr, de, it, pt, nl, pl, cs, ro, hu, el, bg, sr, hr, uk, ru, sv, da, no, fi, tr, ar, he, fa, ur, hi, bn, ta, te, mr, zh, ja, ko, vi, th, id, ms, tl, sw, am, ha, yo, af (aprox. 50 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-base`. La cabeza de clasificación es multi-etiqueta con activación sigmoidea independiente por etiqueta, en lugar de softmax: una misma entrada puede activar simultáneamente `hate` y varios `target_*`. Las etiquetas de grupo objetivo son significativas cuando `hate` es alto y no deben interpretarse como clasificación mutuamente excluyente.

El entrenamiento combina datos de múltiples fuentes. Según la model card, parte de los textos de Measuring Hate Speech y de HateXplain (excluyendo los ítems de test y sus etiquetas) forman parte del conjunto de entrenamiento. La evaluación se realizó sobre conjuntos no vistos: Multilingual HateCheck (40.310 casos funcionales en 11 idiomas), comentarios reales retenidos de Stormfront (`hate_speech18`), ETHOS binario, OLID-BR test y K-MHaS. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al ser un encoder de clasificación, estas técnicas no son el mecanismo habitual.

Como innovación destacable, el modelo incluye exportación ONNX con cuantización int8 (embeddings int8, 641 MB) cuya desviación media de probabilidad respecto a fp32 es de 0,0012 sobre 448 textos de prueba, lo que habilita inferencia en CPU y en navegador con pérdida mínima.

## Capacidades

- Clasificación multi-etiqueta de discurso de odio con probabilidad independiente para `hate` y siete etiquetas de grupo objetivo (`target_race`, `target_religion`, `target_origin`, `target_gender`, `target_sexuality`, `target_age`, `target_disability`).
- Distinción entre discurso de odio y negativos duros: insultos, blasfemias, ataques a políticos, empresas o aficionados deportivos, crítica de ideas y contra-discurso se tratan como no odio.
- Cobertura multilingüe de aproximadamente 50 idiomas, con especial foco en los 11 idiomas de Multilingual HateCheck.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js (`dtype: "q8"`).
- Integración con el pipeline `text-classification` de transformers y con Text Embeddings Inference / endpoints compatibles.
- Capacidad de complementar un modelo de toxicidad general (la model card cita `multilingual-toxicity-small` del mismo autor) para separar toxicidad de odio dirigido a grupos protegidos.
- No soporta generación de texto, tool calling, agentes ni visión: es un clasificador encoder.

## Casos de uso

- Moderación de comentarios en foros y redes: el modelo puntúa cada comentario con `hate` y etiquetas de grupo, permitiendo umbrales diferenciados por comunidad y revisión humana priorizada por probabilidad.
- Filtrado previo en plataformas de noticias con comentarios en varios idiomas: al cubrir decenas de lenguas con un solo modelo, se evita mantener un clasificador por idioma y se unifica el criterio de moderación.
- Detección de contra-discurso frente a odio: gracias a los negativos duros de HateCheck (negación, menciones neutrales, contra-discurso), se reduce el falso positivo al moderar respuestas que citan o condenan un mensaje de odio.
- Análisis de sesgos y monitorización de discurso: las etiquetas `target_*` permiten agregar estadísticas por grupo atacado y detectar picos de odio dirigido a colectivos concretos a lo largo del tiempo.
- Investigación en ciencias sociales y lingüística computacional: la salida probabilística multi-etiqueta y la evaluación sobre Measuring Hate Speech facilitan estudios cuantitativos sobre prevalencia y forma del odio en corpus multilingües.
- Despliegue en el navegador o en el borde: la variante ONNX int8 (641 MB) y transformers.js permiten clasificar en cliente sin enviar el texto a un servidor, útil en extensiones y aplicaciones de privacidad.
- Enriquecimiento de pipelines de trust and safety: el modelo puede actuar como segunda etapa tras un filtro de toxicidad general, aportando la dimensión de grupo protegido que un clasificador binario de toxicidad no ofrece.

## Benchmarks y rendimiento

Datos publicados en la model card. La métrica principal es ROC AUC de la probabilidad de `hate` y F1 con umbral 0,5. Ningún ítem de test se usó en entrenamiento, salvo los marcados como in-domain.

| Modelo | Licencia | HateCheck 11 idiomas: AUC | HateCheck: F1 @ 0,5 | Comentarios reales retenidos, 4 sets: AUC medio | Measuring Hate Speech (EN)¹: AUC | HateXplain (EN)¹: AUC | Nota |
|---|---|---|---|---|---|---|---|
| **este modelo** (308M) | Apache-2.0 | 0,866 | 0,805 | 0,841 | 0,757 | 0,847 | multilingüe |
| facebook/roberta-hate-speech-dynabench-r4-target (125M) | no indicada | 0,607 | 0,435 | 0,781 | 0,752 | 0,761 | inglés |
| cardiffnlp/twitter-roberta-base-hate-latest (125M) | CC-BY-4.0 | 0,541 | 0,167 | 0,713 | 0,863 | 0,731 | inglés, tweets |
| Hate-speech-CNERG/dehatebert-mono-english (110M) | Apache-2.0 | 0,569 | 0,309 | 0,687 | 0,737 | 0,722 | inglés |
| pysentimiento/robertuito-hate-speech (109M) | no indicada | 0,574 | 0,174 | 0,683 | 0,680 | 0,569 | español, tweets |
| IMSyPP/hate_speech_multilingual (178M) | MIT | 0,691 | 0,762 | 0,741 | 0,803 | 0,609 | multilingüe |
| christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New (560M) | MIT | 0,973 | 0,961 | 0,767 | 0,797 | 0,781 | multilingüe; probable contaminación con HateCheck |

¹ In-domain: Measuring Hate Speech (6.000 comentarios, odio = puntuación de los autores > 0,5) y split de test de HateXplain (ofensivo pero no odio cuenta como negativo). Otros textos de estos dos datasets (no los ítems de test, ni sus etiquetas) están en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: al ser un encoder de 308M parámetros, la inferencia en fp32 requiere aproximadamente 1,2-1,5 GB de VRAM; en fp16 alrededor de 0,6-0,8 GB; la variante ONNX int8 ocupa 641 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060/4060 en adelante, así como A100, H100 o L4 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con 2 GB o más de VRAM; también en CPU y en navegador.
- Opciones de despliegue: pipeline `text-classification` de transformers, ONNX Runtime (fp32 e int8), transformers.js, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas en la información disponible; al tratarse de un encoder de 308M con contexto corto típico de moderación, es apto para procesamiento por lotes en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Multilingüe |
|---|---|---|---|---|---|
| **este modelo** | 308M | no disponible | multi-etiqueta (odio + grupo objetivo) | Apache-2.0 | sí, ~50 idiomas |
| IMSyPP/hate_speech_multilingual | 178M | no disponible | binario (score = 1 - P(acceptable)) | MIT | sí |
| christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New | 560M | no disponible | binario | MIT | sí |
| facebook/roberta-hate-speech-dynabench-r4-target | 125M | no disponible | binario, inglés | no indicada | no |

Frente a las alternativas, este modelo destaca por la salida multi-etiqueta con grupo objetivo y por la evaluación en comentarios reales retenidos; IMSyPP obtiene mejor AUC en Measuring Hate Speech (0,803 frente a 0,757) y el modelo XLM-R de 560M obtiene cifras muy altas en HateCheck que la model card atribuye a una probable contaminación con ese conjunto.

## Limitaciones y advertencias

- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos: el umbral 0,5 es una recomendación y debe calibrarse sobre datos propios.
- Las etiquetas `target_*` solo son interpretables cuando `hate` es alto; no deben usarse como clasificación independiente de grupo.
- La evaluación in-domain (Measuring Hate Speech, HateXplain) está contaminada parcialmente por textos de entrenamiento, por lo que sus AUC no reflejan rendimiento totalmente fuera de dominio.
- Cobertura desigual entre idiomas: la evaluación funcional se limita a 11 idiomas de HateCheck, aunque la model card declara alrededor de 50; el rendimiento en los idiomas no evaluados es incierto.
- Sesgos conocidos: no se documentan en la información disponible; como clasificador entrenado con datos de foros y redes, puede heredar sesgos de anotación y de dominio.
- La distinción entre odio, insulto y contra-discurso depende del contexto; textos irónicos, citas o discurso reportado pueden clasificarse erróneamente.
- Licencia Apache-2.0: permite uso comercial, pero el despliegue en moderación automatizada requiere supervisión humana y revisión de apelaciones por implicaciones legales y de derechos fundamentales.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones; para ello haría falta un modelo aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo de toxicidad complementario: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Dataset Multilingual HateCheck: https://huggingface.co/datasets/mteb/multi-hatecheck
- Dataset hate_speech18: https://huggingface.co/datasets/odegiber/hate_speech18
- Dataset ETHOS: https://github.com/intelligence-csd-auth-gr/Ethos-Hate-Speech-Dataset
- Dataset OLID-BR: https://huggingface.co/datasets/dougtrajano/olid-br
- Dataset K-MHaS: https://github.com/adlnlp/K-MHaS
- Dataset Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Dataset HateXplain: https://github.com/hate-alert/HateXplain
- Comparativa facebook/roberta-hate-speech-dynabench-r4-target: https://huggingface.co/facebook/roberta-hate-speech-dynabench-r4-target
- Comparativa cardiffnlp/twitter-roberta-base-hate-latest: https://huggingface.co/cardiffnlp/twitter-roberta-base-hate-latest
- Comparativa Hate-speech-CNERG/dehatebert-mono-english: https://huggingface.co/Hate-speech-CNERG/dehatebert-mono-english
- Comparativa pysentimiento/robertuito-hate-speech: https://huggingface.co/pysentimiento/robertuito-hate-speech
- Comparativa IMSyPP/hate_speech_multilingual: https://huggingface.co/IMSyPP/hate_speech_multilingual
- Comparativa christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New: https://huggingface.co/christinacdl/XLM_RoBERTa-Multilingual-Hate-Speech-Detection-New
