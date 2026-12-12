# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35 038 millones de parametros logicos en el modulo de lenguaje y un total de 56 823 millones de parametros contando el embedding N-gram, la torre de vision y la cabeza MTP (multi-token prediction). El autor de esta version es el usuario de Hugging Face chimpanzeetaxidriver, que la ha generado con la herramienta oQ (oMLX v0.8.6rc1), un esquema de cuantizacion de precision mixta orientado a ejecucion en Apple Silicon mediante MLX.

El checkpoint ocupa 27,3 GB en disco (25,398 GiB de tensores) y aplica una mezcla agresiva de precisiones: el 56,7 % de los pesos logicos queda en 2 bits afines con grupo de 64, mientras que el embedding N-gram (20 480 millones de parametros, el 36 % del total) se conserva en 4 bits con grupo de 32. El resultado es una media efectiva de 3,185 bits por peso excluyendo el embedding N-gram, o 3,839 bits por peso para el checkpoint completo.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion extrema (por debajo de 4 bits efectivos) sobre un MoE grande con vision y decodificacion especulativa; por otro, advierte de que se trata de un artefacto sin pipeline declarado, sin licencia explicita, sin idiomas documentados y sin descargas ni validacion de la comunidad, por lo que su uso en produccion exige verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tag `qwen4_moe`), con torre de vision y cabeza MTP; pesos cuantizados con oQ (oMLX) |
| Parametros totales | 56 823 261 843 (56,823B); 35,038B corresponden al modulo de lenguaje |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, I64 y N-gram affine 4-bit grupo 32; media efectiva 3,839 bits/peso (3,185 sin el embedding N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `mlx`), repo de 27,3 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Lo unico documentado es la estructura de almacenamiento del checkpoint cuantizado. El modulo de lenguaje concentra 35,038B de parametros logicos en 13,086 GB, el embedding N-gram suma 20,480B en 12,800 GB, la torre de vision aporta 0,447B en 0,893 GB y la cabeza MTP 0,859B en 0,492 GB.

La innovacion tecnica visible es el propio esquema de cuantizacion de oQ: asigna 2 bits a la mayoria de las matrices (32,212B de pesos, 9,375 GiB), reserva 8 bits para 2,689B de pesos (2,661 GiB) y mantiene en BF16 0,470B de pesos. El embedding N-gram se trata aparte con 4 bits y grupo 32, lo que explica que su media efectiva (5,00 bits/peso) sea superior a la del resto. La presencia de una cabeza MTP indica soporte de prediccion multi-token, habitualmente empleada para decodificacion especulativa y aceleracion de la generacion.

## Capacidades

- Generacion de texto y razonamiento: el modulo de lenguaje de 35B parametros logicos es la base del modelo.
- Procesamiento de vision: incluye una torre de vision de 0,447B de parametros, por lo que el checkpoint conserva capacidad multimodal imagen-texto.
- Decodificacion multi-token: la cabeza MTP de 0,859B permite prediccion de varios tokens por paso, orientada a reducir latencia.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.
- Ejecucion en Apple Silicon: al estar en formato MLX, esta pensado para `mlx-lm` y hardware de Apple.

## Casos de uso

- Prototipado local en Mac con memoria unificada: el checkpoint de 27,3 GB cabe en equipos Apple Silicon de 32 GB o mas, lo que permite probar un MoE de 35B en un portatil o Mac Studio sin GPU dedicada.
- Evaluacion de cuantizacion extrema: util para investigadores que quieran medir la degradacion de calidad de un MoE a 3,839 bits/peso frente al modelo original en BF16.
- Experimentos de decodificacion especulativa: la cabeza MTP permite comparar latencia y throughput con y sin prediccion multi-token en `mlx-lm`.
- Tareas multimodales ligeras en local: la torre de vision permite describir imagenes o responder preguntas sobre ellas sin salir del equipo, util para demos y pruebas de concepto.
- Generacion de texto offline: escenarios de privacidad estricta donde no se puede enviar datos a una API, con la advertencia de que la licencia no esta declarada.
- Investigacion sobre embeddings N-gram: el tratamiento separado del embedding (4 bits, grupo 32, 20,480B de parametros) lo convierte en un caso de estudio para analizar el impacto de la cuantizacion en tablas de embeddings grandes.
- Benchmarking de herramientas oQ/oMLX: sirve como artefacto de referencia para validar versiones de la herramienta de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tablas de distribucion de bits y desglose de almacenamiento, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria estimada: 27,3 GB de pesos en disco; en ejecucion hay que sumar la cache KV y el overhead del runtime, por lo que se recomienda al menos 32 GB de memoria unificada.
- GPU recomendadas: no aplica en el sentido habitual; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y superiores). No se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es directamente utilizable sin conversion de formato.
- Opciones de despliegue: `mlx-lm` es el runtime natural; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la cuantizacion affine de oQ no es un formato GGUF estandar.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere optimizacion de velocidad, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-mtp (este) | 56,823B totales / 35,038B LM | no disponible | Mixta, 3,839 bits/peso | no disponible | MLX, 0 descargas |
| Modelo base Qwen4-35B-A3B | no disponible | no disponible | BF16 presumiblemente | no disponible | no disponible en esta busqueda |
| Otras cuantizaciones MLX de MoE (genericas) | variable | variable | 4-bit o 8-bit tipicas | variable | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, lo que impide asumir que se pueda desplegar en produccion.
- Artefacto sin validacion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que el checkpoint funcione correctamente.
- Cuantizacion agresiva: 2 bits en el 56,7 % de los pesos logicos puede degradar de forma notable la calidad frente al modelo original; no hay benchmarks que lo cuantifiquen.
- Sin datos de sesgos ni alucinacion: la model card no documenta evaluaciones de seguridad, sesgo o tasas de alucinacion.
- Idiomas y contexto desconocidos: no se puede planificar su uso multilingue ni con ventanas largas sin verificar el modelo base.
- Dependencia de ecosistema: el formato oQ/MLX limita el despliegue a Apple Silicon y a versiones concretas de oMLX (v0.8.6rc1), con riesgo de incompatibilidad futura.
- Autor unico sin trayectoria verificable: conviene auditar los tensores y comparar salidas con el modelo base antes de cualquier uso serio.
- Fecha de creacion futura en los metadatos (2026-12-12): inconsistencia que sugiere revisar la procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-mtp
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo base: no disponible
- Demo o espacio asociado: no disponible
