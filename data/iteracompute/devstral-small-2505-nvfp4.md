# IteraCompute/Devstral-Small-2505-NVFP4

## Resumen

Devstral-Small-2505-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo mistralai/Devstral-Small-2505, un modelo denso de 24B parametros disenado por Mistral AI para tareas de ingenieria de software agente (SWE-agent, OpenHands). La cuantizacion la ha realizado IteraCompute y reduce el checkpoint de 43,91 GiB en BF16 a 14,15 GiB (-67,8%), lo que permite desplegarlo en una unica GPU consumer de 16-24 GB como RTX 5090, RTX 4090 o L4.

El modelo base emplea una arquitectura MistralForCausalLM densa con 40 capas, hidden_size de 5120, intermediate_size de 32768, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 128K tokens. La cuantizacion NVFP4 aplica formato E2M1 con group_size de 16 y escalas FP8-E4M3 por bloque sobre las 280 proyecciones lineales 2D, manteniendo en BF16 nativo las capas sensibles: embeddings (131K, sin atar), lm_head y las 81 RMSNorms.

Su relevancia actual radica en que permite ejecutar un modelo de 24B especializado en agentes de codigo en hardware de gama consumer, con una fidelidad de cuantizacion medida de 20,45 dB de SQNR medio (RMSE aproximado del 9,49%), y con licencia Apache-2.0 tanto del modelo base como de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas, GQA 32/8 cabezas |
| Parametros totales | 24B (etiqueta dense-24b; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32); BF16 nativo en embeddings, lm_head y RMSNorms |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 923 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo MistralForCausalLM con 40 capas, dimension oculta de 5120 y dimension intermedia de 32768, con atencion de consulta agrupada (GQA) de 32 cabezas de consulta y 8 de clave/valor. Esta orientado a flujos de trabajo agente de ingenieria de software (OpenHands, SWE-agent) y soporta una ventana de contexto de 128K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion de IteraCompute se ha realizado mediante cuantizacion en streaming desde el commit fijado c2a9d81a2989af566682b4cecc828c84556076c5 del modelo base. Se cuantizan las 280 proyecciones lineales 2D con NVFP4 E2M1 y group_size=16, usando escalas FP8-E4M3 por bloque y una escala global FP32 cofusionada. Se preservan integramente en BF16 las capas sensibles: embed_tokens y lm_head (131K, sin atar), las 81 RMSNorms y el resto de modulos criticos para la generacion exacta de parches de diff y llamadas a herramientas. El checkpoint resultante ocupa 14,15 GiB (11,65 GiB de proyecciones cuantizadas mas 2,50 GiB de modulos BF16 nativos) y se distribuye en 4 shards con 923 tensores. Incluye validacion estructural mediante scripts/validate_artifact.py, SHA256SUMS y quantization-run.json.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software.
- Generacion y edicion de codigo, incluyendo parches de diff y resolucion de issues en repositorios.
- Flujos agente de multiples pasos (SWE-agent, OpenHands) con uso de herramientas.
- Soporte de tool calling / function calling, reforzado por la preservacion en BF16 de embeddings y lm_head.
- Capacidades multilingues: ingles, chino y otros idiomas.
- Ventana de contexto de 128K tokens para manejar repositorios y conversaciones largas.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede analizar el codigo del repositorio, localizar el fallo y generar un parche de diff gracias a su contexto de 128K tokens y su entrenamiento especifico para SWE-agent.
- Agente de codigo en pipelines de CI/CD: integrado via vLLM con tool calling, puede ejecutar tareas de revision, generacion de tests o correccion de errores de forma autonoma en flujos multi-paso.
- Asistente de programacion en IDE: con 14,15 GiB de pesos cabe en una RTX 4090 o RTX 5090, permitiendo inferencia local con baja latencia para autocompletado, explicacion de codigo y refactorizacion.
- Despliegue en servidores con GPU L4: el formato NVFP4 permite servir el modelo en una unica L4 de 24 GB, adecuado para entornos cloud con presupuesto de VRAM limitado.
- Automatizacion de tareas de mantenimiento de codigo: migraciones de API, actualizacion de dependencias o generacion de documentacion tecnica a partir del codigo fuente.
- Evaluacion de agentes de software en investigacion: al ser Apache-2.0 y caber en GPU consumer, facilita la reproducibilidad de experimentos con SWE-bench y benchmarks similares en laboratorios con recursos limitados.
- Atencion al cliente tecnica multilingue: soporta ingles y chino, con capacidad de consultar herramientas externas para resolver dudas sobre productos o APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad de cuantizacion: SQNR medio de 20,453 dB (minimo 20,43 dB) y RMSE aproximado del 9,49% sobre las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,15 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda una GPU de 16-24 GB.
- GPU recomendadas: RTX 5090, RTX 4090 o L4 (una sola GPU). El modelo base en BF16 requiere 43,91 GiB, es decir, una A100/H100 de 80 GB o dos GPU de 24-48 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB). El formato NVFP4 esta optimizado para NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para Hopper/Ampere con Marlin o AMD ROCm existe la variante MXFP4 hermana.
- Opciones de despliegue: vLLM (libreria declarada en el repo), con soporte de compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| mistralai/Devstral-Small-2505 (BF16) | 24B denso | 128K | BF16, 43,91 GiB | Apache-2.0 | Referencia; requiere 80 GB o 2 GPU |
| IteraCompute/Devstral-Small-2505-NVFP4 | 24B denso | 128K | NVFP4 W4A16, 14,15 GiB | Apache-2.0 | SQNR 20,453 dB; orientado a Blackwell |
| IteraCompute/Devstral-Small-2505-MXFP4 | 24B denso | 128K | MXFP4, 13,50 GiB | Apache-2.0 | SQNR 18,962 dB; compatible con Blackwell, Marlin y ROCm |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,49% en proyecciones lineales); puede degradar tareas sensibles a precision como generacion de codigo muy largo o razonamiento numerico.
- El formato NVFP4 esta optimizado para NVIDIA Blackwell; en arquitecturas anteriores (Hopper/Ampere) puede requerir kernels Marlin o no estar soportado de forma nativa, en cuyo caso conviene la variante MXFP4.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de agente de codigo conviene validar los parches generados con tests.
- Idiomas soportados limitados a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- El recuento de parametros de 24B procede de la etiqueta del repo y no ha sido verificado; no debe inferirse VRAM a partir de el.
- Licencia Apache-2.0 permisiva para uso comercial, pero se recomienda revisar los terminos del modelo base mistralai/Devstral-Small-2505.
- El modelo no incluye vision ni audio segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Devstral-Small-2505-NVFP4
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2505
- Variante MXFP4: https://huggingface.co/IteraCompute/Devstral-Small-2505-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
