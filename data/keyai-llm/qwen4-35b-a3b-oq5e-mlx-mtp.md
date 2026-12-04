# KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP

## Resumen

Qwen4-35B-A3B-oQ5e-MLX-MTP es una distribucion cuantizada y optimizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por KeyAI-LLM. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura Mixture-of-Experts que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce la presion sobre el ancho de banda de memoria y mantiene una eficiencia computacional alta.

La particularidad de esta version es su orientacion a Apple Silicon: los pesos estan en formato MLX con cuantizacion de 5 bits (esquema oQ5e) guiada por una matriz de importancia (imatrix) calculada para preservar la precision en tareas de codigo, tool-use estructurado, razonamiento visual y flujos agenticos. Ademas, conserva los modulos de Multi-Token Prediction (MTP) del modelo base, lo que habilita decodificacion especulativa en runtimes compatibles.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo MoE multimodal de 35.000 millones de parametros en un Mac con memoria unificada de 36 GB o mas, sin depender de GPUs dedicadas. La licencia Apache 2.0 facilita su uso comercial. No se dispone de datos publicos de descargas ni de validacion independiente de esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision; incluye modulos Multi-Token Prediction (MTP) |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | hasta 128k tokens (mencionado para configuracion recomendada; no se detalla el maximo oficial) |
| Tipos de cuantizacion | oQ5e (5 bits optimizado con imatrix); no se listan otras variantes en esta release |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado, compatible con mlx-vlm y oMLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con enrutamiento por token que activa unos 3.000 millones de parametros de los 35.000 millones totales, lo que permite un throughput alto con un coste computacional por token relativamente bajo. Incorpora capacidad de vision (procesamiento image-text-to-text) y modulos de Multi-Token Prediction (MTP) que predicen varios tokens por paso y habilitan decodificacion especulativa en runtimes que los soportan.

Esta release no reentrena el modelo: aplica una conversion a MLX y una cuantizacion de 5 bits denominada oQ5e, guiada por una matriz de importancia (imatrix) calculada con oMLX. La imatrix se usa para proteger los pesos criticos de enrutamiento del MoE, los componentes de proyeccion visual y las representaciones asociadas a codigo y razonamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Procesamiento de vision: descripcion de imagenes, razonamiento visual y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Generacion de codigo y soporte de tool calling / function calling estructurado.
- Flujos agenticos y razonamiento multi-paso, con soporte de decodificacion especulativa via MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Procesamiento de multiples imagenes y contexto largo (hasta 128k tokens en configuracion recomendada).
- Integracion con oMLX Desktop y con la libreria mlx-vlm para inferencia en Apple Silicon.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo con tool calling integrado, aprovechando la cuantizacion de 5 bits para caber en memoria unificada de 36-48 GB y la decodificacion especulativa MTP para reducir latencia por token.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre capturas, graficos o diagramas combinados con texto, usando el pipeline image-text-to-text y contexto de hasta 128k tokens para documentos extensos.
- Agentes automatizados de escritorio: integracion en oMLX Desktop para tareas multi-paso con llamadas a herramientas, adecuado por su soporte de tool-use estructurado y MTP para acelerar la generacion en bucles agenticos.
- Atencion al cliente con contexto largo: gestion de conversaciones multi-turno con historial extenso gracias a la ventana de contexto y a la eficiencia del MoE (solo ~3B parametros activos por token).
- Prototipado de aplicaciones multimodales en local: uso via Python API (mlx_vlm) para validar pipelines de vision-lenguaje antes de desplegar en infraestructura mayor.
- Razonamiento visual en entornos sin GPU dedicada: procesamiento de imagenes y preguntas sobre ellas en equipos Apple Silicon, sin depender de CUDA ni de servicios en la nube.
- Evaluacion de modelos en investigacion: experimentacion con decodificacion especulativa y cuantizacion imatrix en un MoE multimodal de 35B, comparando fidelidad frente al modelo base.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) que referencia Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numericos no estan disponibles en formato textual en la informacion proporcionada, por lo que no se pueden reproducir en tabla. No se han publicado resultados de benchmarks especificos de esta cuantizacion oQ5e en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en Apple Silicon (contextos estandar y resoluciones moderadas).
- Memoria unificada recomendada: 48-64 GB o mas para contexto largo (hasta 128k tokens), multiples imagenes y throughput concurrente alto.
- Plataforma: exclusivamente Apple Silicon con memoria unificada; no se soportan GPUs NVIDIA ni CUDA.
- Despliegue: mlx-vlm (CLI y Python API), oMLX Desktop y librerias mlx / omlx.
- Aceleracion: activar Multi-Token Prediction (MTP) o decodificacion especulativa en el runtime para maximizar el throughput de tokens.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP | 35B (MoE) | ~3B | hasta 128k (recomendado) | MLX 5-bit | Apache 2.0 | Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | ~3B | no disponible | safetensors | Apache 2.0 | GPU / multiples |
| Otras cuantizaciones GGUF del mismo base | 35B (MoE) | ~3B | depende del runtime | GGUF | Apache 2.0 | CPU / GPU / Apple |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con memoria unificada; no es desplegable en GPUs NVIDIA ni en entornos CUDA.
- La cuantizacion de 5 bits puede introducir degradacion de precision frente al modelo base, aunque la imatrix busca minimizarla; no hay validacion independiente publicada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta release.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El contexto de 128k tokens requiere 48-64 GB de memoria unificada; en 36 GB el contexto util sera menor.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni reportes de uso en produccion.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base Qwen4-35B-A3B para usos comerciales especificos.
- Los parametros de muestreo recomendados difieren entre modo thinking y no-thinking; usar los valores incorrectos puede degradar la calidad de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis (fuente de varios benchmarks citados): https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
