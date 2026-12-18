# Convergent-ch/Hyperion-v0

## Resumen

Hyperion v0 es un modelo de la familia "Large Overview Model" (LOM) desarrollado por Convergent, un ajuste fino de Qwen3-4B-Instruct-2507 orientado a la extraccion de grafos de conocimiento y relaciones a partir de documentos. El modelo lee un texto por fragmentos y genera un "Data-Net": un grafo de entidades (personas, lugares, organizaciones, obras, fechas) con enlaces etiquetados y trazabilidad a las frases de origen. El resultado se empaqueta en un unico archivo HTML autocontenido con el grafo, un mapa mental, un resumen y funciones de busqueda y edicion.

La relevancia actual reside en su enfoque de procesamiento por fragmentos de 12 frases, que desacopla la longitud del documento del limite de contexto del modelo, y en su ajuste especifico sobre DocRED para extraccion de relaciones. Ademas, incluye un segundo modelo muy pequeno (Hyperion v0 Chart, 3,3 M de parametros, entrenado desde cero) que selecciona el tipo de grafico adecuado para una tabla. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) con ajuste LoRA |
| Parametros totales | 4B (modelo base); el modelo de graficos tiene 3,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el procesamiento es por fragmentos de 12 frases, independiente de la ventana) |
| Tipos de cuantizacion | Q8_0 (GGUF incluido); LoRA adaptada sobre base 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (hyperion-v0.gguf), safetensors (adapter y chart/model.safetensors) |

## Arquitectura y entrenamiento

Hyperion v0 se construye mediante un ajuste LoRA de rango 32 aplicado sobre Qwen3-4B-Instruct-2507 en cuantizacion de 4 bits, durante una epoca, con 2.685 documentos del conjunto DocRED (licencia MIT) que incluyen entidades y relaciones revisadas por personas. El entrenamiento cubre 1,92 millones de tokens y la funcion de perdida solo contabiliza la respuesta en formato JSON, con una evolucion de la perdida de validacion de 1,336 a 0,103.

El flujo de inferencia combina el modelo con un programa en Python (hyperion.py) que divide el texto en fragmentos de 12 frases, pide al modelo un grafo parcial en JSON por fragmento, fusiona entidades con el mismo nombre o alias, elimina enlaces duplicados y resume de forma jerarquica. El modelo de graficos (chart.py) es un modelo independiente de 3,3 millones de parametros entrenado desde cero, que selecciona el tipo de grafico para una tabla dada.

## Capacidades

- Extraccion de entidades y relaciones desde texto en ingles, con trazabilidad a las frases de origen de cada enlace.
- Generacion de grafos de conocimiento (Data-Net) en formato JSON estructurado.
- Resumen jerarquico por fragmentos para documentos largos.
- Generacion de mapas mentales y vistas HTML autocontenidas con busqueda y edicion.
- Seleccion de tipo de grafico para tablas mediante el modelo auxiliar Hyperion v0 Chart.
- Exportacion a PNG desde el visor HTML.
- Compatibilidad con Ollama mediante el Modelfile incluido.
- Soporte de salida JSON forzada (utilizada en las evaluaciones con temperatura 0).

## Casos de uso

- Analisis de articulos enciclopedicos: extraer entidades y relaciones de introducciones de Wikipedia en ingles y obtener un grafo navegable con citas a las frases originales, util para curaduria de conocimiento.
- Construccion de bases de conocimiento internas: procesar informes y notas en `.txt` o `.md` y consolidar entidades recurrentes en un unico Data-Net editable.
- Resumen de documentacion tecnica extensa: el troceado en fragmentos de 12 frases permite procesar documentos mas largos que la ventana de contexto sin truncamiento.
- Generacion de mapas mentales para presentaciones: el visor HTML agrupa los puntos en temas y dibuja un diseno conectado exportable a PNG.
- Visualizacion rapida de tablas CSV: el modelo Hyperion v0 Chart elige el tipo de grafico adecuado para una tabla dada con una instruccion en lenguaje natural.
- Auditoria de relaciones en corpus: cada enlace conserva las frases que lo respaldan, lo que facilita revision humana antes de confiar en una relacion extraida.
- Prototipado de pipelines de extraccion de informacion: integrable via Ollama y Python para experimentar con grafos de conocimiento sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre 60 documentos del conjunto de desarrollo de DocRED (no usado en entrenamiento), ambos modelos en Ollama a Q8_0 con temperatura 0 y salida JSON. El modelo base recibe ademas una descripcion del formato con un ejemplo; Hyperion no.

| Metrica | Hyperion v0 | Qwen3-4B-Instruct-2507 |
|---|---:|---:|
| Puntos, F1 | 0,733 | 0,478 |
| Enlaces (que dos puntos estan conectados), F1 | 0,438 | 0,130 |
| Hechos (puntos y relacion exacta), F1 | 0,410 | 0,018 |
| JSON valido | 60/60 | 60/60 |
| Segundos por documento (RTX 3060 Ti) | 5,6 | 11,9 |

Hyperion v0 Chart, 300 tablas generadas por fila, requiere que toda la especificacion del grafico sea correcta:

| Escenario | Tipo de grafico correcto | Todo correcto |
|---|---:|---:|
| Nombres de columna similares a los de entrenamiento | 300/300 | 293/300 |
| Nombres de columna nunca vistos en entrenamiento | 278/300 | 262/300 |

Estas cifras incluyen un paso que sustituye un nombre de columna mal escrito por el mas cercano real; sin ese paso, el modelo acierta completamente en 12 de 300 tablas con nombres nuevos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,6 GB y el GGUF incluido esta en Q8_0 sobre un modelo de 4B, por lo que la inferencia requiere aproximadamente el tamano del archivo mas overhead.
- GPU recomendadas: no se especifican; la evaluacion se realizo en una RTX 3060 Ti (8 GB).
- Cabe en GPU de consumo: si, segun la evaluacion en RTX 3060 Ti.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp por el formato GGUF, y carga del adaptador LoRA sobre Qwen3-4B-Instruct-2507 con transformers.
- Latencia y throughput: 5,6 segundos por documento en RTX 3060 Ti para Hyperion v0 frente a 11,9 segundos del modelo base en la misma configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 enlaces DocRED | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hyperion v0 | 4B | No disponible | 0,438 | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | 0,130 | Apache 2.0 | Hugging Face |
| Modelos de extraccion de relaciones genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es con su modelo base Qwen3-4B-Instruct-2507, sobre el que Hyperion mejora el F1 de enlaces de 0,130 a 0,438 y el F1 de hechos de 0,018 a 0,410 en DocRED, a costa de un ajuste especifico para esa tarea y dominio.

## Limitaciones y advertencias

- Omite hechos y en ocasiones inventa enlaces; se recomienda revisar la frase de origen de cada enlace antes de confiar en el.
- Entrenado sobre introducciones de articulos de Wikipedia en ingles; otros tipos de texto y otros idiomas no han sido medidos.
- Textos muy cortos pueden producir un grafo vacio.
- Dos nombres para la misma entidad solo se fusionan si el modelo detecta que pertenecen juntos.
- El modelo de graficos a menudo dibuja una sola columna cuando la tabla tiene varias columnas numericas.
- El paso de correccion de nombres de columna en el modelo de graficos enmascara parte de los errores; sin el, el acierto completo baja a 12 de 300 tablas con nombres nuevos.
- No debe usarse para decisiones medicas, legales, financieras o de seguridad.
- El soporte de documentos se limita a archivos `.txt` y `.md` en esta version.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Hyperion-v0
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conjunto de datos DocRED: https://github.com/thunlp/DocRED
- Convergent: https://convergent-web.vercel.app
