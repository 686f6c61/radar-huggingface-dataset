# jasperan/tool-output-reranker-ONNX

## Resumen

`tool-output-reranker-ONNX` es la version en formato ONNX a precision completa del cross-encoder `jasperan/tool-output-reranker` (v2), desarrollado por jasperan. Su proposito es puntuar cada linea de la salida de una herramienta (tool output) frente a la pregunta o intencion de un agente de programacion, de modo que las lineas relevantes se conserven y el resto se descarte antes de rellenar la ventana de contexto del modelo principal. Resuelve un problema concreto de los agentes de codigo: los resultados de comandos, logs y busquedas son largos y ruidosos, y recortarlos sin criterio elimina informacion critica.

El modelo es un BERT cross-encoder de 23 millones de parametros, entrenado sobre el dataset `jasperan/tool-output-reranker-data` con pares (pregunta, linea con contexto) y pensado para inferencia en CPU o en bases de datos Oracle AI Database, no como generador de texto. Se distribuye como un unico fichero ONNX de 91 MB, con licencia Apache 2.0 y soporte exclusivo de ingles. Es relevante porque ofrece una alternativa ligera y desplegable en entornos sin GPU para la poda de contexto en agentes, con una fidelidad del 100 % respecto al modelo original en la seleccion de las mejores lineas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT cross-encoder (sentence-transformers, backend ONNX) |
| Parametros totales | 23 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; las preguntas se entrenaron con hasta 62 tokens (unas 45 palabras) |
| Tipos de cuantizacion | ONNX a precision completa (fp32, 91 MB); existen variantes int8 (23 MB) y fp16 (46 MB) en repositorios separados |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un unico fichero, 91 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT que recibe un par (pregunta, vista de linea) y produce un logit de relevancia. La vista de linea no es el texto aislado: segun la model card, se construye como `linea | encabezado o inicio de su bloque | 4 lineas anteriores | 4 lineas posteriores`, con recortes de 300 caracteres en la linea, 80 en el encabezado y 60 por linea de contexto. Esta forma de representacion aporta al modelo informacion estructural (indentacion, encabezados Markdown, bloques de log) que ayuda a distinguir lineas relevantes dentro de salidas de herramientas.

El entrenamiento se realizo sobre `jasperan/tool-output-reranker-data`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; al tratarse de un modelo de ranking, lo habitual en esta familia es un objetivo de clasificacion por pares, pero no hay confirmacion en la ficha. La distribucion ONNX es una conversion cuantizada del modelo original, con relacion `quantized` respecto a `jasperan/tool-output-reranker`, y mantiene el 100 % de coincidencia en las mejores lineas (top 10 %) respecto al original.

## Capacidades

- Ranking de lineas de salida de herramientas frente a una pregunta o intencion del agente.
- Puntuacion tipo cross-encoder: devuelve logits que ordenan lineas de un mismo resultado (no son probabilidades).
- Poda de contexto para agentes de programacion: conservar las lineas relevantes y descartar el ruido.
- Inferencia en CPU y en navegador mediante ONNX Runtime.
- Integracion con sentence-transformers (`backend="onnx"`) y con Oracle AI Database via `onnx2oracle` (funcion `PREDICTION` en SQL).
- No soporta generacion de texto, tool calling, agentes multi-paso, vision, audio ni modo de razonamiento: es un modelo de ranking puro.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Poda de logs en agentes de codigo: antes de pasar la salida de un comando `grep`, `pytest` o `docker logs` al LLM principal, se puntua cada linea contra la pregunta del agente ("por que falla el refresh del token") y se conserva solo el top 10 %, reduciendo el consumo de contexto.
- Depuracion de errores en pipelines de CI: el modelo ordena las lineas de un log de build y coloca arriba la excepcion o el error relevante, lo que permite mostrar al desarrollador o al agente solo las lineas utiles.
- Reranking dentro de Oracle AI Database: gracias a `onnx2oracle`, se carga el modelo y se ejecuta `PREDICTION` sobre una tabla de lineas para ordenar resultados sin salir de SQL, util en entornos donde el dato no puede salir de la base de datos.
- Aplicaciones en navegador o edge: al ser un unico fichero ONNX de 91 MB (o 23 MB en int8), puede ejecutarse en el cliente para filtrar resultados de herramientas sin enviar todo el contenido a un servidor.
- Analisis de trazas y salidas estructuradas: localizar la linea que contiene un identificador, codigo de error o valor concreto dentro de salidas de 80 a 120 lineas, usando la vista con encabezado y vecinos de 4 lineas.
- Agentes de investigacion y busqueda web: ordenar fragmentos extraidos de paginas o salidas de herramientas de scraping para quedarse con los pasajes que responden a la consulta.
- Validacion y evaluacion de sistemas de recuperacion: usar los logits como señal de relevancia para construir conjuntos de evaluacion de poda de contexto (el autor reporta metricas sobre 266 salidas reservadas).

## Benchmarks y rendimiento

Evaluacion sobre 266 salidas reservadas (held-out), comparando este fichero ONNX con el modelo original PyTorch:

| Metrica | Este fichero ONNX | Modelo original |
|---|---:|---:|
| Squeez: order | 0.921 | 0.921 |
| Squeez: top 10 % | 76.5 % | 76.5 % |
| SWE-Pruner Pro: order | 0.833 | 0.833 |
| SWE-Pruner Pro: top 10 % | 64.8 % | 64.8 % |

`Order` indica la frecuencia con la que una linea necesaria puntua por encima de otra linea de la misma salida (0.5 seria aleatorio). `Top 10 %` es la proporcion de lineas necesarias que aparecen entre las mejores decimas partes. La comparacion con otros rerankers sobre los conjuntos de test completos esta en la model card del modelo original.

Tiempos de ranking de 100 lineas con dos hilos de CPU (medianas sobre 12 salidas reservadas de 80 a 120 lineas, en un Intel Xeon Platinum 8358):

| Version | En Python | En Oracle AI Database |
|---|---:|---:|
| tool-output-reranker (PyTorch) | 2,2 s | - |
| tool-output-reranker-ONNX-int8 | 1,5 s | 2,2 s |
| tool-output-reranker-ONNX-fp16 | 3,0 s | 6,3 s |
| **este fichero (ONNX fp32)** | 2,5 s | 4,8 s |
| tool-output-reranker-OpenVINO-int8 | 2,7 s | - |
| tool-output-reranker-OpenVINO | 3,5 s | - |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ONNX pesa 91 MB a precision completa (fp32) y la variante int8, 23 MB, ambos aptos para memoria de CPU.
- GPU recomendadas: no aplica como requisito. En GPU puede usarse ONNX Runtime con aceleracion CUDA/TensorRT, pero no hay datos de rendimiento en GPU en la informacion disponible.
- Cabe en cualquier GPU de consumo y en CPU; el caso de uso principal es CPU (2 hilos) o incluso navegador.
- Opciones de despliegue: sentence-transformers con `backend="onnx"`, ONNX Runtime, `onnx2oracle` sobre Oracle AI Database Free 23.26.4 (probado con la version 0.3.0 de la herramienta), y variantes OpenVINO para Intel.
- Latencia y throughput: 2,5 s para rankear 100 lineas en Python (lotes de 32) y 4,8 s en Oracle AI Database (una linea a la vez) con dos hilos de CPU; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Version | Repositorio | Tamano | Coincidencia top lineas con el original | Uso recomendado |
|---|---|---:|---:|---|
| tool-output-reranker | PyTorch (original) | 91 MB | 100,0 % | GPU, reentrenamiento |
| tool-output-reranker-ONNX-int8 | ONNX int8 | 23 MB | 96,0 % | CPU o navegador |
| tool-output-reranker-ONNX-fp16 | ONNX fp16 | 46 MB | 99,9 % | ONNX en GPU |
| **este fichero** | ONNX fp32 | 91 MB | 100,0 % | ONNX, identico al original |
| tool-output-reranker-OpenVINO-int8 | OpenVINO int8 | 23 MB | 99,0 % | Intel CPU pequena |
| tool-output-reranker-OpenVINO | OpenVINO fp32 | 91 MB | 100,0 % | Intel CPU, identico al original |

La model card no proporciona comparativas numericas con rerankers genericos (por ejemplo, cross-encoders BERT de recuperacion) sobre los mismos conjuntos; indica que esa comparacion figura en la ficha del modelo original.

## Limitaciones y advertencias

- Solo ingles: cualquier pregunta o salida de herramienta en otro idioma queda fuera del dominio de entrenamiento.
- Preguntas largas: el modelo se entreno con preguntas de hasta 62 tokens (unas 45 palabras); se recomienda recortar consultas mas largas.
- Los scores son logits, no probabilidades; solo son comparables dentro de una misma salida y sirven para ordenar lineas.
- La vista de linea debe respetar el formato `linea | encabezado o inicio de bloque | 4 lineas antes | 4 lineas despues` con los recortes indicados; usarla de otra forma degrada los resultados.
- No es un modelo generativo: no puede responder preguntas ni razonar, solo puntuar pares (pregunta, linea).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede ordenar mal lineas cuando la pregunta es ambigua o la estructura de la salida es atipica.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- No se dispone de informacion sobre sesgos, datos de entrenamiento en detalle ni evaluaciones fuera de las 266 salidas reservadas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/tool-output-reranker-ONNX
- Modelo original (PyTorch): https://huggingface.co/jasperan/tool-output-reranker
- Variante int8: https://huggingface.co/jasperan/tool-output-reranker-ONNX-int8
- Variante fp16: https://huggingface.co/jasperan/tool-output-reranker-ONNX-fp16
- Variante OpenVINO int8: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO-int8
- Variante OpenVINO: https://huggingface.co/jasperan/tool-output-reranker-OpenVINO
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Demo: https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
- Codigo: https://github.com/jasperan/oracle-vector-agent
- Herramienta onnx2oracle: https://github.com/jasperan/onnx2oracle
- Coleccion: https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
