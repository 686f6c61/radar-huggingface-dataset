# gw-code-satp/satp-flan-t5-large-deaths

## Resumen

`satp-flan-t5-large-deaths` es un ajuste fino de Flan-T5-Large especializado en extraer el numero de fallecidos de informes de incidentes violentos en la insurgencia maoista en India. Lo publica el usuario `gw-code-satp` como parte del proyecto Maoist Conflict Monitor y corresponde al modelo base (S0) del articulo de Teitelbaum (2026) sobre extraccion automatizada de recuentos de victimas en datos de conflictos. Su tarea es muy acotada: recibe un texto de informe y devuelve un numero entero de fallecidos.

Tecnicamente es un modelo encoder-decoder seq2seq de la familia T5 con 783 millones de parametros, entrenado sobre resumenes de incidentes codificados manualmente procedentes del South Asia Terrorism Portal (SATP) entre 2005 y 2016. La relevancia practica radica en que demuestra que un modelo pequeno y abierto puede igualar o superar a modelos de miles de millones de parametros en una tarea de extraccion estructurada cuando se dispone de datos etiquetados de dominio, y ademas puede usarse como router para delegar los casos dificiles a un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base google/flan-t5-large |
| Parametros totales | 783.150.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncado en inferencia); 16 tokens de salida |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-large`, un transformer encoder-decoder de 783 millones de parametros preentrenado con objetivos de span corruption y ajustado con instrucciones (FLAN). Sobre esa base se realizo un ajuste fino supervisado con pares pregunta-respuesta: el prompt es `"How many people were killed? Answer with only a number."` seguido del texto del informe, y la respuesta es el recuento de fallecidos.

Los datos provienen de incidentes del SATP cuyo primer evento codificado fue un asalto armado o un bombardeo, ya que otros tipos de incidente rara vez registran muertes (el 3 % de ellos, segun la model card). El conjunto se dividio 60/20/20 en entrenamiento, validacion y test, estratificando por recuento de muertes (0, 1, 2, 3-5 y 6+) con semilla 42. Se entrenaron hasta 10 epocas con early stopping sobre la perdida de validacion. No se menciona el uso de RLHF, DPO ni datos sinteticos. La innovacion destacable no es arquitectonica sino de aplicacion: el modelo se usa dentro de un sistema de routing que envia los informes con prediccion igual o superior a 3 a Llama-3.1-8B con un prompt few-shot.

## Capacidades

- Extraccion de un numero entero de fallecidos a partir de un informe de incidente en ingles.
- Generacion de texto condicionada por instruccion (herencia de Flan-T5-Large), aunque el ajuste lo restringe a la tarea de conteo.
- Manejo de informes de hasta 512 tokens de entrada.
- Respuesta en formato numero o palabra numerica, con un parser especifico (`extract_number`) que normaliza ambos.
- No dispone de tool calling, function calling, modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles: los datos y la evaluacion son solo en ingles.
- Uso potencial como componente de enrutamiento dentro de un pipeline mayor (modelo S0 que decide cuando delegar a un modelo mas grande).

## Casos de uso

- Monitorizacion de conflictos: procesar de forma automatica boletines y resumenes de incidentes del SATP o de fuentes periodisticas para construir series temporales de victimas mortales sin codificacion manual, reduciendo el coste de mantener bases de datos de violencia politica.
- Investigacion academica en ciencia politica: generar variables dependientes cuantitativas (numero de fallecidos por incidente) a partir de narrativas textuales para estudios de insurgencia y violencia politica, con una tasa de acierto exacto del 95 % en el conjunto de test.
- Enrutamiento de casos dificiles: usar la prediccion del modelo como filtro; los informes con prediccion de 3 o mas fallecidos se derivan a un modelo mayor (Llama-3.1-8B con few-shot), lo que reduce el coste computacional frente a procesar todo con el modelo grande.
- Sistemas de alerta temprana: integrar el modelo en un pipeline que detecte incidentes con alto numero de victimas para activar revision humana o notificaciones, aprovechando su baja latencia al tener solo 783 millones de parametros.
- Etiquetado asistido de corpus: preanotar grandes volumenes de informes para que codificadores humanos revisen y corrijan, acelerando la creacion de nuevos conjuntos de datos de eventos de conflicto.
- Analisis comparado de fuentes: aplicar el mismo extractor a informes de distintas fuentes o periodos para detectar discrepancias en los recuentos de victimas entre medios y organismos oficiales.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo y en CPU con cuantizacion, permite ejecutar el extractor en portatiles o servidores modestos dentro de proyectos de investigacion con presupuesto reducido.

## Benchmarks y rendimiento

Resultados en el conjunto de test (859 incidentes), segun la model card:

| Muertes | Incidentes | MAE | Exactitud exacta |
|---|---|---|---|
| 0 | 319 | 0.066 | 98.1 % |
| 1 | 325 | 0.040 | 96.6 % |
| 2 | 102 | 0.069 | 95.1 % |
| 3-5 | 75 | 0.240 | 86.7 % |
| 6+ | 38 | 1.974 | 71.1 % |
| Todos | 859 | 0.156 | 95.0 % |

Dentro de un margen de un fallecido, la exactitud es del 97.8 %. El sistema hibrido descrito en la model card (enviar predicciones de 3 o mas a Llama-3.1-8B con few-shot) alcanza un MAE de 0.100 y un 89.5 % de exactitud exacta en el tramo de 6 o mas fallecidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3.1 GB de pesos; en fp16/bf16 alrededor de 1.6 GB; en int8 aproximadamente 0.8 GB; en int4 aproximadamente 0.4 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp16; A100, H100, L4 o RTX 4090 sobran para esta carga.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o RTX 4090, y en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (AutoModelForSeq2SeqLM), vLLM, TGI, llama.cpp/GGUF (si se convierte), Ollama (si se empaqueta). La model card solo documenta el uso con `transformers`.
- Latencia y throughput: no publicados en la informacion disponible. Con 783 millones de parametros y salidas de 16 tokens, la latencia esperada es baja, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satp-flan-t5-large-deaths | 783 M | 512 tokens entrada | Conteo de fallecidos en informes SATP | Apache 2.0 | Hugging Face (14 descargas) |
| google/flan-t5-large (base) | 783 M | 512 tokens | Generacion condicionada por instruccion | Apache 2.0 | Hugging Face |
| Llama-3.1-8B (few-shot) | 8 B | 128 K tokens | Conteo de fallecidos en el mismo pipeline | Llama 3.1 Community License | Hugging Face / Meta |
| Modelos de event coding genericos (no disponibles) | no disponible | no disponible | Extraccion de eventos de conflicto | no disponible | no disponible |

El modelo ajustado supera a su base en la tarea especifica (el base no esta entrenado para devolver solo un numero) y es mas barato de ejecutar que Llama-3.1-8B, aunque este ultimo logra mejor exactitud en el tramo de 6 o mas fallecidos segun la model card. No se dispone de comparativas con otros modelos de event coding en la informacion proporcionada.

## Limitaciones y advertencias

- Los recuentos grandes son el punto debil: 71.1 % de exactitud exacta con 6 o mas fallecidos y un MAE de 1.974 en ese tramo.
- Entrenado con informes de 2005-2016; la precision sobre informes posteriores no esta evaluada.
- Devuelve un unico recuento por informe: los textos que describen varios incidentes se resumen en un total.
- Los recuentos siguen las reglas de codificacion de los anotadores (por ejemplo, como contar a los perpetradores muertos), lo que puede no coincidir con otras definiciones.
- Solo ingles: no se ha evaluado en otros idiomas.
- El prompt y el parser deben coincidir exactamente con el entrenamiento; desviaciones pueden degradar la salida.
- Riesgo de alucinacion en informes ambiguos o fuera de distribucion: el modelo siempre devuelve un numero, aunque el texto no contenga la informacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Flan-T5-Large tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Uso etico: se trata de datos de violencia politica y victimas mortales; conviene revisar la salida antes de publicar cifras y documentar la procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gw-code-satp/satp-flan-t5-large-deaths
- Modelo base: https://huggingface.co/google/flan-t5-large
- Repositorio Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Repositorio satp-death-counts: https://github.com/gw-code-satp/satp-death-counts
- Parser de extraccion: https://github.com/gw-code-satp/satp-death-counts/blob/main/models/count-models/utils/extraction_utils.py
- Notebook de entrenamiento: https://github.com/gw-code-satp/satp-death-counts/blob/main/models/count-models/death-count-extraction-seq2seq.ipynb
- Cita: Teitelbaum, Emmanuel (2026), "From Narratives to Numbers: Evaluating Automated Fatality Count Extraction for Conflict Event Data", APSA Virtual Research Meeting, abril de 2026.
