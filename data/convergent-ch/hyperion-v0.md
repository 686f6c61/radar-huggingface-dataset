# Convergent-ch/Hyperion-v0

## Resumen

Hyperion v0 es un modelo de tipo Large Overview Model (LOM) desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Deriva de un ajuste fino mediante LoRA (rango 32) sobre el modelo Qwen3-4B-Instruct-2507 de Alibaba Cloud, y su propósito es transformar documentos de texto en una vision general estructurada: extrae entidades y relaciones, las une en un grafo de conocimiento denominado Data-Net y genera un resumen, un mapa mental y una visualización interactiva en un único fichero HTML autocontenido. El repositorio incluye además Hyperion v0 Chart, un modelo minúsculo de 3,3 millones de parámetros entrenado desde cero para elegir el gráfico adecuado a partir de una tabla.

Con 4.000 millones de parámetros totales y distribuido en formato GGUF Q8_0 junto con el adaptador LoRA original y los scripts de inferencia, el modelo está orientado a la ejecución local mediante Ollama y llama.cpp. Se entrenó con 2.685 documentos del conjunto DocRED (1,92 millones de tokens) con el objetivo de extracción de relaciones documental. Por su enfoque, resulta relevante para desarrolladores que necesiten procesar corpus largos en local y convertirlos en mapas de conocimiento navegables sin depender de servicios en la nube ni de modelos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507, ajustado con LoRA de rango 32) mas un modelo auxiliar de 3,3 M de parametros para graficos |
| Parametros totales | 4.000 millones aproximados (base Qwen3-4B); el componente Chart tiene 3,3 millones |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la documentacion; el procesamiento se segmenta en trozos de 12 frases para no depender de la ventana de contexto |
| Tipos de cuantizacion | Q8_0 en el GGUF publicado; el adaptador LoRA y el modelo Chart se distribuyen en safetensors |
| Idiomas soportados | Ingles (único idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`hyperion-v0.gguf`) mas adaptador LoRA y `chart/model.safetensors` |

## Arquitectura y entrenamiento

El componente principal es un ajuste fino con LoRA de rango 32 aplicado sobre Qwen3-4B-Instruct-2507 cuantizado en 4 bits, entrenado durante una sola época sobre 2.685 documentos del corpus DocRED (licencia MIT) con entidades y relaciones revisadas por personas, lo que suma 1,92 millones de tokens. La función de pérdida se calcula únicamente sobre la respuesta JSON, y la pérdida de validación pasó de 1,336 a 0,103. El resultado se fusiona y se exporta en GGUF Q8_0.

Las innovaciones son de flujo de trabajo más que de arquitectura: el documento se trocea en segmentos de 12 frases para no quedar limitado por la ventana de contexto; el modelo escribe para cada segmento una red reducida en JSON con puntos tipados, nombres alternativos y enlaces etiquetados con los números de frase que los sustentan; los puntos se fusionan por coincidencia de nombre y los enlaces duplicados se eliminan; y los resúmenes por segmento se resumen a su vez sucesivamente. El modelo Hyperion v0 Chart, de 3,3 millones de parámetros entrenado desde cero, selecciona la especificación de gráfico a partir de tablas.

## Capacidades

- Extracción de entidades y relaciones en formato JSON estructurado (puntos con tipo y alias, enlaces con relación y frases de respaldo).
- Construcción de grafos de conocimiento (Data-Net) a partir de texto libre.
- Resumen jerárquico de documentos largos mediante segmentación y resumen recursivo.
- Generación de mapas mentales y visualizaciones interactivas en un HTML autocontenido con búsqueda, edición y exportación a PNG.
- Selección de gráficos a partir de tablas mediante el modelo auxiliar Chart, con 3,3 millones de parámetros.
- Manejo de documentos `.txt` y `.md`; el procesamiento no depende de la ventana de contexto.
- Salida JSON válida en 60/60 documentos de la evaluación según el autor.
- No se documentan capacidades de visión, audio, tool calling ni agentes multietapa.

## Casos de uso

- Análisis de documentación técnica: poblar el modelo con manuales `.md` y obtener un Data-Net navegable que enlaza componentes, dependencias y frases fuente para revisión de ingeniería.
- Revisión de informes internos: procesar informes en `.txt` y generar resúmenes jerárquicos con enlaces que apuntan a la frase de origen, útil para auditorías.
- Prototipos de bases de conocimiento locales: ejecutar el modelo en Ollama para construir grafos de entidades sobre corpus privados sin salida de datos fuera de la máquina.
- Explotación de tablas y métricas: usar Hyperion v0 Chart para elegir el tipo de gráfico adecuado a hojas de cálculo en un script de informes.
- Investigación sobre extracción de relaciones: servir como línea base ajustada sobre DocRED para comparar variantes de prompting o de segmentación.
- Generación de vistas interactivas para equipos: exportar el HTML resultante como artefacto compartible con búsqueda y edición integradas.
- Enriquecimiento de documentación de producto: unir artículos o notas y fusionar entidades coincidentes para construir mapas de conceptos navegables.

## Benchmarks y rendimiento

Evaluación descrita por el autor sobre 60 documentos del conjunto de desarrollo de DocRED no vistos en entrenamiento, ambos modelos en Ollama con Q8_0, temperatura 0 y salida JSON. El modelo base recibe además una descripción del formato con ejemplo; Hyperion no.

| Metrica | Hyperion v0 | Qwen3-4B-Instruct-2507 |
|---|---:|---:|
| Puntos, F1 | 0,733 | 0,478 |
| Enlaces (que dos puntos están conectados), F1 | 0,438 | 0,130 |
| Hechos (puntos y relación exacta), F1 | 0,410 | 0,018 |
| JSON válido | 60/60 | 60/60 |
| Segundos por documento (RTX 3060 Ti) | 5,6 | 11,9 |

Hyperion v0 Chart, con 300 tablas generadas por fila y evaluación de la especificación completa:

| Escenario | Tipo de gráfico correcto | Todo correcto |
|---|---:|---:|
| Nombres de columna similares a los del entrenamiento | 300/300 | 293/300 |
| Nombres de columna nunca vistos en entrenamiento | 278/300 | 262/300 |

La puntuación de hechos es estricta: exige coincidencia literal con la redacción de las relaciones de DocRED. Los resultados incluyen un paso que corrige nombres de columna mal escritos; sin ese paso, el modelo acierta completamente en 12 de 300 tablas con nombres nuevos.

## Requisitos de hardware

- Inferencia en GGUF Q8_0: el repositorio ocupa 4,6 GB, lo que orienta a un consumo de memoria en el rango de los 4 a 6 GB según overhead del motor; no se publica una cifra de VRAM medida.
- GPU recomendadas: el autor reporta 5,6 s por documento en una RTX 3060 Ti, lo que indica que el modelo cabe en GPU de gama media con 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (según la cuantización y el contexto configurado).
- Opciones de despliegue: Ollama (incluye `Modelfile`), llama.cpp y GGUF en general; los scripts `hyperion.py` y `chart.py` requieren Python 3.10+, y los gráficos necesitan `torch` y `safetensors`.
- Latencia y throughput: 5,6 s por documento con RTX 3060 Ti en Q8_0 y temperatura 0; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Extraccion de relaciones (DocRED F1 enlaces) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Hyperion v0 | 4B (Qwen3-4B-Instruct-2507) | No disponible | 0,438 | Apache 2.0 | GGUF, LoRA, scripts en HF |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | 0,130 | Apache 2.0 | Base original en HF |
| Modelos RE academicos (p. ej. REBEL, GLiNER o similares) | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base de Alibaba es el único comparable directo presente en la información disponible; el resto de alternativas de extracción de relaciones no cuenta con datos verificables en este documento.

## Limitaciones y advertencias

- Pierde hechos e inventa enlaces ocasionalmente; el autor recomienda verificar la frase fuente de cada enlace antes de confiar en él.
- Entrenado con introducciones de artículos de Wikipedia en inglés; no se han medido otros tipos de texto ni otros idiomas.
- Los textos muy cortos pueden producir una red vacía.
- Dos nombres para la misma entidad se fusionan solo si el modelo detecta la equivalencia.
- El modelo de gráficos acierta solo una columna cuando la tabla contiene varias columnas numéricas.
- La licencia Apache 2.0 permite uso comercial, pero el autor prohíbe expresamente su uso en decisiones médicas, legales, financieras o de seguridad.
- El alcance del recuento de parámetros no está verificado; el tamaño de pesos y la VRAM no deben inferirse de ese dato.
- El repositorio tiene 474 descargas y 0 likes, lo que refleja una exposición todavía mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Hyperion-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Datos de entrenamiento DocRED: https://github.com/thunlp/DocRED
- Página del modelo en Convergent: https://convergent-web.vercel.app/models/hyperion-v0
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Ejecución local: https://convergent-web.vercel.app/run-locally
- Listado de modelos: https://convergent-web.vercel.app/models
