# ciruai/M5-Max-48-CVQ-Mistral-5-Nano

## Resumen
M5-Max-48-CVQ-Mistral-5-Nano es una cuantizacion especializada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview publicada por el usuario ciruai. Se trata de un modelo de tipo MoE (mixture of experts) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, empaquetado en el formato propietario CVQ v4.0 para su ejecucion en Apple Silicon mediante el software Ciru RCS for Mac.

El objetivo principal es reducir el peso del modelo de 63,3 GB (MXFP4 original) a 34,4 GB, aproximadamente 29 GB menos, comprimiendo los bancos de expertos enrutados a 1,85 bits por peso mientras se preservan el tronco denso, la cache de atencion BF16 y la capacidad de contexto completa de entre 256K y 1M tokens. Con un consumo residente de 32,35 GiB, el modelo cabe en un Mac con 48 GB de RAM unificada.

Es relevante porque permite ejecutar un MoE de casi 100 B en hardware consumer de Apple Silicon con contexto muy largo y decodificacion especulativa hibrida. El autor ha publicado metricas de fidelidad (KL medio de 0,0754 nats frente al original), tasas de decodificacion y resultados de HumanEvalSweep.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con capas de expertos enrutados), 28 capas MoE cuantizadas a CVQ v4.0 |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | 262.144 tokens (preset 48 GB) hasta 1.048.576 tokens (preset Balanced en 64 GB+) |
| Tipos de cuantizacion | CVQ v4.0 a 1,85 bits por peso en expertos enrutados; tronco denso, embeddings y head sin cuantizar; cache de atencion BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (33 ficheros) con manifiesto cvq_manifest.json, params.json y tekken.json |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE derivada de Mistral (base_model: mistralai/NemoChonk-Nano-95B-A7B-Preview). Comprende 95,2 B de parametros totales con 6,7 B activos por token. La cuantizacion CVQ v4.0 actua unicamente sobre las 28 capas de expertos enrutados, comprimiendolas a 1,85 bits por peso, mientras mantiene intactos el tronco denso, los embeddings, la head de salida y la cache de atencion BF16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otra tecnica de alineamiento. Como innovacion tecnica destacable, el empaquetado soporta decodificacion especulativa hibrida (hasta 110-255 tokens/s en M5 Ultra) y procesamiento de prompt con tasas de 6.177 tokens/s en 4K y 6.163 tokens/s en 32K. El autor reporta un estudio de fidelidad frente al original MXFP4 con BF16 denso sobre 65.472 predicciones retenidas: KL medio de 0,07542 nats, acierto top-1 del 91,16 % y top-10 del 99,75 %; en una holdout sellada el KL medio fue de 0,06829 nats.

## Capacidades
- Generacion de texto autoregresiva con razonamiento configurable en cuatro niveles (Low, High, Max) segun preset.
- Generacion de codigo: supera 492 tareas de HumanEvalSweep con una media de 98,17 % en tres pasadas (161/164, 160/164 y 162/164).
- Procesamiento de contexto largo: recuperacion multi-profundidad validada hasta 252.758 tokens (6/6 PASS) en posiciones de 4K, 32K y 253K.
- Soporte multiusuario concurrente: 4 slots con 256K o 8 slots con 1M en presets Balanced.
- Decodificacion especulativa hibrida para acelerar inferencia.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Soporte multilingue: no disponible (idiomas no declarados).
- Capacidades de agentes o multi-step reasoning: el preset "Reasoning (256K)" con nivel Max y limite de salida de 131.072 tokens sugiere soporte, aunque no se detalla tecnicamente.
- Compatibilidad con API compatible OpenAI en el endpoint local http://127.0.0.1:18753/v1/chat/completions.

## Casos de uso
- Autocompletado y generacion de codigo en editor local: el modelo puede atender completaciones mediante los 4 slots concurrentes y su contexto de 256K, con una tasa medida de 259,7 tokens/s en 4-slot coding throughput (HumanEvalSweep) en M5 Ultra.
- Refactorizacion de repositorios completos: la ventana de 256K permite cargar ficheros y contexto de proyecto amplios sin chunking; el preset Balanced de 1M extiende esto a repositorios enormes.
- Asistente de chat con razonamiento largo: el preset Reasoning (256K) con nivel Max y 131.072 tokens de salida permite deliberar sobre problemas complejos con cadenas de razonamiento extensas.
- Recuperacion y analisis de documentos extensos: la validacion de retrieval multi-profundidad hasta ~253K tokens hace al modelo adecuado para RAG sobre contratos, manuales o informes largos.
- Generacion de codigo en pipelines locales: con 33 ficheros safetensors y API estilo OpenAI, puede integrarse en un servidor local para autocompletado o generacion de tests, como en el ejemplo de la model card (funcion Python con tests).
- Investigacion y prototipado en Mac: un Entwickler individual puede ejecutar un MoE de 95 B en un portatil Apple M5 Max sin GPU dedicada, con 34,4 GB de disco y 32,35 GiB de RAM residente.
- Cuantizacion y evaluacion comparativa: el pack incluye metricas de KL y HumanEvalSweep que permiten a investigadores reproducir estudios de fidelidad frente al modelo original MXFP4.

## Benchmarks y rendimiento
La model card reporta resultados del autor, medidos en un M5 Ultra de 512 GiB con Metal 4.1 (las cifras para 48 GB Mac son proyecciones sobre limites simulados, no mediciones fisicas). No se presentan resultados de MMLU, GSM8K u otros benchmarks academicos estandar en la informacion disponible.

| Metrica | Valor |
|---|---|
| Descarga | 34,4 GB |
| Memoria residente tras carga | 32,35 GiB (simulado 48 GB) / 33,12 GiB (M5 Ultra) |
| Decodificacion single-stream M=1 | ~50-55 tokens/s proyectado en M5 Max 40-core; 100,0-105,2 tokens/s en M5 Ultra |
| Decodificacion especulativa hibrida | ~110-145 tokens/s proyectado; 110-255 tokens/s en M5 Ultra |
| Prompt processing 4K / 32K | ~3.100 tokens/s proyectado; 6.177 / 6.163 tokens/s en M5 Ultra |
| HumanEvalSweep 4-slot | 259,7 tokens/s, 98,17 % media de tres pasadas |
| Concordancia top-1 / top-10 frente al original | 91,16 % / 99,75 % sobre 65.472 predicciones |
| KL medio frente al original (valid_raw / sealed) | 0,0754 / 0,0683 nats |
| Retrieval multi-profundidad | 6/6 PASS hasta 252.758 tokens |

## Requisitos de hardware
- VRAM/RAM unificada: 32,35 GiB de memoria residente minima tras carga; presupuesto recomendado por el autor de 33 GiB; 34,4 GB de descarga mas espacio para la app y caches.
- Hardware: Apple M5 Max de 48 GB o superior como minimo; M5 Ultra de 64 GB o 512 GiB recomendado para maximizar velocidad y slots (8 a 1M).
- GPU consumer: no se soportan GPUs NVIDIA o AMD; el formato CVQ v4.0 y el runtime Ciru RCS for Mac estan disenados especificamente para Apple Silicon M5 con Metal 4.1 y macOS 27.2 o posterior.
- Opciones de despliegue: exclusivamente Ciru RCS for Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card. El runtime expone una API compatible con OpenAI en http://127.0.0.1:18753/v1/chat/completions.
- Latencia y throughput: ver tabla de benchmarks; en M5 Ultra 4 slots alcanza 259,7 tokens/s de throughput coding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Descarga | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Max-48-CVQ-Mistral-5-Nano (este) | 95,2 B totales / 6,7 B activos | 256K-1M | 34,4 GB | mistral-5-ecosystem-open-weight-license | Apple M5 (Ciru RCS for Mac) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2 B totales / 6,7 B activos | 256K-1M (heredado) | no disponible en la informacion | no disponible en la informacion | Hugging Face (pesos originales) |
| Mistral 5 Nano MXFP4 (referencia citada en la model card) | 95,2 B totales / 6,7 B activos | no disponible | 63,3 GB | mistral-5-ecosystem-open-weight-license | Apple Silicon (M5) |

En M5 Ultra, el original MXFP4 es aproximadamente un 2-8 % mas rapido que esta edicion CVQ segun el autor. La ventaja de este checkpoint es el ahorro de unos 29 GB de almacenamiento y la capacidad de caber en un Mac de 48 GB, lo que el original MXFP4 no permite.

## Limitaciones y advertencias
- Hardware altamente especifico: requiere Apple M5 con Metal 4.1 y macOS 27.2+, y el runtime propietario Ciru RCS for Mac. No es portable a GPUs NVIDIA/AMD ni a ecosistemas de inferencia estandar.
- Las cifras para 48 GB Mac son proyecciones simuladas, no medidas en hardware fisico; el propio autor las califica como proyectadas hasta ser validadas en un Mac real de 48 GB.
- La cuantizacion a 1,85 bits en expertos introduce una divergencia medible frente al original (KL medio 0,0754 nats), lo que puede degradar tareas sensibles a la fidelidad numerica.
- Licencia "mistral-5-ecosystem-open-weight-license": es "other", con terminos y excepciones que deben revisarse antes de cualquier uso comercial. No se reproduce el texto de la licencia en la informacion disponible.
- Idiomas soportados no declarados; no hay garantia documentada de rendimiento multilingue.
- Valoraciones de calidad limitadas a benchmarks del autor (HumanEvalSweep y recuperacion); no hay MMLU, GSM8K, MT-Bench ni evaluaciones independientes.
- Riesgo de alucinacion inherente a modelos generativos grandes; no se reportan tasas especificas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el alcance del recuento de parametros no esta verificada segun Hugging Face.
- El nombre comercial "Mistral 5 Nano" y el base model "NemoChonk-Nano-95B-A7B-Preview" son nomenclaturas del autor; conviene verificar la correspondencia con la publicacion oficial de Mistral AI antes de citarlos en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/ciruai/M5-Max-48-CVQ-Mistral-5-Nano
- Ficheros y checksums: https://huggingface.co/ciruai/M5-Max-48-CVQ-Mistral-5-Nano/tree/main
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Comparativa de familia Ciru RCS: https://rcs.ciru.ai/mistral-5
- Endpoint local de ejemplo (solo accesible tras instalar Ciru RCS for Mac): http://127.0.0.1:18753/v1/chat/completions
