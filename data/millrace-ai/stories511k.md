# millrace-ai/stories511K

## Resumen

stories511K es un modelo de generacion de texto en ingles de 511.008 parametros, entrenado desde cero por millrace-ai, un proyecto de investigacion independiente de Tim Osterhus. Su proposito es explorar el limite inferior de tamano util en modelos de lenguaje: genera continuaciones de historias infantiles sencillas y se distribuye empaquetado en INT4 dentro de un archivo de 235.952 bytes, tokenizer incluido. El modelo parte de la arquitectura y el tokenizer de llama2.c de Andrej Karpathy y se compara directamente con stories260K.

La relevancia radica en la eficiencia de empaquetado: frente a los 1.064.185 bytes del stories260K en FP32, este paquete ocupa un 77,8% menos y obtiene una perdida de siguiente token de 1,31375 (frente a 1,42403) en 256 historias reservadas. El entrenamiento se realizo en FP32 sobre una GTX 1080 y se complemento con un ajuste fino de 200 actualizaciones sobre 41.117 historias completas filtradas por GPT-6 Luna Medium.

Es un modelo de investigacion, no ajustado a instrucciones, y sus resultados de resolucion completa de la premisa son muy limitados: solo 1 de 192 continuaciones logro una resolucion completa confirmada por dos lectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo llama2.c, con tokenizer propio incluido en el paquete |
| Parametros totales | 511.008 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (exportacion group-64), pesos FP32 en los checkpoints opcionales |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Pesos INT4 empaquetados en XZ (`weights.int4.xz`), expandidos a FP32 en tiempo de ejecucion; checkpoints alternativos en FP32 (`checkpoints/filtered-fp32.pt`, `checkpoints/base-fp32-step-16384.pt`, `checkpoints/base-fp32-step-8192.pt`) y control INT4 (`checkpoints/ordinary-control.int4.xz`) |

## Arquitectura y entrenamiento

El modelo replica el diseno de llama2.c de Karpathy: un transformer autoregresivo pequeno con su tokenizer, inicializado de forma independiente. El paquete ocupa 235.952 bytes (230,4 KiB) en disco con el tokenizer incluido; la carga en memoria expande los pesos a FP32, por lo que el consumo en ejecucion supera ampliamente ese tamano. La exportacion final aplica cuantizacion INT4 group-64 identica en ambas ramas de comparacion.

El entrenamiento partio de una base FP32 de 16.384 actualizaciones, seguida de una pasada de 200 actualizaciones sobre 41.117 historias completas de TinyStories (Eldan y Li) seleccionadas con un filtro de GPT-6 Luna Medium que priorizaba historias con planteamiento y desenlace claros. La rama de control (historias completas sin filtrar) vio el mismo numero de tokens con las mismas longitudes de ejemplo. Las metricas se calcularon sobre los paquetes recargados, de modo que reflejan los pesos descargables.

## Capacidades

- Generacion de texto en ingles: continuacion de aperturas de historias infantiles sencillas.
- Generacion desde el token de inicio de historia cuando no se proporciona apertura.
- Inferencia en CPU mediante el script incluido, que expande los pesos INT4 a FP32.
- Semilla configurable para reproducibilidad (`--seed`).
- No ajustado a instrucciones: no sigue ordenes ni formatos conversacionales.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades very limitadas de mantencion de la premisa: solo 1 de 192 continuaciones logro resolucion completa confirmada por dos lectores.

## Casos de uso

- Investigacion de compresion de modelos: sirve como referencia reproducible para medir el efecto del empaquetado INT4 frente a FP32 en un modelo de tamano extremadamente reducido, gracias a que el repositorio incluye metodologia, manifiesto y resultados de la rama de control.
- Docencia y estudio de transformers minimos: el codigo de generacion y la arquitectura heredada de llama2.c permiten ejecutar un modelo de lenguaje completo en CPU y seguir su funcionamiento interno sin infraestructura.
- Evaluacion de tokenizacion y entrenamiento desde cero: con 16.384 actualizaciones base y una pasada de ajuste fino de 200 actualizaciones, es un caso de estudio manejable de pipelines de entrenamiento completos en una unica GPU consumer.
- Pruebas de protocolos de evaluacion: el protocolo congelado de splitting y scoring, con paneles de 256 historias reservadas y 48 aperturas frescas por cuatro semillas, puede reutilizarse para comparar modelos diminutos con criterios reproducibles.
- Generacion offline de microrelatos de prueba: en entornos muy restringidos de espacio en disco, el paquete de 230,4 KiB con tokenizer incluido permite generar continuaciones de historias simples en ingles para fixtures o datos sinteticos triviales.
- Comparacion de filtrado de datos: la rama filtrada por GPT-6 Luna Medium frente al control de historias completas sin filtrar permite estudiar el efecto del cribado de datos a igual numero de tokens y longitudes de ejemplo.

## Benchmarks y rendimiento

| Modelo | Bytes del paquete (con tokenizer) | NLL en reserva (↓) | Seguimiento temprano de la premisa (↑) | Resolucion completa, dos lectores |
|---|---:|---:|---:|---:|
| Karpathy stories260K FP32 | 1.064.185 | 1,42403 | 41/192 | 0/192 |
| Control de historias completas INT4 | 235.980 | 1,32009 | 78/192 | 0/192 |
| stories511K Luna-filtered INT4 | 235.952 | 1,31375 | 99/192 | 1/192 |

Las cifras de NLL usan el split y el protocolo de scoring congelados del proyecto. El panel de historias empleo 48 aperturas nuevas con cuatro semillas emparejadas por apertura; la coherencia global fue similar y el test no establece una ventaja fiable en los finales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento original: GTX 1080 en FP32, segun la model card.
- Inferencia: el script incluido ejecuta el modelo en CPU expandiendo los pesos a FP32; los optimizadores en la nube no operan sobre el paquete XZ directamente, sino sobre los tensores expandidos (511.008 parametros en FP32, aproximadamente 2 MB de pesos, mas tokenizer y overhead del runtime).
- GPU recomendadas: no disponible; el perfil de 511.008 parametros no requiere GPU y la model card documenta ejecucion en CPU.
- Cabe en cualquier GPU consumer y en placas sin GPU dedicada; el cuello de botella es el proceso de expansion XZ, no la VRAM.
- Opciones de despliegue: script propio `generate.py` con `requirements.txt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Paquete (bytes, con tokenizer) | NLL en reserva (↓) | Licencia | Notas |
|---|---:|---:|---:|---|---|
| stories511K Luna-filtered INT4 (millrace-ai) | 511.008 | 235.952 | 1,31375 | No disponible (ver NOTICES.md del repo) | Ajuste fino filtrado, INT4 group-64 |
| Control de historias completas INT4 (millrace-ai) | 511.008 (misma base) | 235.980 | 1,32009 | No disponible | Rama de control sin filtrar |
| stories260K (Karpathy, tinyllamas) | No disponible en la información | 1.064.185 (FP32) | 1,42403 | No disponible en la información | Referencia de comparacion, llama2.c |

No hay mas modelos comparables documentados en la informacion disponible. La model card no aporta licencias de los modelos de referencia; consultese la documentacion de cada repositorio.

## Limitaciones y advertencias

- Modelo de investigacion para historias infantiles en ingles muy sencillas; no esta ajustado a instrucciones y no debe usarse como asistente general.
- Alucinacion y perdida de hilo: en el panel ciego solo 1 de 192 continuaciones logro una resolucion completa de la premisa confirmada por dos lectores; el test no demuestra una ventaja fiable en los desenlaces.
- Las mejoras frente a stories260K se limitan al NLL en reserva y al seguimiento temprano de la premisa con el protocolo congelado del proyecto; no hay benchmarks estandar publicados.
- Licencia no disponible en la ficha de Hugging Face; antes de cualquier uso comercial debe revisarse `NOTICES.md`, `MANIFEST.json` y los terminos de TinyStories y llama2.c.
- El conteo de 235.952 bytes corresponde al paquete en disco (XZ), no al uso de RAM en tiempo de ejecucion ni al tamano de todo el repositorio.
- Tamano extremadamente reducido (511.008 parametros): capacidad linguistica y de contexto muy acotada; no se ha documentado la longitud de contexto.
- Solo ingles.
- Depende de un formato XZ propio y de un script de expansion a FP32; no hay integracion lista con runtimes de produccion como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/millrace-ai/stories511K
- Pesos empaquetados y tokenizer: https://huggingface.co/millrace-ai/stories511K/resolve/main/weights.int4.xz
- Metodologia: https://huggingface.co/millrace-ai/stories511K/blob/main/METHODOLOGY.md
- Guia de reproducibilidad: https://huggingface.co/millrace-ai/stories511K/blob/main/REPRODUCIBILITY.md
- Manifiesto de artefactos: https://huggingface.co/millrace-ai/stories511K/blob/main/MANIFEST.json
- Resultados del ajuste fino emparejado: https://huggingface.co/millrace-ai/stories511K/blob/main/reports/05-matched-fine-tune/comparison.md
- Regrade ciego: https://huggingface.co/millrace-ai/stories511K/blob/main/reports/05-matched-fine-tune/luna-high-regrade/comparison.md
- Avisos de datos y codigo: https://huggingface.co/millrace-ai/stories511K/blob/main/NOTICES.md
- Sitio del autor: https://timosterhus.com/
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- llama2.c: https://github.com/karpathy/llama2.c
- tinyllamas (modelos de comparacion): https://huggingface.co/karpathy/tinyllamas
