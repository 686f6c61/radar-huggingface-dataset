# aadeshdev/Qwen4-35B-A3B-HOPE

## Resumen

Qwen4-35B-A3B-HOPE es una variante podada y cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aadeshdev. Combina dos tecnicas: la poda de expertos HOPE, que elimina selectivamente expertos enrutados del MoE original, y la cuantizacion GSQ-RCO de ISTA-DASLab a 3,25 bits por peso. El resultado es un modelo orientado a programacion y razonamiento que reduce drasticamente el peso del backbone de texto respecto al BF16 original (65,26 GiB), manteniendo ocho expertos activos por token.

La relevancia practica del modelo esta en su perfil de despliegue: la variante recomendada P37.5 tiene un backbone de texto de 9,76 GiB, lo que permite ejecutarlo en hardware de consumo modesto. El autor reporta haber ejecutado la evaluacion completa de LiveCodeBench v6 en una RTX 3060 Laptop con 6 GiB de VRAM y 16 GB de RAM del sistema, usando colocacion de expertos CPU/GPU y PLE respaldado en SSD.

El modelo conserva la arquitectura Mixture-of-Experts del Qwen4 original, con 22.950 millones de parametros reales en safetensors y licencia Apache 2.0. Se distribuye tanto en safetensors como en GGUF, con archivos auxiliares separados para PLE, MTP y proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con poda de expertos y cuantizacion GSQ-RCO |
| Parametros totales | 22.950.147.200 (safetensors) |
| Parametros activos | 8 expertos enrutados activos por token (numero total de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO a 3,25 BPW (V2); V1 en 3,0, 3,5 y 4,0 BPW; PLE en Q8; draft MTP en Q4_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts. Sobre ese base se aplican dos transformaciones. Primero, HOPE calcula de forma independiente tres mascaras de eliminacion de expertos usando 2.395.815 tokens de calibracion repartidos en 994 secuencias extraidas del modelo BF16 original. La composicion de ese conjunto de calibracion fue 44,9% ingenieria de software agentica, 30,1% programacion, 18,0% razonamiento tecnico y 7,0% seguimiento de instrucciones en ingles. Segundo, las mascaras se aplican directamente sobre los pesos GSQ-RCO a 3,25 BPW publicados por ISTA-DASLab, de modo que las porciones de expertos empaquetadas que se conservan y sus filas de router coinciden byte a byte con la fuente.

El modelo mantiene ocho expertos enrutados activos por token en todas las variantes. Las variantes V2 difieren en cuantos expertos enrutados se retienen: P37.5 conserva 160 de 256, P50 conserva 128 y P62.5 conserva 96. El autor menciona una actualizacion MTP (multi-token prediction) opcional con un draft Q4_0 basado en los pesos del 7 de diciembre de Qwen, aunque los resultados de benchmark presentados usan especulacion desactivada. No se detalla en la informacion disponible si hubo RLHF o DPO adicional sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento tecnico, con enfasis en programacion y resolvedumbre de problemas tipo competicion.
- Generacion de codigo, evaluada en LiveCodeBench v6 con un 68,00% de pass@1 en la variante P37.5.
- Razonamiento multi-paso con cadenas de razonamiento largas (los benchmarks permiten hasta 96.000 tokens de salida incluyendo razonamiento).
- Capacidad de vision mediante un proyector opcional de 0,57 GiB compartido entre variantes.
- Decodificacion especulativa opcional mediante un draft MTP Q4_0 de 1,01 GiB.
- Soporte de llama.cpp con builds CUDA compatibles con Qwen4 y PLE externo.
- Idiomas: unicamente ingles declarado en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: la variante P37.5, con 9,76 GiB de backbone, se puede ejecutar en un portatil con GPU de 6 GiB de VRAM y 16 GB de RAM usando colocacion de expertos CPU/GPU, lo que la hace adecuada para entornos de desarrollo sin acceso a la nube.
- Resolucion de problemas de codigo competitivo: el modelo resuelve 119 de 175 problemas de LiveCodeBench v6 con 96.000 tokens de presupuesto, por lo que sirve como asistente para entrenamiento y evaluacion en plataformas de algoritmia.
- Generacion de codigo con restricciones de memoria: las variantes P50 (8,34 GiB) y P62.5 (6,92 GiB) permiten desplegar el modelo en GPUs de gama media o en sistemas con poca VRAM, a costa de menor precision (58,29% pass@1 en P50).
- Razonamiento tecnico con cadenas largas: el modelo mantiene el rendimiento hasta 96.000 tokens de salida, util para tareas de analisis que requieren exploracion extensa antes de concluir.
- Procesamiento de imagenes con el proyector de vision opcional: en escenarios donde se necesita interpretar diagramas o capturas junto con codigo, el proyector de 0,57 GiB anade capacidad multimodal sin recargar el backbone.
- Despliegue en pipelines de CI/CD con llama.cpp: al distribuirse en GGUF y requerir solo el archivo PLE Q8 compartido, se puede integrar en flujos automatizados de revision o generacion de codigo en maquinas sin GPU dedicada de gran capacidad.

## Benchmarks y rendimiento

Resultados en LiveCodeBench v6 (175 problemas, presupuesto de 96.000 tokens de salida incluyendo razonamiento):

| Modelo | Backbone | Resueltos a 96K | Pass@1 | Tokens totales | Tokens por solucion |
|---|---:|---:|---:|---:|---:|
| HOPE V2 P37.5 | 9,75 GiB | 119/175 | 68,00% | 3,834M | 32,2K |
| HOPE V2 P50 | 8,33 GiB | 102/175 | 58,29% | 3,216M | 31,5K |
| Qwen4-35B-A3B BF16 original | 65,26 GiB | 125/175 | 71,43% | 4,520M | 36,2K |
| TernaryNet T-Qwen4 | 8,58 GiB | 104/175 | 59,43% | 6,154M | 59,2K |
| Unsloth UD-IQ1_S | 8,62 GiB | 92/175 | 52,57% | 6,370M | 69,2K |

A 32.000 tokens de salida, P37.5 resuelve 99/175 frente a 101/175 del BF16, 83/175 de TernaryNet y 77/175 de UD-IQ1_S. P37.5 resuelve 17 problemas mas que P50, incluidos 10 problemas dificiles, por 1,42 GiB adicionales de backbone. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone de texto de P37.5 ocupa 9,76 GiB; el archivo PLE Q8 compartido requiere 20,27 GiB adicionales, aunque el autor indica soporte de PLE respaldado en SSD para reducir la presion de memoria.
- El autor ejecuto la evaluacion completa en una RTX 3060 Laptop con 6 GiB de VRAM y 16 GB de RAM del sistema, usando colocacion de expertos CPU/GPU y PLE en SSD.
- GPU recomendadas: no disponibles de forma explicita; por el perfil de memoria, el modelo esta pensado para GPUs de consumo con soporte de offload a CPU y SSD.
- Cabe en GPU de consumo: si, segun el reporte del autor, en una RTX 3060 Laptop de 6 GiB con offload.
- Opciones de despliegue: llama.cpp con build CUDA compatible con Qwen4 y soporte de PLE externo; el modelo incluye etiquetas de endpoints compatibles.
- Latencia y throughput: no disponibles. Los recuentos de tokens miden carga de generacion, no velocidad en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | LiveCodeBench v6 pass@1 | Licencia | Formato |
|---|---|---:|---:|---|---|
| HOPE V2 P37.5 | 22,95B (safetensors) | 9,75 GiB | 68,00% | Apache 2.0 | safetensors, GGUF |
| HOPE V2 P50 | no disponible | 8,33 GiB | 58,29% | Apache 2.0 | GGUF |
| TernaryNet T-Qwen4 | no disponible | 8,58 GiB | 59,43% | no disponible | GGUF |
| Unsloth UD-IQ1_S | no disponible | 8,62 GiB | 52,57% | no disponible | GGUF |
| Qwen4-35B-A3B BF16 | 35B nominales | 65,26 GiB | 71,43% | Apache 2.0 | safetensors |

La comparativa se limita a los datos de LiveCodeBench v6 aportados por el autor. La longitud de contexto de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la precision: P37.5 alcanza el 95,2% del numero de soluciones del BF16 en LiveCodeBench v6, y las variantes P50 y P62.5 pierden mas rendimiento.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos GSQ-RCO de terceros pueden tener condiciones adicionales que deben verificarse.
- Requiere un archivo PLE Q8 externo de 20,27 GiB para generar texto, lo que anade complejidad de despliegue y almacenamiento.
- El soporte de tool calling y function calling no esta documentado en la informacion disponible.
- Los resultados de benchmark usan una unica semilla y un unico intento por problema; los autores advierten que samplers, runtimes y politicas de continuacion pueden afectar la precision medida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- La evaluacion se realizo con especulacion desactivada; el impacto del draft MTP en calidad no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivos auxiliares: auxiliary/README.md (ruta relativa en el repositorio)
- Observaciones de calibracion y mascaras: calibration/README.md (ruta relativa en el repositorio)
- Referencia tecnica y contabilidad de BPW: docs/technical-reference.md (ruta relativa en el repositorio)
- Resultados completos de LiveCodeBench v6: results/livecodebench-v6/README.md (ruta relativa en el repositorio)
- Inventario V2: GGUF/V2-GSQ-RCO/inventory.json (ruta relativa en el repositorio)
- TernaryNet: https://ternarynet.com/
- Model card de TernaryNet T-Qwen4: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Discusion con datos por problema: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF/discussions/1
