# IsValorum/MiniCPM5-15B-A2.5B-APEX-I-MiniPlus-V2.1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-I-MiniPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario independiente IsValorum bajo la serie "APEX Quantization". No se trata de un modelo entrenado desde cero, sino de una conversion a formato llama.cpp con una asignacion quirurgica de precisiones por tensor (mezcla de Q4_K, Q5_K, Q6_K, Q8_0, IQ3_S e IQ3_XXS) orientada a preservar las proyecciones de atencion y los expertos compartidos mientras se comprime agresivamente el enrutamiento de expertos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales (unos 15B) y, segun el nombre, aproximadamente 2.5B parametros activos por token. La nomenclatura "MiniPlus" identifica esta variante dentro de la familia APEX, con un peso en disco de 6.17 GiB y un repositorio total de 6.6 GB. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es practica: permite ejecutar un MoE de 15B en hardware de consumo gracias a la cuantizacion a ~3-5 bits efectivos, manteniendo las capas criticas (atencion, expertos compartidos, proyeccion de salida) en mayor precision. El autor mantiene ademas una herramienta de agente de escritorio (V-Agent) para Windows que integra llama.cpp y otros motores locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos compartidos y enrutados |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (segun denominacion del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q8_0, Q6_K, Q5_K, Q4_K, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano en disco | 6.17 GiB (repo: 6.6 GB) |
| Capas (bloques) | 28 (blk.0 a blk.27) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Cuantizado por | IsValorum |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 bloques. La estructura de pesos auditada revela un diseno con atencion con compuerta (attn_gate), proyecciones q/k/v/output estandar, un FFN denso en el primer bloque (blk.0) y, a partir del bloque 1, un esquema de expertos compartidos (ffn_*_shexp) mas expertos enrutados (ffn_*_exps). Esta es la topologia tipica de los modelos MiniCPM MoE de OpenBMB, que combinan un experto compartido siempre activo con un conjunto de expertos enrutados por token.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o alineacion por preferencias. La model card del cuantizador no incluye esa informacion; corresponderia al modelo base de OpenBMB. La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion por capas: las proyecciones de atencion y las compuertas se mantienen en Q8_0/Q6_K, los expertos compartidos en Q5_K, y solo los expertos enrutados se degradan a IQ3_S o IQ3_XXS (los bloques centrales 8-20 a la precision mas baja).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling, segun el tag explicito `tool-calling` de la model card.
- Razonamiento multi-paso y uso como agente local a traves de V-Agent (siete servidores MCP integrados: ficheros, comandos, busqueda web, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles; no hay evidencia en la model card de que el modelo base los soporte.
- Inferencia local en llama.cpp con backends CUDA, Vulkan y CPU.

## Casos de uso

- Agente de escritorio local en Windows: el modelo se integra en V-Agent para ejecutar tareas con herramientas reales (lectura de ficheros, comandos, busqueda web) sin enviar datos a la nube, aprovechando que el GGUF cabe en 6.17 GiB.
- Asistente de codigo en estaciones de trabajo con GPU de consumo: con ~2.5B parametros activos y cuantizacion mixta, permite autocompletado y generacion de codigo en local con latencia aceptable en GPUs de 8-12 GB de VRAM.
- Automatizacion de tareas de oficina con MCP: el modelo puede orquestar llamadas a herramientas para gestionar documentos, descargar ficheros y ejecutar comandos, adecuado por su soporte de tool calling.
- Prototipado de agentes multi-paso: util para desarrolladores que quieren probar flujos de razonamiento encadenado con llamadas a funciones antes de desplegar en modelos mayores.
- Chatbot de atencion al cliente autoalojado: al ser Apache 2.0 y ejecutable en local, permite desplegar un asistente conversacional sin dependencia de APIs externas, con la salvedad de que la longitud de contexto no esta documentada.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion selectiva por tensor en un MoE, comparando esta variante MiniPlus con la NanoPlus (5.11 GiB) del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad comparativas entre MiniPlus y NanoPlus.

## Requisitos de hardware

- VRAM estimada: ~6.2-7 GB para cargar el GGUF completo en GPU; con offload parcial a CPU puede ejecutarse con menos VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en datacenter, A100 o H100 (sobredimensionadas para este tamano).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; en 6 GB requerira offload parcial.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows), y cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp) siempre que soporte la arquitectura MoE de MiniCPM5.
- Latencia y throughput: no disponibles; dependen del hardware y del numero de expertos activos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B APEX MiniPlus (este) | 15B totales / ~2.5B activos | no disponible | Apache 2.0 | GGUF mixto (6.17 GiB) | Cuantizacion selectiva por tensor |
| MiniCPM5-15B-A2.5B APEX NanoPlus | 15B totales / ~2.5B activos | no disponible | Apache 2.0 | GGUF (5.11 GiB) | Misma familia, menor huella |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / ~2.5B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion degrada los expertos enrutados a IQ3_S e IQ3_XXS en la mayoria de bloques; puede haber perdida de calidad frente al modelo base en tareas que dependan de esos expertos.
- No hay datos publicados de perplejidad ni de benchmarks que cuantifiquen la perdida respecto al modelo original.
- Sesgos conocidos: no documentados en la informacion disponible; heredables del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo agente con herramientas.
- Longitud de contexto e idiomas soportados no estan documentados en la model card del cuantizador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B antes de produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria ni reportes de calidad independientes.
- El autor recomienda V-Agent para ejecutarlo; otros frontends deben soportar la arquitectura MoE de MiniCPM5 en GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-MiniPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante NanoPlus: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-NanoPlus-V2.1-GGUF
- Mapa por tensor: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-MiniPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
