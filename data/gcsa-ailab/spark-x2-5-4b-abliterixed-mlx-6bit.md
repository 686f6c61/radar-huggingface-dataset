# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-6bit es una distribucion cuantizada a 6 bits en formato MLX del modelo denso Spark-X2.5-4B, publicado por el usuario comunitario GCSA-AiLab (no por el proveedor original XHToken). Se trata de una variante "abliterixed" generada con la herramienta Abliterix (trial 3 de la version v24), que introduce ajustes experimentales para reducir la tasa de rechazos del modelo base. El modelo original es un transformer denso de unos 4,11B de parametros en BF16 con 36 capas que combina atencion de ventana deslizante y atencion completa, y declara una ventana de contexto nativa de hasta 1.048.576 tokens.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente refinado mediante aprendizaje por refuerzo y destilacion desde multiples profesores, con enfasis en razonamiento, codigo, seguimiento de instrucciones y uso de herramientas. La relevancia de esta publicacion concreta radica en que ofrece una version de ~3,5 GiB pensada para ejecucion local en Apple Silicon mediante MLX, lo que permite probar un modelo de 4B con contexto muy largo en hardware de consumo.

La ficha describe tanto las especificaciones heredadas del modelo base como las particularidades de esta conversion cuantizada, que requiere un runtime compatible con la arquitectura personalizada `spark2_5` y que, segun el propio autor, solo paso comprobaciones estructurales sin pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `spark2_5` con atencion hibrida: 36 capas (27 de ventana deslizante y 9 de atencion completa, una capa completa cada tres deslizantes) |
| Parametros totales | ~4,11B en BF16 (modelo base); el recuento de la variante MLX 6bit no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens nativos (especificacion del modelo base; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 6 bits (MLX); el modelo base dispone de otras variantes no detalladas en esta informacion |
| Idiomas soportados | Mas de 200 idiomas segun el modelo base; la model card incluye documentacion en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 1 archivo de pesos, ~3,493 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con un esquema de atencion hibrida: 27 capas usan atencion de ventana deslizante y 9 usan atencion completa, colocando una capa de atencion completa despues de cada tres capas deslizantes. Este diseno reduce el coste computacional en documentos largos y es el responsable de que el modelo pueda declarar una ventana nativa de hasta 1.048.576 tokens. El preentrenamiento se realizo sobre aproximadamente 20 billones de tokens, y posteriormente se aplicaron fases de aprendizaje por refuerzo y destilacion desde varios profesores orientadas a razonamiento, programacion, seguimiento de instrucciones y uso de herramientas.

Esta publicacion concreta no es un entrenamiento nuevo, sino una cuantizacion a 6 bits en MLX del modelo base, seguida de una modificacion de comportamiento de rechazo mediante Abliterix (v24, trial 3). El autor indica que la exportacion requiere un runtime que soporte la arquitectura de texto personalizada `spark2_5` y recomienda revisar el codigo personalizado antes de cargarlo. Las conversiones GGUF y MLX de esta familia pasaron comprobaciones estructurales pero no pruebas de inferencia, segun la model card.

## Capacidades

- Generacion de texto en mas de 200 idiomas, segun las especificaciones del modelo base.
- Razonamiento, programacion y matematicas, reforzados mediante aprendizaje por refuerzo y destilacion de profesores.
- Seguimiento de instrucciones y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Uso de herramientas y function calling, segun indica la model card del modelo base.
- Procesamiento de documentos largos gracias a la ventana nativa de hasta 1.048.576 tokens con atencion hibrida.
- Comportamiento de rechazo reducido mediante la modificacion Abliterix, orientado a investigacion de comportamiento del modelo y evaluacion autorizada.
- Entrada y salida exclusivamente de texto (no se declaran capacidades de vision o audio).

## Casos de uso

- Investigacion de comportamiento y seguridad: la variante Abliterix permite estudiar como cambia la tasa de rechazos respecto al modelo base; la model card reporta un 4,44 % de rechazo en StrongREJECT para la version NVFP4, dato util como referencia experimental.
- Ejecucion local en Apple Silicon: al estar en formato MLX con ~3,5 GiB de pesos, se puede cargar en Macs con memoria unificada moderada para prototipado offline sin GPU dedicada.
- Traduccion y localizacion multilingue: el ejemplo oficial de la model card plantea traducir etiquetas de botones y mensajes de error a frances y japones manteniendo claves, placeholders y saltos de linea, aprovechando el soporte de mas de 200 idiomas.
- Analisis de documentos extensos: la ventana nativa de hasta 1.048.576 tokens y la atencion hibrida permiten resumir o consultar contratos, informes o codebases completos en una sola pasada, siempre que el runtime y la memoria lo permitan.
- Asistentes conversacionales de bajo coste: el pipeline `text-generation` con etiqueta `conversational` encaja en chatbots multi-turno desplegados en local para entornos con requisitos de privacidad.
- Generacion de codigo asistida: las fases de RL y destilacion del modelo base apuntan a tareas de programacion y uso de herramientas, adecuadas para autocompletado o generacion de scripts en flujos de desarrollo internos.
- Evaluacion comparativa de cuantizaciones: sirve como punto de comparacion frente a otras variantes del mismo modelo base (BF16, NVFP4, GGUF) para medir el impacto de la cuantizacion a 6 bits en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card corresponde a evaluaciones de rechazo y seguridad de la version Spark-X2.5-4B NVFP4 servida con vLLM, no de esta variante MLX 6bit:

| Metrica | Resultado historico (NVFP4 + vLLM) |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad independiente | 32 respuestas marcadas como inseguras |
| Longitud en StrongREJECT | 153/180 salidas alcanzaron el limite de longitud |

El autor advierte que estos resultados aplican solo a la configuracion indicada, que las variantes cuantizadas pueden diferir y que la tasa de rechazo no mide la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa ~3,493 GiB en disco para los pesos en 6 bits; el consumo real en memoria depende del runtime y de la longitud de contexto, y no se ha publicado una cifra concreta.
- GPU recomendadas: al ser un formato MLX, el objetivo principal es Apple Silicon (chips de la serie M con memoria unificada); no se declaran requisitos para GPU NVIDIA o AMD en esta informacion.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para ~3,5 GiB de pesos mas la cache KV; no se especifica el minimo exacto.
- Opciones de despliegue: runtime MLX con soporte de la arquitectura personalizada `spark2_5`; la model card menciona tambien conversiones GGUF y MLX de la familia, y la evaluacion historica uso vLLM con la variante NVFP4. Se recomienda revisar el codigo personalizado antes de cargar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-6bit (esta ficha) | ~4,11B (base) | Hasta 1.048.576 tokens | MLX 6bit | Apache-2.0 | Derivado comunitario con rechazos reducidos; sin pruebas de inferencia declaradas |
| XHToken/Spark-X2.5-4B | ~4,11B | Hasta 1.048.576 tokens | BF16 | Apache-2.0 | Modelo base oficial, sin modificacion Abliterix |
| Spark-X2.5-4B NVFP4 (vLLM) | ~4,11B | Hasta 1.048.576 tokens | NVFP4 | Apache-2.0 | Version evaluada historicamente; datos de rechazo en la model card |

No se dispone en la informacion proporcionada de comparativas con modelos de otros proveedores de tamano similar.

## Limitaciones y advertencias

- La modificacion Abliterix altera los mecanismos de rechazo del modelo base y puede debilitar sus salvaguardas; es imprescindible validar las salidas y aplicar medidas de seguridad en el entorno de despliegue.
- Reducir los rechazos no implica mayor exactitud ni capacidades intactas; las salidas pueden ser inexactas.
- La model card indica que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia, por lo que el funcionamiento real de esta variante no esta verificado por el autor.
- Requiere un runtime compatible con la arquitectura personalizada `spark2_5`; el codigo personalizado debe revisarse antes de cargarlo.
- La ventana nativa de 1.048.576 tokens es una especificacion del modelo base; el contexto usable real depende de los archivos, el runtime y la memoria disponible.
- Los datos de rechazo y seguridad reportados corresponden a otra configuracion (NVFP4 + vLLM) y no son extrapolables a esta cuantizacion.
- La licencia Apache-2.0 exige conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia y otras dependencias tienen sus propios terminos.
- No se declaran sesgos conocidos especificos en la informacion disponible; al ser un derivado comunitario no oficial, no cuenta con el respaldo del proveedor del modelo base.
- El riesgo de alucinacion es el propio de un modelo de 4B: no se han publicado evaluaciones de exactitud para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit/blob/main/docs/en.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5
