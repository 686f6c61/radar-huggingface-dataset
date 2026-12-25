# jamescaden/DudZ-Kestrel-Maths-Light-Small-Experimental

## Resumen

DudZ Kestrel Maths Light Small Experimental es un modelo de generacion de texto orientado a aritmetica y resolucion de problemas matematicos, publicado por el usuario jamescaden bajo la marca DudZ. Se trata de un merge experimental construido a partir de tres checkpoints de la familia Qwen2.5 de 1,5B: Qwen2.5-Math-1.5B-Instruct, DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview. El autor reduce el ancho de las capas feed-forward del checkpoint matematico de Qwen e incorpora canales seleccionados de los otros dos modelos, conservando los embeddings, la atencion y el tokenizador originales de Qwen.

El modelo se distribuye en formato GGUF y en dos variantes de tamano (Light y Small), con cuantizaciones Q4_K_M y Q5_K_M, ademas de copias BF16 y archivos comprimidos en un formato propietario denominado Osmium. El checkpoint tiene 1.510.684.160 parametros. Su interes reside en ofrecer un solver matematico pequeno, desplegable en una unica GPU de consumo con llama.cpp y sin dependencia del modelo padre, con licencia Apache 2.0.

El repositorio es experimental y no incluye un segundo modelo verificador: la variante con verificacion en dos etapas se publica por separado como Kestrel Maths Verify. A fecha de esta ficha el modelo no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decode-only), con capas feed-forward reducidas y fusionadas (merge) con pesos de DeepSeek-R1-Distill y DeepScaleR |
| Parametros totales | 1.510.684.160 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q4_K_M, Q5_K_M; copias comprimidas en formato propietario Osmium (.dosm) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (Qwen2.5-Math-1.5B-Instruct); deben conservarse los avisos MIT de DeepSeek y DeepScaleR |
| Formato de pesos | GGUF (principal); copias .dosm para el lector DudZ |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1,5B de parametros. Segun la model card, el autor estrecha las capas feed-forward del checkpoint matematico de Qwen e integra canales seleccionados de DeepSeek-R1-Distill-Qwen-1.5B y de DeepScaleR-1.5B-Preview. Los embeddings, los mecanismos de atencion y el tokenizador de Qwen se mantienen sin cambios. Las variantes Light y Small difieren en el ancho resultante de las capas modificadas.

No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni el proceso de fusion (por ejemplo, si fue un merge por interpolacion de pesos, por seleccion de canales o por destilacion). Tampoco consta si el ajuste posterior incluyo RLHF o DPO. Los archivos de menor precision se obtuvieron por cuantizacion de los pesos resultantes y se empaquetaron tambien en formato Osmium. El modelo esta marcado en la model card como `inference: false`, por lo que no se garantiza su ejecucion como modelo estandar en infraestructura de inferencia generica fuera de los formatos proporcionados.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos y matematicos: el modelo se presenta explicitamente como solver de aritmetica y matematicas.
- Razonamiento paso a paso en dominios matematicos, heredado en parte de los modelos base DeepSeek-R1-Distill y DeepScaleR, orientados a problemas de competicion.
- Capacidad conversacional: la etiqueta `conversational` y la plantilla de chat embebida en el GGUF permiten interaccion multi-turno.
- Compatibilidad con clientes llama.cpp compatibles con Qwen2, siempre que se conserve la plantilla de chat integrada.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo thinking nativo en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resolucion de ejercicios de aritmetica y algebra en un entorno local: el modelo puede procesar problemas escritos en lenguaje natural y devolver la solucion paso a paso, con una huella de aproximadamente 0,9-1,1 GB en Q4 o Q5, lo que permite ejecutarlo en portatiles con GPU modesta.
- Asistente de estudio offline para secundaria y bachillerato: con la plantilla de chat embebida, un cliente llama.cpp puede gestionar sesiones conversacionales para resolver dudas matematicas sin conexion a internet.
- Integracion en pipelines de correccion automatica de ejercicios: el modelo puede utilizarse como primer filtro para clasificar respuestas correctas o incorrectas en un banco de preguntas, aunque se recomienda verificacion humana o un segundo modelo dado el riesgo de alucinacion en calculos.
- Prototipado de tutores matematicos en aplicaciones de escritorio: por su tamano reducido y su licencia Apache 2.0, es adecuado para pruebas de concepto embebidas en aplicaciones educativas sin coste de licencia.
- Generacion de datos sinteticos de entrenamiento en matematicas a pequena escala: el modelo puede producir variantes de problemas y soluciones que, tras filtrado, sirvan como datos de destilacion para modelos mayores.
- Evaluacion comparativa de tecnicas de merge de pesos: investigadores interesados en merge quirurgico de capas feed-forward pueden usar este checkpoint como caso de estudio reproducible, dado que el repositorio publica los pesos y resultados de puntuacion.
- Benchmarking de cuantizacion en matematicas: las variantes BF16, Q5_K_M y Q4_K_M permiten medir la degradacion de precision en tareas aritmeticas, con resultados reportados de 66/72, 66/72 y 63/72 respectivamente sobre 72 preguntas.

## Benchmarks y rendimiento

La model card del autor incluye una tabla de evaluacion local realizada sobre 72 preguntas retenidas en ocho temas, con puntuacion strict integer y descarga completa en GPU (RTX 5090). Se reproduce tal cual:

| Variante | GGUF (GB) | Aciertos estrictos | Tokens/s en decodificacion | Segundos por respuesta |
|---|---:|---:|---:|---:|
| Light BF16 | 3.028 | 66/72 | 370,74 | 0,992 |
| Light Q5 (Q5_K_M) | 1.102 | 66/72 | 575,96 | 0,661 |
| Small Q4 (Q4_K_M) | 0.886 | 63/72 | 634,16 | 0,558 |

El autor senala que, tras revision manual posterior, se aceptaron tres respuestas adicionales de Light Q5, aunque la tabla conserva la puntuacion original por consistencia. No se publican resultados en benchmarks estandar como MMLU, GSM8K o HumanEval, ni comparativas con modelos de referencia; el propio autor advierte de que el estudio es pequeno y no permite establecer una jerarquia universal.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,9 GB para Small Q4_K_M, 1,1 GB para Light Q5_K_M y algo mas de 3 GB para Light BF16, mas el overhead del contexto y del runtime.
- GPU recomendadas: funciona en GPU de consumo; los resultados del autor se obtuvieron con una RTX 5090, pero el tamano permite ejecutarlo en tarjetas con 6-8 GB o inferiores. Para lotes grandes en servidor se puede usar A100 u H100, aunque el modelo no los requiere.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 4 GB para Q4/Q5, y en CPU mediante llama.cpp si se renuncia a la aceleracion por GPU.
- Opciones de despliegue: llama.cpp (cliente compatible con Qwen2), Ollama u otras herramientas basadas en llama.cpp. Los archivos .dosm solo son legibles con el lector DudZ correspondiente; no se puede abrir con lectores GGUF convencionales.
- Latencia y throughput reportados por el autor en RTX 5090: entre 370 y 634 tokens por segundo segun variante, y 0,56-0,99 segundos por respuesta. El autor advierte de que estos valores dependen del runtime y del hardware y no son extrapolables a otras maquinas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Kestrel Maths Light / Small (este modelo) | 1,51B | No disponible | Apache 2.0 (+ avisos MIT de DeepSeek y DeepScaleR) | GGUF en Hub, experimental | Merge quirurgico de tres checkpoints matematicos; sin verificador integrado |
| Qwen2.5-Math-1.5B-Instruct | 1,54B (aprox.) | No disponible en la informacion proporcionada | Apache 2.0 | Disponible en Hugging Face | Modelo base matematico de Qwen; soporte amplio de ecosistema |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en la informacion proporcionada | MIT | Disponible en Hugging Face | Destilado de razonamiento de DeepSeek sobre Qwen |
| DeepScaleR-1.5B-Preview | 1,5B | No disponible en la informacion proporcionada | MIT | Disponible en Hugging Face | Orientado a razonamiento matematico de competicion |

Los datos de contexto de los modelos comparables no fueron proporcionados en la informacion disponible; se recomienda consultar sus respectivas model cards.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y no genera ranking universal a partir de su estudio de 72 preguntas.
- Riesgo de alucinacion en calculos: la model card recomienda comprobar los calculos, especialmente en problemas de conteo; no incluye un segundo modelo verificador.
- La cuantizacion Q4 y Q5 introduce perdida de precision frente a BF16, con 3 aciertos menos en el estudio del autor para Small Q4.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto; no se recomienda su uso en produccion multilingue sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 para los pesos de Qwen; si se redistribuye, deben conservarse los avisos MIT de DeepSeek y DeepScaleR y el archivo NOTICE. El compresor Osmium es propietario y las claves privadas del autor no se incluyen.
- Los archivos .dosm no se pueden abrir con lectores GGUF convencionales; requiere el lector DudZ compatible.
- El modelo esta marcado con `inference: false` en la model card, lo que limita su uso mediante utilidades de inferencia generica del Hub.
- El estudio de rendimiento se realizo en una RTX 5090 con descarga completa en GPU; los valores de latencia y throughput no son extrapolables a hardware distinto.
- Verificacion de integridad: el autor recomienda comprobar cada descarga con SHA256SUMS.txt antes de usar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-Maths-Light-Small-Experimental
- Modelo base Qwen2.5-Math-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/tree/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Modelo base DeepScaleR-1.5B-Preview: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/tree/e3f524ce413a296b4d388e7560dd5c82c1c56725
- Variante con verificacion en dos etapas: https://huggingface.co/jamescaden/Kestrel-Maths-Verify
