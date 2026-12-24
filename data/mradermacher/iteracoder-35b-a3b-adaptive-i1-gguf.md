# mradermacher/IteraCoder-35B-A3B-Adaptive-i1-GGUF

## Resumen

IteraCoder-35B-A3B-Adaptive-i1-GGUF es la version cuantizada en formato GGUF, generada con tecnicas de imatrix, del modelo IteraCoder-35B-A3B-Adaptive de IteraCompute. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B), derivado de la familia Qwen3.6 y especializado en generacion de codigo, uso de herramientas y flujos de agentes.

El modelo base ha sido ajustado mediante una combinacion de tecnicas: SFT sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, seguido de optimizacion por preferencias (ORPO) y aprendizaje por refuerzo con recompensas verificables (RLVR/GRPO). Ademas incorpora un modo de razonamiento adaptativo (adaptive thinking) que ajusta el esfuerzo de computo segun la tarea. La cuantizacion i1 de mradermacher aplica pesos ponderados por imatrix para preservar la calidad en rangos de cuantizacion bajos, ofreciendo desde IQ1_S (7,9 GB) hasta Q6_K (29,3 GB).

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantizaciones de 4 bits (en torno a 20-22 GB), manteniendo capacidades orientadas a agentes, tool calling y codigo, con licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen3.6 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas variantes i1 con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de tipo transformer, con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. La nomenclatura y las etiquetas (qwen3.6, moe) indican que la arquitectura base proviene de la familia Qwen3.6.

El proceso de entrenamiento del modelo base incluye varias fases: SFT sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, optimizacion por preferencias con ORPO (Odds Ratio Preference Optimization), y aprendizaje por refuerzo con recompensas verificables mediante RLVR y GRPO. Las etiquetas rslora y loraplus sugieren el uso de tecnicas de ajuste fino eficiente en parametros. El modelo incorpora un modo de razonamiento adaptativo (adaptive-thinking) que permite ajustar la profundidad del razonamiento segun la tarea, y etiquetas think para separar el proceso de razonamiento de la respuesta final. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Generacion y asistencia de codigo (etiqueta coding).
- Uso de herramientas y function calling (etiqueta tool-use).
- Flujos de agentes y razonamiento multi-paso (etiqueta agent).
- Modo de razonamiento adaptativo (adaptive-thinking), con etiquetas think para el proceso interno.
- Capacidades de vision segun la model card del cuantizador, que indica que los archivos mmproj se encuentran en el repositorio estatico.
- Compatibilidad con vLLM y SGLang para despliegue de alto rendimiento.

## Casos de uso

- Asistente de codigo integrado en IDE: el modelo puede completar y revisar codigo en lenguajes habituales, y su tamano activo de ~3B permite respuestas rapidas en local con cuantizaciones Q4_K_M.
- Agente autonomo de desarrollo: gracias al soporte de tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas (ejecucion de tests, lectura de ficheros, consultas a APIs) en tareas de refactorizacion o depuracion.
- Automatizacion de pipelines CI/CD: puede generar parches, revisar pull requests y proponer correcciones con razonamiento adaptativo, ajustando el esfuerzo segun la complejidad del cambio.
- Chatbot tecnico en ingles y chino: soporte bilingue para documentacion, soporte de producto y atencion tecnica en ambos idiomas.
- Generacion de scripts y consultas: creacion de scripts de shell, SQL y configuraciones de infraestructura con validacion mediante herramientas.
- Prototipado en estaciones de trabajo con GPU de consumo: al caber en cuantizaciones de 20-22 GB, permite experimentar con un MoE de 35B en equipos con RTX 4090 o similares sin depender de la nube.
- Analisis de imagenes y documentos tecnicos: si se cargan los archivos mmproj del repositorio estatico, puede procesar capturas de pantalla o diagramas junto con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~7,9 GB; IQ2_M ~12,1 GB; IQ3_M ~15,9 GB; IQ4_XS ~19,3 GB; Q4_K_M ~21,8 GB; Q5_K_M ~25,5 GB; Q6_K ~29,3 GB (mas overhead de contexto KV cache).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones de hasta ~22 GB; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y SGLang (el modelo base es compatible con vLLM y SGLang; las cuantizaciones GGUF se ejecutan con llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive-i1-GGUF | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Especializado en codigo, agentes y tool use; razonamiento adaptativo |
| IteraCoder-35B-A3B-Adaptive (base) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (formato HF) | Version sin cuantizar del mismo modelo |
| IteraCoder-35B-A3B-Adaptive-GGUF (estatico) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix; incluye mmproj de vision |
| Qwen3.6 (familia base) | no disponible | no disponible | no disponible | no disponible | Arquitectura base declarada en las etiquetas |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de codigo y agentes conviene validar las salidas con herramientas y tests.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones conocidas adicionales.
- Caveats para produccion: las cuantizaciones por debajo de Q3 degradan notablemente la calidad (la propia model card advierte de "very low quality" en Q2_K_S y "lower quality" en IQ3_XXS); para produccion se recomienda Q4_K_M o superior. La cuantizacion i1 con imatrix puede diferir ligeramente de las cuantizaciones estaticas. Los archivos mmproj de vision no estan en este repositorio sino en el estatico, por lo que la vision requiere descargarlos aparte. El modelo es una cuantizacion de terceros (mradermacher), no la version oficial del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#IteraCoder-35B-A3B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
