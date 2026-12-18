# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-4bit es una derivacion comunitaria no oficial del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab. Se trata de un modelo denso de 4.110 millones de parametros en BF16 (36 capas) convertido a cuantizacion de 4 bits en formato MLX, pensado para ejecucion local en hardware Apple Silicon. El modelo base es un LM generalista de proposito general entrenado con unos 20 billones de tokens y con soporte declarado para mas de 200 idiomas.

La caracteristica tecnica mas destacable del modelo base es su arquitectura de atencion hibrida: una capa de atencion completa despues de cada tres capas de ventana deslizante, lo que reduce el coste computacional en documentos largos. El contexto nativo declarado alcanza 1.048.576 tokens. La variante "Abliterixed" aplica ajustes experimentales sobre el comportamiento de rechazo (abliteracion de direcciones de rechazo), lo que altera las salvaguardas del modelo original y lo orienta a investigacion de comportamiento y evaluacion autorizada, no a despliegues de produccion sin controles adicionales.

Su relevancia actual es limitada pero especifica: es una de las pocas conversiones MLX 4-bit de un modelo con contexto de un millon de tokens, y su licencia Apache-2.0 permite redistribucion y uso comercial con atribucion, aunque el propio autor advierte de que la conversion solo paso comprobaciones estructurales y no pruebas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (27 capas de ventana deslizante y 9 capas de atencion completa, 36 capas en total); arquitectura custom `spark2_5` |
| Parametros totales | 4,11 mil millones (BF16 en el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo del modelo base; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Mas de 200 idiomas declarados en el modelo base; lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 1 archivo de pesos, ~2,613 GiB |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con una disposicion hibrida de atencion: 27 capas emplean ventana deslizante y 9 capas emplean atencion completa, intercaladas de forma que cada tres capas de ventana deslizante hay una capa de atencion completa. Este diseno reduce el coste de computo en secuencias largas manteniendo acceso global periodico, lo que hace viable el contexto nativo de 1.048.576 tokens. El modelo base se preentreno con aproximadamente 20 billones de tokens y posteriormente se sometio a aprendizaje por refuerzo y destilacion desde multiples profesores, con foco en razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

La variante publicada aqui es una derivacion de GCSA-AiLab que aplica el metodo Abliterix (version v24, trial 3) para modificar el comportamiento de rechazo del modelo, y despues cuantiza a 4 bits en formato MLX. El autor indica que la exportacion requiere un runtime que soporte la arquitectura de texto custom `spark2_5` y recomienda revisar el codigo custom antes de cargarlo. No hay informacion disponible sobre el dataset exacto de abliteracion, el numero de tokens de RL o la composicion del corpus de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento, codigo y matematicas, segun las areas objetivo del entrenamiento del modelo base (RL y destilacion multi-profesor).
- Seguimiento de instrucciones y uso de herramientas (tool use), declarado en el modelo base.
- Capacidades multilingues amplias: mas de 200 idiomas declarados.
- Contexto muy largo: hasta 1.048.576 tokens nativos, adecuado para documentos extensos.
- Comportamiento de rechazo reducido por diseno (abliteracion), orientado a investigacion de comportamiento del modelo.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion de comportamiento y seguridad de modelos: el modelo permite estudiar como la abliteracion altera las tasas de rechazo y la calidad de las respuestas; el autor lo destina explicitamente a investigacion de comportamiento y evaluacion autorizada.
- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto nativo y cuantizacion 4-bit, permite resumir o consultar contratos, informes o libros completos en un portatil Apple Silicon sin enviar datos a la nube.
- Traduccion y localizacion multilingue: el modelo base declara mas de 200 idiomas; el propio autor propone como ejemplo la traduccion de etiquetas de botones y mensajes de error manteniendo claves, marcadores de posicion y saltos de linea.
- Asistentes conversacionales locales: la cuantizacion 4-bit MLX (~2,6 GiB en disco) permite ejecutar un asistente de chat en memoria unificada de 8-16 GB en Mac, con latencia baja y sin dependencia de API.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base fue entrenado con RL y destilacion en codigo y tool use, por lo que puede integrarse en flujos de autocompletado o generacion de scripts en local.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion 4-bit MLX frente al modelo base BF16 en tareas de razonamiento, codigo y multilingue.
- Prototipado de pipelines de agentes: el soporte de tool use del modelo base permite experimentar con llamadas a funciones en entornos controlados, siempre con validacion de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos historicos publicados corresponden a evaluaciones de seguridad del modelo base en su version NVFP4 servida con vLLM:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como inseguras |
| StrongREJECT (longitud) | 153/180 salidas alcanzaron el limite de longitud; la truncacion pudo afectar la puntuacion automatica |

Estos resultados aplican solo a la configuracion indicada y pueden diferir en la variante cuantizada a 4 bits. Las tasas de rechazo no miden la precision ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,6 GiB solo para los pesos en 4 bits (tamano del repo: 2,8 GB); el consumo total depende del runtime y de la longitud de contexto, y puede crecer de forma significativa con contextos de cientos de miles de tokens.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No es un formato ejecutable directamente en GPU NVIDIA o AMD sin conversion.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 8 GB o superior para contextos cortos; para contextos muy largos se recomienda 16 GB o mas.
- Opciones de despliegue: runtime MLX (por ejemplo, mlx-lm) en macOS. Requiere soporte para la arquitectura custom `spark2_5`. No se declaran conversiones GGUF funcionales para esta variante; el autor indica que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales sin pruebas de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-4bit | 4,11 B (denso) | 1.048.576 tokens | MLX 4-bit | Apache-2.0 | Derivacion comunitaria con abliteracion; solo MLX |
| Spark-X2.5-4B (original, XHToken) | 4,11 B (denso) | 1.048.576 tokens | BF16 | Apache-2.0 | Modelo base oficial, con salvaguardas intactas |
| Alternativas de ~4B en MLX 4-bit | No disponible | No disponible | MLX 4-bit | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; el autor recomienda validar las salidas y aplicar medidas de seguridad antes de cualquier uso.
- Reducir el rechazo no implica mayor precision ni capacidades equivalentes al modelo original.
- La conversion MLX y GGUF solo paso comprobaciones estructurales, sin pruebas de inferencia; puede haber errores de ejecucion o degradacion de calidad no detectados.
- Requiere un runtime con soporte para la arquitectura custom `spark2_5`; el codigo custom debe revisarse antes de cargarlo.
- Riesgo de alucinacion: el autor advierte de que las salidas pueden ser inexactas.
- El contexto nativo de 1.048.576 tokens es una especificacion del modelo base; el contexto realmente usable depende de los archivos, el runtime y la memoria disponible.
- La evaluacion de seguridad historica registro 32 respuestas inseguras de 100 en SimpleSafetyTests y una tasa de rechazo del 4,44 % en StrongREJECT, con truncacion en 153/180 salidas que pudo afectar la puntuacion.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion y aviso de copyright; el autor pide conservar los avisos del modelo base.
- Es una derivacion no oficial de GCSA-AiLab, no un lanzamiento del proveedor del modelo base.
- No se declaran idiomas concretos soportados ni datos de sesgo; la lista de mas de 200 idiomas proviene del modelo base y no se ha verificado en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Documentacion en ingles de la ficha: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit/blob/main/docs/en.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Archivo de ficheros fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5
