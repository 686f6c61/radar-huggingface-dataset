# jucee/Qwen3.8-Flash-Next-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por Qwen (Alibaba) y distribuido en este repositorio por el usuario jucee en formato GGUF, optimizado para su ejecución en Apple Silicon mediante la aplicación Jucee. El modelo base cuenta con 187.604.114.048 parametros (aproximadamente 187,6 mil millones), lo que lo situa en la categoria de modelos de gran tamano orientados a razonamiento, codigo y tareas multimodales. Esta publicacion concreta es una cuantizacion del modelo original, no un entrenamiento nuevo.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de casi 188 mil millones de parametros en hardware de consumo Apple (Mac Studio y MacBook Pro con chip M5), algo impensable hace pocos anos. El repositorio incluye dos niveles de cuantizacion (Q4 y Q2) mas un codificador de vision separado, y aprovecha la decodificacion especulativa MTP integrada en el modelo base. El contexto maximo alcanza los 262.000 tokens segun la model card.

El modelo esta pensado para desarrolladores que trabajan en ecosistema Mac y necesitan inferencia local de un modelo grande con capacidades de vision, sin depender de la nube. La licencia Qwen Community 1.0 impone condiciones especificas para uso comercial que deben revisarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next; se infiere transformer con decodificacion especulativa MTP integrada) |
| Parametros totales | 187.604.114.048 (aprox. 187,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (segun model card, contexto completo en tier Q4) |
| Tipos de cuantizacion | Q4 (Fresh/Balanced) y Q2 (Squeezed); codificador de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card menciona que el modelo incorpora decodificacion especulativa MTP (multi-token prediction) integrada, sin necesidad de un modelo drafter separado, lo que acelera la generacion. Tambien incluye una tabla n-gram original en BF16 (95,37 GiB) que permanece en disco y no se carga en memoria. El modelo es multimodal: requiere un codificador de vision separado (`mmproj-...-Q8_0.gguf`) para procesar imagenes.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio es una cuantizacion del modelo original de Qwen, por lo que las decisiones de entrenamiento corresponden al modelo base, no a este autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de vision: el codificador `mmproj` permite entrada de imagenes junto con texto.
- Razonamiento y tareas de codigo (heredadas del modelo base Qwen3.8-Flash-Next).
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Soporte de contexto largo de hasta 262.000 tokens en el tier Q4.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: ejecutar un modelo de 187,6 mil millones de parametros directamente en un Mac Studio M5 Ultra con 256 GB, sin enviar datos a la nube, gracias a los 69,74 GiB en memoria del tier Q4.
- Analisis de documentos e imagenes: usar el codificador de vision junto con el contexto de 262.000 tokens para procesar capturas, diagramas o PDFs escaneados y extraer informacion estructurada.
- Generacion de codigo en local: integrar el modelo en flujos de trabajo de desarrollo en macOS para autocompletado, refactorizacion y explicacion de codigo, manteniendo el codigo propietario en la maquina.
- Procesamiento por lotes de textos largos: aprovechar la ventana de 262K tokens para resumir o clasificar documentos extensos en un solo paso, con el tier Q4 en un Mac Studio.
- Despliegue en cluster de Macs: usar Jucee con Thunderbolt 5 RDMA para repartir el modelo entre varios Macs, alcanzando 5.323 tok/s de prefill en modo Co-Prefill a 32K, util para servir a un pequeno equipo.
- Investigacion y evaluacion de modelos: probar un modelo de gran escala en hardware de consumo para experimentos de prompting, evaluacion de capacidades o prototipado rapido antes de pasar a infraestructura cloud.
- Inferencia en portatil: el tier Q2 (41,73 GiB en memoria) permite ejecutar el modelo en un MacBook Pro de 128 GB, adecuado para demos y trabajo de campo sin conexion.

## Benchmarks y rendimiento

Los datos publicados en la model card miden velocidad de inferencia en Jucee v0.1.0, no calidad de modelo (MMLU, HumanEval, etc.), que no esta disponible.

| Modo / Prompt | Jucee v0.1.0 | Comparacion (exo 0.3.70) |
|---|---|---|
| TB5 Co-Prefill · 32K | 5.323 tok/s prefill · 108,7 tok/s decodificacion (3,3x prefill) | exo TB5 Tensor: 1.620 tok/s prefill · 38,8 tok/s decodificacion |
| 1x Mac Studio · 16K | 121,6 tok/s decodificacion · 4.864 tok/s prefill (2,8x) | exo 1x Studio: 43,5 tok/s decodificacion · 2.693 tok/s prefill |
| 1x MacBook Pro (128 GB) · 4K / 16K / 32K | 80,5 / 73,2 / 65,2 tok/s decodificacion · 1.822 / 1.796 / 1.769 tok/s prefill | Cabe en RAM en MacBook Pro de 128 GB |

Medido en Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB), con cache KV en frio, 128 tokens de salida y RDMA por Thunderbolt 5 verificado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: tier Q4 requiere 69,74 GiB en memoria (recomendado 128 GB para contexto completo de 262K); tier Q2 requiere 41,73 GiB (recomendado 96 GB, o 64 GB a partir de 8K de contexto).
- Codificador de vision: 0,57 GiB adicionales en memoria.
- Almacenamiento: descarga de 165,11 GiB (Q4) o 137,10 GiB (Q2); el archivo incluye una tabla n-gram en BF16 de 95,37 GiB que permanece en disco, por lo que se recomienda SSD local rapido.
- GPU recomendadas: exclusivamente Apple Silicon (M5 Ultra, M5 Max) segun la model card; no se mencionan GPUs NVIDIA.
- Cabe en GPU de consumo: si, en MacBook Pro de 128 GB con tier Q2 o Q4; en Mac Studio de 256 GB con tier Q4 y contexto completo.
- Opciones de despliegue: aplicacion Jucee (macOS 15 o posterior) o compilacion desde el repositorio fuente con `download_model.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 121,6 tok/s de decodificacion en Mac Studio (16K) y 80,5 tok/s en MacBook Pro (4K), con prefill de 4.864 y 1.822 tok/s respectivamente.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparativa de parametros, contexto, rendimiento y licencia. La model card solo compara el rendimiento de Jucee frente a exo 0.3.70 en el mismo hardware, no frente a otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este, GGUF) | 187,6 mil millones | 262.000 tokens | Qwen Community 1.0 | Hugging Face (jucee) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Qwen Community 1.0: impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados: la model card no especifica que idiomas cubre el modelo, lo que limita la planificacion para aplicaciones multilingues.
- Dependencia de hardware Apple Silicon: el despliegue documentado esta ligado a Jucee y macOS 15+, sin soporte declarado para GPUs NVIDIA ni otros backends.
- Requisitos de memoria elevados: incluso el tier Q2 necesita 41,73 GiB en memoria, lo que excluye Macs con menos de 64 GB.
- Almacenamiento: el archivo incluye una tabla n-gram de 95,37 GiB que debe permanecer en disco, lo que exige SSD rapido y espacio libre considerable.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8G ni evaluaciones de sesgo en la informacion proporcionada.
- Repositorio de terceros: la cuantizacion la publica el usuario jucee, no Qwen; los archivos Q4 y Q2 son copias identicas de los de antirez y el codificador de vision de ggml-org.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de cuantizaciones Q4/Q2 originales: https://huggingface.co/antirez/qwen3.8-flash-next-gguf
- Codificador de vision original: https://huggingface.co/ggml-org/Qwen3.8-Flash-Next-GGUF
- Aplicacion Jucee: https://jucee.ai
- Repositorio Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
