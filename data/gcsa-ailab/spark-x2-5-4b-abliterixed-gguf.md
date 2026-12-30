# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF es una cuantizacion en formato GGUF del modelo Spark-X2.5-4B de XHToken, publicada por GCSA-AiLab como derivado comunitario no oficial. Se trata de una variante "abliterized" (con el comportamiento de rechazo experimentalmente atenuado) distribuida en tres precisiones: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB) y Q8_0 (4,075 GiB). El modelo base es un transformer denso de 4,112 millones de parametros en BF16, pensado para inferencia local en llama.cpp.

El modelo upstream resuelve el problema de disponer de un LLM generalista compacto, multilingue (mas de 200 idiomas) y con ventana de contexto nativa de hasta 1.048.576 tokens, ejecutable en hardware de consumo. Su arquitectura alterna 27 capas de atencion de ventana deslizante y 9 capas de atencion global completa, una cada tres capas, lo que reduce el coste computacional en documentos largos. Fue preentrenado con unos 20 billones de tokens y posteriormente ajustado mediante refuerzo y destilacion multi-profesor para razonamiento, programacion, seguimiento de instrucciones y uso de herramientas.

Su relevancia actual radica en la combinacion de contexto muy largo y tamano reducido, junto con la disponibilidad de pesos GGUF listos para llama.cpp, vLLM o endpoints compatibles con la API de OpenAI. No obstante, la adaptacion abliterizada altera las salvaguardas habituales, por lo que el propio autor recomienda uso en investigacion y entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 36 capas (27 de ventana deslizante + 9 de atencion global completa, una global cada tres capas) |
| Parametros totales | 4.112.079.360 (aprox. 4,11 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (segun especificacion upstream; el contexto usable depende del archivo, runtime y memoria) |
| Tipos de cuantizacion | Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | Mas de 200 segun el modelo upstream; no se detalla la lista en los metadatos del Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36 capas y aproximadamente 4,11 mil millones de parametros. La innovacion principal reside en la atencion hibrida: 27 capas emplean atencion de ventana deslizante y cada tres capas hay una capa de atencion global completa (9 en total). Este patron reduce el coste de atencion en documentos largos sin perder acceso global puntual, lo que hace viable operar con la ventana nativa de 1.048.576 tokens.

El entrenamiento del modelo upstream combina un preentrenamiento de aproximadamente 20 billones de tokens con refuerzo y destilacion de multiples profesores, orientados a razonamiento, codigo, seguimiento de instrucciones y uso de herramientas. Sobre esa base, GCSA-AiLab aplica una modificacion experimental de comportamiento de rechazo (linea "Abliterix v24 trial 3") y genera las tres cuantizaciones GGUF. No se dispone de detalle publico sobre la composicion del dataset, el algoritmo exacto de RLHF/DPO ni las tecnicas de decodificacion especulativa en esta variante.

## Capacidades

- Generacion de texto en mas de 200 idiomas segun el modelo upstream.
- Razonamiento, matematicas y generacion de codigo, reforzados mediante RL y destilacion.
- Seguimiento de instrucciones conversacionales (pipeline text-generation, tag conversational).
- Uso de herramientas y llamadas a funciones (tool use), segun la descripcion del modelo upstream.
- Procesamiento de documentos muy largos gracias al contexto nativo de 1.048.576 tokens.
- Compatible con endpoints de API (tag endpoints_compatible).
- Variante con comportamiento de rechazo atenuado (abliterix): no es una capacidad adicional, sino una modificacion experimental del comportamiento.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su contexto nativo de 1.048.576 tokens, evitando tecnicas de recuperacion fragmentada.
- Investigacion sobre desbloqueo de modelos y comportamiento de rechazo: la modificacion abliterix permite estudiar como se alteran las salvaguardas y las respuestas del modelo, en entornos controlados y con revision manual.
- Generacion de codigo asistida en local: el modelo sigue instrucciones de programacion y puede ejecutarse en llama.cpp o vLLM dentro de entornos de desarrollo sin enviar datos a la nube.
- Prototipado de asistentes conversacionales multilingues: al soportar mas de 200 idiomas, sirve para validar pipelines de chat en varios idiomas antes de pasar a modelos mayores.
- Evaluacion de pipelines de tool calling: el modelo base soporta uso de herramientas, lo que permite probar esquemas de function calling en un modelo de 4B con bajo coste de inferencia.
- Investigacion academica reproducible: los pesos GGUF en tres precisiones permiten comparar efectos de cuantizacion (Q4_K_M frente a Q6_K y Q8_0) sobre la calidad de salida con hardware modesto.
- Procesamiento batch de resumenes y extraccion de informacion: la ventana larga permite resumir lotes de articulos o notas legales en una sola llamada por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GiB con Q4_K_M, unos 3,5 GiB con Q6_K y unos 4,5 GiB con Q8_0, considerando el tamano del archivo mas overhead de contexto KV (el contexto de 1.048.576 tokens exige memoria adicional significativa no cuantificada en la model card).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para Q4_K_M; para Q8_0 se recomienda 6 GB o mas. En GPU profesional, A100/H100 permitirian contexto largo completo, si bien el modelo no requiere ese hardware por tamano.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM (o CPU con RAM equivalente via llama.cpp).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y LM Studio mediante GGUF, vLLM/TGI si se convierte a un formato compatible; tag endpoints_compatible en el Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF | 4,11 B (denso) | 1.048.576 tokens nativos | Apache-2.0 | GGUF publicado por GCSA-AiLab |
| XHToken/Spark-X2.5-4B (upstream) | 4,11 B (denso) | 1.048.576 tokens nativos | Apache-2.0 | Modelo base oficial en BF16 |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive | 4,11 B (denso) | 1.048.576 tokens nativos | Apache-2.0 | Coleccion completa de cuantizaciones |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer una comparacion cuantitativa frente a otros modelos de 4B.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: la filtracion de seguridad se ha reducido de forma significativa; el autor recomienda revisar rigurosamente las salidas.
- No apto para todos los publicos: las salidas pueden ser inapropiadas para entornos publicos, menores o aplicaciones con requisitos de seguridad elevados.
- Sin garantias de seguridad por defecto: el modelo no ha recibido optimizacion de seguridad rigurosa y GCSA-AiLab declina responsabilidad sobre sus consecuencias.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; el autor desaconseja el despliegue directo en produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision humana de las salidas.
- Alucinaciones: no hay datos publicados sobre tasas de alucinacion; como todo LLM de 4B, presenta riesgo de generar informacion erronea, especialmente en contextos muy largos.
- El contexto de 1.048.576 tokens es una especificacion upstream: el contexto usable depende del archivo elegido, el runtime y la memoria disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, pero el uso debe cumplir la legislacion aplicable y las condiciones del proyecto upstream.
- Derivado comunitario no oficial: no existe respaldo de XHToken sobre las modificaciones introducidas por GCSA-AiLab.
- Se desconocen capacidades reales de tool calling y calidad multilingue tras la cuantizacion y la modificacion abliterix.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Cuantizacion Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Cuantizacion Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Cuantizacion Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Coleccion anterior: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive
- Documentacion tecnica (ingles): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/technical-zh-CN.md
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/en.md
