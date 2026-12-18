# IteraCompute/Devstral-Small-2505-NVFP4

## Resumen

Devstral-Small-2505-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo denso mistralai/Devstral-Small-2505, publicada por IteraCompute. El modelo base es un transformer denso de 24B parametros de Mistral AI, orientado a tareas de ingenieria de software agentica (flujos tipo SWE-agent y OpenHands) con una ventana de contexto de 128K tokens. Esta version cuantizada reduce el checkpoint de 43,91 GiB en BF16 a 14,15 GiB, una reduccion del 67,8%, manteniendo en BF16 nativo los modulos sensibles (embeddings, LM head y todas las RMSNorm) para preservar la fidelidad en generacion de parches, sintaxis y llamadas a herramientas.

La relevancia de esta build radica en que permite desplegar un modelo de 24B orientado a agentes de codigo en una unica GPU consumer de 16-24 GB (RTX 4090, RTX 5090 o L4), algo inviable con el checkpoint BF16 original, que requiere una A100/H100 de 80 GB o dos GPUs de 24-48 GB. La cuantizacion emplea NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, con una fidelidad media declarada de 20,453 dB SQNR (RMSE aproximado del 9,49%). La licencia es Apache-2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas, hidden_size 5120, intermediate_size 32768, GQA 32/8 cabezas |
| Parametros totales | 24B (modelo base denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16), group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato compressed-tensors, 4 shards, 923 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI con 40 capas, dimension oculta de 5120, dimension intermedia de 32768 y atencion con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor. Esta disenado especificamente para flujos de trabajo de agentes de software (SWE-agent, OpenHands), con enfasis en generacion de codigo, edicion de ficheros y llamadas a herramientas. La model card de esta build cuantizada no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta build es el esquema de cuantizacion mixta: se cuantizan las 280 proyecciones lineales 2D a NVFP4 (4 bits, group_size=16) con escalas FP8-E4M3 por bloque y una escala global FP32, mientras que los 131K embeddings no atados, el lm_head y las 81 RMSNorm de capa se conservan en BF16 nativo. El resultado son 11,65 GiB de pesos cuantizados mas 2,50 GiB de modulos BF16 protegidos, con una fidelidad media declarada de 20,453 dB SQNR y un minimo de 20,43 dB. La build se genero desde el commit c2a9d81a2989af566682b4cecc828c84556076c5 del modelo base mediante cuantizacion en streaming, con validacion estructural y sumas SHA256 publicadas.

## Capacidades

- Generacion de texto y razonamiento tecnico orientado a ingenieria de software.
- Generacion y edicion de codigo, incluida produccion de parches de tipo diff.
- Flujos agenticos multi-paso: resolucion de issues, navegacion de repositorios y ejecucion de tareas con herramientas.
- Soporte de tool calling y function calling (el modelo base esta disenado para integracion con SWE-agent y OpenHands).
- Capacidades multilingues: ingles, chino y otros idiomas.
- Contexto largo de 128K tokens para manejar repositorios y conversaciones extensas.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir el codigo relevante y la descripcion del problema, razonar en varios pasos y generar un parche diff; sus 128K tokens de contexto permiten incluir varios ficheros y el historial de la issue.
- Integracion en pipelines de CI/CD para revision de codigo: con tool calling puede consultar el diff, ejecutar comprobaciones y proponer correcciones dentro de un flujo automatizado de pull requests.
- Agentes de mantenimiento de codigo en produccion: desplegado en una unica RTX 4090 o 5090, puede atender tareas de refactorizacion o actualizacion de dependencias sin depender de GPUs de centro de datos.
- Asistente de desarrollo en IDE o entorno local: la cuantizacion a 14,15 GiB permite ejecutar el modelo en una estacion de trabajo con 16-24 GB de VRAM, ofreciendo autocompletado y explicacion de codigo con contexto de repositorio.
- Generacion de tests y documentacion tecnica: el modelo puede analizar funciones y producir pruebas unitarias o documentacion a partir del codigo fuente incluido en el contexto.
- Automatizacion de tareas de migracion de codigo: su capacidad de edicion estructurada y generacion de diffs lo hace adecuado para transformar APIs o actualizar sintaxis en bases de codigo grandes.
- Evaluacion de agentes de software en entornos de investigacion: al ser una build Apache-2.0 y ligera, sirve para reproducir experimentos tipo SWE-bench en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion: SQNR medio de 20,453 dB, minimo de 20,43 dB y RMSE aproximado del 9,49% sobre las 280 proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 14,15 GiB (15,19 GB); con overhead de activaciones y KV cache para contexto largo se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: una RTX 5090, RTX 4090 o L4 de 16-24 GB para el checkpoint cuantizado; el modelo BF16 original requiere una A100/H100 de 80 GB o dos GPUs de 24-48 GB.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090 (16-24 GB). La build NVFP4 esta orientada a NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para otras arquitecturas existe la build hermana MXFP4.
- Opciones de despliegue: vLLM (libreria declarada en el repo, con soporte de compressed-tensors), y en general formatos safetensors compatibles con servidores de inferencia NVIDIA. No se mencionan GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Devstral-Small-2505-NVFP4 | 24B denso | 128K | NVFP4 W4A16, 14,15 GiB | Apache-2.0 | Hugging Face, orientado a vLLM y Blackwell |
| mistralai/Devstral-Small-2505 (BF16) | 24B denso | 128K | BF16, 43,91 GiB | Apache-2.0 | Hugging Face, requiere 80 GB o multi-GPU |
| IteraCompute/Devstral-Small-2505-MXFP4 | 24B denso | 128K | MXFP4, ~13,5 GiB | Apache-2.0 | Hugging Face, compatible con Blackwell, Marlin y ROCm |

La comparativa con otros modelos de codigo de tamano similar (por ejemplo, familias Qwen-Coder o Codestral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de fidelidad del 9,49% RMSE en las proyecciones lineales; aunque los modulos sensibles se conservan en BF16, puede haber degradacion en tareas de razonamiento complejo o generacion de codigo muy preciso frente al modelo BF16.
- La build NVFP4 esta optimizada para NVIDIA Blackwell; en GPUs Ampere u Hopper conviene usar la variante MXFP4 o verificar el soporte de kernels en vLLM.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs o librerias poco representadas en los datos de entrenamiento.
- El soporte multilingue se declara para ingles, chino y otros idiomas, pero no hay evaluacion publicada de rendimiento en castellano.
- El recuento de descargas y likes es cero y la build es reciente; no hay evidencia comunitaria de validacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y verificar las sumas SHA256 antes de desplegar.
- El contexto de 128K tokens exige planificacion de memoria: el KV cache puede consumir varios GB adicionales en funcion de la longitud de las conversaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Devstral-Small-2505-NVFP4
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2505
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Devstral-Small-2505-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
