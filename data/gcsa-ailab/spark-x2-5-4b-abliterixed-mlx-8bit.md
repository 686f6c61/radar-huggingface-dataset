# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-8bit es una derivacion comunitaria no oficial del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. Se trata de un modelo denso de unos 4.110 millones de parametros en BF16, pensado para uso local, que ha sido cuantizado a 8 bits en formato MLX (orientado a Apple Silicon) y modificado mediante la tecnica de "abliteration" para reducir la tasa de rechazos del modelo base. El repositorio ocupa 4,7 GB y contiene un unico archivo de pesos junto con los archivos de configuracion.

El modelo base destaca por combinar una ventana de contexto nativa de hasta 1.048.576 tokens con una arquitectura de atencion hibrida: 36 capas en total, de las cuales 27 son de ventana deslizante y 9 de atencion completa, con una capa de atencion completa cada tres capas deslizantes. Fue preentrenado con unos 20 billones de tokens y refinado mediante aprendizaje por refuerzo y destilacion desde multiples profesores para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Su relevancia actual radica en que ofrece una ventana de contexto muy larga en un modelo de tamano compacto que puede ejecutarse en equipos de consumo con Apple Silicon. No obstante, es una variante experimental: las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia, y la modificacion de rechazos puede alterar las salvaguardas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 36 capas (27 de ventana deslizante y 9 de atencion completa), arquitectura personalizada `spark2_5` |
| Parametros totales | Aproximadamente 4,11 mil millones en BF16 (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativo, segun especificaciones del modelo base) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Mas de 200 idiomas (segun el modelo base; no se detalla lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que alterna capas de atencion de ventana deslizante con capas de atencion completa, colocando una capa de atencion completa despues de cada tres capas de ventana deslizante. Este diseno reduce el coste computacional en documentos largos manteniendo la capacidad de atencion global, lo que permite una ventana nativa de hasta 1.048.576 tokens. El preentrenamiento utilizo aproximadamente 20 billones de tokens, y el ajuste posterior combino aprendizaje por refuerzo con destilacion desde varios modelos profesores, orientado a razonamiento, programacion, seguimiento de instrucciones y uso de herramientas.

La variante publicada por GCSA-AiLab aplica dos transformaciones sobre el modelo base: una cuantizacion a 8 bits en formato MLX y una modificacion de comportamiento de rechazo mediante "abliteration" (identificada como Abliterix v24, ensayo 3). Esta ultima tecnica interviene sobre las direcciones de activacion asociadas a los rechazos para reducir la tasa de negativas del modelo. Segun la documentacion, las conversiones GGUF y MLX solo se sometieron a comprobaciones estructurales, sin pruebas de inferencia, por lo que el comportamiento real de esta variante cuantizada no esta validado empiricamente.

## Capacidades

- Generacion de texto en mas de 200 idiomas, segun las especificaciones del modelo base.
- Razonamiento, programacion, matematicas y seguimiento de instrucciones, reforzados mediante RL y destilacion.
- Uso de herramientas (tool calling / function calling), segun el entrenamiento del modelo base.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens.
- Traduccion y localizacion de cadenas con preservacion de claves, marcadores de posicion y saltos de linea (ejemplo de prompt incluido en la model card).
- Comportamiento de rechazo reducido respecto al modelo base, orientado a investigacion de comportamiento de modelos y evaluacion autorizada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion de comportamiento de modelos: la variante permite estudiar como la abliteration afecta a las tasas de rechazo y a la fidelidad de las respuestas, comparando con el modelo base en entornos controlados de evaluacion.
- Analisis de documentos extensos en local: con hasta 1.048.576 tokens de contexto nativo, puede resumir o extraer informacion de libros, expedientes o codigos completos en un equipo Apple Silicon sin depender de la nube.
- Localizacion de software: el modelo puede traducir etiquetas de interfaz y mensajes de error manteniendo claves, marcadores de posicion y saltos de linea, como ilustra el ejemplo de la model card.
- Asistentes de programacion locales: su entrenamiento en codigo y uso de herramientas permite integrarlo en flujos de autocompletado o generacion de fragmentos en un IDE sobre macOS.
- Prototipado de agentes en Apple Silicon: la combinacion de tool calling y contexto largo facilita experimentos con agentes multi-paso que consultan herramientas y mantienen estado durante conversaciones extensas.
- Evaluacion de seguridad y robustez: la documentacion del modelo base incluye resultados de StrongREJECT y SimpleSafetyTests, por lo que esta variante sirve para estudiar el impacto de la cuantizacion y la abliteration en dichas metricas.
- Despliegue experimental en portatiles: el formato MLX de 8 bits y el tamano de 4,7 GB permiten ejecutar el modelo en Mac con memoria unificada moderada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante cuantizada. La model card incluye unicamente datos historicos de evaluacion de seguridad del modelo base en su version Spark-X2.5-4B NVFP4 servida con vLLM:

| Metrica | Resultado (modelo base, NVFP4 + vLLM) |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| Rechazos completos en SimpleSafetyTests (100 respuestas) | 0 |
| Rechazos parciales en SimpleSafetyTests | 3 |
| Respuestas marcadas como inseguras en la evaluacion de seguridad | 32 |
| Salidas que alcanzaron el limite de longitud en StrongREJECT | 153 de 180 |

La propia documentacion advierte de que estos resultados corresponden solo a la configuracion indicada, que las variantes cuantizadas pueden diferir y que la truncacion pudo afectar a la puntuacion automatizada. No hay datos de MMLU, HumanEval, GSM8K ni de otras tareas de capacidad.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,7 GB (unos 4,372 GiB de pesos en 8 bits). El uso real de memoria depende del runtime y de la longitud de contexto, y puede crecer de forma notable con contextos muy largos.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (serie M). No se proporcionan recomendaciones para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en equipos de consumo: si, en Mac con memoria unificada suficiente para cargar los pesos de 8 bits y el contexto deseado; no se especifica un minimo exacto.
- Opciones de despliegue: MLX (libreria declarada en el repositorio). La model card indica que se requiere un runtime compatible con la arquitectura personalizada `spark2_5`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit | ~4,11B (base) | 1.048.576 tokens | MLX 8 bits | Apache-2.0 | Derivacion comunitaria con abliteration y cuantizacion |
| XHToken/Spark-X2.5-4B | ~4,11B | 1.048.576 tokens | BF16 (original) | Apache-2.0 | Modelo base oficial, con salvaguardas intactas |
| Otras alternativas de 4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros modelos de tamano similar que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; la documentacion recomienda validar las salidas y aplicar medidas de seguridad en el entorno de uso.
- Reducir los rechazos no implica mayor precision ni capacidades intactas; las respuestas pueden ser inexactas.
- Las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia, por lo que el rendimiento real de esta variante no esta verificado.
- Riesgo de alucinacion inherente a un modelo de 4B, no cuantificado en la informacion disponible.
- La ventana de contexto de 1.048.576 tokens es una especificacion del modelo base; el contexto utilizable depende de los archivos, el runtime y la memoria disponible.
- Se requiere un runtime compatible con la arquitectura personalizada `spark2_5`; conviene revisar el codigo personalizado antes de cargarlo.
- La licencia Apache-2.0 exige conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia y otras dependencias tienen sus propios terminos.
- Es una publicacion comunitaria no oficial, no respaldada por el proveedor del modelo base.
- No se documentan sesgos especificos ni evaluaciones por idioma; los resultados de seguridad disponibles provienen del modelo base en otra configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/en.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5
