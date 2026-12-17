# akashiitkanpur/indian-legal-lm-58m-summarization

## Resumen

Indian Legal LM 58M: Judgment Summarisation es un modelo de lenguaje de 57,2 millones de parametros desarrollado por el equipo del proyecto CS781 del IIT Kanpur (publicado bajo el usuario akashiitkanpur). Su tarea es generar resumenes abstractivos de sentencias judiciales indias completas en ingles, mediante un esquema de decodificacion map-reduce: el documento se divide en fragmentos, cada uno se resume por separado y los resumenes parciales se concatenan.

Tecnicamente es la variante de atencion latente multi-cabeza (MLA) del modelo base indian-legal-lm-58m, con adaptadores Houlsby de cuello de botella 48 entrenados especificamente para resumir. Solo se entrenaron 1,13 millones de parametros (adaptadores y normalizaciones de capa); el resto del backbone quedo congelado. Fue la mejor entrega del equipo en la competicion de la fase 6 del capstone, con un BERTScore F1 de 0,8430 en el test oficial (puesto 53 de 124).

Su relevancia es acotada: es un modelo de investigacion pequeno, con 2 descargas y 0 likes en el Hub, orientado a un dominio muy concreto (derecho indio en ingles) y con limitaciones documentadas por el propio autor (resumenes mas cortos que las referencias, un 17 % de cifras incorrectas). Resulta util como referencia reproducible de un pipeline map-reduce con adaptadores sobre un transformer pequeno, no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 10 capas con multi-head latent attention (MLA), RMSNorm, RoPE desacoplado, SwiGLU y embeddings de entrada/salida atados |
| Parametros totales | 57.238.784 (57,2 M) |
| Parametros activos | No aplica (no es MoE); de los 57,2 M solo se entrenaron 1,13 M (adaptadores Houlsby y layer norms) |
| Longitud de contexto | No disponible como ventana unica; el pipeline trocea en fragmentos de hasta 768 tokens con solapamiento de una frase y conserva como maximo 10 fragmentos por sentencia |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (pesos compartidos con permiso de Exploration Lab, propietario del dataset CS-781 Capstone) |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El backbone es un decoder de 10 capas con atencion latente multi-cabeza (MLA), 576 dimensiones ocultas, latente de clave/valor de 128 y embeddings de entrada y salida atados. Sobre cada bloque se insertan dos adaptadores Houlsby de cuello de botella 48, uno tras la atencion y otro tras la capa feed-forward. Durante el ajuste se entrenaron unicamente los adaptadores y las layer norms de los bloques; el resto de los pesos permanecio congelado.

El entrenamiento se realizo sobre el conjunto de la fase 6 de la competicion CS781, con un 10 % de las sentencias (703) reservado como dev. Cada frase del resumen de referencia se asigno al fragmento mas similar segun TF-IDF, de modo que cada fragmento tiene su propio objetivo; un 25 % de fragmentos con objetivo vacio se conservaron para ensenar al modelo a detenerse de inmediato en partes poco relevantes. La perdida fue entropia cruzada solo sobre los tokens del resumen, con label smoothing 0,05. Optimizador AdamW con learning rate 5e-4 para los adaptadores, weight decay 0,01, 10 % de warmup, recorte de gradiente 1,0 y lote de 12 fragmentos (6 x 2 de acumulacion). Se ejecutaron 8 epocas de 1000 ejemplos muestreados al azar, evaluando cada 2 epocas; el checkpoint publicado corresponde a la epoca 8. Todo el entrenamiento se hizo en una Tesla T4 de Colab con precision mixta.

La innovacion principal no esta en el backbone sino en el pipeline de inferencia: un ranking de frases por TF-IDF frente al centroide del documento, con bonus para frases iniciales, finales y palabras clave legales ("held", "dismissed", "section"), y MMR para penalizar casi duplicados; despues una fase map con chunks de hasta 768 tokens y una fase reduce que concatena los resumenes parciales en orden de documento eliminando frases incompletas y casi repetidas. La decodificacion usa busqueda por haz con haz 3, sin 3-gramas repetidos y length scale 0,7, con un limite de hasta 192 tokens por fragmento. Las estadisticas TF-IDF se distribuyen en el archivo `tfidf.json`.

## Capacidades

- Generacion de resumenes abstractivos de sentencias judiciales indias en ingles mediante pipeline map-reduce.
- Manejo de documentos largos por troceado en fragmentos de hasta 768 tokens con solapamiento de una frase y seleccion de hasta 10 fragmentos relevantes.
- Segmentacion de frases con reglas para abreviaturas legales ("v.", "No.", "Sec.").
- Ranking de importancia de frases mediante TF-IDF, bonus posicional, palabras clave legales y MMR.
- Decodificacion con busqueda por haz configurable (`beam=`), control de longitud (`len_scale=`) y supresion de 3-gramas repetidos.
- Interfaz simple: `model.summarize(texto, tokenizer)` acepta un texto o una lista de textos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Resumen exploratorio de sentencias para abogados: el modelo genera en 15 segundos (GPU T4) un resumen de unas 290 palabras de una sentencia completa, util como primera lectura antes de revisar el documento original.
- Indexacion y clasificacion de archivos judiciales: los resumenes generados pueden alimentar un buscador o un sistema de etiquetado sobre corpus de sentencias indias en ingles, aprovechando el ranking TF-IDF interno para priorizar las partes relevantes.
- Investigacion academica sobre summarizacion legal: el repositorio documenta el pipeline completo (ranking, chunking, adaptadores, decodificacion) y permite reproducir el experimento con un coste de computo minimo en una T4.
- Linea base de comparacion en competiciones o tesis: con 57,2 M de parametros y BERTScore F1 de 0,8430 en test, sirve como referencia barata frente a modelos generativos grandes en tareas de resumen legal.
- Prototipado de pipelines map-reduce: el codigo de decodificacion y el esquema de adaptadores Houlsby son reutilizables para otros dominios con documentos largos y etiquetas de resumen por fragmento.
- Extraccion preliminar de datos estructurados con revision humana: fechas, secciones y resultados pueden localizarse en el resumen, pero dado que un 17 % de las cifras no aparecen en la fuente, cualquier uso requiere verificacion contra la sentencia original.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BERTScore F1 (test oficial) | 0,8430 |
| ROUGE-1 (test oficial) | 0,4154 |
| ROUGE-L (test oficial) | 0,2181 |
| Ranking en competicion | 53 de 124 |
| BERTScore F1 (dev, 50 sentencias) | 0,843 |
| ROUGE-1 (dev) | 0,420 |
| ROUGE-L (dev) | 0,228 |
| Verificacion de reproducibilidad (dev) | 29 de 50 resumenes identicos palabra por palabra; ROUGE-L 0,963 entre conjuntos; ROUGE-1 0,4217 frente a 0,4204; ROUGE-L 0,2297 frente a 0,2276 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 57,2 M de parametros en fp32 los pesos ocupan aproximadamente 0,23 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: el autor reporta unos 15 segundos por sentencia tipica en una Tesla T4; en CPU el mismo proceso tarda 2-3 minutos.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), aunque no se han publicado mediciones especificas por modelo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y la dependencia `scikit-learn` para el ranking de frases; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~15 s por sentencia en T4 y 2-3 minutos en CPU; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian Legal LM 58M: Judgment Summarisation | 57,2 M (1,13 M entrenados) | Fragmentos de 768 tokens, hasta 10 por sentencia | BERTScore F1 0,8430, ROUGE-1 0,4154 (test oficial) | other (permiso de Exploration Lab) | Hugging Face, requiere `trust_remote_code` |
| indian-legal-lm-58m | 57,2 M | No disponible | No disponible | No disponible | Hugging Face (mismo autor), variante con atencion multi-cabeza |
| Modelos legales genericos tipo LegalBERT | ~110 M | 512 tokens | No disponible para resumen abstractivo | No disponible | Hugging Face |
| Modelos generativos grandes (p. ej. familia Llama) | 7-70 B | 4096-128000 tokens | No disponible en esta comparacion | Variable | Hugging Face |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico pariente documentado es `indian-legal-lm-58m`, la variante con atencion multi-cabeza del mismo backbone.

## Limitaciones y advertencias

- Los resumenes son mas cortos que las referencias: en dev promedian unas 290 palabras frente a 670, y cubren aproximadamente una quinta parte de las palabras de contenido de la referencia.
- Riesgo de alucinacion factica: alrededor del 17 % de los numeros en los resumenes de dev (fechas, secciones, importes) no aparecen en la sentencia fuente. Hay que verificar nombres, fechas, secciones y resultados contra el documento original.
- Estilo mayoritariamente extractivo: cerca de la mitad de los 3-gramas del resumen se copian literalmente de la fuente.
- Datos de entrenamiento estrechos: solo sentencias indias en ingles; no se ha evaluado en otros dominios ni idiomas.
- Licencia "other" con permisos dependientes de Exploration Lab, propietario del dataset CS-781 Capstone; las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de cualquier despliegue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- No es asesoramiento legal.
- El modelo no esta pensado para generacion general, razonamiento, codigo ni conversacion; su unico uso previsto es el resumen de sentencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-summarization
- Modelo hermano (variante multi-head attention): https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Dataset CS-781 Capstone de Exploration Lab: https://huggingface.co/dat (referencia incompleta en la model card; no se dispone de la URL completa)
