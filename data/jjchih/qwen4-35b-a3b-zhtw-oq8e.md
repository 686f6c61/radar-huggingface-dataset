# JJchih/Qwen4-35B-A3B-zhTW-oQ8e

## Resumen

Qwen4-35B-A3B-zhTW-oQ8e es una cuantizacion del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario JJchih para su carga nativa en MLX 0.8.5 sobre hardware Apple Silicon. El modelo base es un transformer MoE multimodal (image-text-to-text) con una ventana de contexto nativa de 1.048.576 tokens. Esta variante aplica cuantizacion afin mixta de precision con el cuantizador oMLX `quantize_oq_streaming` en el nivel oQ8e (`oq_level=8`, `enhanced=true`), con un presupuesto efectivo de 8,74 bits por peso, y anade una configuracion de estilo de salida en chino tradicional de Taiwan.

El problema que aborda es doble: reducir el peso del modelo base para que quepa en memoria unificada de equipos Apple (62,05 GB en 13 shards safetensors) y forzar respuestas en chino tradicional taiwanes mediante una plantilla de chat y una lista de 27.618 tokens suprimidos. La relevancia es acotada: el autor declara explicitamente que este nivel oQ8e no ha sido sometido a pruebas independientes de carga ni de inferencia; solo los niveles oQ4e (original y Uncensored) superaron una prueba de humo de carga directa.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio no registra descargas ni likes en el momento de la consulta. No hay datos publicados de benchmarks, latencia ni calidad de inferencia para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.048.576 tokens (limite nativo del modelo base; no probado en este nivel) |
| Tipos de cuantizacion | oQ8e con MLX affine de precision mixta; `oq_level=8`, `enhanced=true`; ~8,74 bpw efectivos; almacenamiento en BF16 |
| Idiomas soportados | no disponible en metadatos; configuracion de salida orientada a chino tradicional de Taiwan |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards, 62.053.903.613 bytes), libreria MLX |
| Tamano del repositorio | 62,1 GB |
| Tensores | 3.260 en el indice, de los cuales 76 son MTP |
| Calibracion | `oqe_code_multilingual`, 1.024 muestras, 785 items de calibracion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de caracter multimodal, capaz de procesar entrada de imagen y texto y generar texto. La informacion disponible no detalla el numero de expertos por capa, la composicion del dataset de preentrenamiento, el volumen de tokens ni si se aplicaron fases de RLHF o DPO. El repositorio conserva los pesos MTP (multi-token prediction), lo que sugiere que el modelo base incorpora decodificacion especulativa o prediccion multi-token, aunque el autor no lo confirma ni documenta su uso en esta variante.

La innovacion tecnica de esta ficha es el pipeline de cuantizacion: oMLX 0.8.5 aplica cuantizacion afin de precision mixta (no todos los tensores a 8 bits fijos), con refinamiento oQe sobre 722 tensores y una reduccion reportada del error de Hessian del 10,70 % como metrica interna del cuantizador, no como mejora de capacidad del modelo. La calibracion uso `oqe_code_multilingual` y dejo 12 de los 31.488 expertos sin activar por las muestras, con `coverage_sufficient=false` en el informe. No se realizo ajuste fino en chino tradicional, ni ajuste de rechazo, ni instruccion adicional: la adaptacion al chino de Taiwan es puramente de plantilla y enmascaramiento de tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B; sin benchmarks publicados para esta variante.
- Capacidad multimodal: procesamiento de imagenes junto a texto, segun el pipeline declarado.
- Prediccion multi-token (MTP): los pesos MTP se conservan en el checkpoint, aunque no se documenta su activacion en inferencia.
- Salida en chino tradicional de Taiwan: la plantilla de chat fuerza estilo taiwanes y vocabulario local, incluso ante entrada en caracteres simplificados.
- Supresion de 27.618 tokens mediante `generation_config.json`, orientada a controlar la forma de la salida.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local en Mac con memoria unificada: el formato MLX y los 62 GB en safetensors permiten cargar el modelo en equipos Apple de gama alta sin GPU dedicada, usando la libreria mlx y el flujo de descarga documentado con `hf download`.
- Generacion de texto en chino tradicional para audiencias de Taiwan: la plantilla de chat y el vocabulario local permiten producir respuestas con terminologia taiwanesa en productos de contenido o asistencia, sin necesidad de postprocesado.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer y describir contenido de capturas, diagramas o formularios combinados con instrucciones textuales.
- Experimentacion con cuantizacion de precision mixta: el repositorio incluye el informe `oq_imatrix_report.json` y los artefactos de calibracion, utiles para investigadores que quieran reproducir o auditar el pipeline oQe sobre un MoE multimodal.
- Base para evaluacion comparativa de niveles de cuantizacion: al existir variantes oQ4e y oQ8e del mismo modelo base, sirve para estudiar el compromiso entre tamano, precision y calidad en MLX, siempre que se validen primero las pruebas de inferencia.
- Integracion en prototipos de asistentes conversacionales: la ventana de 1.048.576 tokens del modelo base permitiria, en teoria, mantener historiales muy largos, aunque este nivel no ha sido probado en contexto largo y su uso en produccion requeriria validacion previa.
- Filtrado y control de salida mediante lista de tokens suprimidos: el mecanismo de 27.618 tokens puede reutilizarse como ejemplo de control de formato y estilo en pipelines de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han medido puntuaciones formales, comportamiento de rechazo, estabilidad en ejecuciones largas ni la diferencia de capacidad frente a BF16.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 62,05 GB en safetensors; la carga en MLX requiere memoria unificada suficiente para pesos mas estados de activacion y cache KV, por lo que en la practica se necesita un equipo Apple con 96 GB o mas de memoria unificada. No hay medicion publicada.
- GPU recomendadas: el formato es MLX, pensado para Apple Silicon (series M). No se documenta soporte para A100, H100 ni RTX 4090 en esta variante.
- Cabe en GPU de consumo: no confirmado; el tamano de 62 GB excede la VRAM de las RTX consumer actuales, y el autor no reporta pruebas en CUDA.
- Opciones de despliegue: libreria mlx con carga nativa segun oMLX 0.8.5; el autor no verifica que otros motores (llama.cpp, vLLM, Ollama, TGI) lean la misma configuracion.
- Latencia y throughput: no disponibles; no se realizaron pruebas de inferencia en este nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado de validacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zhTW-oQ8e (este) | 56,8B totales | 1.048.576 (nativo, sin probar) | safetensors MLX, ~8,74 bpw | Apache-2.0 | Sin prueba de inferencia |
| Qwen4-35B-A3B-zhTW-oQ4e (misma familia) | mismo base | 1.048.576 (nativo) | safetensors MLX, 4 bits | Apache-2.0 | Prueba de humo superada (original y Uncensored) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | 1.048.576 | safetensors BF16 | Apache-2.0 | Modelo de referencia |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El nivel oQ8e no ha sido cargado ni probado en inferencia; el autor solo confirma que se generaron los artefactos de cuantizacion y la configuracion de chino tradicional. No debe asumirse que funciona en produccion.
- No se ha medido la diferencia de capacidad frente al modelo base en BF16, ni el comportamiento de rechazo, ni la estabilidad en ejecuciones prolongadas.
- La ventana de 1.048.576 tokens es el limite nativo del modelo base; este nivel no ha sido probado en contexto largo.
- La calibracion dejo 12 de 31.488 expertos sin activar y el informe marca `coverage_sufficient=false`, lo que puede introducir sesgos en la cuantizacion de esos expertos.
- La reduccion del 10,70 % en error de Hessian es una metrica interna del cuantizador y no implica mejora de calidad, razonamiento ni puntuaciones de benchmark.
- La adaptacion al chino tradicional es solo de plantilla y enmascaramiento de tokens; no hubo ajuste fino, por lo que no garantiza un estilo perfecto ni evita todos los cruces de tokens no deseados.
- La lista de 27.618 tokens suprimidos incluye 243 identificadores reservados que el tokenizer compatible no proporciona; su efecto real no esta verificado.
- No se ha comprobado que otros motores de inferencia distintos de MLX lean la misma configuracion.
- Riesgo de alucinacion y sesgos del modelo base: no evaluado en esta variante.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre los datos de calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-zhTW-oQ8e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: `849378c8db0d4537b7c6731738147378729d8920`
- Informe de cuantizacion incluido en el repo: `oq_imatrix_report.json`
- Configuracion de chino tradicional incluida en el repo: `zhTW/`
