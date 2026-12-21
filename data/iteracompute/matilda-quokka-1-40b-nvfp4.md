# IteraCompute/Matilda-Quokka-1-40B-NVFP4

## Resumen

Matilda-Quokka-1-40B-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 (W4A16) del modelo denso Maincode/Matilda-Quokka-1-40B, publicada por IteraCompute. El modelo base es un transformer hibrido de 40.000 millones de parametros con 96 capas que combina 72 capas de Gated DeltaNet (atencion recurrente lineal) con 24 capas de atencion completa, orientado a tareas de razonamiento y generacion de texto conversacional.

La relevancia de esta version radica en la compresion: reduce el checkpoint de 72,88 GiB en BF16 a 24,02 GiB (una reduccion del 67,0 %) manteniendo una fidelidad de cuantizacion declarada de 20,461 dB de SQNR medio, lo que permite desplegar un modelo de 40B en una unica GPU consumer de 32 GB como la RTX 5090 o en una L40S de 48 GB. La cuantizacion usa NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3, y preserva en BF16 nativo los modulos sensibles: las puertas de estado de las 72 capas Gated DeltaNet, los embeddings de 248K, la lm_head y todas las layer norms.

La licencia es Apache-2.0, los idiomas declarados son ingles, chino y multilingue, y la libreria de despliegue indicada es vLLM. Se trata de una build tecnica de cuantizacion, no de un modelo nuevo: hereda las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 72 capas Gated DeltaNet + 24 capas de atencion completa (96 capas en total) |
| Parametros totales | 40B (modelo denso, segun el nombre y los tags del repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3); modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 6 shards, 2.477 tensores |

Datos adicionales del checkpoint: hidden_size=5120, intermediate_size=17408, vocabulario de 248K con embeddings no atados (untied), 600 proyecciones lineales cuantizadas (19,12 GiB) mas 4,91 GiB de modulos en BF16 nativo. Tamano del repo en Hugging Face: 25,8 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 96 capas que alterna capas de Gated DeltaNet (una variante de atencion lineal recurrente con compuertas que gestiona el estado de forma eficiente en memoria) con capas de atencion completa. Esta combinacion busca reducir el coste cuadratico de la atencion en contextos largos manteniendo la capacidad de recuperacion de informacion de la atencion clasica. El vocabulario es de 248.000 tokens y los embeddings de entrada y la lm_head no estan atados.

La cuantizacion de IteraCompute se aplica sobre el commit fijado 86b1d4e3462822e60f077c1454d501cd24adfb15 del modelo base mediante cuantizacion en streaming. Las 600 proyecciones lineales 2D se cuantizan a NVFP4 E2M1 con grupo de 16 y escalas por bloque en FP8-E4M3, con una escala global en FP32 cofusionada. Se protegen en BF16 nativo todas las puertas de estado de las capas Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), los embeddings, la lm_head y las layer norms y QK-norms. El repositorio incluye SHA256SUMS, un quantization-run.json y un script de validacion estructural (validate_artifact.py). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento: el modelo base esta etiquetado como modelo de razonamiento (tag reasoning); la model card no detalla si emplea etiquetas think.
- Codigo y matematicas: no hay informacion especifica en la documentacion disponible; se asume lo heredado del modelo base, sin datos verificables.
- Soporte multilingue: ingles y chino declarados explicitamente, mas etiqueta multilingue.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el modelo es solo de texto.

## Casos de uso

- Despliegue de un modelo de 40B en una unica GPU consumer: la cuantizacion NVFP4 reduce el peso a 24,02 GiB, por lo que cabe en una RTX 5090 de 32 GB y permite servir el modelo en local sin infraestructura multi-GPU.
- Razonamiento en produccion con vLLM: el repo esta preparado para vLLM (library_name vllm, formato compressed-tensors), lo que facilita servir un endpoint de generacion de texto con batching continuo en una L40S de 48 GB.
- Atencion al cliente multilingue: el modelo soporta ingles y chino y conversacion multi-turno; su arquitectura hibrida con 72 capas Gated DeltaNet esta disenada para mantener costes de memoria estables en conversaciones largas, aunque la longitud de contexto exacta no esta publicada.
- Procesamiento de documentos largos en chino e ingles: las capas Gated DeltaNet reducen el coste de atencion en secuencias extensas, lo que resulta adecuado para resumen y extraccion sobre textos largos en esos dos idiomas.
- Evaluacion de cuantizacion en investigacion: el checkpoint incluye SQNR por modulo (20,461 dB medio, 20,43 dB minimo), SHA256SUMS y quantization-run.json, lo que permite reproducir y auditar el impacto de NVFP4 frente al modelo BF16.
- Prototipado de asistentes conversacionales en estaciones de trabajo: con 24,02 GiB de pesos, un equipo con una RTX 5090 o una L40S puede ejecutar el modelo en local para desarrollo y pruebas sin depender de la nube.
- Comparacion de formatos de cuantizacion: la existencia de una build hermana MXFP4 (22,96 GiB, 18,958 dB de SQNR) permite evaluar el compromiso entre fidelidad y compatibilidad de hardware en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (proyecciones lineales) | 20,461 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,48 % |
| Tamano del checkpoint | 24,02 GiB (25,80 GB) frente a 72,88 GiB en BF16 (-67,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: 24,02 GiB de pesos; con cache KV y overhead de ejecucion se recomienda una GPU de 32 GB o superior.
- GPU recomendadas: RTX 5090 de 32 GB (Blackwell, soporte nativo NVFP4), L40S de 48 GB; el modelo base BF16 requiere 1 o 2 A100/H100 de 80 GB o 2 GPU de 48 GB.
- GPU consumer: si, cabe en una RTX 5090 de 32 GB. No cabe en GPU consumer de 24 GB con este formato NVFP4.
- Opciones de despliegue: vLLM (libreria indicada en el repo, con compressed-tensors); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR / rendimiento | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Matilda-Quokka-1-40B-NVFP4 | 40B denso | No disponible | 24,02 GiB | 20,461 dB SQNR | Apache-2.0 |
| IteraCompute/Matilda-Quokka-1-40B-MXFP4 | 40B denso | No disponible | 22,96 GiB | 18,958 dB SQNR | Apache-2.0 |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B denso | No disponible | 72,88 GiB | Referencia BF16 | Apache-2.0 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con otros modelos de 40B de la competencia.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible (SQNR medio de 20,461 dB, RMSE aproximado del 9,48 % en las proyecciones lineales); puede degradar tareas sensibles a precision como matematicas o codigo, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- El soporte NVFP4 esta orientado a GPU NVIDIA Blackwell; en hardware Hopper, Ampere o AMD es preferible la build MXFP4 hermana.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad del modelo base ni de esta cuantizacion.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Cobertura de idiomas: solo ingles y chino estan declarados de forma explicita; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta publicada, lo que dificulta planificar casos de uso con secuencias largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de vLLM y compressed-tensors.
- El modelo es solo de texto; no incluye vision ni audio.
- El repositorio tiene 62 descargas y 0 likes en el momento de la consulta: es una build reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-NVFP4
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
