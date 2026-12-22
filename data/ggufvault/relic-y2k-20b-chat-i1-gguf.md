# ggufvault/Relic-Y2K-20B-Chat-i1-GGUF

## Resumen

Relic-Y2K-20B-Chat-i1-GGUF es la version cuantizada en formato GGUF del modelo GeneralReasoning/Relic-Y2K-20B-Chat, publicada por ggufvault. Se trata de un modelo conversacional de 20.356 millones de parametros orientado a generacion de texto, con una ventana de contexto de 131.072 tokens y arquitectura Y2kSwaForCausalLM (familia qwen3). Su proposito declarado es el analisis y la prevision sobre puntos temporales historicos (point-in-time, y2k), combinado con capacidades de chat y uso de herramientas.

La relevancia de esta publicacion radica en que ofrece cuantizaciones con Importance Matrix (imatrix) en tres niveles (IQ4_NL, IQ4_XS e IQ3_M), pensadas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, reduciendo el peso del modelo respecto a los pesos originales de 20,36B parametros. El repositorio incluye el fichero de calibracion `imatrix.dat` y una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas en XML.

El modelo esta licenciado bajo Apache 2.0, soporta unicamente ingles y se distribuye como cuantizacion del modelo base, no como pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja2 embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La arquitectura declarada es Y2kSwaForCausalLM, etiquetada como qwen3, con una ventana maxima de 131.072 tokens. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion de ventana deslizante pese al sufijo "Swa" del nombre. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset de preentrenamiento del modelo base.

Lo que si se documenta es el proceso de cuantizacion: se aplica cuantizacion ponderada por Importance Matrix (imatrix) con un tensor-lock `kaggle_27b_q8`, calibrada con el corpus `bartowski_v6`, descrito como una mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat ChatML se copia del modelo base y es compatible con `--jinja`; los tokens de parada son `<|im_end|>` y `<|im_start|>`. No se documenta si el modelo base recibio RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Modo de razonamiento: la plantilla permite que el modelo abra su propio bloque de etiquetas think antes de responder, por lo que conviene servirlo con un parser de razonamiento que no fuerce el razonamiento (por ejemplo, el de qwen3).
- Llamada a herramientas y funciones: la plantilla incluye una seccion XML de definicion de herramientas y el formato `<tool_call>` con `<function=NAME>` y `<parameter=K>`, con valores serializados en XML en lugar de JSON.
- Manejo de resultados de herramientas: los mensajes de resultado se agrupan en turnos de usuario con bloques `<tool_response>`.
- Contexto largo de hasta 131.072 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Capacidades orientadas a analisis historico y prevision sobre puntos temporales (point-in-time, y2k), segun las etiquetas del repositorio.
- No se documentan capacidades de vision, audio, generacion de imagenes ni soporte multilingue mas alla del ingles.

## Casos de uso

- Analisis de series historicas con corte temporal: el modelo puede recibir un conjunto de registros con fecha de publicacion y razonar solo con la informacion disponible en cada punto temporal, evitando fuga de datos futuros, gracias a su contexto de 131.072 tokens.
- Asistentes conversacionales locales en ingles: con las cuantizaciones IQ4_NL o IQ4_XS puede ejecutarse en una estacion de trabajo con GPU de consumo y servir conversaciones multi-turno mediante Ollama o LM Studio.
- Agentes con llamadas a herramientas: la plantilla XML de herramientas permite integrar el modelo en flujos donde debe invocar funciones externas (consultas a bases de datos, APIs) y encadenar varios pasos antes de responder.
- Generacion y revision de codigo asistida: el corpus de calibracion incluye instrucciones de codigo Python y el formato de herramientas admite funciones, por lo que es utilizable en tareas de autocompletado y explicacion de codigo en entornos locales.
- Razonamiento matematico con cadena de pensamiento: el modo de razonamiento con etiquetas think y la calibracion sobre GSM8K lo hacen adecuado para problemas aritmeticos de varios pasos en un asistente de estudio.
- Despliegue en entornos con restricciones de red o privacidad: al ser GGUF y Apache 2.0, puede ejecutarse completamente en local con llama.cpp sin enviar datos a servicios externos, lo que encaja en analisis de datos internos.
- Prototipado rapido de aplicaciones de prevision: las etiquetas y2k y forecasting sugieren su uso en experimentos de prediccion sobre datos historicos, aunque no se publican evaluaciones que respalden esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion de la cuantizacion, no metricas de evaluacion del modelo base ni de las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 20,36B parametros en IQ4_NL o IQ4_XS ocupa del orden de 11-13 GB de pesos, mas la cache KV; en IQ3_M el peso baja a unos 9-10 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados en la ficha.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabria en GPU de consumo de 16 GB o 24 GB (por ejemplo, RTX 4080 o RTX 4090) con cuantizaciones IQ4 o IQ3, y en GPU de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 16 GB o mas con IQ4_NL o IQ4_XS; en IQ3_M el margen aumenta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El repositorio incluye `imatrix.dat` para reproducir la calibracion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de las cuantizaciones, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-i1-GGUF | 20,36B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion imatrix de un modelo qwen3 especializado en analisis historico |
| Relic-Y2K-20B-Chat-GGUF (ggufvault) | 20,36B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizaciones K estaticas |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20,36B | 131.072 | Apache 2.0 | pesos originales | Modelo base sin cuantizar |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se publican benchmarks, por lo que no hay garantia empirica de calidad en razonamiento, codigo o matematicas.
- La especializacion declarada en datos historicos y prevision (point-in-time, y2k) no esta respaldada por evaluaciones en la ficha; conviene validar el comportamiento en el dominio antes de usarlo en produccion.
- El modo de razonamiento con etiquetas think requiere un parser adecuado en el servidor; si se fuerza el razonamiento o se corta mal, pueden aparecer respuestas incompletas.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto a los pesos originales; para tareas sensibles conviene usar IQ4_NL o las cuantizaciones K del repositorio separado.
- La plantilla de herramientas serializa los valores en XML, no en JSON; los clientes que esperen JSON en las llamadas a herramientas necesitaran adaptacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la ficha del modelo base para condiciones adicionales.
- El repositorio ocupa 36,3 GB, por lo que la descarga completa requiere espacio en disco considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Cuantizaciones K estaticas: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
