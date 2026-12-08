# Abhisek987/sheettruth-glimmer-30b-lora

## Resumen

SheetTruth Glimmer 30B LoRA es un adaptador LoRA (PEFT) publicado por Abhisek987 que convierte el modelo base Muse Glimmer 30B en un auditor de formulas de hoja de calculo. Recibe una descripcion en texto plano de una celda con formula y su entorno (etiquetas, formulas vecinas, rangos referenciados y sus limites) y devuelve un objeto JSON con veredicto, tipo de error, formula corregida y una frase de justificacion. El adaptador es una pieza del pipeline SheetTruth, en el que un agente de verificacion comprueba cada hallazgo contra el libro real y un modelo revisor emite una segunda opinion.

El interes practico esta en que el adaptador es abierto (Apache 2.0) y el resto del pipeline es codigo, de modo que una empresa puede ejecutar la auditoria completa dentro de su propia red: el adaptador en una GPU local, el verificador con LibreOffice y cualquier modelo compatible con OpenAI alojado localmente como revisor. El adaptador ocupa 0,4 GB, se entrena con QLoRA sobre las proyecciones de atencion y MLP del modelo de lenguaje (la torre de vision queda intacta) y esta especializado en un unico dominio, no en generacion general.

La relevancia es acotada y muy concreta: no compite con modelos generalistas, sino que resuelve una tarea estrecha (deteccion de errores de formula en hojas de calculo) con metricas publicadas sobre dos corpus academicos independientes (Enron Errors Corpus y ExceLint), incluyendo precision, recall y acuerdo con un baseline prompted del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Muse Glimmer 30B; rango 16, alpha 32, dropout 0.05 en proyecciones de atencion y MLP del modelo de lenguaje |
| Parametros totales | No disponible (el adaptador pesa 0,4 GB; el modelo base es de 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usa un limite de secuencia de 2.048 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador; el entrenamiento se hizo en QLoRA (cuantizacion del base), y la inferencia de referencia usa bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/Muse-Glimmer-30B` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse Glimmer 30B, un modelo multimodal (la carga de referencia usa `AutoModelForImageTextToText`), mediante LoRA de rango 16 y alpha 32 con dropout 0.05 sobre las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision no se modifica. El entrenamiento es QLoRA en una sola H100, una epoca sobre 16.107 ejemplos, schedule coseno, learning rate 1e-4, batch efectivo 16, secuencias limitadas a 2.048 tokens y funcion de perdida aplicada solo a la respuesta del asistente. La perdida de validacion es 0,079 sobre 1.830 ejemplos de la misma distribucion, separados por libro de trabajo.

Los datos se generaron por codigo a partir del corpus publico de hojas de calculo Enron, eliminando por hash, nombre y contenido de etiquetas cualquier libro que solapara con el conjunto de test. Los errores se inyectaron con nueve mutadores deterministas o los propuso un modelo revisor, aplicandose y comprobandose despues por codigo. La mitad de los ejemplos `ok` son negativos duros: celdas que un mutador podria haber roto y que se dejaron tal cual. Cada copia corrupta se recalculo para que los valores en cache coincidieran con la formula rota. En inferencia se usa la linea de fuerza de razonamiento de la plantilla de chat ajustada a `low`, de modo que el modelo responde sin bloque de pensamiento; la probabilidad del veredicto `error` se lee del paso de generacion que escribe la palabra del veredicto, lo que permite fijar el umbral de marcado como parametro en tiempo de inferencia.

## Capacidades

- Clasificacion de formulas de hoja de calculo en tres veredictos: `ok`, `error` y `unsupported`.
- Tipificacion del error en nueve clases: `wrong_function`, `skipped_rows`, `extra_rows`, `double_count`, `wrong_sign`, `wrong_reference`, `missing_term`, `wrong_operator` y `missing_factor`.
- Propuesta de formula corregida en el campo `expected` y justificacion de una frase en el campo `reason`.
- Salida estructurada en JSON, parseable con `sheettruth.prompt.parse_reply`.
- Cobertura limitada a formulas construidas con SUM, AVERAGE, COUNT, MIN, MAX y aritmetica simple; el resto se responde como `unsupported`.
- Capacidad de ejecucion local y offline dentro de la red de una organizacion, al ser el adaptador abierto y el resto del pipeline codigo.
- No soporta tool calling, agentes multi-paso ni capacidades multilingues mas alla del ingles; la vision del modelo base no se usa en esta tarea.

## Casos de uso

- Auditoria de modelos financieros en Excel: el adaptador revisa celda a celda las formulas de sumatorios, medias y conteos, y devuelve el tipo de error y la correccion propuesta; el agente de verificacion recalcula con LibreOffice antes de que nadie actue sobre el hallazgo.
- Control de calidad previo al cierre contable: se pasan las ventanas generadas por `sheettruth/windows/` sobre el libro y se revisan las celdas marcadas con probabilidad de error superior al umbral, priorizando las que coinciden con la segunda opinion del revisor.
- Migracion y consolidacion de libros heredados: al integrar hojas de distintas areas, el modelo detecta referencias erroneas, filas omitidas o duplicados que se arrastran en las plantillas antiguas.
- Revision de plantillas internas antes de su publicacion: se ejecuta el adaptador sobre la plantilla y se comparan los patrones de formula de celdas vecinas para localizar desviaciones introducidas al copiar y pegar.
- Formacion y revision asistida de analistas: el campo `reason` de una frase y la formula corregida sirven como explicacion concreta del fallo, sin exponer datos fuera de la red corporativa.
- Integracion en pipelines de datos: el servidor de inferencia por lotes del repositorio (`training/predict_glimmer_modal.py`) permite procesar ventanas de forma masiva y volcar los hallazgos a un sistema de tickets o a un informe.

## Benchmarks y rendimiento

Evaluacion sobre el Enron Errors Corpus (Schmitz y Jannach, 2016): 30 libros reales, 33 errores de formula documentados, 16.286 celdas de formula en 2.817 ventanas; 29 errores dentro del alcance del modelo.

| Sistema | Errores documentados encontrados (de 29) | Ventanas marcadas fuera del conjunto documentado | Precision |
|---|---|---|---|
| Este adaptador, P(error) >= 0.5 | 18 | 222 | 0,11 |
| + agente de verificacion | 18 | 76 | 0,23 |
| + segunda opinion del revisor | 17 | 31 | 0,38 |

Diez de los 18 hallazgos incluyen la correccion documentada exacta. Una revision independiente de 160 celdas marcadas fuera de la lista considero 59 como errores reales. En el subconjunto de 578 ventanas comparado con el baseline prompted (Muse Spark Open), este adaptador encontro 18 con 45 marcadas fuera de la lista, frente a 18 y 49 del baseline; ambos coinciden solo en 16 hallazgos.

Segunda evaluacion sobre el corpus ExceLint (Barowy, Berger y Zorn, 2018): 70 hojas auditadas a mano de EUSES, 317 errores documentados, 314 en alcance, 6.210 ventanas, con el mismo umbral fijo sin ajuste.

| Sistema | Errores documentados encontrados (de 314) | Ventanas marcadas fuera del conjunto documentado | Precision |
|---|---|---|---|
| Este adaptador, P(error) >= 0.5 | 100 | 185 | 0,35 |
| + agente de verificacion | 70 | 100 | 0,41 |
| + segunda opinion del revisor | 52 | 49 | 0,52 |

El recall es menor en ExceLint en parte porque sus anotaciones incluyen celdas cuya formula rompe el patron de las vecinas sin cambiar el valor, algo que este adaptador no esta entrenado para marcar.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; el coste real esta en el modelo base de 30B, que en bfloat16 requiere del orden de 60 GB de VRAM solo para pesos, mas cache KV y overhead.
- GPU recomendadas: H100 o A100 de 80 GB para bfloat16 sin cuantizar; el entrenamiento documentado se hizo en una sola H100.
- En GPU de consumo: no cabe en bfloat16. Requiere cuantizacion del base (por ejemplo, 4 bits) para aproximarse a 24 GB, lo que encaja en una RTX 4090 o RTX 3090, aunque el autor no documenta resultados con cuantizacion.
- Despliegue: la carga de referencia usa `transformers` con `PeftModel` y `device_map="auto"`; el repositorio incluye un servidor de inferencia por lotes (`training/predict_glimmer_modal.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento limita las secuencias a 2.048 tokens y la inferencia se hace en lote, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SheetTruth Glimmer 30B LoRA | Adaptador LoRA sobre Muse Glimmer 30B | Base de 30B | No disponible | Auditoria de formulas de hoja de calculo | Apache 2.0 | Hugging Face, 20 descargas |
| Muse Spark Open (baseline prompted) | Modelo generalista con prompt | No disponible | No disponible | Misma tarea mediante prompting | No disponible | Usado como baseline en la evaluacion del autor |
| Muse Spark 1.3 | Modelo revisor | No disponible | No disponible | Segunda opinion sobre hallazgos | No disponible | Componente del pipeline SheetTruth |
| Muse Glimmer 30B (base) | Modelo multimodal | 30B | No disponible | Generacion general y vision | No disponible en la informacion | Hugging Face (`unsloth/Muse-Glimmer-30B`) |

En el unico subconjunto con comparacion directa (578 ventanas de Enron), el adaptador y el baseline prompted encuentran 18 errores cada uno, con 45 y 49 marcados fuera de la lista respectivamente, y coinciden solo en 16 hallazgos. No se dispone de comparaciones con herramientas deterministas de auditoria de hojas de calculo en la informacion proporcionada.

## Limitaciones y advertencias

- Sobremarca patrones de resta en los que la convencion de signo depende de la intencion del autor, lo que explica buena parte de los falsos positivos.
- No ve enlaces entre hojas ni referencias externas, por lo que errores que cruzan libros o dependen de fuentes externas quedan fuera de su alcance.
- Los tipos de error mas raros (`missing_factor`, `wrong_operator`) tienen pocos ejemplos de entrenamiento y su deteccion es menos fiable.
- Precision baja en modo aislado: 0,11 en Enron y 0,35 en ExceLint con umbral 0,5; el uso previsto exige el agente de verificacion y, preferiblemente, la segunda opinion del revisor antes de actuar sobre un hallazgo.
- Solo ingles: las etiquetas, formulas y descripciones del contexto deben estar en ingles.
- Formulas con funciones fuera de SUM, AVERAGE, COUNT, MIN, MAX y aritmetica simple se responden como `unsupported`, no como error.
- El adaptador no es un modelo de generacion general: usarlo fuera del pipeline SheetTruth con el prompt y el parser del repositorio produce salidas no validas.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Muse Glimmer 30B, no detallada en la informacion disponible.
- El corpus de evaluacion es de hojas historicas de Enron y EUSES; el rendimiento en plantillas modernas con funciones dinamicas o tablas no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhisek987/sheettruth-glimmer-30b-lora
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-30B
- Repositorio SheetTruth: https://github.com/Abhisek12378/sheettruth
- Demo: https://sheettruth.com
- Enron Errors Corpus (Schmitz y Jannach, 2016): no disponible en la informacion proporcionada
- ExceLint (Barowy, Berger y Zorn, 2018): no disponible en la informacion proporcionada
