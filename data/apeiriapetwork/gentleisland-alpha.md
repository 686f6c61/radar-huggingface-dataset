# apeiriapetwork/gentleisland-alpha

## Resumen

gentleisland-alpha es un clasificador de texto especializado en deteccion de texto generado por IA en novelas en chino simplificado. Lo desarrolla el usuario apeiriapetwork y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de Qwen/Qwen3-4B-Base, un transformer de 4.000 millones de parametros, y lo adapta como cabeza de clasificacion en dos etapas sobre ONNX, con el tronco cuantizado a INT4, embeddings en FP16 y una cabeza de deteccion en punto flotante, con un peso total de 3,16 GiB.

El modelo resuelve un problema concreto: determinar si un texto en chino ha sido escrito por un humano o generado por un modelo de lenguaje, con puntuacion a nivel de documento, coloreado por parrafos y atribucion de la familia de modelo que lo genero. Segun la model card, alcanza un AUROC de 0,9966 en un conjunto de prueba de muestreo regular y de 0,9080 en un conjunto fuera de distribucion, con tasas de falsos positivos sobre texto humano de 3/256 y 16/140 respectivamente.

Su relevancia radica en el enfoque de despliegue: al estar empaquetado como ONNX en dos etapas con cuantizacion INT4, cabe en una GPU de consumo de 8 GB (el autor lo probo en una RTX 4060) y ofrece dos puntos de entrada, un banco de pruebas web y una CLI que devuelve JSON. No es un modelo generativo, sino un detector entrenado sobre un corpus propio de unas 16.900 muestras de texto largo en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Base) con cabeza de clasificacion en dos etapas sobre ONNX |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; limite de inferencia de 36.000 caracteres y 768 bloques por documento |
| Tipos de cuantizacion | INT4 (tronco), FP16 (embeddings), punto flotante (cabeza de deteccion) |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 3,4 GB; paquete de 3,16 GiB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-4B-Base, un transformer denso de 4.000 millones de parametros, y se reentrena o adapta como clasificador binario de texto generado por IA. La inferencia se organiza en dos etapas ONNX: el tronco se ejecuta en INT4, los embeddings en FP16 y la cabeza de deteccion en punto flotante. El paquete completo ocupa 3,16 GiB. El pipeline de HF es text-classification y el modelo esta etiquetado como ai-text-detection.

El conjunto de entrenamiento de deteccion contiene aproximadamente 16.900 fragmentos largos en chino: unos 9.400 de texto humano y unos 7.500 con texto generado por IA. Alrededor del 90 % son novelas, y el resto son prosa y no ficcion creativa. Las tareas sinteticas de generacion incluyen continuacion, relleno de fragmentos faltantes, pulido y expansion de esquemas. Los datos sinteticos provienen de varias familias de modelos: Gemini (4 Carbon, 4 Neon, 4 Hydrogen, 4 Argon, Helium), DeepSeek (4.1 Flash, Flash), GLM (5.2), Claude (Opus 5.5, Fable 5.2) y GPT (6.3 Astra, 6.2 Sol, 6.2 Astra). No se especifica si hubo RLHF o DPO; el modelo no es generativo, por lo que ese tipo de alineamiento no aplica directamente.

## Capacidades

- Deteccion de texto generado por IA en chino simplificado, con puntuacion a nivel de documento (`doc_ai_prob`, umbral por defecto 0,50).
- Coloreado y puntuacion por parrafos, con offsets de parrafo calculados sobre el texto limpio.
- Atribucion de estilo por familia de modelo: Top-1 del 84,67 % y Top-2 del 95,34 % sobre 1.996 textos con IA de origen conocido.
- Clasificacion de parrafos mixtos con Macro-F1 de 0,9641 en la referencia en punto flotante.
- Verdicto por niveles (`verdict`) calibrado segun la tasa de falsos positivos de la validacion.
- Salida estructurada en JSON desde la CLI (`infer.py`) y banco de pruebas web (`workbench.py`) en http://127.0.0.1:8780.
- Ejecucion en GPU CUDA (probado en RTX 4060 8 GB con CUDA 12) y en CPU en modo experimental (`--device cpu`).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderacion de plataformas de ficcion y autoedicion: el modelo puntua un manuscrito completo con un umbral calibrado (0,50) y devuelve un veredicto por niveles, lo que permite filtrar envios sospechosos antes de revision humana.
- Revision editorial de novelas web: el coloreado por parrafos y la atribucion de familia de modelo permiten a un editor localizar que secciones concretas de un capitulo parecen generadas por IA y con que estilo.
- Investigacion sobre deteccion de texto generado: el modelo sirve como linea base reproducible en chino, con conjuntos de prueba separados por obra y una evaluacion fuera de distribucion documentada (AUROC 0,9080).
- Integracion en pipelines de publicacion: la CLI `infer.py` acepta un fichero UTF-8 y devuelve JSON, de modo que puede encadenarse a un proceso de aprobacion automatica con umbral configurable.
- Analisis forense de contenido: la atribucion Top-1/Top-2 por familia (Gemini, DeepSeek, GLM, Claude, GPT) ayuda a estimar el origen de un texto sospechoso en investigaciones de fraude o plagio.
- Despliegue en equipos modestos: al caber en 8 GB de VRAM y ofrecer modo CPU experimental, es viable en estaciones de trabajo sin GPU de datacenter para pruebas locales o demostraciones.
- Monitorizacion de foros o concursos literarios: el limite de 36.000 caracteres y 768 bloques por documento cubre capitulos completos, lo que permite clasificar envios de concurso de forma individual.

## Benchmarks y rendimiento

| Version | Conjunto de prueba | AUROC | Falsos positivos en humano | Deteccion con IA |
|---|---|---:|---:|---:|
| INT4 | Muestreo regular | 0,9966 | 3/256 | 249/256 |
| INT4 | Fuera de distribucion | 0,9080 | 16/140 | 18/25 |
| Referencia en punto flotante | Conjunto regular completo | 0,9987 | 18/1.951 | 1.604/1.628 |
| Referencia en punto flotante | Fuera de distribucion | 0,9189 | 16/140 | 19/25 |

Datos adicionales de la model card:

- Conjunto regular dividido por grupos de obra (held-out por obra).
- En el conjunto fuera de distribucion, los textos humanos con menos de 1.000 caracteres validos producen 10/51 falsos positivos.
- Referencia en punto flotante: Macro-F1 de 0,9641 en parrafos mixtos.
- Atribucion de familia de modelo sobre 1.996 textos con IA de origen conocido: Top-1 84,67 %, Top-2 95,34 %.
- La evaluacion INT4 se realizo con el script incluido en el paquete.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,16 GiB de pesos en el paquete ONNX (INT4 + FP16 + cabeza en punto flotante); el autor lo ejecuto en una RTX 4060 de 8 GB con CUDA 12, por lo que 8 GB de VRAM son suficientes con margen.
- GPU recomendadas: cualquier GPU CUDA con 8 GB o mas (RTX 4060, RTX 4070, RTX 4090, A100, H100). No se publican datos especificos para GPUs de datacenter.
- GPU de consumo: si, cabe en GPU de consumo de 8 GB; el entorno de referencia es una RTX 4060 8 GB.
- Opciones de despliegue: ONNX Runtime GPU (`onnxruntime-gpu[cuda,cudnn]==1.23.2`), banco de pruebas web (`workbench.py` en http://127.0.0.1:8780) y CLI (`infer.py input.txt`). Modo CPU experimental con `--device cpu`.
- Dependencias fijadas: `numpy==2.0.2`, `tokenizers==0.23.3`, `onnxruntime-gpu[cuda,cudnn]==1.23.2`, Python 3.10.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gentleisland-alpha | 4.000 M (base Qwen3-4B-Base, INT4) | no disponible; 36.000 caracteres / 768 bloques por documento | Deteccion de texto IA en chino | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Base | 4.000 M | no disponible en la informacion proporcionada | Modelo base generativo multilingue | Apache 2.0 | Hugging Face |
| Otros detectores de texto IA en chino | no disponible | no disponible | Deteccion de texto IA | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgo de familia de modelos: la model card reconoce que, tras ajustar presets, estilo o flujo de trabajo, las salidas de Gemini se clasifican a menudo erroneamente como GLM, Claude o GPT.
- Riesgo de falsos positivos en textos humanos cortos: en el conjunto fuera de distribucion, los textos humanos con menos de 1.000 caracteres validos generan 10/51 falsos positivos, una tasa notablemente alta.
- Cobertura linguistica limitada: solo chino simplificado (zh). No hay soporte declarado para otros idiomas.
- Dominio acotado: el entrenamiento es aproximadamente 90 % novela, con algo de prosa y no ficcion creativa; el rendimiento fuera de esos generos no esta documentado.
- Restricciones de entrada: maximo 36.000 caracteres y 768 bloques por documento, y al menos 60 caracteres validos tras la limpieza; los offsets de parrafo se calculan sobre el texto limpio.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B-Base tambien es Apache 2.0; conviene verificar obligaciones de atribucion en produccion.
- Modo CPU experimental: el propio autor lo etiqueta como experimental, por lo que no es recomendable para produccion.
- Modelo con 0 descargas y 0 likes en Hugging Face y fecha de creacion 2026-12-31: no hay validacion independiente de la comunidad ni informes de terceros.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/apeiriapetwork/gentleisland-alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
