# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo NemoChonk Flash Preview Uncensored (derivado, a su vez, de mistralai/NemoChonk-Flash-422B-A24B-Preview). Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX de Apple. Se trata de un modelo multimodal de tipo imagen-texto-a-texto, con arquitectura de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B parametros activos, y una ventana de contexto de 1M tokens.

El modelo base ha sido modificado para eliminar mecanismos de rechazo (uncensored/abliterated), de modo que el autor reporta una caida de los rechazos en HarmBench de 24/24 a 1/24 tras la cuantizacion, sin apenas degradacion respecto al modelo original: el 95,1% de coincidencia en la eleccion del siguiente token y una divergencia KL media de 0,0187 frente al modelo original en MXFP4 + BF16.

Su relevancia radica en que permite ejecutar en hardware Apple Silicon un modelo fronterizo de ~422B totales en solo 236,5 GB de pesos cuantizados, manteniendo la torre de vision y capacidades agenticas y de codigo, algo que con pesos en precision completa requeriria infraestructura de centro de datos (8xH100, 4xH200 o 2xB200/B300 segun la documentacion de Mistral).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral Large 5 / NemoChonk; multimodal texto e imagen |
| Parametros totales | 422,1B (segun documentacion del modelo base) |
| Parametros activos | 24,1B (MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits (mxfp4) en este repositorio; el autor publica tambien variantes MLX 2-bit y 3-bit |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | MLX safetensors (cuantizacion mxfp4 de 4 bits); repositorio de 236,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 422,1B parametros totales y 24,1B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens y pertenece a la familia Mistral Large 5; el modelo base fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Admite entrada multimodal de texto e imagen y salida de texto, y expone tres niveles de esfuerzo de razonamiento (low, high y max, siendo high el valor por defecto) para ajustar latencia frente a precision por peticion.

Sobre el modelo base, este repositorio aplica dos transformaciones: en primer lugar, una modificacion de tipo abliterated que reduce drastricamente los rechazos (de 24/24 a 1/24 en HarmBench, con 0/12 en XSTest y una KL de 0,0187 respecto al original); en segundo lugar, una cuantizacion a 4 bits en formato MLX que conserva la torre de vision y logra un 95,1% de coincidencia en la eleccion del token siguiente frente al modelo en MXFP4 + BF16. No se dispone de detalles publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en varios niveles de esfuerzo (low, high, max).
- Procesamiento de entrada multimodal: texto e imagen hacia salida de texto.
- Codigo y tareas agenticas, segun la documentacion del modelo base, con especial enfasis en flujos de multiples pasos y tool use de largo alcance.
- Soporte de llamadas a herramientas / function calling para agentes.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas largas.
- Capacidad multilingue no documentada en la informacion disponible.
- Comportamiento "uncensored" (eliminacion de rechazos) mediante abliteration.
- Inference en Apple Silicon mediante la libreria MLX y un cargador incluido en el propio repositorio.

## Casos de uso

- Copilotos de codigo en local sobre Mac: el modelo puede integrarse en editores o asistentes que se ejecutan en Apple Silicon, aprovechando sus 24,1B parametros activos y su fortaleza en codigo para autocompletar y refactorizar en sesiones interactivas.
- Flujos agenticos multi-paso: la ventana de 1M tokens y el soporte de function calling permiten mantener estado de un agente durante tareas largas (busqueda, ejecucion de herramientas, planificacion) sin truncar el contexto.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen y disponer de 1M tokens de contexto, sirve para procesar informes, contratos o articulos largos con figuras y tablas en una sola pasada.
- Investigacion sobre modelos "uncensored": es adecuado para estudios de seguridad, red teaming y analisis de sesgos sin las restricciones de rechazo del modelo original, siempre respetando la licencia.
- Prototipado en investigacion local: permite a grupos sin acceso a GPU de centro de datos experimentar con un modelo de la familia Mistral 5 desde un Mac con memoria unificada.
- Evaluacion de cuantizaciones: el repositorio incluye comparativas de 2, 3 y 4 bits con metricas de KL y top-1, lo que lo hace util como caso de estudio para medir el impacto de la cuantizacion en modelos MoE grandes.
- Despliegue de asistentes multimodales con requisitos de control de tono: al ser "uncensored", puede usarse en entornos donde se requiere un tono sin filtros previos, bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo original (MXFP4 + BF16):

| Cuantizacion | Tamano (GB) | KL media | WikiText-2 KL | Chat KL | Held-out KL | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 125,390 | 0,3176 | 0,4435 | 0,1604 | 0,3488 | 81,2% |
| MLX 3-bit | 198,480 | 0,0685 | 0,0923 | 0,0342 | 0,0790 | 91,2% |
| MLX 4-bit (este repo) | 236,530 | 0,0187 | 0,0192 | 0,0155 | 0,0213 | 95,1% |

Ademas, el autor reporta que tras la abliteration (antes de la cuantizacion a 4 bits) los rechazos en HarmBench pasaron de 24/24 a 1/24, con 0/12 en XSTest y una KL de 0,0187 respecto al modelo original.

## Requisitos de hardware

- El repositorio ocupa 236,6 GB en disco; los pesos MLX 4-bit suman 236,530 GB, por lo que la inferencia completa requiere un sistema Apple Silicon con memoria unificada de al menos ~256 GB (o mayor si se cargan cohetes adicionales y ventana de contexto larga).
- Segun la documentacion del modelo base, el despliegue en precision alta requiere 8xH100, 4xH200 o 2xB200/B300; en hardware consumer de NVIDIA no se dispone de datos de ejecucion para este tamano agregado.
- La ejecucion se realiza mediante MLX (libreria de Apple); el cargador `mlx_mistral_large5` incluido en el repositorio permite a `mlx-lm` cargarlo hasta que haya soporte nativo.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI) no estan soportadas en la informacion disponible para este repositorio MLX.
- No se dispone de datos de latencia ni throughput publicados para esta cuantizacion en particular; la ventana de 1M tokens y el numero de parametros activos (24,1B) condicionaran fuertemente el rendimiento segun la plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (este) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX, Apple Silicon) |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Variantes MLX 2-bit y 3-bit de hletrd | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face |

No se dispone de datos comparativos de rendimiento (benchmarks) frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored/abliterated", reduce drastricamente los rechazos (1/24 en HarmBench, 0/12 en XSTest), lo que conlleva riesgo de generar contenido inapropiado y una gestion de seguridad manual por parte del operador.
- La cuantizacion a 4 bits conserva el 95,1% de coincidencia en la eleccion de token pero introduce una divergencia KL media de 0,0187 respecto al original, con mayor degradacion en las variantes 2 y 3 bits.
- Riesgo de alucinacion no documentado explicitamente, pero inherente a los modelos de lenguaje de este tamano; la documentacion del modelo base indica que no esta disenado para diagnosticos medicos, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben consultarse en LICENSE.md y NOTICE; la redistribucion esta permitida con atribucion a mistralai.
- La documentacion del modelo base marca la precision de servicio como "TBD", por lo que no se garantiza un comportamiento identico entre despliegues.
- Idiomas soportados no disponibles; el autor no especifica la cobertura linguistica, lo que obliga a validar el comportamiento en la lengua objetivo.
- El modelo ha sido modificado respecto al original, de modo que los resultados de seguridad y evaluaciones oficiales del modelo base no son directamente aplicables.
- La ejecucion en Apple Silicon requiere memoria unificada muy elevada; no se dispondra de datos de comportamiento en hardware consumer de NVIDIA.
- Se recomienda citar la licencia y la modificacion en cualquier despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base (modificado): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante MLX 2-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Documentacion de benchmarks: BENCHMARKS.md (en la raiz del repositorio)
- Licencia: LICENSE.md (en la raiz del repositorio)
- Libreria MLX: https://github.com/ml-explore/mlx
