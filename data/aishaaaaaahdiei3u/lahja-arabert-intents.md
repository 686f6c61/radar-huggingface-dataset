# Aishaaaaaahdiei3u/lahja-arabert-intents

## Resumen

`lahja-arabert-intents` es un clasificador de intenciones para conversaciones de clientes de restaurantes en arabe, afinado sobre `aubmindlab/bert-base-arabertv02`. Lo publica el usuario de Hugging Face Aishaaaaaahdiei3u como parte de un proyecto experimental de procesamiento de lenguaje natural para el dialecto yemeni (`lahja` significa dialecto en arabe). El modelo resuelve la tarea de etiquetar una frase corta del cliente en una de 21 intenciones predefinidas o en la clase fuera de alcance, un paso previo habitual en bots de atencion al cliente y sistemas de gestion de pedidos.

Es relevante por su caracter de ejemplo reproducible y de bajo coste: el ajuste se hizo en CPU, con 368 ejemplos de entrenamiento y un limite de 32 tokens, y solo se publica el adaptador de la ultima capa transformer mas la cabeza de clasificacion (`adapter.safetensors`, que no es un adaptador PEFT ni un modelo completo). La arquitectura subyacente es un transformer encoder BERT de 12 capas con aproximadamente 136 millones de parametros en su version base, aunque la ficha del autor no desglosa el recuento exacto de parametros.

El proyecto es deliberadamente acotado: el propio autor advierte que el modelo no debe usarse para decisiones de pago, cancelacion ni alergias alimentarias, y que las metricas publicadas provienen de un conjunto de prueba del propio proyecto, no de un benchmark ciego externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), afinado parcialmente sobre `aubmindlab/bert-base-arabertv02` |
| Parametros totales | No disponible en la ficha; el modelo base AraBERTv02 es de tamano base (aprox. 136 M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32 tokens durante el entrenamiento y la evaluacion (limite de longitud fijado por el autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`), con enfasis en dialecto yemeni |
| Licencia | `other`, con `license_name: arabert` (licencia AraBERT incluida en el archivo LICENSE del repo) |
| Formato de pesos | `adapter.safetensors` (ultima capa transformer y cabeza de clasificacion) mas `classes.json` para el mapeo de etiquetas |

## Arquitectura y entrenamiento

El modelo parte de AraBERTv02, un transformer encoder tipo BERT preentrenado para arabe por AUB MIND Lab. El ajuste congela las once primeras capas, entrena solo la ultima capa transformer y anade una cabeza de clasificacion lineal sobre la media de las representaciones de tokens no rellenados (mean pooling sobre tokens no pad). La salida es una distribucion sobre 22 clases: 21 intenciones mas una clase fuera de alcance. El orden de las claves en `classes.json` define la numeracion de las clases.

El conjunto de entrenamiento procede del dataset `Aishaaaaaahdiei3u/yemeni-restaurant-nlp`: 109 ejemplos arabes escritos a mano mas 330 variantes sinteticas, de los que 71 se reservaron para validacion y 368 para entrenamiento. Se entrenaron 15 epocas con semilla 31 y se selecciono la epoca 8 por menor perdida de validacion. El autor indica que no se publican los archivos `old.csv` y `eval.csv` del equipo, por lo que no es posible reproducir el entrenamiento completo. Los plots `learning.png` y `confusion.png` documentan la curva de aprendizaje y la matriz de confusion.

## Capacidades

- Clasificacion de texto en una de 21 intenciones de cliente de restaurante mas una clase fuera de alcance.
- Comprension de frases cortas en arabe, con enfasis en expresiones del dialecto yemeni.
- Salida determinista por etiqueta con puntuaciones de probabilidad de la cabeza de clasificacion.
- Inferencia en CPU sin requisitos de GPU.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni capacidades multimodales.
- No se ha documentado soporte multilingue fuera del arabe.

## Casos de uso

- Enrutado de mensajes en un crht o bot de restaurante: clasificar cada mensaje del cliente en una de las 21 intenciones para dirigirlo al flujo adecuado (reserva, horario, menu, direccion, etc.). Es adecuado porque la tarea es de clasificacion corta y el modelo esta afinado exactamente para ese dominio.
- Analitica de conversaciones: etiquetar grandes volumenes de mensajes historicos de clientes para construir dashboards de motivos de contacto por intencion.
- Filtro previo a un modelo generativo: detectar mensajes fuera de alcance para no invocar un LLM (mas caro) en consultas que no pertenecen al restaurante.
- Automatizacion de preguntas frecuentes: combinar la etiqueta de intencion con plantillas de respuesta predefinidas para horarios, ubicacion o metodos de pago.
- Prototipado de bajo coste en CPU: validar una taxonomia de intenciones en un entorno local antes de invertir en un modelo mayor o en un ajuste completo.
- Investigacion sobre dialectos arabes: servir como punto de partida y linea base para experimentos de clasificacion de intenciones con variantes dialectales.
- Moderacion de comentarios: identificar mensajes fuera de alcance o que requieren atencion humana y escalarlos a un operador.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 96 preguntas arabes depuradas de 116 lineas de cuatro pruebas previas del proyecto (se excluyeron las no arabes, duplicados y solapamientos tras normalizacion). El autor advierte que no es un conjunto ciego nuevo.

| Metrica | Resultado |
|---|---|
| Precision global | 74 de 96 (77,08 %) |
| Macro F1 | 0,8209 |
| Precision dentro de alcance | 64 de 67 |
| Precision fuera de alcance | 10 de 29 |
| Linea base: clasificador lineal con expansion | 73 de 96 (entrenado con los 439 ejemplos completos) |

El autor senala que la diferencia de tamano de entrenamiento y el reducido tamano de la muestra impiden concluir una superioridad general, y que estos numeros no son comparables con resultados de analisis de sentimiento.

## Requisitos de hardware

- Inferencia en CPU: el ajuste y la evaluacion se realizaron en CPU, por lo que el modelo puede ejecutarse sin GPU.
- VRAM estimada: no disponible en la ficha; un modelo base BERT de 12 capas suele requerir entre 1 y 2 GB en FP32 y menos en FP16, pero este dato no esta publicado por el autor.
- GPU recomendadas: no disponibles; al ser un modelo de aproximadamente 136 M de parametros cabria en cualquier GPU consumer, aunque no hay datos oficiales.
- Cabe en GPU consumer: no hay dato explicito; por tamano seria esperable que si, pero el autor no lo confirma.
- Opciones de despliegue: script propio `fit.py` proporcionado en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lahja-arabert-intents` | No disponible (base AraBERTv02) | 32 tokens (limite de entrenamiento) | 77,08 % / Macro F1 0,8209 en 96 ejemplos propios | AraBERT (other) | Hugging Face, descargas 0, likes 0 |
| `aubmindlab/bert-base-arabertv02` | Aprox. 136 M (modelo base) | Hasta 512 tokens estandar de BERT | No disponible en la informacion | AraBERT (other) | Hugging Face |
| Otros clasificadores de intenciones para arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor no proporciona comparativa con otros modelos de la misma categoria; la unica linea base es un clasificador lineal entrenado con su propio conjunto.

## Limitaciones y advertencias

- Precision baja en la clase fuera de alcance: solo 10 aciertos de 29, por lo que conviene revisar manualmente las entradas que el modelo clasifique como fuera de alcance o con baja confianza.
- El conjunto de evaluacion no es ciego y proviene del propio proyecto, lo que infla la metricas respecto a un uso real.
- No debe usarse para decisiones de pago, cancelacion ni deteccion de alergias alimentarias; el autor recomienda escalar los casos ambiguos a un operador humano.
- La longitud de contexto esta limitada a 32 tokens: mensajes mas largos pueden quedar truncados y perder informacion relevante.
- El repo indica 0 GB, descargas 0 y likes 0; es un proyecto experimental sin adopcion publica ni revision externa.
- No se publican los ficheros `old.csv` y `eval.csv`, por lo que la reproducibilidad del entrenamiento es incompleta.
- El archivo `adapter.safetensors` no es un adaptador PEFT ni un modelo completo: requiere el modelo base y el codigo `fit.py` para funcionar; su uso con librerias estandar de transformers no esta documentado.
- La licencia `arabet` (AraBERT) impone las condiciones del autor original; conviene revisar el archivo LICENSE del repositorio antes de un uso comercial.
- Los sesgos especificos del dominio y del dialecto yemeni no han sido cuantificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/lahja-arabert-intents
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/yemeni-restaurant-nlp
- Demo en Spaces: https://huggingface.co/spaces/Aishaaaaaahdiei3u/lahja-yemen
- Modelo base AraBERTv02: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Paper de AraBERT (Antoun, Baly y Hajj, 2020): https://aclanthology.org/2020.osact-1.2/
