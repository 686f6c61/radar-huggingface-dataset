# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M

## Resumen
Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M es una cuantizacion GGUF Q4_K_M publicada por GCSA-AiLab de un derivado comunitario del modelo base XHToken/Spark-X2.5-4B, un modelo denso de 4.112 millones de parametros orientado a generacion de texto local en mas de 200 idiomas. El paquete integra el ajuste experimental de comportamiento de rechazo conocido como Abliterix (version v24, trial 3) y se distribuye en un unico fichero GGUF de aproximadamente 2,422 GiB para su uso con llama.cpp y runtimes compatibles.

El modelo base fue preentrenado con unos 20 billones de tokens y combina atencion de ventana deslizante con capas de atencion completa (una completa cada tres deslizantes), lo que reduce el coste computacional en documentos largos y permite una ventana de contexto nativa de hasta 1.048.576 tokens. El ajuste posterior incluye aprendizaje por refuerzo y destilacion desde varios profesores en tareas de razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Su relevancia radica en que ofrece un modelo de 4B con contexto muy largo y cuantizacion de 4 bits que cabe en GPU de consumo y en equipos con poca VRAM, orientado a experimentacion local y a investigacion sobre el comportamiento de rechazo. No obstante, es un derivado no oficial y la propia model card advierte de que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con atencion de ventana deslizante y atencion completa; 36 capas (27 deslizantes y 9 completas) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | Mas de 200 idiomas segun el modelo base; no se detalla lista |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de aproximadamente 2,422 GiB) |

## Arquitectura y entrenamiento
El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con un patron hibrido de atencion: 27 capas de ventana deslizante y 9 capas de atencion completa intercaladas (una completa cada tres deslizantes). Este diseno reduce el coste de atencion en secuencias largas sin perder acceso global, lo que permite una ventana nativa de hasta 1.048.576 tokens. El preentrenamiento se realizo sobre aproximadamente 20 billones de tokens en mas de 200 idiomas, seguido de aprendizaje por refuerzo y destilacion desde varios profesores orientados a razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Sobre el modelo base se aplico el ajuste Abliterix (v24, trial 3), una modificacion experimental que altera el comportamiento de rechazo del modelo. La cuantizacion Q4_K_M fue generada por GCSA-AiLab y, segun la model card, solo paso comprobaciones estructurales sin pruebas de inferencia. El runtime debe soportar la arquitectura personalizada `spark2_5`; no se dispone de informacion sobre el numero exacto de tokens de entrenamiento del ajuste ni sobre el dataset empleado en el proceso de abliteracion.

## Capacidades
- Generacion de texto conversacional en mas de 200 idiomas.
- Razonamiento, codigo, matematicas y seguimiento de instrucciones, segun el entrenamiento del modelo base (aprendizaje por refuerzo y destilacion).
- Uso de herramientas (tool calling) y uso en agentes, segun la model card del modelo base.
- Procesamiento de documentos muy largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens.
- Comportamiento de rechazo reducido por el ajuste Abliterix, orientado a investigacion sobre seguridad y comportamiento del modelo.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Investigacion sobre comportamiento de rechazo: el ajuste Abliterix permite estudiar como cambia la tasa de rechazo del modelo base en entornos controlados, comparando con la version original y midiendo efectos sobre la calidad de las respuestas.
- Procesamiento de documentos largos en local: con hasta 1.048.576 tokens de contexto, el modelo puede resumir o responder preguntas sobre contratos, informes o libros completos en equipos con poca VRAM gracias a la cuantizacion Q4_K_M.
- Generacion de codigo en entornos de desarrollo local: el modelo base fue entrenado con RL y destilacion en codigo y uso de herramientas, por lo que puede integrarse en asistentes de editor o scripts de automatizacion con llama.cpp.
- Traduccion y localizacion multilingue: el soporte de mas de 200 idiomas lo hace adecuado para traducir cadenas de interfaz, mensajes de error y documentacion manteniendo claves y marcadores, como muestra el ejemplo de la model card.
- Asistente conversacional offline: al caber en GPU de consumo, puede desplegarse como chatbot local sin conexion a servicios externos para prototipos y demos.
- Evaluacion de cuantizacion: util para comparar el impacto de Q4_K_M frente a BF16 u otras cuantizaciones en calidad, latencia y consumo de memoria sobre un modelo de 4B con contexto largo.
- Experimentacion con arquitecturas hibridas: sirve para probar runtimes que soporten `spark2_5` y medir el rendimiento de la atencion deslizante frente a la completa en secuencias largas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye datos historicos de evaluaciones de seguridad del modelo base en su version NVFP4 servida con vLLM:

| Metrica | Resultado historico |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como no seguras |
| Longitud en StrongREJECT | 153 de 180 salidas alcanzaron el limite de longitud |

Estos resultados corresponden a una configuracion concreta (NVFP4 con vLLM) y pueden diferir en la variante Q4_K_M. La propia model card advierte de que la truncacion pudo afectar a la puntuacion automatica y que la tasa de rechazo no mide la exactitud de las respuestas.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa aproximadamente 2,422 GiB en disco; el consumo en memoria depende del runtime y de la longitud de contexto, y con contextos muy largos la cache KV puede crecer considerablemente.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contextos moderados; para contextos cercanos al maximo de 1.048.576 tokens se requiere hardware de mayor capacidad (A100, H100 o GPUs con mucha memoria) o tecnicas de offload.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se ajuste la longitud de contexto a la VRAM disponible.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF que soporten la arquitectura `spark2_5`; la model card menciona tambien conversiones MLX. No se confirma compatibilidad con vLLM u Ollama para esta variante concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M (este) | 4,11B denso | Hasta 1.048.576 tokens | Apache-2.0 | GGUF Q4_K_M en Hugging Face | Derivado comunitario con ajuste Abliterix; sin pruebas de inferencia documentadas |
| XHToken/Spark-X2.5-4B (base) | 4,11B denso | Hasta 1.048.576 tokens | Apache-2.0 | Pesos originales en Hugging Face | Modelo oficial sin modificacion de rechazo |
| Modelos densos de 4B de la competencia | 3-4B | Variable, generalmente 8K-128K | Variable | Multiples formatos | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias
- Derivado no oficial: no es un lanzamiento del proveedor del modelo base y no cuenta con su respaldo.
- Ajuste Abliterix experimental: modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; no hay evidencia de que reduzca el rechazo sin afectar a la exactitud o a otras capacidades.
- Riesgo de alucinacion: la model card advierte de que las salidas pueden ser inexactas y que una menor tasa de rechazo no implica mayor precision.
- Evaluacion incompleta: las conversiones GGUF y MLX solo pasaron comprobaciones estructurales sin pruebas de inferencia; el comportamiento real de esta cuantizacion no esta verificado.
- Compatibilidad de runtime: requiere un runtime que soporte la arquitectura personalizada `spark2_5`; revisar el codigo personalizado antes de cargar el modelo.
- Contexto efectivo: aunque la ventana nativa es de hasta 1.048.576 tokens, el contexto utilizable depende del runtime y de la memoria disponible.
- Datos de seguridad historicos: en la evaluacion del modelo base, 32 de 100 respuestas de SimpleSafetyTests fueron marcadas como no seguras y 153 de 180 salidas de StrongREJECT alcanzaron el limite de longitud, lo que pudo afectar a la puntuacion.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de copyright y atribucion al redistribuir; el software de inferencia y las dependencias tienen sus propios terminos.
- Idiomas: se declaran mas de 200 idiomas en el modelo base, pero no se detalla la calidad por idioma ni la lista concreta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Archivo de evaluaciones tecnicas: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guia original archivada: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Fichero GGUF: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q4_K_M.gguf
