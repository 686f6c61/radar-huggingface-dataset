# hf-index-slots/few-label-intent-rd3f351f7

## Resumen

Few-label-intent-rd3f351f7 es un clasificador de intenciones para tickets de paqueteria, publicado en Hugging Face bajo el espacio de nombres hf-index-slots y descrito en su model card como "Parcelo intent classifier (offline, 20 intents)". No es una red neuronal profunda ni un modelo de lenguaje generativo, sino un pipeline hibrido determinista: normalizacion de texto, correccion ortografica basada en vocabulario frecuente, un motor de plantillas y reglas con unos 180 patrones por intent, y un fallback de aprendizaje automatico (TF-IDF con n-gramas de palabra y de caracteres mas regresion logistica multinomial).

El sistema resuelve la clasificacion en 20 intenciones a partir de ficheros JSONL de tickets, con resolucion de tickets multi-intencion mediante conteo de spans y una prioridad de desempate ajustada manualmente. Su relevancia practica reside en que funciona completamente en local, sin GPU, con un tiempo de ejecucion declarado de aproximadamente 2 ms por ticket sobre 2 nucleos de CPU, y con un rendimiento reportado de 50/50 sobre el conjunto de desarrollo etiquetado.

La informacion publicada es muy limitada: el repositorio ocupa 0,0 GB, no declara licencia, idiomas ni pipeline, y la model card no ofrece datos de parametros, contexto, benchmarks ni cuantizacion, por lo que la ficha refleja esos huecos como "no disponible" en lugar de inferirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: normalizacion + correccion ortografica (Damerau-Levenshtein) + motor de plantillas/reglas (~180 patrones por intent) + fallback TF-IDF (word 1-2-grams y char_wb 3-5-grams) con regresion logistica multinomial |
| Parametros totales | No disponible (no es un modelo de lenguaje; el fallback ML se distribuye como `model.pkl` con joblib/pickle) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (clasificacion por ticket, no generacion con ventana de contexto) |
| Tipos de cuantizacion | No disponible (no procede: no hay pesos en precision reducida) |
| Idiomas soportados | No disponible (la model card muestra ejemplos en ingles, sin declarar idiomas oficiales) |
| Licencia | No disponible |
| Formato de pesos | `model.pkl` (joblib/pickle) y `vocab.json`; artefactos adicionales `predict.py`, `classifier.py`, `templates.py` |

## Arquitectura y entrenamiento

La arquitectura es un sistema de clasificacion en cascada con cuatro etapas. La primera es una normalizacion que pasa el texto a minusculas, sustituye numeros de pedido y de paquete (`PC-567718`, `#123`) por `#`, elimina apostrofes y convierte la puntuacion en espacios. La segunda es una correccion de erratas: cada token se sustituye por la palabra de mayor frecuencia del vocabulario del corpus si se encuentra a distancia Damerau-Levenshtein 1 y el candidato es al menos 8 veces mas frecuente, lo que cubre casos como `sennd`, `hasnt` o `wehn`. La tercera etapa es un motor de plantillas y reglas (`templates.py`, `classifier.py`) con aproximadamente 180 patrones de frase por incidencia e incluye filtrado de distractores: los spans se conservan como incidencia real o se descartan cuando aparecen envueltos en marcadores como "already fixed", "this is NOT about the time ...", "before you ask: no, it's not that ...", "unlike last week ..." o "Btw / PS / a friend told me ...". Los tickets con varias incidencias se resuelven por conteo de spans con una prioridad de desempate ajustada manualmente.

La cuarta etapa es un fallback de aprendizaje automatico que solo se invoca cuando ninguna plantilla coincide: un vectorizador TF-IDF (n-gramas de palabra de 1 a 2 y n-gramas de caracteres `char_wb` de 3 a 5) seguido de una regresion logistica multinomial. Este fallback se entreno con 4.000 tickets pseudo-etiquetados por el propio motor de reglas, por lo que su supervision es indirecta y hereda los sesgos y la cobertura del sistema de plantillas; no se documenta el numero de tokens, la composicion del dataset, ni el uso de RLHF o DPO (no aplicables a este tipo de sistema). El vocabulario de correccion de erratas (`vocab.json`) almacena pares palabra-frecuencia, y no se requieren dependencias adicionales empaquetadas en `wheels/`.

## Capacidades

- Clasificacion de tickets de paqueteria en 20 intenciones a partir de `tickets.jsonl`, con salida de un objeto JSON por linea (`{"id": ..., "intent": ...}`).
- Resolucion de tickets con multiples incidencias mediante conteo de spans y prioridad de desempate.
- Filtrado de distractores y negaciones explicitas en el texto del ticket ("already fixed", "this is NOT about", "unlike last week", entre otros marcadores).
- Tolerancia a erratas, transposiciones y apostrofes perdidos gracias a la correccion por distancia Damerau-Levenshtein y frecuencia de corpus.
- Normalizacion de identificadores de pedidos y paquetes para que no introduzcan ruido en la clasificacion.
- Ejecucion completamente offline, sin GPU, con aproximadamente 2 ms por ticket en 2 nucleos de CPU.
- Fallback de ML estadistico cuando no hay coincidencia con ninguna plantilla.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni modo "thinking".
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion en lote de tickets de atencion al cliente: el script `predict.py --input <dir with tickets.jsonl> --output <predictions.jsonl>` procesa directorios completos y genera predicciones linea a linea, lo que permite enrutar automaticamente reclamaciones de paqueteria hacia los equipos responsables sin depender de servicios externos.
- Enrutamiento en sistemas de ticketing (Zendesk, Freshdesk u homologos): el resultado JSON por ticket con el campo `intent` se puede mapear a colas, etiquetas o SLA distintos, y el bajo coste (2 ms por ticket) hace viable clasificar colas historicas completas en segundos.
- Entornos con requisitos de privacidad y sin conectividad: al ser offline y no requerir GPU ni descargas en tiempo de inferencia, encaja en despliegues on-premise o en redes aisladas donde los datos de clientes no pueden salir de la organizacion.
- Limpieza y retiquetado de historicos: con 4.000 tickets juntos en un fichero JSONL, el pipeline puede reprocesar meses de tickets archivados por lotes para medir la distribucion de intenciones y detectar categorias infrarrepresentadas.
- Preprocesado para analitica de calidad: la salida de intenciones sirve como entrada de cuadros de mando de incidencias por tipo, y la resolucion de tickets multi-incidencia por conteo de spans aporta senal sobre la complejidad del caso.
- Clasificacion inicial en pipelines de agentes o RAG: el campo `intent` puede actuar como router previo que selecciona base de conocimiento o herramienta antes de invocar un modelo generativo mayor, evitando esa invocacion en los casos que resuelven las plantillas.
- Pruebas y validacion de reglas: el codigo separa plantillas (`templates.py`), motor (`classifier.py`) y modelo de fallback (`model.pkl`), lo que permite evaluar aisladamente el motor de reglas y el end-to-end sobre el conjunto de desarrollo, tal como reporta la model card con 50/50.
- Monitorizacion de texto ruidoso en produccion: la correccion de erratas y la normalizacion de identificadores permiten clasificar mensajes escritos rapidamente por usuarios, con abreviaturas y errores tipicos de transposicion.

## Benchmarks y rendimiento

La model card solo reporta una medida interna de validacion: 50/50 sobre el conjunto de desarrollo etiquetado, tanto para el motor de reglas en solitario como para el sistema end-to-end. No se especifica la metrica exacta (se presume exactitud por la notacion), por lo que no se pueden presentar resultados comparables de MMLU, HumanEval, GSM8K u otros benchmarks.

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Validacion del autor (motor de reglas solo) | 50/50 | Conjunto de desarrollo etiquetado | La model card no explicita la metrica |
| Validacion del autor (end-to-end) | 50/50 | Conjunto de desarrollo etiquetado | Incluye fallback TF-IDF + regresion logistica |
| Tiempo de inferencia | ~2 ms/ticket | 2 nucleos de CPU | Sin GPU, totalmente offline |
| Tamano del entrenamiento del fallback | 4.000 tickets pseudo-etiquetados | Etiquetados por el motor de reglas | Supervision indirecta |

No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU ni contiene pesos de red neuronal profunda. En CPU requiere memoria suficiente para cargar `vocab.json` y `model.pkl`, cuyo tamano no se especifica (el repositorio declara 0,0 GB).
- GPUs recomendadas: no disponible; no requiere GPU.
- Encaje en GPU de consumo: no procede, funciona en CPU. La model card declara ejecucion en 2 nucleos de CPU y unos 2 ms por ticket.
- Opciones de despliegue: ejecucion directa del script `predict.py` con directorios de entrada y salida JSONL. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de artefacto (`.pkl` + scripts Python).
- Latencia y throughput: aproximadamente 2 ms por ticket en 2 nucleos de CPU segun la model card, lo que equivale a unos 500 tickets por segundo por nucleo en cifras ideales; no se reportan medidas bajo carga concurrente ni con ficheros de gran tamano.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El sistema es un clasificador de reglas con fallback estadistico, no un modelo de lenguaje preentrenado, por lo que las comparaciones habituales basadas en parametros, longitud de contexto o benchmarks no son aplicables.

| Aspecto | Few-label-intent-rd3f351f7 | Alternativas de la misma categoria | Notas |
|---|---|---|---|
| Tipo | Reglas + TF-IDF + regresion logistica | Clasificadores de intenciones con fine-tuning de transformers; no disponible en esta busqueda | No hay datos de terceros en la informacion |
| Parametros | No disponible (no es un LM) | No disponible | - |
| Contexto | No disponible (clasificacion por ticket) | No disponible | - |
| Rendimiento | 50/50 en desarrollo (segun autor) | No disponible | - |
| Licencia | No disponible | No disponible | Impide comparar condiciones de uso |
| Disponibilidad | Publico en Hugging Face | No disponible | - |

## Limitaciones y advertencias

- No se declara licencia, por lo que no se puede asumir permiso para uso comercial ni para redistribucion; es necesario contactar con el autor antes de integrarlo en un producto.
- El repositorio ocupa 0,0 GB segun los metadatos y las descargas y likes son 0, lo que sugiere un espacio de trabajo o un artefacto de indice de Hugging Face mas que un modelo consolidado y auditado.
- Sin licencia, idiomas ni pipeline declarados, no es posible verificar soporte multilingue; los ejemplos de la model card estan en ingles.
- El fallback de ML se entreno con 4.000 tickets pseudo-etiquetados por el propio motor de reglas, lo que introduce sesgo de confirmacion heredado de las plantillas y limita la cobertura fuera de los patrones definidos.
- La validacion reportada (50/50 en el conjunto de desarrollo) es muy pequena y no se acompana de metrica explicita, matriz de confusion ni evaluacion en conjuntos externos; no ofrece garantias de generalizacion a trafico real.
- El motor de reglas con unos 180 patrones por intent y una prioridad de desempate ajustada manualmente es fragil frente a formulaciones no previstas y puede requerir mantenimiento continuo.
- Riesgo de errores de clasificacion en tickets con varias incidencias y negaciones complejas, aunque el sistema filtra marcadores de distractor conocidos.
- Los resultados de correccion ortografica dependen de una frecuencia 8 veces mayor en el corpus de vocabulario; palabras de dominio poco frecuentes o mal escritas pueden no corregirse.
- No hay informacion sobre la memoria consumida ni sobre el comportamiento con ficheros JSONL de gran tamano, por lo que el rendimiento a escala debe medirse antes de llevar el pipeline a produccion.
- Al no requerir GPU ni pesos cuantizados, no aplican las advertencias habituales de VRAM, pero si las de mantenimiento del codigo Python y de las dependencias de joblib/pickle, cuyo formato de pickle supone un riesgo de seguridad si se cargan artefactos de origen no confiable.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/hf-index-slots/few-label-intent-rd3f351f7
- Repositorio y archivos referenciados en la model card (`predict.py`, `classifier.py`, `templates.py`, `vocab.json`, `model.pkl`): https://huggingface.co/hf-index-slots/few-label-intent-rd3f351f7/tree/main
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios externos adicionales.
