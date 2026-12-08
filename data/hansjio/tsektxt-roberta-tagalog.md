# hansjio/tsektxt-roberta-tagalog

## Resumen

TsekTxt (revision v2) es un clasificador binario de credibilidad para texto periodistico en filipino e ingles, desarrollado por el usuario hansjio y publicado en Hugging Face. El modelo parte de `jcblaise/roberta-tagalog-base` y se afina para distinguir entre contenido creible (`1`) y no creible (`0`), abordando el problema de la desinformacion en entornos donde el tagalo y el taglish (mezcla de tagalo e ingles) dominan la conversacion digital. Es relevante porque cubre un nicho poco atendido: la deteccion de desinformacion en lenguas filipinas, con un corpus auditado y deduplicado de 25.339 ejemplos.

Arquitectura RoBERTa base con 109 millones de parametros, orientada a clasificacion de secuencias con una longitud maxima de 128 tokens. El modelo se distribuye en formato safetensors, con un tamano de repositorio de 1,3 GB, e incluye una temperatura de calibracion ajustada sobre validacion (T = 1,5831) que no se aplica en el checkpoint del Hub, que emite logits crudos.

Con 60 descargas y ninguna interaccion social, es un modelo de investigacion temprana, no un producto listo para produccion. Su licencia CC-BY-NC-4.0 restringe el uso comercial, lo que limita su adopcion en plataformas de moderacion de contenidos con animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | 109.083.650 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32) |
| Idiomas soportados | tl (tagalo), en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `jcblaise/roberta-tagalog-base`, un RoBERTa base adaptado al tagalo. La cabeza de clasificacion es binaria sobre la representacion del token `[CLS]`. El entrenamiento se realizo sobre el corpus primario v2 auditado y deduplicado (`n = 25339`), con etiquetas Cruz corregidas y particiones agrupadas 70/15/15. Los hiperparametros declarados son: learning rate 2e-05, batch size 16, maximo 5 epocas con early stopping (paciencia 2 sobre perdida de validacion), max length 128, weight decay 0,01, warmup 0,1, entropia cruzada con pesos de clase y semilla 42.

La innovacion tecnica destacable es la calibracion post-hoc: se ajusto una temperatura de validacion T = 1,5831 sobre `val.csv`, pero el checkpoint publicado emite logits crudos, por lo que el consumidor debe aplicar el escalado manualmente si desea probabilidades calibradas. No se menciona RLHF ni DPO; es un fine-tune supervisado clasico con class weighting para compensar desbalance.

## Capacidades

- Clasificacion binaria de credibilidad: devuelve `0 = not_credible` o `1 = credible` para un texto de entrada.
- Deteccion de desinformacion en texto periodistico en tagalo, ingles y taglish.
- Clasificacion de credibilidad de fuentes o fragmentos noticiosos.
- Manejo de texto mixto tagalo-ingles (code-switching), frecuente en redes sociales filipinas.
- Entrada limitada a 128 tokens, adecuada para titulares, resumenes y parrafos cortos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas.

## Casos de uso

- Moderacion de comentarios en plataformas filipinas: clasificar respuestas y comentarios cortos (menos de 128 tokens) como creibles o no creibles para priorizar revision humana, aprovechando el soporte de taglish.
- Verificacion de titulares en agregadores de noticias: puntuar titulares en tagalo o ingles antes de publicarlos, usando la etiqueta binaria como senal de alarma.
- Investigacion sobre desinformacion en Filipinas: etiquetar corpus de redes sociales para estudios academicos, dado que el modelo se entreno sobre un corpus auditado y deduplicado.
- Filtrado previo en pipelines de fact-checking: descartar contenido claramente creible y dirigir solo los casos dudosos a verificadores humanos, reduciendo carga manual.
- Monitorizacion de campanas de desinformacion: procesar lotes de mensajes cortos y agregar tasas de contenido no creible por fuente o hashtag.
- Clasificacion de credibilidad en herramientas de alfabetizacion mediatica: mostrar al usuario una etiqueta orientativa sobre un fragmento noticioso, con la advertencia de que es una senal automatica y no un veredicto.
- Analisis de discurso politico en redes: etiquetar publicaciones cortas de candidatos o simpatizantes para medir prevalencia de contenido no creible.

## Benchmarks y rendimiento

Resultados internos declarados por el autor sobre el conjunto de test interno (n = 3798; clase positiva = not_credible):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9352 |
| Precision (not_credible) | 0,8993 |
| Recall (not_credible) | 0,9218 |
| F1 (not_credible) | 0,9104 |
| Precision (credible) | 0,9560 |
| Recall (credible) | 0,9427 |
| F1 (credible) | 0,9493 |
| Macro F1 | 0,9298 |
| Weighted F1 | 0,9354 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (109 M de parametros), aproximadamente 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4090, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (libreria nativa), ONNX Runtime, TorchScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son para modelos generativos, no aplicables directamente a un clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hansjio/tsektxt-roberta-tagalog | 109 M | 128 tokens | Clasificacion de credibilidad (tl/en) | cc-by-nc-4.0 | Hugging Face |
| jcblaise/roberta-tagalog-base | no disponible | no disponible | Modelo base tagalo (MLM) | no disponible | Hugging Face |
| Modelos de deteccion de desinformacion multilingues (genericos) | variable | variable | Clasificacion de credibilidad | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Entrenado sobre un unico corpus (n = 25339) con etiquetas Cruz corregidas; puede no generalizar a otras fuentes, dominios o variedades del tagalo.
- Longitud maxima de 128 tokens: textos mas largos se truncan, lo que puede perder contexto relevante.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- El checkpoint del Hub emite logits crudos; la temperatura de calibracion T = 1,5831 debe aplicarse manualmente para obtener probabilidades calibradas.
- Sesgos potenciales derivados del corpus de entrenamiento (fuentes, periodo, sesgo editorial de las etiquetas) no documentados.
- Solo cubre tagalo e ingles; no soporta otras lenguas filipinas como cebuano o ilocano.
- Modelo de investigacion con 60 descargas y sin validacion externa independiente; no recomendado para produccion sin evaluacion propia.
- No es un verificador de hechos: clasifica credibilidad superficial, no verifica afirmaciones contra fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hansjio/tsektxt-roberta-tagalog
- Modelo base: https://huggingface.co/jcblaise/roberta-tagalog-base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
