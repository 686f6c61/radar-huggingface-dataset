# asterbraid/jqweave-1.5b-synthetic-v3

## Resumen

Jqweave 1.5B Synthetic v3 es un ajuste fino mediante LoRA de Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario asterbraid, especializado en una unica tarea: traducir una peticion en ingles de procesamiento de JSON, junto con una entrada representativa, a un comando `jq` ejecutable. El problema que resuelve es acotado y concreto: eliminar la barrera de escribir expresiones `jq` correctas a mano, generando una unica linea de comando sin explicaciones, Markdown ni nombre de fichero, conforme a un contrato de salida estricto.

El modelo tiene 1.543.714.304 parametros (aproximadamente 1,5B) y se distribuye en formatos safetensors y GGUF, lo que permite inferencia local y sin conexion sin clave de API. Su relevancia actual reside en que demuestra un flujo de trabajo completo de especializacion de un modelo pequeno: datos generados por gramatica, verificacion de ejecucion real con `jq` 1.6 sobre dos entradas por comando, publicado con evaluacion reproducible y con separacion explicita entre conjuntos de desarrollo y confirmacion.

Es un modelo de nicho, no un asistente general: su utilidad depende de que la peticion se ajuste a las familias de tareas cubiertas en el dataset de entrenamiento y de que el consumidor aplique su propio control de seguridad antes de ejecutar el comando generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); pesos de exportacion en BF16 |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La base es Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decodificador de tipo Qwen2 con el que se comparte arquitectura; el modelo final no anade capas ni cabeceras nuevas, sino que fusiona un adaptador LoRA en los pesos ordinarios de Transformers. El ajuste se realizo con rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y de MLP, con un unico epoch, decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64, longitud maxima de secuencia de 1024 tokens y optimizacion en FP32 con exportacion en BF16 y AdamW no fusionado (norma de gradiente maxima 0,5).

Los datos proceden del dataset asterbraid/jqweave-data: 43.320 filas de entrenamiento y 5.180 de validacion, de las que 500 se muestrearon para evaluacion durante el entrenamiento. Cada comando de referencia se ejecuto sobre dos entradas con jq 1.6, de ahi la etiqueta de "execution-verified". La version v3 incorpora 6.120 filas de entrenamiento y 680 de validacion adicionales repartidas en 34 familias generales de `jq`, con formulaciones naturales explicitas para recursion, particionado, valores por defecto, redondeo, agrupacion, ordenacion, reformado de objetos y formateo. La configuracion completa esta en `training_config.json` del repositorio.

## Capacidades

- Generacion de texto orientada a codigo: produce un comando `jq` a partir de una peticion en ingles y de una entrada JSON representativa.
- Traduccion de intencion natural a expresion `jq` en tareas de seleccion de campos, filtrado, agrupacion, ordenacion, recursion, particionado, redondeo, fallbacks y reformado de objetos.
- Cumplimiento de un contrato de salida estricto: un unico comando `jq` desnudo, sin nombre de fichero, sin tuberia de shell, sin Markdown y sin explicacion.
- Inferencia local y offline: no requiere clave de API ni conectividad.
- Despliegue en multiples runtimes: Transformers, GGUF via llama.cpp y Ollama.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision, audio, modo de razonamiento extendido ni etiquetas think.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Preprocesado de respuestas de API en pipelines de datos: el modelo recibe la peticion "extract the value of the name field" y un ejemplo del JSON y devuelve `jq '.name'`, que el pipeline aplica sobre miles de registros log o de terceros para normalizar campos antes de cargarlos en un almacen.
- Limpieza de inventarios JSON de gran volumen en entornos aislados: al ser un modelo de 1,5B con cuantizacion Q4_K_M, puede desplegarse en un portatil sin salida a Internet para procesar ficheros de configuracion o exportaciones internas que no deben salir de la red corporativa.
- Generacion de expresiones para herramientas de linea de comandos: un CLI de operaciones sobre JSON puede delegar en el modelo la traduccion de peticiones en lenguaje natural a filtros `jq` del tipo "keep the items whose score is above 90", con el resultado revisado por el operador antes de ejecutarse.
- Reduccion de la curva de aprendizaje de `jq` en equipos de desarrollo: el modelo sirve como generador de borradores de filtros complicados, como agrupaciones y redondeos, a partir de la descripcion en ingles y de una muestra del documento, momento en el que un desarrollador valida el comando.
- Automatizacion en scripts de CI/CD sobre informes JSON: se puede invocar el modelo offline para construir el filtro que extrae un campo concreto de los informes de artefactos o de auditoria, evitando expresiones fragiles escritas a mano.
- Prototipado de asistentes tecnicos especializados en `jq`: al publicarse un demostrador en Hugging Face Spaces y un paquete con funcion `generate_command`, un equipo puede integrar rapidamente la generacion de comandos en un chat interno y medir la tasa de comandos validos en sus propias peticiones.

## Benchmarks y rendimiento

Generacion voraz, una prediccion por fila. "Valido" significa que `jq` ejecuta el comando sobre la entrada principal. "Correcto" exige igualdad exacta de salida en la entrada principal y en la segunda. Solo se eliminan los tokens especiales finales; no se repara Markdown.

| Modelo | Test valido | Test correcto |
| --- | ---: | ---: |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 0,0 % (0/3900) | 0,0 % (0/3900) |
| Jqweave 1.5B Synthetic v3 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

El conjunto de test contiene 3900 filas generadas por gramatica, pertenecientes a las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion, no competencia general en el mundo real.

Resultados de generalizacion (el conjunto `challenge_test` de Jqweave Data guio esta release y es dato de desarrollo; `confirmation_test` contiene 24 tareas originales de composicion y variacion sin solapamiento de entradas ni de pares peticion/comando con el entrenamiento):

| Modelo | Desarrollo valido | Desarrollo correcto | Confirmacion valido | Confirmacion correcto | Sintetico correcto |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jqweave 1.5B Synthetic v2, Transformers | 24/30 | 20/30 | 10/24 | 4/24 | 3900/3900 |
| Jqweave 1.5B Synthetic v2, Q4_K_M | 23/30 | 20/30 | 11/24 | 4/24 | 3900/3900 |
| Jqweave 1.5B Synthetic v3, Transformers | 29/30 | 28/30 | 19/24 | 9/24 | 3900/3900 |
| Jqweave 1.5B Synthetic v3, Q4_K_M | 29/30 | 29/30 | 18/24 | 8/24 | 3900/3900 |

Las predicciones completas y los resumenes se incluyen en el directorio `evaluation/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB con pesos en BF16 (1,5B parametros) y aproximadamente 1 GB con Q4_K_M; la memoria de activaciones depende de la longitud de la secuencia, acotada en entrenamiento a 1024 tokens.
- GPU recomendadas: cualquier GPU NVIDIA con 4 GB o mas de VRAM, como RTX 3050, RTX 4060 o superiores; para servir varias peticiones concurrentes, modelos de datacenter como A100 o H100 estan sobredimensionados para esta tarea.
- Cabe en GPU de consumo: si, en tarjetas integradas o dedicadas de gama media y en CPU mediante GGUF; el build Q4_K_M ocupa aproximadamente 1 GB y corre en portatiles comunes.
- Opciones de despliegue: Transformers (libreria `jqweave` con `generate_command`), llama.cpp (`llama-server -m jqweave-1.5b-synthetic-v3.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-1.5b-synthetic-v3 -f Modelfile`) y Text Generation Inference, segun los tags del modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.
- El build Q4_K_M paso generacion real y la evaluacion completa; Q8_0 se ofrece por preferencia de precision y no se evaluo por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Jqweave 1.5B Synthetic v3 | 1,5B | no disponible | 3900/3900 en test sintetico; 19/24 valido y 9/24 correcto en confirmacion (Transformers) | Apache-2.0 | Hugging Face, GGUF, demo en Spaces |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 0/3900 en test sintetico con el contrato estricto de salida | Apache-2.0 | Hugging Face |
| Jqweave 1.5B Synthetic v2 | 1,5B | no disponible | 3900/3900 sintetico; 10/24 valido y 4/24 correcto en confirmacion | Apache-2.0 | no disponible en la informacion proporcionada |

No se han identificado en la informacion proporcionada otros modelos especializados en traduccion de peticiones a comandos `jq` con los que establecer una comparacion adicional.

## Limitaciones y advertencias

- Solo ingles: el modelo no se ha entrenado ni evaluado con peticiones en castellano u otros idiomas.
- Solo `jq` de una unica entrada: no admite nombres de fichero, modulos, acceso al entorno ni entradas adicionales.
- El contrato de salida es estricto y no se repara Markdown, por lo que cualquier desviacion de formato invalida directamente la prediccion.
- La evaluacion se ha realizado sobre datos sinteticos en distribucion: los 3900/3900 del test no establecen precision en el mundo real; la cifra mas informativa es la del conjunto de confirmacion sin solapamiento, con 9 de 24 correctos en Transformers y 8 de 24 en Q4_K_M.
- Sensibilidad a la formulacion de la peticion: se recomienda ser explicito con las operaciones, campos y valores para reducir variabilidad en la salida.
- Riesgo de alucinacion de expresiones: un comando puede ser sintacticamente valido y no implementar la peticion; la propia documentacion advierte de revisar los comandos generados antes de usarlos.
- El modelo solo emite texto: no ejecuta comandos. La ejecucion opcional del CLI y del Space utiliza `jqweave.execution.run_jq`, que restringe la ejecucion a `jq` sobre stdin/stdout y aplica limites de CPU, memoria, tamano de fichero y tiempo de reloj.
- Sesgos conocidos: no disponibles.
- El build Q8_0 no cuenta con evaluacion de precision separada.
- Licencia Apache-2.0: permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-synthetic-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/asterbraid/jqweave-1.5b-synthetic-v3-demo
- Repositorio del modelo (clonado con Git, incluye CLI y `evaluation/`): https://huggingface.co/asterbraid/jqweave-1.5b-synthetic-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
