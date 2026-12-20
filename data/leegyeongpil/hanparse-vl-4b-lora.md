# LeeGyeongPil/hanparse-vl-4b-lora

## Resumen

hanparse-vl-4b-lora es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen/Qwen3.5-4B, desarrollado por LeeGyeongPil, especializado en extraccion de estructura de documentos coreanos. El modelo recibe la imagen de una pagina de documento y genera texto estructurado en Markdown con tablas HTML (incluyendo celdas combinadas como `rowspan`/`colspan`), orden de lectura correcto en documentos a dos y tres columnas, graficos representados como `<figure>` con tabla de valores, y descripciones breves en `<desc>`.

Su relevancia radica en que resuelve un problema concreto y mal cubierto por los modelos generalistas: la conversion fiable de documentos administrativos coreanos (HWP/HWPX, PDF, actas parlamentarias a doble columna) a texto estructurado. El adaptador tiene un tamano de repositorio de 0,1 GB, se entrena con QLoRA de rango 16 sobre una unica GPU de 8 GB y la licencia es Apache-2.0, tanto del adaptador como del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B multimodal (image-text-to-text); rango 16, alpha 32, aplicado a todas las capas lineales del modelo de lenguaje (q/k/v/o, in_proj_qkv/in_proj_z/out_proj, MLP); el codificador de imagen permanece congelado |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen/Qwen3.5-4B tiene aproximadamente 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); evaluacion con el adaptador fusionado en bf16 y ejecucion en FP8 con vLLM |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cargado en 4 bits NF4, con rango 16 y alpha 32, aplicando los adaptadores a todas las capas lineales del modelo de lenguaje, incluidas las capas de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), lo que indica que el modelo base emplea una arquitectura hibrida con atencion lineal. El codificador de vision no se modifica. La perdida se calcula unicamente sobre los tokens de respuesta. El entrenamiento completo se ejecuto en una sola NVIDIA RTX 5060 de 8 GB con tamano de lote 1.

El proceso de entrenamiento consta de cinco ejecuciones encadenadas (E-020 a E-027) que suman aproximadamente 24.000 pasos y 27 horas: E-020 (3.000 pasos, tasa maxima 1e-4), E-021 (6.000 pasos sobre paginas no vistas), E-023 (5.101 pasos con paginas restantes y notas subrayadas), E-024 (5.027 pasos centrados en paginas con tablas y graficos, tasa 3e-5) y E-027 (5.027 pasos, tasa 2e-5). Cada ejecucion conto con criterios de mantenimiento o descarte definidos antes del entrenamiento.

El conjunto de datos ronda las 13.500 paginas mas datos de aumento: 1.295 comunicados de prensa del Ministerio del Interior y Seguridad (HWPX y PDF con la estructura HWPX alineada como verdad de referencia), 205 actas parlamentarias a doble columna, graficos generados a partir de tablas reales y sinteticas, tablas sinteticas con cabeceras multinivel, paginas de examen a dos columnas, fotografias de documentos impresos, caligrafia sintetica con fuentes OFL y notas subrayadas sinteticas. No se emplearon datos de AI Hub. Se excluyeron de todos los splits tres documentos del Ministerio del Interior y Seguridad cuyo texto coincide con paginas de KoOCR-Bench.

## Capacidades

- Generacion de texto estructurado a partir de imagenes de documentos: Markdown con tablas HTML, incluyendo celdas combinadas mediante `rowspan` y `colspan`.
- Reconocimiento de orden de lectura en documentos a dos y tres columnas (se lee la columna izquierda completa antes de pasar a la derecha).
- Representacion de graficos como bloque `<figure>` con titulo y tabla de valores numericos.
- Generacion de descripciones breves en `<desc>` tras tablas numericas y graficos, limitadas a los valores visibles.
- Representacion de fotografias e ilustraciones como bloques `<figure>` (el texto dentro de estas areas queda mayoritariamente vacio).
- OCR de documentos impresos coreanos con metricas de caracter 1−CER superiores a 0,98 en sus dominios de entrenamiento.
- Capacidad multimodal heredada del modelo base Qwen/Qwen3.5-4B (entrada de imagen y texto).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de comunicados de prensa de administraciones publicas coreanas: el adaptador convierte la imagen de cada pagina en Markdown con tablas HTML fieles, con 1−CER de 0,989 y TEDS de 0,9496 en el split de evaluacion, lo que permite indexar y buscar contenido de boletines institucionales.
- Extraccion de actas parlamentarias a doble columna: el modelo respeta el orden de lectura con una puntuacion de 0,995 en el conjunto de 39 paginas de actas del Congreso, algo critico para reconstruir el hilo de las intervenciones sin mezclar columnas.
- Conversion de tablas estadisticas y graficos de informes a datos estructurados: el modelo genera tablas de valores a partir de graficos (puntuacion de 0,966 en valores numericos) y tablas HTML con celdas combinadas, util para pipelines de analisis de informes institucionales.
- Generacion de descripciones automaticas de figuras para accesibilidad: el bloque `<desc>` produce frases breves sobre valores maximos, minimos y tendencias, aprovechable en sistemas de lectura asistida o revision documental.
- Procesamiento de documentos HWP/HWPX exportados a PDF: el entrenamiento alinea la estructura HWPX con la pagina PDF, por lo que el modelo reconoce la maquetacion tipica de documentos administrativos coreanos y produce Markdown directamente consumible por un sistema de gestion documental.
- OCR de documentos impresos fotografiados: con 0,992 de 1−CER en el conjunto de fotografias de documentos impresos, puede emplearse en captura movil de formularios y boletines oficiales.
- Reconocimiento de caligrafia sintetica en formularios: el adaptador alcanza 0,992 de 1−CER en paginas con caligrafia generada con fuentes OFL, aunque con la advertencia de que el rendimiento cae en caligrafia real.

## Benchmarks y rendimiento

| Conjunto | Metrica | Qwen3.5-4B original | Adaptador E-027 | Objetivo |
|---|---|---|---|---|
| Split de evaluacion de comunicados del Ministerio del Interior (272 paginas) | Caracter 1−CER / TEDS de tabla (127 tablas) / Orden de lectura | No disponible | 0,989 / 0,9496 / 1,000 | 0,95 |
| Dev del mismo origen (60 paginas) | Caracter / TEDS de tabla | 0,706 / 0,424 | 0,992 / 0,949 | 0,95 |
| Actas parlamentarias a doble columna (39 paginas) | Caracter / Orden de lectura | 0,596 / 0,817 | 0,989 / 0,995 | 0,95 |
| Caligrafia sintetica (60 paginas) | Caracter | 0,828 | 0,992 | 0,95 |
| Graficos (116 imagenes) | Valores numericos / Hechos de descripcion | 0,563 / 0,985 | 0,966 / 0,970 | 0,95 |
| KoOCR-Bench v2.0c publico (877 paginas) | Puntuacion oficial / Sin paginas de AI Hub | No disponible | 0,862 / 0,868 | 0,90 (sin AI Hub) |
| KoOCR-Bench v2.0c (desglose) | Tabla / Caracter / Caligrafia / Orden | No disponible | 0,869 / 0,856 / 0,794 / 0,979 | No disponible |

Notas sobre los resultados: la columna del modelo original corresponde a una configuracion de ejecucion anterior (limite de 2.097.152 pixeles, sin regeneracion); el TEDS queda justo por debajo del objetivo de 0,95; la puntuacion oficial de KoOCR-Bench no es directamente comparable con la tabla publica porque esta usa 1.070 paginas (877 publicas mas 193 privadas). En esa tabla publica, una puntuacion oficial de 0,86 es cercana a PaddleOCR-VL-1.8 (0,864), chandra-ocr-2 (0,860) y OCRia-1 (0,841).

## Requisitos de hardware

- Inferencia del modelo base Qwen/Qwen3.5-4B en bf16: aproximadamente 8-10 GB de VRAM; el adaptador anade un consumo despreciable (repositorio de 0,1 GB).
- Entrenamiento documentado: una unica NVIDIA RTX 5060 de 8 GB con QLoRA en 4 bits NF4, lote 1, durante unas 27 horas para el total de ejecuciones.
- Evaluacion documentada: adaptador fusionado en bf16, ejecucion con vLLM en FP8, limite de 4.000.000 pixeles por imagen, limite de 8.192 tokens de respuesta, decodificacion voraz y `repetition_penalty 1.05` en reintento para bucles de repeticion. El autor indica que funciona en una GPU de 8 GB.
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers con PEFT (ejemplo oficial en la model card), llama.cpp/Ollama no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento KoOCR-Bench (oficial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanparse-vl-4b-lora (este) | ~4B (base) + LoRA | No disponible | 0,862 (877 paginas) | Apache-2.0 | Hugging Face (6 descargas) |
| PaddleOCR-VL-1.8 | No disponible | No disponible | 0,864 (tabla publica, 1.070 paginas) | No disponible | No disponible |
| chandra-ocr-2 | No disponible | No disponible | 0,860 (tabla publica, 1.070 paginas) | No disponible | No disponible |
| OCRia-1 | No disponible | No disponible | 0,841 (tabla publica, 1.070 paginas) | No disponible | No disponible |

Advertencia: los valores de la tabla publica de KoOCR-Bench corresponden a 1.070 paginas, mientras que la puntuacion de 0,862 del adaptador se midio sobre las 877 paginas publicas, por lo que no son directamente comparables. El autor situa el adaptador en torno a esos modelos en la tabla publica.

## Limitaciones y advertencias

- Caligrafia real: el rendimiento cae en fotografias de caligrafia autentica (errores de caracter de 0,15 a 0,21 en KoOCR-Bench); el entrenamiento solo incluyo caligrafia sintetica generada con fuentes OFL.
- Tablas estadisticas densas: en tablas anchas de informes estadisticos (KoOCR-Bench 0,825) y tablas generales (0,795) el modelo falla con frecuencia al delimitar el alcance de celdas combinadas en cabeceras multinivel.
- Texto dentro de figuras: el contenido textual de fotografias e ilustraciones queda mayoritariamente vacio.
- Descripciones: el bloque `<desc>` sigue una plantilla fija (valores maximo y minimo, primera y ultima variacion) y los numeros de graficos sin etiquetas de valor son estimaciones a partir de los ejes; la puntuacion de hechos de descripcion baja de 0,970 a 0,928 si todos los numeros se puntuan con el criterio estricto del 0,5%.
- Dominio: el entrenamiento cubre comunicados de organismos publicos coreanos, actas parlamentarias y datos sinteticos; no se ha verificado en otros dominios como formularios medicos o legales, recibos o capturas de pantalla.
- Alucinacion: al ser un modelo generativo puede inventar caracteres inexistentes; los documentos importantes deben contrastarse con el original.
- Licencia y datos de entrenamiento: el adaptador y el modelo base son Apache-2.0, pero el entrenamiento empleo materiales bajo KOGL tipo 0 y 1 (comunicados del Ministerio del Interior y Seguridad y actas parlamentarias) y fuentes OFL para la caligrafia sintetica. Los documentos, imagenes y anotaciones de entrenamiento no se publican.
- Reproducibilidad: requiere usar el prompt de entrenamiento (`prompt_v4.txt`, incluido en el repositorio), orden imagen primero y texto despues, pensamiento desactivado (`enable_thinking=False`), decodificacion voraz y un limite de 4.000.000 pixeles por imagen; desviarse de esta configuracion puede degradar el resultado.
- Madurez: el repositorio tiene 6 descargas y 0 likes, sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeeGyeongPil/hanparse-vl-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto (incluye `research/` y scripts de reproduccion): https://github.com/LeeGyeongPil/hanparse-vl
- Herramienta de analisis HWP/HWPX: https://github.com/LeeGyeongPil/hwpdown
- Dataset KoOCR-Bench v2.0c: https://huggingface.co/datasets/schift-io/koocr-bench-v2
- Ministerio del Interior y Seguridad (fuente de datos): https://www.mois.go.kr
- Actas parlamentarias (fuente de datos): https://record.assembly.go.kr
