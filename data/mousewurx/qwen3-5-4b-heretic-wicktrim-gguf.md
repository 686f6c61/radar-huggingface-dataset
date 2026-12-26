# MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF

## Resumen

MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF es un conjunto de seis compilaciones GGUF de investigacion del modelo base tvall43/Qwen3.5-4B-heretic, generadas con un metodo de cuantizacion experimental denominado WickTrim en su variante trellis del 2 de diciembre de 2026. Los archivos se produjeron durante una ejecucion de prueba en un pod con GPU L40S y se evaluaron sobre tareas de retencion del autor (correo, ofimatica, repositorio y web). El repositorio ocupa 8,9 GB en Hugging Face y acumula 5810 descargas.

El punto critico es que estos archivos no son GGUF convencionales: la mayoria de sus tensores de pesos usan tipos propietarios de Lamplight (codigos trellis y otros tipos exclusivos), por lo que solo pueden cargarse en Lamplight, el motor derivado de llama.cpp del mismo autor. llama.cpp estandar, LM Studio, Ollama y otras aplicaciones basadas en llama.cpp los rechazan o informan de un tipo de tensor desconocido. Se conservan para poder verificar los resultados, no para uso cotidiano; ademas, solo tres de los seis archivos (WICK-2, WICK-1.6 y NARIQ-2) constan como probados correctamente, y unicamente en CPU.

El modelo base es una variante "heretic" de Qwen3.5-4B, es decir, un ajuste del Qwen3.5 de 4B orientado a reducir rechazos. El interes de esta publicacion es metodologico: sirve para comparar el truncamiento WickTrim frente al codificado NARIQ a unos 2 y 1,6 bits por peso, y frente a cuantizaciones estandar (IQ2_XXS e IQ1_M) y un techo Q8 denominado FRAME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (deriva de Qwen3.5-4B; la model card no describe la arquitectura) |
| Parametros totales | No disponible (el nombre indica el modelo base Qwen3.5-4B; la model card no confirma el recuento de parametros) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tres variantes: IQ2_XXS (unos 2 bits por peso) e IQ1_M (unos 1,6 bits por peso), con codificado NARIQ o WickTrim, plus una version "heal" de WickTrim en cada tamano. Los tipos de tensor reales son propietarios de Lamplight (trellis) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card no la indica) |
| Formato de pesos | GGUF con tipos de tensor no estandar de Lamplight; no cargable en llama.cpp estandar |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni los datos de entrenamiento: no hay numero de tokens, composicion del dataset ni informacion sobre RLHF, DPO u otras fases de alineamiento. La unica informacion disponible sobre el ajuste "heretic" es la referencia al modelo base tvall43/Qwen3.5-4B-heretic, sin detalle de su proceso de entrenamiento.

Lo que si se documenta es el proceso de cuantizacion. Partiendo de tvall43/Qwen3.5-4B-heretic se generaron seis archivos GGUF en una ejecucion de WickTrim del 2 de diciembre de 2026 sobre un pod con GPU L40S: tres parejas de configuracion (NARIQ a 2 bits, NARIQ a 1,6 bits, WickTrim a 2 bits, WickTrim a 1,6 bits) mas dos variantes adicionales de WickTrim tras una etapa de "heal" (HEAL-WICK-2 y HEAL-WICK-1.6). Cada archivo se compara contra la cuantizacion estandar equivalente (STOCK-IQ2_XXS para el tamano 2 y STOCK-IQ1_M para el tamano 1,6), y el techo de referencia es una cuantizacion Q8 llamada FRAME. Los archivos `.base` del repositorio indican contra que cuantizacion estandar se comparo cada compilacion, y `keep-sha256.txt` contiene las sumas de verificacion. Segun el autor, las herramientas actuales de WickTrim en GitHub escriben tipos estandar de llama.cpp, pero estos archivos proceden de la forma trellis anterior y no se generaron con ellas.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational`.
- Compatibilidad declarada con endpoints: la etiqueta `endpoints_compatible` figura en los metadatos del repositorio de Hugging Face.
- Evaluacion cualitativa sobre tareas especificas: los archivos se puntuaron en trabajos de retencion de correo, ofimatica, repositorio y web, aunque los resultados no se publican en la model card.
- No hay informacion disponible sobre tool calling, function calling, uso en agentes, razonamiento multi-paso, capacidades multilingues, modo de pensamiento (se desconoce si el modelo base usa etiquetas think), vision, audio, codigo o matematicas.
- El modelo base es una variante "heretic" de Qwen3.5-4B, orientada, segun la nomenclatura del autor del ajuste, a reducir comportamientos de rechazo; no se detallan efectos concretos.

## Casos de uso

- Verificacion de resultados de investigacion en cuantizacion: el proposito declarado del repositorio es conservar las compilaciones para poder comprobar los resultados del experimento; se cargarian en Lamplight (commit 2908ea7 o posterior) y se compararian frente a IQ2_XXS e IQ1_M estandar y frente al techo Q8 FRAME.
- Estudio de codificacion a muy baja precision: los archivos a aproximadamente 1,6 bits por peso (IQ1_M) permiten analizar la perdida de calidad al comprimir un modelo de 4B por debajo de los 2 bits, siempre que el investigador tenga montado el motor Lamplight.
- Comparacion de metodos de trituracion frente a codificacion: las parejas NARIQ-2 / WICK-2 y NARIQ-1.6 / WICK-1.6 permiten medir, sobre las mismas tareas de retencion, que metodo preserva mejor la calidad a igual presupuesto de bits.
- Evaluacion del efecto de la etapa "heal": los archivos HEAL-WICK-2 y HEAL-WICK-1.6 sirven para cuantificar si el paso de reparacion posterior mejora frente a WICK-2 y WICK-1.6 sin reparar.
- Integracion en endpoints propios: la etiqueta `endpoints_compatible` sugiere que el repositorio encaja en flujos de despliegue por API, aunque la incompatibilidad con llama.cpp estandar limita este uso a Lamplight; es un caso condicionado a esa infraestructura.
- Entorno de laboratorio en CPU para pruebas de regresion: los tres archivos verificados (WICK-2, WICK-1.6 y NARIQ-2) se probaron en CPU con Lamplight, por lo que son adecuados para tests automatizados de carga y respuesta sin GPU, no para servicio en produccion.
- No se recomienda ningun uso en produccion de cara a usuario final mientras no existan compilaciones WickTrim con tipos estandar de llama.cpp.

## Benchmarks y rendimiento

La model card no publica tablas numericas de benchmarks. Indica que los seis archivos se puntuaron sobre los trabajos de retencion de "Bob" (correo, ofimatica, repositorio y web), pero no incluye los valores obtenidos.

| Metrica | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Metricas de retencion (correo, ofimatica, repositorio, web) | Evaluadas segun la model card; valores no publicados |
| Comparacion frente a IQ2_XXS / IQ1_M estandar y Q8 FRAME | No disponible (los archivos de referencia no se almacenan en el repositorio) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El autor no publica cifras de VRAM y las cuantizaciones se expresan como bits por peso (unos 2 bits en IQ2_XXS y unos 1,6 bits en IQ1_M), no como tamanos de archivo por variante; el repositorio completo ocupa 8,9 GB incluyendo los seis archivos. Cualquier estimacion basada en el nombre del modelo base debe tomarse como no verificada.
- GPUs recomendadas: no disponibles. El experimento se ejecuto en un pod con una GPU L40S, pero las pruebas de carga y respuesta documentadas se hicieron en CPU (Lamplight commit 2908ea7); las pruebas en GPU no estaban realizadas en el momento de escribir la model card.
- GPU de consumo: no disponible; no hay confirmacion de ejecucion en RTX 4090 ni en otras GPU de consumo, y las compilaciones solo son legibles por Lamplight.
- Opciones de despliegue: exclusivamente Lamplight (https://github.com/MouseWurX/Lamplight), motor basado en llama.cpp que entiende los tipos trellis. Se debe descartar llama.cpp estandar, LM Studio, Ollama y cualquier aplicacion basada en llama.cpp. Se indica que las futuras compilaciones WickTrim usaran tipos estandar de llama.cpp, pero no se especifica soporte para vLLM o TGI.
- Latencia y throughput: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de los pesos | Compatibilidad de motor | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-WickTrim-GGUF (este) | Base de 4B (recuento sin verificar) | No disponible | ~2 y ~1,6 bits por peso (IQ2_XXS, IQ1_M), tipos trellis propietarios | Solo Lamplight | No disponible | Investigacion, no recomendado para uso general |
| tvall43/Qwen3.5-4B-heretic (base) | 4B | No disponible | Pesos sin cuantizar del ajuste heretic | Segun el formato del repositorio base | No disponible | Modelo de partida |
| Cuantizaciones estandar IQ2_XXS / IQ1_M del modelo base (STOCK, no almacenadas) | Base de 4B | No disponible | 2 y 1,6 bits por peso con tipos estandar de llama.cpp | llama.cpp y derivados | Segun el modelo base | Referencia de comparacion, reconstruible |
| Codificado NARIQ del mismo modelo base (NARIQ-2, NARIQ-1.6) | Base de 4B | No disponible | ~2 y ~1,6 bits por peso, tipos de Lamplight | Solo Lamplight | No disponible | Variante alternativa dentro del mismo repositorio |

No se indican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de motor: estos archivos no se cargan en llama.cpp estandar, LM Studio, Ollama ni otras aplicaciones basadas en llama.cpp; reportaran tipo de tensor desconocido. Solo funcionan en Lamplight.
- Estado experimental: proceden de la forma trellis anterior (2 de diciembre de 2026) del metodo WickTrim y se conservan unicamente como material de investigacion; el propio autor indica que no son para uso diario.
- Pruebas incompletas: solo WICK-2, WICK-1.6 y NARIQ-2 constan como cargados y con respuesta correcta en Lamplight commit 2908ea7 sobre CPU. Los otros tres archivos (NARIQ-1.6, HEAL-WICK-2 y HEAL-WICK-1.6) y la ejecucion en GPU no estaban probados.
- Puede haber limitaciones de contexto e idioma propias del modelo base, pero no hay informacion disponible al respecto.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribucion sin consultar la licencia del modelo base y la del repositorio.
- Sesgos y riesgo de alucinacion: no documentados; se desconocen tanto los datos de entrenamiento como las evaluaciones de seguridad. El ajuste "heretic" sugiere un cambio deliberado en el comportamiento de rechazo, lo que hace mas necesario revisar el modelo antes de cualquier uso con usuarios finales.
- Recuento de parametros no verificado: el nombre indica un modelo base de 4B, pero la model card no confirma la cifra y no procede inferir tamano de pesos o VRAM a partir del nombre.
- Comparaciones frente a cuantizaciones estandar no reproducibles dentro del repositorio: los archivos STOCK y el techo Q8 FRAME no estan almacenados y deben regenerarse para verificar los resultados.
- Nada de lo anterior debe interpretarse como apto para produccion; el repositorio es un artefacto de investigacion con dependencia de un motor propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Qwen3.5-4B-heretic-WickTrim-GGUF
- Modelo base: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Articulo de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Metodo y herramientas WickTrim (GitHub): https://github.com/MouseWurX/WickTrim
- Motor Lamplight (GitHub): https://github.com/MouseWurX/Lamplight
