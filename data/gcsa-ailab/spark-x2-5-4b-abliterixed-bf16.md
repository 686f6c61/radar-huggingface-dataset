# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16

## Resumen

Spark-X2.5-4B-Abliterixed-BF16 es una variante "abliterada" (con los mecanismos de rechazo atenuados) del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab en Hugging Face. Se trata de un modelo denso de 4.112 millones de parametros en precision BF16, orientado a generacion de texto en local y con soporte declarado para mas de 200 idiomas. El modelo base fue preentrenado con aproximadamente 20 billones (trillions) de tokens y ajustado mediante refuerzo y destilacion desde multiples profesores para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Su relevancia tecnica radica en dos aspectos: por un lado, emplea una arquitectura hibrida de atencion con 36 capas, de las cuales 27 son de ventana deslizante y 9 de atencion completa (una capa completa cada tres deslizantes), lo que reduce el coste computacional en documentos largos y le permite declarar una ventana de contexto nativa de hasta 1.048.576 tokens. Por otro, la variante abliterada busca eliminar las respuestas de rechazo del modelo original, algo relevante para desarrolladores que necesitan modelos sin filtros de negativa para tareas de investigacion o generacion creativa, aunque con las advertencias de seguridad correspondientes.

El repositorio incluye codigo personalizado (`configuration_spark.py` y `modeling_spark.py`) y requiere un runtime que soporte la arquitectura `spark2_5`. La licencia es Apache 2.0, lo que facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con atencion de ventana deslizante y atencion completa (tipo `spark2_5`); 36 capas (27 sliding-window + 9 full attention) |
| Parametros totales | 4.112.079.360 (~4,11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo declarado) |
| Tipos de cuantizacion | BF16 en este repositorio; el modelo base dispone de variantes NVFP4 y conversiones GGUF/MLX (estas ultimas solo con comprobacion estructural, sin pruebas de inferencia) |
| Idiomas soportados | Mas de 200 idiomas (segun el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); el repo ocupa 8,2 GB, con 7,669 GiB de ficheros de modelo |

## Arquitectura y entrenamiento

Spark-X2.5-4B es un transformer denso de 36 capas que alterna capas de atencion de ventana deslizante (27) con capas de atencion completa (9), colocando una capa de atencion completa despues de cada tres capas deslizantes. Este diseno reduce el coste computacional en documentos largos manteniendo acceso global periodico al contexto, lo que le permite declarar una ventana nativa de hasta 1.048.576 tokens. El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente ajustado con aprendizaje por refuerzo y destilacion desde multiples modelos profesores, orientado a razonamiento, programacion, seguimiento de instrucciones y uso de herramientas.

La variante Abliterixed aplica tecnicas de "abliteration" sobre el modelo base para atenuar la direccion de rechazo en el espacio de activaciones, reduciendo la tasa de negativas del modelo. Segun la evaluacion historica del autor (realizada sobre la version NVFP4 servida con vLLM), StrongREJECT registro una tasa de rechazo del 4,44%; en 100 respuestas de SimpleSafetyTests, 0 fueron rechazos completos y 3 parciales, mientras que una evaluacion de seguridad separada marco 32 como inseguras. En StrongREJECT, 153 de 180 salidas alcanzaron el limite de longitud, lo que puede haber afectado la puntuacion automatizada. No se dispone de detalles sobre la composicion del dataset de entrenamiento ni sobre el proceso exacto de abliteration.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en mas de 200 idiomas.
- Razonamiento y resolucion de problemas, segun el ajuste del modelo base con RL y destilacion.
- Generacion y asistencia de codigo.
- Uso de herramientas (tool calling / function calling) y flujos de varios pasos, segun las capacidades del modelo base.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens.
- Modo conversacional con plantilla de chat (pipeline `text-generation`, tag `conversational`).
- Comportamiento con rechazo reducido (abliterated), pensado para escenarios donde las negativas del modelo base resultan limitantes.
- Entrada y salida exclusivamente de texto (Text -> text); no se declaran capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente y documentacion de producto en una sola sesion sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y su ajuste en programacion permiten integrarlo en pipelines de CI/CD para sugerencias de parches, revision de codigo o generacion de tests, siempre que el runtime soporte `spark2_5`.
- Traduccion y localizacion multilingue: con mas de 200 idiomas declarados, es adecuado para traducir etiquetas de interfaz, mensajes de error y documentacion manteniendo claves y marcadores de posicion, como en el ejemplo de prompt de la model card.
- Procesamiento de documentos largos en local: analisis de contratos, informes o bases de codigo completas en maquinas con una unica GPU de gama alta, aprovechando la atencion hibrida para reducir el coste frente a atencion completa.
- Asistentes de investigacion sin filtros de rechazo: la variante abliterada resulta util en entornos de investigacion academica o generacion creativa donde las negativas del modelo base interrumpen el flujo, con la debida revision de seguridad.
- Despliegue en infraestructura propia con vLLM: el tag `vllm` y el formato BF16 permiten servir el modelo en clusters internos con control total de datos, algo relevante en sectores regulados.
- Prototipado rapido de agentes: su tamano de 4B permite iterar en local con costes moderados mientras se desarrollan flujos de varios pasos y uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion recogida en la model card corresponde a medidas de seguridad y rechazo sobre la version NVFP4 servida con vLLM:

| Metrica | Resultado |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44% |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como inseguras |
| StrongREJECT con limite de longitud | 153/180 salidas truncadas |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4,11B parametros a 2 bytes), mas la memoria de la cache KV, que crece con la longitud de contexto; con el contexto maximo de 1.048.576 tokens la cache KV puede requerir decenas de GB adicionales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para contextos largos; una RTX 4090 (24 GB) es suficiente para BF16 con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas (RTX 3090, 4090, 4080) para contextos cortos o medios; para contextos muy largos se necesita cuantizacion o GPUs de datacenter.
- Opciones de despliegue: vLLM (tag explicito `vllm`), transformers con codigo personalizado (`trust_remote_code`), y conversiones GGUF/MLX para llama.cpp/Ollama/MLX, aunque el autor advierte que estas conversiones solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: es obligatorio revisar `configuration_spark.py` y `modeling_spark.py` antes de permitir la ejecucion de codigo personalizado en el loader.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-BF16 | ~4,11B denso | Hasta 1.048.576 tokens | Apache 2.0 | Variante abliterada; requiere runtime `spark2_5` |
| Spark-X2.5-4B (original) | ~4,11B denso | Hasta 1.048.576 tokens | Apache 2.0 | Modelo base sin abliteration; mismas specs de arquitectura |
| Modelos densos de ~4B de la familia Qwen/Llama | ~4B | Variable (tipicamente 32K-128K) | Variable | No disponibles datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica un mayor riesgo de generar contenido inseguro o inapropiado; la evaluacion del autor marco 32 respuestas como inseguras en SimpleSafetyTests.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado benchmarks de precision que permitan acotarlo.
- La evaluacion de seguridad se realizo sobre la version NVFP4 con vLLM, no sobre esta variante BF16; los resultados pueden diferir.
- En StrongREJECT, 153 de 180 salidas alcanzaron el limite de longitud, lo que pudo sesgar la puntuacion automatizada.
- El contexto maximo declarado (1.048.576 tokens) depende del runtime y de la memoria disponible; en la practica sera menor en GPUs de consumo.
- Requiere cargar codigo personalizado (`configuration_spark.py`, `modeling_spark.py`) y un runtime compatible con `spark2_5`; los loaders genericos pueden no funcionar.
- Las conversiones GGUF y MLX no han sido probadas en inferencia, solo en comprobaciones estructurales.
- No se dispone de informacion sobre sesgos por idioma o dominio; el soporte de 200+ idiomas no implica calidad uniforme.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterado puede incumplir politicas de plataformas o requisitos regulatorios en aplicaciones orientadas al publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Repositorio de archivo con tablas de evaluacion: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Ficheros BF16 en el archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/tree/174457951f2a032450a9d7db162fa91612853a2a/BF16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
