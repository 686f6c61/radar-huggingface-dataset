# AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS

## Resumen

Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS es una cuantizacion a 4 bits en formato NVFP4 del modelo Aeon3.8-Flash-Next-Ultimate-Uncensored (BF16), una version "abliterated" —sin mecanismos de rechazo— del Qwen3.8-Flash-Next de Alibaba. Lo desarrolla AEON-7, un colectivo independiente que publica builds optimizados para hardware NVIDIA DGX Spark. El objetivo es claro: hacer que un modelo de mezcla de expertos de gran tamano quepa y funcione en una sola estacion de trabajo de escritorio, en lugar de requerir un rack de servidores.

La relevancia practica viene de la compresion: el modelo en BF16 ocupa unos 360 GB, mientras que esta version NVFP4 se reduce a 98 GiB, lo que permite ejecutarlo con 131K tokens de contexto e incluso entrada de imagenes en un unico DGX Spark. El autor reporta 60,6 tokens por segundo en un solo dispositivo y hasta 748 tok/s agregados con cuatro unidades en paralelo. Es, por tanto, un caso de estudio de cuantizacion agresiva aplicada a un MoE de gran escala.

Conviene senalar una discrepancia importante: la model card describe un modelo de 180B parametros, pero los pesos safetensors del repositorio suman 4.947.698.560 parametros (unos 5B). Esta ficha recoge ambos datos y advierte sobre la incoherencia en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con 512 expertos por capa y 10 activos por token; incluye tabla n-grama de 51B parametros segun model card |
| Parametros totales | 180B segun model card; 4.947.698.560 segun safetensors reales (discrepancia no resuelta) |
| Parametros activos | 10 de 512 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 131K tokens (256K en configuracion de dos Sparks) |
| Tipos de cuantizacion | NVFP4 (4 bits), GPTQ; el repo incluye tambien GGUF |
| Idiomas soportados | Ingles, chino, multilingue (sin lista detallada) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura descrita es una mezcla de expertos con 512 expertos por capa de los que se consultan diez por token, complementada con una tabla de n-gramas de 51B parametros que actua como memoria de consulta para secuencias cortas de tokens. El modelo base es Qwen3.8-Flash-Next, presentado por el autor como avance de la arquitectura de Qwen4. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal de esta build es la cuantizacion NVFP4 (formato de 4 bits de NVIDIA) combinada con decodificacion especulativa DFlash2 y soporte de MTP (multi-token prediction), integradas en una build propia de vLLM ("AEON vLLM Ultimate") optimizada para DGX Spark. El proceso de "abliteration" elimina los comportamientos de rechazo del modelo original, segun el autor: 0 rechazos de 56 peticiones frente a 29 del modelo stock.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento (thinking) activable; el autor reporta 26 de 28 problemas de razonamiento dificil resueltos, igual que el modelo sin cuantizar.
- Entrada de imagenes: lectura de facturas, graficos y diagramas (pipeline image-text-to-text).
- Tool calling y function calling.
- Soporte para agentes y razonamiento multi-paso.
- Recuperacion de informacion en contexto largo: 28 de 28 hechos ocultos en documentos de hasta 128K tokens.
- Capacidades multilingues limitadas a ingles, chino y "multilingue" sin detalle.
- API compatible con OpenAI mediante Strata o vLLM.

## Casos de uso

- Asistente personal en estacion de trabajo: un unico DGX Spark sirve el modelo a 60,6 tok/s con 131K de contexto, adecuado para un desarrollador que necesita un asistente local sin depender de la nube.
- Procesamiento de documentos largos: con 256K de contexto en configuracion de dos Sparks, permite analizar libros completos o expedientes extensos en una sola pasada, aprovechando la recuperacion de hechos en contexto largo reportada.
- Digitalizacion de facturas y documentos visuales: la entrada de imagenes permite extraer datos estructurados de facturas, graficos y diagramas sin pipeline OCR separado.
- Servidor de equipo para agentes: con dos Sparks y 359 tok/s agregados en 16 flujos, puede alimentar varios agentes concurrentes en un equipo pequeno.
- Enjambre de agentes a escala departamental: cuatro Sparks con balanceador alcanzan 748 tok/s en 32 flujos, util para orquestaciones con muchos agentes en paralelo.
- Generacion de codigo con tool calling: integrable en pipelines de CI/CD mediante la API compatible con OpenAI, con llamadas a herramientas para ejecutar tests o consultar repositorios.
- Investigacion sobre alineacion y seguridad: al ser una version sin rechazos, sirve para estudiar comportamientos del modelo sin filtros, siempre con las precauciones de la seccion de limitaciones.

## Benchmarks y rendimiento

Datos medidos por el autor entre el 21 y el 25 de noviembre de 2026 en sus propios DGX Spark:

| Metrica | Resultado |
|---|---|
| Parametros (segun autor) | 180B |
| Tamano en disco | 98 GiB |
| Un Spark, un usuario (Strata + DFlash2) | 60,6 tok/s |
| Un Spark, cuatro flujos (Strata) | 73 tok/s |
| Un Spark, cuatro flujos (AEON vLLM Ultimate) | 97,5 tok/s |
| Dos Sparks, 16 flujos | 359 tok/s |
| Cuatro Sparks, 32 flujos | 748 tok/s |
| Rechazos | 0 de 56 (stock: 29 de 56) |
| Hechos ocultos recuperados (hasta 128K) | 28 de 28 |
| Razonamiento dificil | 26 de 28 (igual que stock) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/disco: 98 GiB de pesos en NVFP4; un DGX Spark (GB10) con memoria unificada suficiente para alojarlo con contexto de 131K.
- GPU recomendadas: NVIDIA DGX Spark (GB10) como objetivo principal; configuraciones de 1, 2 y 4 unidades validadas por el autor. No se mencionan A100, H100 ni RTX 4090 como soportadas.
- GPU de consumo: no hay indicacion de que quepa en GPUs consumer convencionales; el diseno apunta al DGX Spark.
- Despliegue: Strata (motor propio, mas rapido en un solo flujo) o AEON vLLM Ultimate (mejor concurrencia), con decodificacion especulativa DFlash2 y opcion MTP; tambien hay pesos GGUF en el repo.
- Latencia y throughput: 60,6 tok/s un usuario en un Spark; 38,9 tok/s con vLLM en un Spark; escalado hasta 748 tok/s con cuatro unidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | 180B (model card) / ~5B (safetensors) | 131K-256K | NVFP4, GPTQ, GGUF | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (stock) | 180B | no disponible | BF16 | Qwen | Hugging Face |
| Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 (base) | 180B | no disponible | BF16 | qwen-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia critica de parametros: la model card afirma 180B, pero los safetensors suman 4.947.698.560 parametros (~5B). Verificar antes de planificar hardware o comparaciones.
- Modelo sin rechazos (abliterated): puede generar contenido danino, ilegal o inseguro; no apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion a 4 bits puede agravar degradaciones en tareas de precision.
- Rendimiento medido exclusivamente en DGX Spark; no hay datos de latencia en otras GPUs.
- Idiomas limitados a ingles, chino y "multilingue" sin lista; el castellano no esta confirmado.
- Licencia qwen-community-1.0: revisar las condiciones de uso comercial, que pueden imponer restricciones adicionales sobre el modelo base.
- Los benchmarks son mediciones propias del autor, no verificadas de forma independiente.
- El contexto de 256K solo esta validado en configuracion de dos Sparks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Modelo base BF16: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GitHub con recetas: https://github.com/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored
- Build de vLLM para DGX Spark: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Instrucciones para agentes (AGENTS.md): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS/blob/main/AGENTS.md
- Paper de referencia NVFP4: arxiv:2210.17323
