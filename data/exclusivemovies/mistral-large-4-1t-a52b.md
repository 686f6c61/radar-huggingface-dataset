# ExclusiveMovies/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 (apodado "Le Chonk") es el modelo mas grande publicado por Mistral AI hasta la fecha: un modelo de mezcla de expertos (MoE) de aproximadamente 1 billon (1T) de parametros totales con unos 52.000 millones de parametros activos por token. Es nativamente multimodal (acepta texto e imagen como entrada y devuelve texto) y soporta una ventana de contexto de 1M de tokens. Segun la model card, fue entrenado desde cero en 3.800 GPU NVIDIA Grace Blackwell en los propios centros de datos de Mistral en Europa.

El checkpoint alojado en este repositorio, `ExclusiveMovies/Mistral-Large-4-1T-A52B`, empaqueta el lanzamiento de 1T/A52B integrando de forma adicional una cabeza de decodificacion especulativa DSpark embebida. El modelo unifica seguimiento de instrucciones, razonamiento configurable en tres niveles, generacion de codigo y flujos agente (tool calling, JSON estricto) en un unico conjunto de pesos, con especial enfasis en ciberseguridad, finanzas y derecho, y un encoder de vision de estilo Pixtral.

Su relevancia actual radica en ser uno de los mayores modelos abiertos multimodales con contexto de 1M y licencia abierta para uso comercial (no asi para operar un negocio de Model-as-a-Service sin licencia adicional). El peso de las indicaciones de rendimiento recae en benchmarks de terceros (Artificial Analysis), sin resultados propios de MMLU, HumanEval o GSM8K en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (128 expertos enrutados, 4 activos/token + 1 compartido); encoder de vision estilo Pixtral para entrada |
| Parametros totales | ~1 billon (1T) |
| Parametros activos | ~49.000 millones por token (52.000 millones incluyendo embeddings y capas de salida) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | fp8 (tag del repo); checkpoint NVFP4 oficial adicional; compatibilidad con llama.cpp (GGUF) y backends vLLM/SGLang |
| Idiomas soportados | 160+ idiomas declarados, incluidas todas las lenguas oficiales de la UE; los 38 codigos listados en la ficha (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl) |
| Licencia | Mistral Ecosystem Open-Weight License (variante de MIT; exige licencia comercial separada para Model-as-a-Service) |
| Formato de pesos | safetensors (repo de 1060,6 GB); disponible GGUF/NVFP4 para variantes reducidas o cuantas |

## Arquitectura y entrenamiento

Mistral Large 4 es un modelo de mezcla de expertos de grano fino: 128 expertos enrutados con 4 activos por token y 1 experto compartido, lo que resulta en ~52.000 millones de parametros activos sobre un total cercano a 1T. La entrada multimodal se gestiona mediante un encoder de vision de estilo Pixtral disenado para manejar tamanos de imagen y ratios de aspecto variables. El checkpoint incluye una cabeza de decodificacion especulativa DSpark embebida para acelerar la generacion autoregresiva.

Segun la model card, el entrenamiento se hizo desde cero en 3.800 GPU verdes Grace Blackwell en centros de datos propios de Mistral en Europa. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF/DPO; el informe tecnico enlazado (`assets/technical_report.pdf`) es la fuente para esos datos. El modelo permite configurar el esfuerzo de razonamiento (`low`, `medium`, `high`; por defecto `high`) por peticion, con parametros de muestreo recomendados `temperature=1.0` y `top_p=0.95`.

## Capacidades

- Generacion de texto con seguimiento de instrucciones y adherencia a system prompt.
- Razonamiento de multiples pasos con tres niveles configurables por peticion (`low`, `medium`, `high`).
- Generacion de codigo y capacidades de agente de programacion (coding agent).
- Vision: analisis de imagenes, graficos, planos tecnicos y documentos, con visual grounding de referencia entre modelos abiertos declarada por el autor.
- Tool calling / function calling nativo, salida JSON y enforcement estricto de JSON Schema.
- Flujos agente de multiples pasos mediante orquestacion de herramientas y modo razonamiento.
- Multilingue nativo en 160+ idiomas, incluidas todas las lenguas oficiales de la UE.
- Especial enfasis en ciberseguridad, finanzas y derecho (con rechazo de peticiones maliciosas).
- Ventana de contexto de 1M de tokens para cargas de contexto largo.

## Casos de uso

- Agentes de programacion autonomos: el modelo integra function calling y JSON Schema estricto, y la model card reporta un uso de un 47% menos de tokens por tarea en el Artificial Analysis Coding Agent Index, lo que reduce el coste de ejecucion a escala en pipelines de CI/CD y tareas de refactorizacion.
- Analisis documental y de planos tecnicos: el encoder de vision permite procesar documentos, graficos y planos con grounding visual, adecuado para extraccion y QA sobre documentacion conversacional de ingenieria.
- Atencion al cliente multilingue de contexto largo: con 1M de tokens y fluidez declarada en 160+ idiomas, el modelo puede gestionar conversaciones multi-turno y consultas que requieran cargar historial y politicas extensas.
- Copiloto agente en ciberseguridad: el modelo declara rendimiento de referencia entre pesos abiertos para tareas de seguridad y rechaza peticiones maliciosas; se integraria como asistente de triaje con herramientas en lazo de razonamiento alto.
- Generacion y validacion de JSON en integraciones: el enforcement de JSON Schema permite producir salidas estructuradas consumibles por APIs y ETL, reduciendo postprocesado en integraciones empresariales.
- Razonamiento financiero y legal: la model card declara buen rendimiento en finanzas y derecho; se usaria como analista asistido sobre expedientes y estados financieros con periodo de contexto extendido.
- Analisis multimodal a escala de 1M tokens: combinacion de imagenes y contexto masivo para revisiones largas de contratos, informes o repositorios, donde un contexto reducido obligaria a trocear.

## Benchmarks y rendimiento

| Benchmark | Mistral Large 4 | Modelo comparado | Fuente |
|---|---|---|---|
| Artificial Analysis Coding Agent Index | 48% (47% menos tokens por tarea) | GLM-5.3 (practicamente empatado) | Model card / AA |
| Artificial Analysis Intelligence Index v5 | 26 (mejor entre pesos abiertos occidentales) | Modelos abiertos chinos (superiores en el indice agregado) | Model card / AA |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite al blog y al informe tecnico para ciberseguridad, finanzas y derecho.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 1.060,6 GB; el checkpoint oficial NVFP4 (formato NVIDIA Blackwell) tiene huella considerablemente menor; con cuantizacion fp8/GGUF se reduce frente al fp16 pero sigue exigiendo un cluster multinodo.
- GPU recomendadas: NVIDIA Grace Blackwell (entrenamiento declarado sobre 3.800 unidades) y por tanto H100/B200 para servir a escala; NVFP4 esta dirigido a GPU Blackwell y soporta vLLM y SGLang.
- GPU de consumo: la variante de 1T no cabe en consumer GPU; con cuantizaciones GGUF de baja precision puede ser servida en configuraciones multigpu o con offload, sin datos de rendimiento publicados en la info disponible.
- Opciones de despliegue: vLLM, SGLang, llama.cpp, transformers; frameworks con soporte explicito en tags.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabeza especulativa DSpark embebida y el checkpoint NVFP4 reducen el coste frente a fp16 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 (1T / 52B activos) | 1T MoE | 1M tokens | Coding Agent Index 48% (47% menos tokens); Intelligence Index 26 | Mistral Ecosystem Open-Weight (MIT modificada, restriccion MaaS) | Pesos en HF (fp8, NVFP4), API mistral-large-4 |
| GLM-5.3 | no disponible | no disponible | Practicamente empatado en Coding Agent Index segun la model card | no disponible | no disponible |
| Modelos abiertos de origen chino (agregado AA Intelligence Index v5) | no disponible | no disponible | Puntuacion superior al agregado de ML4 | no disponible | no disponible |

Solo se dispone de comparativa cualitativa a partir del blog y de la model card; no hay cifras de otros modelos en la informacion disponible para tabular parametros, contexto o licencia.

## Limitaciones y advertencias

- Licencia: Mistral Ecosystem Open-Weight License permite uso comercial de forma general, pero operar un negocio de Model-as-a-Service requiere licencia comercial separada con Mistral.
- Contexto: la ventana de 1M es declarada, pero no se ofrecen datos de degradacion de calidad en extremos; con un modelo MoE de 1T, atender ese contexto encarece la inferencia.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el modelo esta entrenado en 160+ idiomas con enfasis europeo, con posibles desbalances.
- Alucinacion: no se aportan tasas de alucinacion; el modo razonamiento `high` y la salida JSON estricta reducen errores estructurales pero no garantizan veracidad.
- Idiomas: la model card declara fluidez en 160+ idiomas; no se detalla el rendimiento por idioma ni evaluaciones, por lo que el soporte para lenguas menos frecuentes no esta cuantificado.
- Entrenamiento y datos: no se publican en la info disponible el numero de tokens, composicion del dataset ni fases de alineacion (RLHF/DPO), lo que limita evaluar sesgos o contaminacion.
- Rendimiento reportado: los indices de Artificial Analysis son de terceros y no estan reproducidos en la model card con tablas detalladas por tarea; faltan benchmarks estandar (MMLU, HumanEval, GSM8K).
- Hardware: requiere clusters grandes (1.060,6 GB de pesos en fp16), por lo que en produccion se debe asumir infraestructura multinodo o el checkpoint NVFP4.
- Vision: aunque se declara ground truth visual estado del arte, no hay metricas publicadas en la info disponible.
- Restricciones de uso: la model card declara que rechaza peticiones maliciosas, lo que puede ocultar falsos negativos en tareas legitimas de ciberseguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/Mistral-Large-4-1T-A52B
- Blog oficial: https://mistral.ai/news/mistral-large-4-oss/
- Informe tecnico (PDF): https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Documentacion de la API: https://docs.mistral.ai/models/mistral-large-4-0
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- Galeria de demos (Le Chonk Gallery): https://mistralai-ml4-le-chonk-gallery.hf.space/
- Agente de programacion Mistral Vibe: https://github.com/mistralai/mistral-vibe
