# altslate/indic-chat-mt-small

## Resumen

Indic Chat MT Small es un modelo de traduccion automatica de 483 millones de parametros desarrollado por el usuario altslate, orientado especificamente a traducir texto de chat indio code-mixed y romanizado al ingles. Se trata de un fine-tuning de facebook/m2m100_418M que aborda un problema practico muy concreto: la mayoria de los modelos de traduccion abiertos esperan texto limpio en escritura nativa y, ante entradas romanizadas o con mezcla de idiomas como el hinglish, tienden a copiar la entrada sin traducirla.

El modelo cubre diez idiomas indios (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punjabi y urdu) mas el ingles, tanto en escritura nativa como en romanizacion, incluyendo casos de code-mixing como devanagari entremezclado con palabras inglesas en alfabeto latino. Su tamano reducido permite ejecutarlo en CPU o directamente en el navegador mediante ONNX y transformers.js.

La revision de diciembre de 2026 se presenta como "commercial-clean", con todos los datos de entrenamiento y el modelo profesor bajo licencias que permiten uso comercial. El modelo se distribuye con licencia MIT y pesos en safetensors y ONNX (fp32, fp16 e int8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parametros totales | 483.905.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (ONNX); safetensors en precision completa |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo parte de facebook/m2m100_418M, un transformer encoder-decoder multilingue con tokenizador SentencePiece y vocabulario compartido entre idiomas. Sobre esta base se realizo un fine-tuning orientado a traduccion al ingles desde entradas romanizadas y code-mixed. El modelo emplea el mecanismo estandar de M2M100 con token de idioma de origen (`src_lang`) y token forzado de idioma destino (`forced_bos_token_id`).

Los datos de entrenamiento provienen de tres fuentes: PHINC (traducciones humanas de publicaciones de redes sociales en hinglish), COMI-LINGUA (split de entrenamiento de traduccion, estilo noticias hindi-ingles en variantes romanizada y mixta) y allenai/nllb. La revision de diciembre de 2026 se entreno sobre el split de entrenamiento de COMI-LINGUA MT. No se detalla en la informacion disponible el numero total de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Una particularidad tecnica destacable es la ausencia de letras telugu en el vocabulario de M2M100: para traducir telugu debe mapearse previamente a escritura kannada (mismo diseno, desplazamiento Unicode de 0x80) y usar el codigo de idioma `kn`. El modelo incluye variantes ONNX verificadas contra decodificacion greedy en PyTorch sobre 250 frases, con coincidencia exacta en fp32 (250/250) y del 58% en int8, sin perdida de calidad medida en chrF++.

## Capacidades

- Traduccion de texto hinglish y code-mixed al ingles.
- Traduccion de texto romanizado en diez idiomas indios al ingles.
- Traduccion desde escritura nativa (incluido devanagari mezclado con palabras inglesas).
- Manejo de entradas de estilo chat y redes sociales, no solo texto formal.
- Ejecucion en navegador mediante transformers.js con cuantizacion int8.
- Inferencia en CPU con latencia reducida (200 ms por frase en int8 sobre CPU Apple M-series).
- Deteccion automatica de idioma opcional mediante el modelo complementario altslate/indic-chat-lid-small.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Moderacion y analisis de contenido en redes sociales: el modelo traduce publicaciones en hinglish y texto romanizado al ingles para que los equipos de moderacion puedan revisarlas sin conocer los idiomas de origen, aprovechando su entrenamiento especifico en PHINC.
- Atencion al cliente multilingue en India: permite convertir mensajes de chat de usuarios en hindi, tamil o bengali romanizado al ingles para su procesamiento por sistemas de tickets o clasificadores entrenados en ingles.
- Localizacion de conversaciones de soporte: integrado en pipelines de post-procesado, traduce transcripciones de chat para generar informes en ingles a partir de interacciones en diez idiomas indios.
- Procesamiento de resenas y encuestas: traduce opiniones de usuarios escritas en escritura nativa o romanizada para agregarlas en dashboards analiticos en ingles.
- Traduccion en el navegador sin servidor: la variante ONNX int8 (0.7 GB) permite desplegar traduccion local en aplicaciones web con transformers.js, sin enviar datos a un servicio externo.
- Preprocesado para pipelines de NLP: sirve como paso previo de traduccion al ingles para alimentar clasificadores, buscadores o sistemas de resumen que solo operan en ingles.
- Investigacion en traduccion code-mixed: proporciona una linea base reproducible y ligera para experimentos sobre hinglish y romanizacion, con licencia MIT y datos comercialmente limpios.

## Benchmarks y rendimiento

Resultados publicados en la model card (chrF++ / BLEU con sacrebleu 2.6, minusculas):

| Metrica | PHINC test | COMI roman | COMI mixed |
|---|---|---|---|
| Copiar la entrada (sin traduccion) | 43.8 / 28.8 | 38.6 | 19.1 |
| Indic Chat MT Small | 57.0 / no disponible | no disponible | no disponible |
| NLLB-200-distilled-600M | 42.5 / no disponible | no disponible | no disponible |
| opus-mt-mul-en | 36.5 / no disponible | no disponible | no disponible |

En mensajes de chat reservados en los diez idiomas, un juez LLM puntua las traducciones desde entrada romanizada con 3.48 sobre 5, frente a 1.14 de NLLB-200-distilled-600M. En la comparacion de variantes ONNX frente a PyTorch (greedy, 250 frases): PyTorch 52.1 chrF++, fp32 52.1 (250/250 coincidencias), fp16 52.1 (246/250), int8 52.2 (146/250). Latencia en CPU Apple M-series: 520 ms (fp32), 1.880 ms (fp16, lento en CPU), 200 ms (int8). El conjunto COMI es in-domain para esta revision, por lo que sus columnas no son comparables con los otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en fp32 para inferencia (483M parametros), unos 0.5 GB en fp16 y unos 0.25 GB en int8 para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta pensado para CPU y navegador. Una RTX 4090 o A100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o integradas, y en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch), transformers.js (ONNX, navegador y Node), y cualquier runtime compatible con ONNX. No se menciona soporte especifico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 200 ms por frase en int8 sobre CPU Apple M-series; 520 ms en fp32. El throughput no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PHINC chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Chat MT Small | 483M | no disponible | 57.0 | MIT | Hugging Face, ONNX, transformers.js |
| NLLB-200-distilled-600M | 600M | no disponible | 42.5 | CC-BY-NC (no comercial) | Hugging Face |
| opus-mt-mul-en | no disponible | no disponible | 36.5 | no disponible | Hugging Face |
| Copiar la entrada (baseline) | no aplica | no aplica | 43.8 | no aplica | no aplica |

Indic Chat MT Small supera a NLLB-200-distilled-600M en 14.5 puntos de chrF++ en PHINC y ofrece licencia MIT comercialmente limpia, frente a la licencia no comercial de NLLB. Su ventaja principal es el entrenamiento especifico en texto romanizado y code-mixed, terreno donde los modelos genericos fallan.

## Limitaciones y advertencias

- El modelo solo traduce hacia ingles; no soporta traduccion entre idiomas indios ni desde el ingles.
- El telugu requiere un mapeo manual de escritura a kannada y el codigo `kn`; no funciona directamente con letras telugu.
- Las referencias de PHINC son ruidosas (algunas sin traducir, a medias o incorrectas), lo que afecta a la fiabilidad de las metricas.
- El conjunto COMI es in-domain para esta revision, por lo que sus resultados no deben compararse directamente con otros modelos.
- La decodificacion en transformers.js es greedy, con calidad algo inferior al ejemplo en Python con beam search (beam 4).
- La cuantizacion int8 altera aproximadamente el 40% de las salidas ligeramente, aunque sin perdida de calidad medida en la muestra evaluada.
- Riesgo de alucinacion y de traducciones inexactas en entradas muy coloquiales, con abreviaturas o jerga no vista en entrenamiento.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de los conjuntos citados.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (PHINC y COMI-LINGUA son CC-BY-4.0) si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-mt-small
- Demo en el navegador (Space): https://huggingface.co/spaces/altslate/indic-chat-mt
- Modelo de deteccion de idioma: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Tokenizador para transformers.js: https://huggingface.co/Xenova/m2m100_418M
- Dataset PHINC: https://huggingface.co/datasets/LingoIITGN/PHINC
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Dataset NLLB: https://huggingface.co/datasets/allenai/nllb
