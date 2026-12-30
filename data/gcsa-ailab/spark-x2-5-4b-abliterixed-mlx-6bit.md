# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-6bit es una derivacion comunitaria no oficial del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. Se trata de un modelo denso de unos 4.110 millones de parametros en BF16, convertido a formato MLX con cuantizacion de 6 bits y sometido a un ajuste experimental de tipo "abliteration" (la variante Abliterix v24, trial 3) que reduce el comportamiento de rechazo del modelo base. El repositorio contiene unicamente la release de 6 bits para el runtime MLX de Apple, con un unico fichero de pesos de aproximadamente 3,493 GiB.

El modelo base resuelve generacion de texto generalista en local: fue preentrenado con unos 20 billones de tokens y ajustado con refuerzo y destilacion desde varios profesores para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas. Su rasgo arquitectonico distintivo es una atencion hibrida que intercala una capa de atencion completa cada tres capas de ventana deslizante (36 capas en total: 27 de ventana deslizante y 9 completas), lo que reduce el coste de computo en documentos largos y le permite declarar una ventana de contexto nativa de hasta 1.048.576 tokens.

Su relevancia ahora es doble: por un lado, ofrece una alternativa compacta de 4B con contexto muy largo y soporte declarado de mas de 200 idiomas para ejecucion local; por otro, es un ejemplo de derivado de investigacion en comportamiento de modelos, donde el ajuste de rechazo altera las salvaguardas del original y exige validacion propia antes de cualquier uso. La model card advierte explicitamente de que las conversiones GGUF y MLX pasaron comprobaciones estructurales pero no pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 36 capas (27 de ventana deslizante y 9 de atencion completa, una completa cada tres) |
| Parametros totales | Aproximadamente 4.110 millones (BF16, segun el modelo base); el recuento de parametros del repo MLX no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (especificacion del modelo base) |
| Tipos de cuantizacion | 6 bits (formato MLX); existe tambien una conversion GGUF segun la model card |
| Idiomas soportados | Mas de 200 idiomas declarados en el modelo base; el repositorio no publica lista de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (1 fichero de pesos, unos 3,493 GiB) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con esquivado de atencion hibrido: 27 capas de ventana deslizante seguidas periodicamente de capas de atencion completa (una cada tres), con el objetivo de reducir el coste computacional en documentos largos manteniendo capacidad de recuperacion global. La cuantizacion de esta release es de 6 bits en formato MLX, orientada a ejecucion en hardware de Apple mediante la libreria `mlx`.

El preentrenamiento del original cubrio unos 20 billones de tokens, y el ajuste posterior combino refuerzo y destilacion desde multiples modelos profesores, con foco en razonamiento, generacion de codigo, seguimiento de instrucciones y uso de herramientas. La derivacion de GCSA-AiLab aplica una modificacion tipo abliteration (Abliterix v24 trial 3) orientada a reducir la tasa de rechazo; la model card no detalla el metodo exacto, los datos de entrenamiento ni los hiperparametros empleados. No hay informacion sobre decodificacion especulativa u otras optimizaciones de inferencia en la documentacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, generacion de codigo, matematicas y seguimiento de instrucciones, segun el ajuste del modelo base.
- Uso de herramientas (tool use) declarado en las especificaciones del modelo original.
- Multilingue con mas de 200 idiomas declarados en el modelo base.
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens y a la atencion hibrida.
- Traduccion y localizacion de cadenas de interfaz con preservacion de claves y marcadores de posicion (ejemplo de prompt de la model card).
- Comportamiento de rechazo reducido respecto al modelo original (caracteristica experimental de esta derivacion).

## Casos de uso

- Analisis de documentos muy largos: el modelo puede recibir libros tecnicos, expedientes o registros completos en una sola pasada gracias a la ventana de 1.048.576 tokens, con atencion completa periodica que mantiene acceso a fragmentos distantes.
- Asistente local en Mac: al estar cuantizado a 6 bits en MLX, se puede integrar en aplicaciones de escritorio para macOS con la libreria `mlx`, sin dependencia de la nube y con un peso en disco de unos 3,5 GiB.
- Localizacion de software: traduccion de mensajes de error, etiquetas de interfaz y cadenas con marcadores de posicion a varios idiomas manteniendo el orden de claves, como ilustra el ejemplo de la model card.
- Generacion de codigo en herramientas de desarrollador: el modelo base declara capacidades de codigo y uso de herramientas, lo que permite integrarlo en asistentes de edicion o scripts de automatizacion de tareas de programacion.
- Investigacion sobre seguridad y comportamiento de modelos: esta release es explicitamente un artefacto para estudiar el efecto de la abliteration sobre las tasas de rechazo respecto al original, comparando respuestas en entornos controlados.
- Evaluacion comparativa de cuantizaciones: util para medir diferencias de calidad y latencia entre el modelo en BF16, en MLX 6 bits y en GGUF dentro de un mismo banco de pruebas.
- Resumen y extraccion de informacion en corpus extensos: con contexto de un millon de tokens, se pueden generar resumenes de colecciones de articulos o hilos completos sin troceado previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo recoge evaluaciones historicas de seguridad y rechazo del versionado Spark-X2.5-4B en NVFP4 servido con vLLM, que no son benchmarks de capacidad:

| Evaluacion | Resultado historico (version NVFP4, vLLM) |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 %; 153 de 180 salidas alcanzaron el limite de longitud |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos y 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como no seguras |

Estos resultados corresponden a una version y un runtime distintos de esta release MLX de 6 bits y no permiten extrapolar el rendimiento de capacidad del modelo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio indica un unico fichero de pesos de aproximadamente 3,493 GiB; el consumo real depende del runtime y de la longitud de contexto.
- Hardware objetivo: el formato MLX esta orientado a Apple Silicon (familias M1, M2, M3 y M4 con memoria unificada); no se proporcionan cifras de latencia ni throughput.
- GPU de consumo: no hay datos publicados para GPUs NVIDIA o AMD; la model card indica que el runtime debe soportar la arquitectura personalizada `spark2_5`.
- Despliegue: libreria MLX para Apple; la model card menciona tambien una conversion GGUF. Las instrucciones historicamente citadas en el repositorio usan vLLM sobre una version NVFP4 del modelo base, no esta release de 6 bits.
- Descarga: `hf download GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit --local-dir ./Spark-X2.5-4B-Abliterixed-MLX-6bit`, cargando la carpeta que contiene `config.json`.
- Nota de soporte: las conversiones GGUF y MLX pasaron comprobaciones estructurales sin pruebas de inferencia, por lo que el funcionamiento en cada runtime debe verificarse antes de adoptarlas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-6bit (esta release) | ~4,11B (base) | 1.048.576 tokens | MLX safetensors 6 bits | Apache-2.0 | Derivado comunitario con rechazo reducido; sin pruebas de inferencia declaradas |
| XHToken/Spark-X2.5-4B (original) | ~4,11B | 1.048.576 tokens | No disponible en la informacion proporcionada | Apache-2.0 | Modelo oficial, con salvaguardas intactas y multilingue de mas de 200 idiomas |
| GGUF de Spark-X2.5-4B (mencionado en la model card) | ~4,11B | No disponible | GGUF | Apache-2.0 | Conversion con comprobaciones solo estructurales; datos de rendimiento no disponibles |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- El ajuste de rechazo reduce la filtracion de seguridad del modelo original, con riesgo de generar contenido sensible o inapropiado; la propia model card lo desaconseja para entornos publicos, usuarios menores de edad o aplicaciones que exijan alta seguridad.
- El ejemplo historico de SimpleSafetyTests mostro un caso de seguridad separado con 32 salidas marcadas como no seguras y 3 rechazos parciales, aunque estos datos son de otra version y otro runtime.
- Riesgo de alucinacion: el modelo base genera texto libre y la card recomienda validar las salidas; reducir los rechazos no implica mayor exactitud ni capacidades intactas.
- Las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia; el estado de funcionamiento en produccion no esta verificado.
- Los resultados de evaluacion historica pueden verse afectados por truncamiento: en StrongREJECT, 153 de 180 salidas alcanzaron el limite de longitud, lo que puede alterar la puntuacion automatica.
- Es un derivado comunitario no oficial; puede contener cambios respecto al modelo base que no estan documentados con detalle.
- Es un modelo solo de texto; no se declaran capacidades de vision ni audio.
- La licencia Apache-2.0 obliga a conservar los avisos de copyright y atribucion al redistribuir los ficheros.
- No se proporciona lista detallada de idiomas ni datos de sesgos del modelo base en esta release.
- La arquitectura `spark2_5` requiere runtimes compatibles con codigo personalizado; se recomienda revisar el codigo antes de cargarlo.

## Enlaces

- [Repositorio Hugging Face de la release](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit)
- [Modelo base oficial XHToken/Spark-X2.5-4B](https://huggingface.co/XHToken/Spark-X2.5-4B)
- [Configuracion oficial del modelo base](https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json)
- [Licencia Apache-2.0 del upstream](https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE)
- [Documentacion en ingles de la release](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit/blob/main/docs/en.md)
- [Documentacion en espanol latinoamericano](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit/blob/main/docs/pt.md)
- [Tablas de evaluacion originales](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation)
- [Guia original del derivado](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md)
- [Ficheros fuente del archive, version 79899c2c](https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5)
