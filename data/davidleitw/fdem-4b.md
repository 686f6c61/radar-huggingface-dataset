# davidleitw/fdem-4b

## Resumen

fdem-4b es un modelo de extraccion de informacion estructurada desarrollado por davidleitw, obtenido mediante fine-tuning de Qwen/Qwen3.5-4B. Su tarea concreta es rellenar una lista de campos definidos por el usuario a partir de un unico documento, que puede entregarse como texto, imagen de pagina o una pagina de PDF. El modelo devuelve un valor tipado por campo (texto, numero, fecha, hora, duracion, listas y tablas) y esta entrenado para responder `null` con una razon explicita cuando el documento no declara el dato, priorizando la abstención frente a la invencion.

El modelo tiene 4.659.865.088 parametros en pesos bf16 (9,3 GB de repositorio) y mantiene la torre de vision de su base, por lo que procesa tanto texto como imagenes de pagina. Se distribuye bajo licencia Apache 2.0 y con adaptadores de despliegue en varios formatos: FP8 para vLLM, GGUF para llama.cpp/Ollama/LM Studio y cuantizaciones MLX de 4 y 8 bits para Apple Silicon. El autor publica tambien una variante de mayor tamano, fdem-9b.

Su relevancia practica esta en el diseno orientado a produccion: un contrato de tipos estricto, spans, niveles de confianza y razones de nulidad en cada respuesta, junto con una version de prompt fija (`general-v8-en`) que el paquete Python `fdem-extract` construye por el usuario. Los resultados publicados en su propio benchmark muestran una tasa de error y de relleno indebido de campos vacios inferior a la de modelos comparables de la misma clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; detalles internos de la base no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); FP8 (variante para vLLM); GGUF (llama.cpp, Ollama, LM Studio); MLX 4-bit y MLX 8-bit |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); variantes FP8, GGUF y MLX |

## Arquitectura y entrenamiento

fdem-4b es un fine-tune completo de Qwen/Qwen3.5-4B fusionado en pesos bf16. Hereda la arquitectura multimodal de la base, capaz de recibir texto e imagenes de pagina, y anade un comportamiento especializado de extraccion guiada por esquema: el prompt se organiza con los campos primero y el documento despues, en la version `general-v8-en`, e incluye un contrato de tipos que obliga a que cada valor se emita en la forma estandar de su tipo (por ejemplo, fechas en formato ISO y numeros sin simbolos de moneda).

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor documenta el esquema de evaluacion en un benchmark propio con conjuntos en ingles, chino (DRCD) y japones (JaWildText), ademas de un conjunto de uso real, y describe que las respuestas rellenadas que no coincidian con la respuesta esperada ni con alternativas listadas fueron evaluadas por revisores a ciegas respecto del modelo de origen. El repositorio incluye un fichero `fdem.json` que declara la version de prompt y el contrato de tipos, leido por el paquete `fdem`.

## Capacidades

- Extraccion de campos tipados desde texto, imagen de pagina o una pagina de PDF: texto, numeros, fechas, horas, duraciones, listas y tablas.
- Abtencion calibrada: devuelve `null` con una razon (`null_reasons`, por ejemplo `not_stated`) cuando el documento no declara el campo.
- Contrato de tipos: normaliza cada valor a la forma estandar de su tipo.
- Trazabilidad por respuesta: incluye `spans`, `confidence` y comprobaciones (`checks`) para auditar cada extraccion.
- Procesamiento multimodal: lectura de documentos escaneados o fotografias de recibos y facturas mediante la torre de vision heredada.
- Soporte multilingue en ingles, chino y japones, con conjuntos de evaluacion especificos para cada uno.
- Integracion con vLLM (version 0.33.0) y con Transformers mediante el paquete `fdem-extract`, que expone una API `/v1/extract`.
- No se documenta soporte de tool calling generico, modo thinking ni razonamiento multi-paso; el modelo esta especializado en extraccion de un unico documento.

## Casos de uso

- Digitalizacion de facturas: enviar el texto o la imagen de la factura con un esquema de campos (numero, fecha, total, vencimiento) y obtener valores tipados; el modelo devuelve `null` con razon cuando el vencimiento no aparece, lo que evita introducir datos falsos en el ERP.
- Procesamiento de recibos y tickets: extraccion de importes, fechas y lineas de detalle desde fotografias, con spans que permiten resaltar en la interfaz el fragmento exacto del que procede cada valor.
- Tramitacion de formularios y declaraciones: rellenar campos estructurados desde documentos administrativos, usando `confidence` para derivar a revision humana los campos de baja confianza.
- Analisis de contratos y escrituras: extraer partes, fechas y clausulas concretas de una pagina, con la garantia de que los campos no mencionados quedan vacios en lugar de inventados.
- Extraccion desde paginas web y avisos: convertir contenido no estructurado en registros tipados para pipelines de datos, aprovechando la salida en JSON con comprobaciones.
- Automatizacion de back office financiero: lectura de extractos y notificaciones para poblar sistemas contables, con despliegue en vLLM y throughput medido de 11,4 documentos por segundo con 32 peticiones en vuelo en una RTX 5090.
- Enriquecimiento documental en lote: uso del formato GGUF o MLX para ejecutar la extraccion en estaciones de trabajo sin GPU dedicada, aceptando el coste de rendimiento de la cuantizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en el fdem benchmark. Right, Wrong y Blank cuentan solo los campos que el documento declara; "Filled empty fields" cuenta campos que el documento deja vacios y el modelo relleno igualmente.

| Conjunto | Right | Wrong | Blank | Filled empty fields | Documentos totalmente correctos |
|---|---|---|---|---|---|
| Held-back, ingles (343 documentos) | 2.899 | 30 | 28 | 7 / 218 | 297 / 343 |
| Held-back, chino DRCD (270 pasajes) | 890 | 31 | 27 | - | 221 / 270 |
| Held-back, japones JaWildText (320 recibos) | 1.048 | 23 | 6 | 8 / 156 | 285 / 320 |
| Uso real (198 documentos) | 1.570 | 121 | 66 | 21 / 389 | 87 / 198 |

Comparativa de errores por cada 100 campos en los documentos held-back en ingles: 1,17 para fdem-4b (respuestas erroneas mas rellenos de campos vacios), frente a 1,54 de NuExtract3, 1,67 de Qwen3.5-9B sin entrenar y 2,74 de Qwen3.5-4B sin entrenar. En recibos japoneses, fdem-4b comete menos respuestas erroneas que fdem-9b (23 frente a 49). Los modelos abiertos de clase 9B o inferior probados rellenan entre 19 y 119 campos vacios en ingles, 38 y 107 en japones y 67 y 92 en el conjunto de uso real.

Rendimiento: en una RTX 5090 con vLLM 0.33.0, sobre 200 documentos enviados como texto con su propia lista de campos, mediana de 0,345 s por documento en peticiones secuenciales y 11,4 documentos por segundo con 32 peticiones en vuelo. Los demas formatos tienen sus propias puntuaciones medidas, publicadas en el repositorio.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan 9,3 GB, por lo que la inferencia en bf16 requiere aproximadamente 10-12 GB de VRAM incluyendo cache y overhead; la variante FP8 reduce el requisito a unos 5-6 GB.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 5090 para despliegue con vLLM en bf16 o FP8. La variante GGUF permite ejecucion en CPU y GPU consumer con cuantizaciones reducidas.
- GPU consumer: cabe en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, RTX 5090); en FP8 o GGUF cabe en tarjetas de 8 GB.
- Apple Silicon: variantes MLX 4-bit y MLX 8-bit publicadas para Mac.
- Despliegue: vLLM 0.33.0 en Linux con GPU NVIDIA (script `examples/serve_vllm.sh`, API en el puerto 8000 y vLLM en el 8091), Transformers mediante `Extractor.transformers`, llama.cpp, Ollama y LM Studio a traves del formato GGUF.
- Latencia y throughput: mediana de 0,345 s por documento en secuencial y 11,4 documentos/s con 32 peticiones concurrentes en una RTX 5090 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Errores por 100 campos (held-back ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdem-4b | 4,66B | no disponible | 1,17 | Apache 2.0 | HF, FP8, GGUF, MLX |
| NuExtract3 | no disponible | no disponible | 1,54 | no disponible | HF |
| Qwen3.5-4B (sin entrenar) | 4B | no disponible | 2,74 | no disponible | HF |
| Qwen3.5-9B (sin entrenar) | 9B | no disponible | 1,67 | no disponible | HF |
| fdem-9b | no disponible | no disponible | no disponible | no disponible | HF |

La metrica de errores agrega respuestas erroneas y rellenos de campos vacios por cada 100 campos declarados por el documento. En recibos japoneses, fdem-4b registra 23 respuestas erroneas frente a 49 de fdem-9b. LFM2 1.2B Extract rellena solo 5 campos vacios en ese conjunto, pero deja en blanco 1.061 de los 1.077 campos declarados.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion de un unico documento; el razonamiento multi-pagina sobre un PDF completo queda fuera de alcance segun el autor.
- Fuera de alcance declarado: decisiones sobre personas sin revision humana (credito, contratacion, prestaciones) e identificacion de personas en documentos.
- Riesgo de alucinacion no eliminado: en el conjunto de uso real rellena 21 de 389 campos vacios y comete 121 respuestas erroneas, por lo que los campos criticos deben verificarse con `spans`, `null_reasons` y `confidence`.
- Cobertura linguistica limitada a ingles, chino y japones; no se documenta soporte de castellano.
- El prompt debe construirse con la version `general-v8-en`; usar el modelo con prompts propios puede degradar la calidad y romper el contrato de tipos.
- No se han publicado datos sobre sesgos, numero de tokens de entrenamiento ni composicion del dataset, lo que dificulta evaluar riesgos sistematicos.
- Las puntuaciones proceden de un benchmark mantenido por el propio autor; conviene validarlas en el dominio concreto antes de desplegar.
- Las variantes cuantizadas (FP8, GGUF, MLX) tienen puntuaciones propias y distintas de las del modelo bf16; no deben asumirse equivalentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidleitw/fdem-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante FP8: https://huggingface.co/davidleitw/fdem-4b-FP8
- Variante GGUF: https://huggingface.co/davidleitw/fdem-4b-GGUF
- Variante MLX 4-bit: https://huggingface.co/davidleitw/fdem-4b-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/davidleitw/fdem-4b-MLX-8bit
- Variante de mayor tamano: https://huggingface.co/davidleitw/fdem-9b
- Repositorio GitHub: https://github.com/davidleitw/fdem
- Benchmark: https://huggingface.co/datasets/davidleitw/fdem-benchmark
- Referencia de API: https://github.com/davidleitw/fdem/blob/master/docs/api.md
- Recetario: https://github.com/davidleitw/fdem/blob/master/docs/cookbook.md
- Resultados detallados: https://github.com/davidleitw/fdem/blob/master/docs/results.md
