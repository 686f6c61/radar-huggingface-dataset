# andrea-ardenti/Qwen3.5-397B-A17B-LLM2EXE

## Resumen

Qwen3.5-397B-A17B-LLM2EXE es una distribucion cuantizada y empaquetada del modelo Qwen3.5-397B-A17B de Qwen (Alibaba Cloud), preparada por Andrea Ardenti para su motor de inferencia LLM2EXE. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 397.000 millones de parametros totales y 17.000 millones activos por token, publicado bajo licencia Apache-2.0. Esta version concreta no es un modelo nuevo: es el mismo conjunto de pesos cuantizado en Q4_K_M (con imatrix de Unsloth) y dividido en un GGUF "base" mas seis ficheros `.l2ex` que contienen los expertos.

La propuesta de valor es permitir ejecutar un modelo MoE de casi 400.000 millones de parametros en un PC Windows convencional con 64 GB de RAM, leyendo desde un SSD NVMe los expertos que no caben en memoria. El motor LLM2EXE, escrito en C, mantiene en RAM solo una parte de los expertos (cache configurable) y accede al resto en disco durante el calculo, lo que reduce drasticamente los requisitos de memoria a costa de velocidad de generacion (2-2,6 tokens/s en el hardware de referencia).

Es relevante ahora porque demuestra una via practica para inferir modelos de escala frontier en hardware de consumo, sin GPU de datacenter y sin cloud, a cambio de throughput bajo. El proyecto esta en fase temprana y solo se ha validado en un unico equipo (Ryzen 7 8700G, 64 GB DDR5, NVMe, GTX 1660 Super), por lo que debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atencion y DeltaNet; pesos no-expertos en Q8_0 |
| Parametros totales | 397.000 millones (modelo base Qwen3.5-397B-A17B) |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | 131.072 tokens (128k) segun los ejemplos de uso del motor |
| Tipos de cuantizacion | Q4_K_M con imatrix (expertos gate/up en Q4_K, down en Q5_K; resto Q8_0) |
| Idiomas soportados | en, it |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF base (10,55 GB) + 6 ficheros `.l2ex` (244 GB total); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B es un transformer MoE con 397.000 millones de parametros totales y 17.000 millones activos por token. La model card del empaquetado menciona explicitamente componentes de atencion y DeltaNet, ademas de un experto compartido, lo que sugiere una arquitectura hibrida con capas de atencion lineal/DeltaNet combinadas con capas de atencion clasica. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de este repositorio no modifica los pesos: `l2e_split` copia los pesos de la cuantizacion Q4_K_M de Unsloth sin alterarlos, de modo que la salida es bit a bit identica a la del GGUF original (verificado por el autor). La innovacion tecnica esta en el motor LLM2EXE, que implementa offload de expertos a SSD: mantiene en RAM una cache de expertos (16-40 GB) y lee del disco los restantes durante el forward pass. El autor verifica paridad de generacion greedy con llama.cpp en 5 de 5 prompts y equivalencia byte a byte entre las 6 partes `.l2ex` y el fichero unico de expertos.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat incluida en el GGUF base.
- Razonamiento y respuesta a instrucciones propias del modelo Qwen3.5-397B-A17B subyacente.
- Capacidades multilingues limitadas a ingles e italiano segun los metadatos del repositorio.
- Servidor compatible con la API de OpenAI (`l2e_server.exe`), lo que permite integrarlo con clientes como opencode o llama-swap.
- Procesamiento de prompts largos (hasta 128k tokens de contexto) con cache de prompt reutilizable entre peticiones.
- Aceleracion opcional de prompt processing mediante GPU con Vulkan 1.3.
- No se documentan en la informacion disponible capacidades especificas de tool calling, agentes, vision o audio para este empaquetado.

## Casos de uso

- Inferencia local de un modelo de escala frontier en estaciones de trabajo sin GPU de datacenter: con 64 GB de RAM y un NVMe de 244 GB se puede servir el modelo en local para tareas de razonamiento, aceptando 2-2,6 tokens/s.
- Asistencia de programacion con opencode: el autor documenta el uso con opencode; el primer prompt de ~10.000 tokens tarda unos 5 minutos con `--gpu`, pero las peticiones siguientes reutilizan el prompt cacheado y arrancan en segundos.
- Servidor compatible con OpenAI para prototipos internos: `l2e_server.exe` expone un endpoint en el puerto configurado, integrable con llama-swap y otros clientes que hablan el protocolo de OpenAI.
- Procesamiento de documentos largos en italiano o ingles: la ventana de 128k tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con el coste de latencia asociado.
- Evaluacion e investigacion de modelos MoE masivos sin acceso a cloud: util para estudiar comportamiento de modelos de 397B en hardware de consumo, con la ventaja de que los pesos son identicos al GGUF original.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse completamente en local, los datos no salen del equipo, lo que encaja en escenarios con requisitos de soberania del dato.
- Experimentacion con motores de inferencia alternativos: sirve como banco de pruebas para comparar LLM2EXE frente a llama.cpp en el mismo hardware (el autor reporta 0,46 tokens/s en llama.cpp frente a 2,1-2,6 en LLM2EXE).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de rendimiento del motor en su hardware de referencia (Ryzen 7 8700G, 64 GB DDR5, NVMe, GTX 1660 Super 6 GB, 16 hilos):

| Metrica | Valor |
|---|---|
| Generacion, cache de expertos 16 GB | 2,1 tokens/s |
| Generacion, cache de expertos 40 GB | 2,6 tokens/s |
| Prompt de 2048 tokens, solo CPU | 16,2 tokens/s |
| Prompt de 2048 tokens, `--gpu` y cache 24 GB | 45,7 tokens/s |
| Generacion con llama.cpp en el mismo PC (mmap, 8 hilos) | 0,46 tokens/s |
| Primer prompt de opencode (~10.000 tokens, `--gpu`) | ~5 minutos |
| Generacion en SSD SATA en lugar de NVMe | ~0,2 tokens/s |

## Requisitos de hardware

- RAM: 64 GB recomendados; el motor usa ~35 GB al inicio de la conversacion y ~45 GB con 128k tokens de contexto y `--cache 24`.
- Disco: SSD NVMe con 244 GB libres; en SATA la generacion cae de ~2 a ~0,2 tokens/s porque los expertos se leen durante el calculo.
- CPU: Windows 10/11 64 bits con AVX2 y FMA (Intel desde 2013, cualquier AMD Ryzen).
- GPU: opcional, con Vulkan 1.3; acelera el prompt processing de ~16 a ~46 tokens/s con una GTX 1660 Super de 6 GB.
- No cabe en GPU de consumo para inferencia completa: el modelo ocupa 244 GB en Q4_K_M y depende del offload a SSD.
- Despliegue: exclusivamente con LLM2EXE (`l2e_run.exe` para una pregunta, `l2e_server.exe` para servidor OpenAI-compatible); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Throughput estimado: 2,1-2,6 tokens/s de generacion y 16-46 tokens/s de procesamiento de prompt en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-LLM2EXE (este) | 397B / 17B | 128k | Apache-2.0 | GGUF + `.l2ex` / LLM2EXE | Offload de expertos a SSD, 2-2,6 tok/s en PC de 64 GB |
| Qwen3.5-397B-A17B (original) | 397B / 17B | no disponible | Apache-2.0 | safetensors | Pesos completos; requiere infraestructura de datacenter |
| Unsloth Qwen3.5-397B-A17B-GGUF | 397B / 17B | no disponible | Apache-2.0 | GGUF Q4_K_M | Origen de la cuantizacion; ejecutable con llama.cpp (0,46 tok/s en el hardware de referencia) |

No se dispone en la informacion proporcionada de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Proyecto en fase temprana: LLM2EXE solo se ha probado en un unico PC; el autor pide reportes de otros hardware.
- Throughput muy bajo: 2-2,6 tokens/s de generacion limita su uso a tareas asincronas o por lotes, no a interaccion en tiempo real.
- Dependencia critica del almacenamiento: en SSD SATA el rendimiento cae a ~0,2 tokens/s, lo que hace el modelo practicamente inutilizable.
- Incompatibilidad de formato: los ficheros `.l2ex` solo funcionan con LLM2EXE; el GGUF base por si solo no es utilizable con llama.cpp ni otros motores.
- Idiomas: los metadatos declaran unicamente ingles e italiano; no se garantiza un buen comportamiento en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de calidad en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el motor LLM2EXE esta en licencia MIT y en desarrollo activo, con posible inestabilidad.
- Requiere 244 GB de disco libre y descarga de 7 ficheros que deben estar en la misma carpeta; descargas incompletas se detectan al arrancar el motor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andrea-ardenti/Qwen3.5-397B-A17B-LLM2EXE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen3.5-397B-A17B-GGUF
- Motor LLM2EXE (GitHub): https://github.com/andreaardenti/LLM2EXE
- Releases de LLM2EXE: https://github.com/andreaardenti/LLM2EXE/releases
- Incidencias de LLM2EXE: https://github.com/andreaardenti/LLM2EXE/issues
- Guia de opencode: https://github.com/andreaardenti/LLM2EXE#using-the-model-with-opencode
- Guia de llama-swap: https://github.com/andreaardenti/LLM2EXE#using-the-model-with-llama-swap
- llama.cpp: https://github.com/ggml-org/llama.cpp
