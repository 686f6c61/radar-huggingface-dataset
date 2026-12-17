# antocreadev/mbert-argmining-abstrct-multilingual-onnx

## Resumen

`antocreadev/mbert-argmining-abstrct-multilingual-onnx` es una conversión a ONNX cuantizada a 8 bits del modelo `HiTZ/mbert-argmining-abstrct-multilingual`, desarrollado originalmente por el grupo HiTZ (Universidad del País Vasco) para la tarea de *argument mining* sobre resúmenes científicos. El modelo realiza etiquetado de tokens (*token classification*) identificando afirmaciones (`Claim`) y premisas (`Premise`) dentro de texto en francés, inglés, español e italiano, siguiendo el esquema de anotación de AbstRCT.

La versión publicada por `antocreadev` no reentrena los pesos: mantiene exactamente los mismos parámetros y etiquetas del modelo base, pero los exporta con `optimum` y los cuantiza dinámicamente a 8 bits (`QInt8`, cuantización por canal con rango reducido) para su uso con `transformers.js` y `onnxruntime-web`. Esto permite ejecutar la inferencia directamente en el navegador o en entornos sin GPU, algo relevante para aplicaciones web de análisis de literatura científica sin backend dedicado.

El modelo está pensado para un caso de uso muy concreto: extraer la estructura argumentativa (qué se afirma y con qué evidencia) de resúmenes de artículos biomédicos y científicos multilingües. Su licencia Apache 2.0 en esta conversión facilita la integración, aunque los datos de entrenamiento originales (AbstRCT) tienen licencia CC-BY-NC-SA-4.0, lo que introduce una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT multilingüe (mBERT) para token classification |
| Parametros totales | no disponible (modelo base tipo BERT-base, ~110M estimado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (típica de BERT: 512 tokens) |
| Tipos de cuantizacion | ONNX QInt8 dinámica, por canal y rango reducido (`per_channel`, `reduce_range`) |
| Idiomas soportados | fr, en, es, it |
| Licencia | apache-2.0 (conversión); datos originales AbstRCT: CC-BY-NC-SA-4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), librería `transformers.js` |
| Pipeline | token-classification |
| Etiquetas | `B-Claim`, `I-Claim`, `B-Premise`, `I-Premise`, `O` |
| Tamaño del repositorio | 0.4 GB |
| Modelo base | HiTZ/mbert-argmining-abstrct-multilingual (revisión `b8995204`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es mBERT (BERT multilingüe), un transformer encoder preentrenado de forma multilingüe sobre Wikipedia en más de 100 idiomas. Sobre esa base, el modelo original `HiTZ/mbert-argmining-abstrct-multilingual` fue ajustado (*fine-tuning*) para la tarea de *argument mining* sobre el corpus AbstRCT multilingüe, que anota afirmaciones y premisas en resúmenes de ensayos clínicos. La cabeza de clasificación produce las cinco etiquetas BIO mencionadas (`B-Claim`, `I-Claim`, `B-Premise`, `I-Premise`, `O`).

La conversión realizada por `antocreadev` no modifica el entrenamiento: exporta el modelo con `optimum` para la tarea `token-classification` y aplica cuantización dinámica de 8 bits con `onnxruntime` (`QInt8`), usando cuantización por canal y rango reducido, coherente con el flujo de `transformers.js`. Según la model card, la verificación muestra que la versión ONNX coincide con el modelo PyTorch original en el 93 % de los tokens, y que en pruebas en navegador sobre tres frases en francés detecta los mismos pasajes de afirmación en las tres. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en un modelo encoder de clasificación).

## Capacidades

- Etiquetado de tokens para *argument mining*: identifica afirmaciones (`Claim`) y premisas (`Premise`) en texto científico.
- Soporte multilingüe en francés, inglés, español e italiano.
- Clasificación a nivel de token con esquema BIO, adecuada para extraer fragmentos (spans) de texto.
- Ejecución en navegador mediante `transformers.js` y `onnxruntime-web`.
- Inferencia en CPU sin GPU gracias a la cuantización a 8 bits.
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de clasificación.
- No dispone de modo de razonamiento (*thinking mode*) ni de etiquetas think.

## Casos de uso

- Extracción de estructura argumentativa en resúmenes científicos: el modelo permite separar qué afirmación principal hace un artículo y qué premisas la sustentan, facilitando revisiones sistemáticas y meta-análisis automatizados sobre corpus en inglés, francés, español e italiano.
- Análisis de literatura biomédica en navegador: al ejecutarse con `transformers.js`, puede integrarse en una aplicación web que resalte afirmaciones y premisas en resúmenes clínicos sin enviar datos a un servidor, útil para herramientas de lectura asistida con requisitos de privacidad.
- Indexación semántica de repositorios documentales: los spans extraídos pueden usarse como metadatos estructurados en un motor de búsqueda para filtrar por tipo de contenido (claim vs. premise) en bases de artículos científicos.
- Preprocesado para pipelines de extracción de conocimiento: los fragmentos etiquetados como `Claim` y `Premise` sirven de entrada a sistemas posteriores de relación entre entidades o de construcción de grafos de argumentación.
- Detección de afirmaciones en foros o informes técnicos multilingües: el modelo puede señalar qué frases funcionan como aserciones principales, útil en moderación de contenido o resumen extractivo sobre textos en los cuatro idiomas soportados.
- Prototipado rápido en entornos sin GPU: al ser un ONNX de 8 bits de 0.4 GB, permite validar ideas de *argument mining* en portátiles o en funciones serverless con coste reducido antes de escalar a un modelo mayor.
- Filtrado previo en revisiones de literatura: descartar o priorizar resúmenes según la densidad de premisas detectadas, reduciendo el volumen que debe revisar un analista humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una verificación de fidelidad de la cuantización: coincidencia del 93 % de tokens con el modelo PyTorch original y detección equivalente en tres frases francesas de prueba en navegador. No se proporcionan métricas como F1, precisión o recall sobre AbstRCT.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto, ya que el modelo está pensado para CPU y navegador; el archivo cuantizado ocupa parte de los 0.4 GB del repositorio.
- GPU recomendadas: no se requieren; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia mediante `onnxruntime` con proveedor CUDA, pero no es necesaria.
- Cabe en GPU consumer: sí, con enorme margen, e incluso en CPU y en el navegador.
- Opciones de despliegue: `transformers.js` (principal), `onnxruntime-web`, `onnxruntime` en Python, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un BERT-base cuantizado a 8 bits, se espera inferencia de decenas de milisegundos por frase en CPU moderna, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| antocreadev/mbert-argmining-abstrct-multilingual-onnx | no disponible (~110M estimado) | no disponible (512 típico de BERT) | fr, en, es, it | apache-2.0 (conversión) | ONNX QInt8 | Conversión cuantizada para transformers.js |
| HiTZ/mbert-argmining-abstrct-multilingual | no disponible (~110M estimado) | no disponible | fr, en, es, it | no disponible en la información | PyTorch/safetensors | Modelo base original, sin cuantizar |
| Modelos BERT multilingües genéricos (p. ej. bert-base-multilingual-cased) | ~110M | 512 típico | >100 | apache-2.0 | safetensors/ONNX | No especializados en argument mining |

La comparativa detallada con alternativas específicas de *argument mining* multilingüe no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato ONNX cuantizado y la orientación a `transformers.js`, con una ligera pérdida de fidelidad (93 % de coincidencia de tokens).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de mBERT y de AbstRCT (resúmenes clínicos), puede heredar sesgos del dominio biomédico y de los idiomas representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la detección de `Claim` y `Premise`, especialmente con textos fuera del dominio científico.
- Limitaciones de contexto e idioma: solo cubre fr, en, es e it; no se garantiza rendimiento en otros idiomas. La longitud máxima de contexto no está documentada en la información disponible (se asume la de BERT, 512 tokens).
- Restricciones de licencia: la conversión se publica como Apache 2.0, pero los datos de entrenamiento originales (AbstRCT multilingüe) tienen licencia CC-BY-NC-SA-4.0, lo que puede restringir el uso comercial del modelo derivado; conviene revisar la licencia del modelo base antes de usarlo en producción comercial.
- Caveat de cuantización: la versión ONNX QInt8 coincide con el original en el 93 % de los tokens, por lo que existe una pérdida de precisión medible respecto al modelo PyTorch.
- Modelo muy específico: no es un modelo de propósito general; fuera de la tarea de *argument mining* sobre resúmenes científicos su utilidad es limitada.
- Repositorio con pocas señales de uso (42 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Hugging Face (conversión ONNX): https://huggingface.co/antocreadev/mbert-argmining-abstrct-multilingual-onnx
- Modelo base: https://huggingface.co/HiTZ/mbert-argmining-abstrct-multilingual
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
