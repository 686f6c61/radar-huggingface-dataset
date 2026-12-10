# drofn/Nanbeige4.3-3B-QAT-8GB-GGUF

## Resumen

Nanbeige4.3-3B-QAT-8GB-GGUF es una distribucion en formato GGUF del checkpoint INT4 con entrenamiento consciente de cuantizacion (QAT) publicado por Nanbeige, preparada por el usuario drofn para su ejecucion en llama.cpp sobre tarjetas graficas de 8 GB de VRAM. El modelo base es Nanbeige/Nanbeige4.3-3B-INT4, un transformer de aproximadamente 4.170 millones de parametros totales segun los datos de safetensors, orientado a generacion de texto conversacional. Su interes practico radica en que traslada los pesos INT4 asimetricos originales (grupos de 32) a bloques nativos Q4_1 de llama.cpp sin recalibrar ni recuantizar, lo que preserva la calidad del entrenamiento QAT.

El paquete incluye scripts de lanzamiento para bash y PowerShell, con perfiles de contexto de 32K con draft especulativo, 32K sin draft y 48K sin draft, ademas de un servidor compatible con la API de OpenAI. Segun las mediciones del autor en una RTX 4060 de 8 GB, el perfil por defecto alcanza 102 tokens/s en prompts cortos de matematicas y codigo, frente a 47 tokens/s sin el draft, lo que supone una aceleracion de 2,16x gracias al modelo borrador DFlash2.

La relevancia actual del modelo es doble: por un lado demuestra que es viable servir un modelo de 3B con contexto de 32K y decodificacion especulativa dentro del presupuesto de VRAM de una GPU de consumo de gama media; por otro, valida una ruta de conversion limpia entre cuantizaciones QAT propietarias y formatos estandar de llama.cpp, un problema recurrente en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige 4.3), pesos INT4 QAT convertidos a bloques Q4_1/Q8_0 de llama.cpp |
| Parametros totales | 4.169.800.704 (aprox. 4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K por defecto con draft; 48K sin draft segun los perfiles incluidos |
| Tipos de cuantizacion | INT4 asimetrico QAT (grupos de 32) mapeado a Q4_1; INT8 simetrico (grupos de 128) mapeado a Q8_0; embeddings y cabeza de salida en Q6_K; cache KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 2.950.998.656 bytes, 2,75 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Nanbeige 4.3 con aproximadamente 4,17B de parametros. El checkpoint original fue entrenado con cuantizacion consciente (QAT) en INT4, con grupos asimetricos de 32 elementos para los pesos principales y grupos simetricos de 128 en INT8 para otras capas. Esta distribucion GGUF no recuantiza: copia directamente los valores INT4 entrenados a los bloques Q4_1 de llama.cpp, que coinciden exactamente en geometria, y los INT8 a bloques Q8_0. La unica intervencion del autor de la conversion es la cuantizacion a Q6_K del token embedding y la cabeza de salida, que en la release original permanecian en BF16. No se uso fichero imatrix porque, al tratarse de pesos ya entrenados en INT4, no hay nada que calibrar.

El paquete incorpora decodificacion especulativa mediante el modelo borrador DFlash2 de Nanbeige (convertido a GGUF por un tercero, aj9o9/Nanbeige4.3-3B-Dflash2-GGUF, fijado a un commit concreto y verificado por SHA-256). Los scripts de lanzamiento activan `--spec-type draft-dflash2` con hasta 7 tokens borrador por paso. Los flags por defecto incluyen `-ngl 99`, atencion flash activada, cache KV en q8_0, plantilla Jinja y formato de razonamiento deepseek, con temperatura 0,6, top-p 0,95 y top-k 20, valores tomados del `generation_config.json` de Nanbeige. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens (48K sin draft).
- Razonamiento en prompts cortos de matematicas y codigo, segun las pruebas de velocidad del autor.
- Recuperacion en contexto largo: el perfil por defecto supero 15 de 15 casos de la prueba de aguja (needle) del autor con 32K de contexto y el draft cargado.
- Servidor compatible con la API de OpenAI mediante `llama-server`, lo que facilita la integracion con clientes existentes.
- Soporte de formato de razonamiento deepseek (`--reasoning-format deepseek`) y plantillas Jinja.
- Decodificacion especulativa con modelo borrador DFlash2 para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 8 GB: el perfil de 32K con draft permite mantener conversaciones largas con latencia baja (102 tokens/s en RTX 4060) sin depender de la nube.
- Generacion de codigo en entornos con recursos limitados: el modelo responde a prompts de codigo con buena velocidad y puede servirse mediante la API compatible de OpenAI para integrarse en editores o pipelines internos.
- Recuperacion aumentada (RAG) sobre documentos extensos: los 32K de contexto y el resultado 15/15 en la prueba de aguja lo hacen apto para inyectar varios documentos y formular preguntas sobre ellos.
- Prototipado rapido de agentes conversacionales: el servidor OpenAI-compatible y el formato de razonamiento deepseek permiten conectar frameworks de agentes sin adaptadores adicionales.
- Despliegue en portatiles gaming o equipos de desarrollo con RTX 4060: el perfil `32k-nodraft` reduce el pico de VRAM en 1.370 MiB respecto al perfil por defecto, lo que deja margen cuando la GPU tambien controla el escritorio.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete incluye scripts de medicion y datos brutos que permiten reproducir la comparativa entre 47 y 102 tokens/s con y sin draft.
- Servicio de inferencia de bajo coste en produccion pequena: al caber en una unica GPU de consumo y ofrecer API estandar, puede desplegarse como backend de chatbots internos o herramientas de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta mediciones de velocidad y de recuperacion en contexto largo:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion con draft | 102 tokens/s | RTX 4060 8 GB, 32K contexto, prompts cortos de matematicas y codigo |
| Velocidad de generacion sin draft | 47 tokens/s | RTX 4060 8 GB, mismas condiciones |
| Aceleracion por decodificacion especulativa | 2,16x | Respecto al perfil sin draft |
| Prueba de aguja (needle) | 15/15 aciertos | 32K contexto con draft cargado |
| VRAM compartida observada | 112-206 MiB | Proceso llama-server con cache de prompt desactivada |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 2,75 GiB; con cache KV en q8_0 y contexto de 32K el perfil por defecto cabe en 8 GB, y el perfil `32k-nodraft` reduce el pico en 1.370 MiB.
- GPU recomendadas: RTX 4060 8 GB (probada por el autor); cualquier GPU NVIDIA con 8 GB o mas deberia funcionar con los mismos flags.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como la RTX 4060. En GPUs con menos VRAM no hay datos.
- Opciones de despliegue: llama.cpp (probado con la release b13032, que incluye soporte DFlash2) mediante `llama-server`; los scripts `run-8gb.sh` y `run-8gb.ps1` automatizan la descarga, la verificacion SHA-256 y el lanzamiento.
- Latencia y throughput: 102 tokens/s con draft y 47 tokens/s sin draft en RTX 4060 para prompts cortos; no hay datos para otras GPU ni para contextos largos.
- Advertencia de hardware: en Windows, si el modelo no cabe en VRAM se desborda silenciosamente a memoria compartida y la generacion se ralentiza; conviene vigilar la "Shared GPU memory" del proceso en el Administrador de tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QAT-8GB-GGUF (este) | 4,17B | 32K con draft / 48K sin draft | INT4 QAT a Q4_1, Q8_0, Q6_K | Apache-2.0 | Incluye scripts para 8 GB y draft DFlash2 |
| Nanbeige/Nanbeige4.3-3B-INT4 (base) | 4,17B | no disponible | INT4 QAT, embeddings en BF16 | Apache-2.0 | Checkpoint original, sin formato GGUF |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Modelo borrador para decodificacion especulativa |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de la misma categoria. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de 3-4B; no se han publicado evaluaciones de fidelidad factual.
- La cobertura de idiomas no esta documentada; no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del que se uso en el entrenamiento.
- El contexto maximo probado con draft es de 32K; el perfil de 48K funciona sin draft y no se ha validado con decodificacion especulativa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo borrador DFlash2 se descarga de un repositorio de terceros cuya licencia no se detalla en la informacion disponible; conviene verificarla antes de un despliegue en produccion.
- Los scripts solo se han probado en Windows 11 (PowerShell y Git Bash); no se han ejecutado en Linux ni en macOS.
- El desbordamiento silencioso de VRAM en Windows puede degradar el rendimiento sin aviso; es necesario monitorizar la memoria compartida.
- Requiere una build de llama.cpp con soporte DFlash2 (probada la b13032); versiones anteriores pueden no reconocer los flags del draft.
- El rendimiento medido corresponde a una unica GPU (RTX 4060) y a prompts cortos; no hay datos de throughput en contextos largos ni en otras tarjetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drofn/Nanbeige4.3-3B-QAT-8GB-GGUF
- Modelo base INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Modelo borrador DFlash2 original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Conversion GGUF del draft por un tercero: https://huggingface.co/aj9o9/Nanbeige4.3-3B-Dflash2-GGUF
