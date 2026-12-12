# captgouda24/dun-reader-models

## Resumen

Dun reference book readers es un par de modelos vision-language de pequeno tamano (673 millones de parametros en total, segun los pesos safetensors del repositorio) ajustados para leer las listas de empresas de *The Mercantile Agency Reference Book* de R. G. Dun & Co., publicado entre los anos 1900 y 1920. El repositorio lo mantiene el usuario de Hugging Face captgouda24 y contiene dos lectores independientes: `dun-glm`, derivado de GLM-OCR (0,9B, licencia MIT), y `dun-ovis`, derivado de OvisOCR3 (0,8B, construido sobre Qwen3.5-0.8B, licencia Apache-2.0). Ambos se usan conjuntamente: cada uno procesa el mismo recorte de pagina y las dos lecturas se fusionan, aprovechando que sus errores tienden a caer en lineas distintas.

El modelo resuelve un problema muy concreto de digitalizacion de patrimonio documental: convertir recortes de escaneos historicos en lineas estructuradas con campos separados por barras verticales (simbolo de margen, nombre de la firma, linea de comercio, codigo de capital, codigo de credito y nota). No es un OCR generico ni un modelo de proposito general: es una herramienta de dominio especifico para directorios mercantiles estadounidenses de principios del siglo XX.

Es relevante ahora porque demuestra un patron util para proyectos de humanidades digitales: fine-tuning completo de modelos OCR pequenos sobre etiquetas asistidas por un LLM grande (Claude Opus), con iteraciones rapidas (15 minutos de entrenamiento en una RTX 4090 para la version 2) y una tasa de acierto en fila completa cercana al 98% en tareas no vistas. El contexto y la arquitectura exacta de los modelos base no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en los modelos base GLM-OCR y OvisOCR3 (arquitectura interna no detallada) |
| Parametros totales | 673.285.632 (suma de los pesos safetensors del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 8192` en vLLM) |
| Tipos de cuantizacion | GGUF incluido en el repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | other (MIT y Apache-2.0 combinadas: MIT para el derivado de GLM-OCR, Apache-2.0 para el derivado de OvisOCR3) |
| Formato de pesos | safetensors y GGUF (con `.mmproj.gguf` para cada lector) |

## Arquitectura y entrenamiento

El repositorio contiene dos lectores independientes, cada uno un fine-tune completo (sin adaptadores LoRA) de un modelo vision-language OCR ya publicado: GLM-OCR de zai-org (0,9B) y OvisOCR3 de ATH-MaaS (0,8B, a su vez basado en Qwen3.5-0.8B). El entrenamiento se realizo con el script propio del proyecto `ft_train.py`, con batch size 1 y acumulacion de gradientes en bf16, sobre pares de (imagen de recorte, lineas de texto esperadas). La entrada es un recorte de aproximadamente 700x1700 pixeles (un tercio de una de las cinco columnas de la pagina) con el prompt `Text Recognition:`; la salida es una linea por entrada impresa con campos separados por `|`.

El proceso tuvo tres versiones. La version 1 se entreno con 1.294 recortes que contenian 63.383 lineas de firmas, procedentes de 25 tareas de las ediciones de enero de 1905 y enero de 1910 transcritas por colaboradores con Claude Opus, durante tres epocas y unas dos horas por lector en una GPU. La version 2 anadio seis tareas de 1920 etiquetadas por Claude Opus (dos se reservaron para evaluacion) y entreno tres epocas mas desde los pesos de la version 1 con learning rate 1e-5, en 15 minutos sobre una RTX 4090 alquilada; la edicion de 1913 se midio y no requirio entrenamiento. La version 3 corrigio las etiquetas de los simbolos de margen de 1920 (un caracter acordado por marca) y reentreno ambos lectores desde la version 1. No se menciona RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Reconocimiento optico de texto especializado en listas de firmas de directorios mercantiles historicos (1900-1920), con salida estructurada por campos.
- Distincion entre lineas de encabezado de ciudad (`T|`), lineas de firma (`F|`) y lineas de estado (`S|`, no fiables).
- Extraccion de codigos de rating propios de la obra: capital (`AA, A+, A, B+, B, C+, C, D+, D, E, F, G, H, J, K, L, M`) y credito (`A1, 1, 1½, 2, 2½, 3, 3½, 4`), con posibilidad de ausencia.
- Lectura de simbolos de margen con un caracter acordado por marca.
- Procesamiento de recortes de columna de aproximadamente 700x1700 pixeles a resolucion completa del escaneo.
- Fusion de dos lecturas independientes para reducir errores (cada lector comete fallos en lineas distintas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking, vision adicional o audio no disponibles; la unica modalidad documentada es imagen a texto.

## Casos de uso

- Digitalizacion de directorios mercantiles historicos: el par de lectores convierte recortes de columna de los escaneos de R. G. Dun & Co. en lineas estructuradas con nombre, oficio, capital y credito, listas para cargar en una base de datos relacional. Es adecuado porque la salida ya viene separada por campos y la fusion de dos lectores eleva la precision en fila completa por encima del 98% en tareas no vistas.
- Investigacion economica e historia de empresas: extraer series de ratings de credito y capital por firma y ciudad entre 1905 y 1920 para analizar la evolucion de la solvencia del comercio local. El modelo proporciona los codigos de rating tal como aparecen impresos, sin normalizacion posterior.
- Construccion de corpus para NLP historico: generar transcripciones alineadas con las imagenes para entrenar o evaluar modelos de extraccion de entidades en texto de principios del siglo XX.
- Verificacion cruzada de transcripciones humanas: usar las dos lecturas fusionadas como segunda opinion sobre transcripciones de colaboradores, ya que el propio autor documenta que las referencias no estan exentas de error.
- Pipeline de catalogacion en bibliotecas y archivos: procesar lotes de escaneos de la obra y derivar la ciudad y el estado mediante reglas posteriores a partir de los encabezados, reduciendo el trabajo manual de indizacion.
- Prototipado de OCR de dominio especifico: servir de plantilla para fine-tunear lectores similares sobre otras publicaciones seriadas historicas con estructura tabular, dado el bajo coste de entrenamiento documentado (15 minutos en una RTX 4090 para una iteracion).
- Despliegue en hardware modesto: al caber los tres modelos (los dos lectores mas el GLM-OCR original para encabezados) en una tarjeta de 16 GB con vLLM, permite montar el servicio en una estacion de trabajo con GPU de consumo.

## Benchmarks y rendimiento

Precision medida como porcentaje de filas en que nombre de firma, codigo de capital y codigo de credito coinciden todos con la transcripcion de referencia, en tareas nunca entrenadas y con las dos lecturas fusionadas (datos del 10 de diciembre de 2026):

| Tarea reservada | Version 3 |
|---|---|
| Enero 1920, dos tareas | 98,2% y 98,6% (simbolos de margen 99,3% y 99,5%) |
| Enero 1913, dos tareas | 99,0% y 98,1% |
| Enero 1910, una tarea | 98,0% |
| Enero 1905, una tarea | 98,9% |

Comprobacion posterior de la salida completa del pipeline contra los escaneos (657 filas, 12 de diciembre de 2026): codigo de capital erroneo en el 0,3% de las filas, codigo de credito en el 0,5%, oficio en el 0,9% y nombre de firma en el 1,6%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los tres modelos (dun-glm, dun-ovis y GLM-OCR original) caben juntos en una tarjeta de 16 GB, segun la model card.
- GPU recomendadas: RTX 4090 (usada para el reentrenamiento de la version 2), tarjetas de 16 GB o mas para servir el conjunto completo; A100 y H100 no estan mencionadas pero son compatibles por capacidad.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores.
- Opciones de despliegue: vLLM (ejemplo documentado con `vllm serve`, `--max-model-len 8192` y `--limit-mm-per-prompt '{"video": 0}'`), llama.cpp mediante los ficheros GGUF y `.mmproj.gguf` incluidos. TGI y Ollama no estan mencionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dun-glm (este repositorio) | ~0,9B (base GLM-OCR) | no disponible | 98,0-99,0% de filas completas en tareas reservadas | MIT | Hugging Face, safetensors y GGUF |
| dun-ovis (este repositorio) | ~0,8B (base OvisOCR3) | no disponible | mismo rango, fusionado con dun-glm | Apache-2.0 | Hugging Face, safetensors y GGUF |
| GLM-OCR (modelo base) | 0,9B | no disponible | no disponible | MIT | Hugging Face (zai-org/GLM-OCR) |
| OvisOCR3 (modelo base) | 0,8B | no disponible | no disponible | Apache-2.0 | Hugging Face (ATH-MaaS/OvisOCR3) |

No se dispone de datos de benchmarks comparables de los modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- Encabezados de ciudad inventados: cuando un encabezado a todo lo ancho se corta en cinco franjas, el lector Ovis tiende a completar una linea de ciudad con nombre, condado, cuadricula y poblacion inventados (por ejemplo, `T|SILICON VALLEY|San Francisco|4 H|238910||`). La causa esta en las etiquetas de entrenamiento; el pipeline de reglas lo detecta, pero un lector usado en solitario no.
- Bucles: el lector GLM ocasionalmente repite una linea o un campo hasta agotar su limite de tokens, sobre todo en paginas que no son listas de firmas (mapas, tablas).
- Paginas ajenas a las listas de firmas (directorios bancarios, mapas estatales, leyes de cobro) suelen no producir lineas de firma, pero algunas lineas sueltas se escriben como firmas.
- Las lineas de estado (`S|`) escritas por los lectores no son fiables y deben ignorarse; el estado figura en el encabezado de la pagina.
- Cobertura de ediciones limitada: entrenados con 1905, 1910 y 1920 y medidos en 1913; otras ediciones deben medirse antes de usarse y, si quedan por debajo del 98% de filas completas y el 99% de codigos de rating, requieren fine-tuning con unas pocas tareas etiquetadas.
- Las referencias de evaluacion son transcripciones de Claude o de colaboradores, que no estan exentas de error, por lo que las cifras de precision son relativas a esas referencias.
- Riesgo de alucinacion en campos concretos (nombres de ciudad, codigos) en recortes ambiguos o parciales.
- Idioma: solo ingles; los documentos fuente estan en ingles.
- Licencia combinada MIT y Apache-2.0 segun el lector; la model card la declara como "other" con nombre `mit-and-apache-2.0`, por lo que conviene revisar los terminos de cada modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/captgouda24/dun-reader-models
- Dataset de datos leidos: https://huggingface.co/datasets/captgouda24/r-g-dun
- Modelo base GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
- Modelo base OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Modelo base de OvisOCR3 (Qwen3.5-0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
