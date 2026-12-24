# agentionai/Qwen4-35B-A3B-Gyro-GGUF

## Resumen

Qwen4-35B-A3B Gyro es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos, segun la nomenclatura A3B), publicada por agentionai bajo licencia Apache 2.0. El autor aplica un esquema propio de codificacion llamado "rotor code" sobre los expertos enrutados, con el objetivo de reducir el peso del fichero manteniendo baja la divergencia respecto a su referencia de 8 bits.

El resultado son cuatro variantes: Gyro-L (16,9 GB / 15,73 GiB), Gyro-M (12,9 GB / 11,36 GiB) y sus versiones "fast" (16,1 GB y 11,4 GB), que decodifican aproximadamente un 18 % y un 20 % mas rapido respectivamente. El modelo incluye la capa de prediccion multi-token de Qwen para drafting, lo que habilita decodificacion especulativa.

Su relevancia practica es que reduce un MoE de 35.000 millones de parametros a un fichero de 16,9 GB con calidad medible frente a cuantizaciones de terceros del mismo tamano (UD-Q2_K_XL, UD-IQ2_M, IQ3_S), lo que permite ejecutarlo en GPU de consumo de gama alta. La contrapartida: los ficheros Gyro usan tipos tensoriales que llama.cpp upstream todavia no carga, y el propio autor confirma que las pruebas end-to-end se han hecho solo en ROCm y CPU, no en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B; incluye capa de prediccion multi-token (PLE, n-gram table) |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | No disponible con cifra oficial; la nomenclatura A3B indica aproximadamente 3.000 millones activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Gyro-L, Gyro-M, Gyro-L-fast, Gyro-M-fast (rotor code propio sobre expertos enrutados); el repo AP separado ofrece Q8_0 y Q4_K_XL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); requiere la tabla PLE en un segundo fichero |
| Tamano del repo | 98,8 GB (incluye todas las variantes publicadas) |
| Tamano de los ficheros | Gyro-L-noPLE 15,73 GiB (16,9 GB); Gyro-M-noPLE 11,36 GiB (12,2 GB); Gyro-L-fast-noPLE 15,01 GiB (16,1 GB); Gyro-M-fast-noPLE 10,64 GiB (11,4 GB) |
| Tabla PLE | `Qwen4-35B-A3B-Q8_0-PLE.gguf`, 20,27 GiB, alojada en el repo `agentionai/Qwen4-35B-A3B-AP-GGUF` |
| Motor de ejecucion | agentionai/Strata fork, release `v0.2.40-gyro1` (no compatible con llama.cpp upstream ni Strata upstream) |
| Fecha de creacion / ultima actualizacion | 2026-12-06 / 2026-12-23 |
| Descargas / likes | 21.418 / 13 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35.896.231.808 parametros totales. La ficha publicada no detalla la composicion del dataset ni el numero de tokens de entrenamiento del modelo original; no hay informacion disponible sobre fases de RLHF o DPO.

La contribucion del publisher esta en la cuantizacion, no en el entrenamiento. Los expertos enrutados se almacenan con un codec propio ("rotor code") que sustituye el esquema de cuantizacion por bloques habitual, y las variantes "fast" anaden un codificador adicional que reduce el fichero en 0,8 GB y acelera la decodificacion un 18 % (Gyro-L fast) y un 20 % (Gyro-M fast). Ademas, los ficheros no incluyen la tabla PLE: esta se carga por separado desde el repo AP, junto con la capa de prediccion multi-token que Qwen usa para drafting en decodificacion especulativa. El modo "thinking" esta activado por defecto y las recomendaciones de muestreo remiten a la model card del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento extendido mediante modo thinking activado por defecto.
- Generacion de codigo y trabajo como agente de programacion: el autor reporta 121 y 119 tareas superadas de 152 en dos pasadas de una suite de coding-agent.
- Uso en sesiones de agente de multiples pasos: se reportan 90 sesiones de agente con Gyro-M sin bucles de repeticion.
- Decodificacion especulativa apoyada en la capa de prediccion multi-token incluida.
- Escritura de transcripciones de tool calls, uno de los tipos de texto evaluados en las mediciones de divergencia.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistencia de programacion en local: un fichero de 15,73 GiB ejecutable en una GPU de 24 GB deja margen para el contexto y la tabla PLE; el modelo maneja codigo y transcripciones de tool calls, los dos dominios donde la divergencia medida es mas baja (0,0306 y 0,1813).
- Agentes de codigo autonomos en CI: el autor reporta 121 y 119 de 152 tareas de coding-agent completadas, y 90 sesiones de agente consecutivas sin bucles de repeticion con Gyro-M, lo que lo hace apto para pipelines donde el fallo por repeticion infinita es el riesgo principal.
- Servidor de inferencia en una sola GPU de gama alta: la variante fast de Gyro-L (15,01 GiB) ofrece un 18 % mas de velocidad de decodificacion con 0,8 GB menos de memoria, util cuando el cuello de botella es el throughput y no la calidad.
- Evaluacion comparativa de cuantizaciones: el autor publica metodologia reproducible (KL divergence de la distribucion del siguiente token frente a una referencia de 8 bits sobre cinco tipos de texto), por lo que sirve como referencia metodologica para validar otras cuantizaciones de modelos MoE.
- Experimentacion en hardware AMD: los binarios de Strata incluyen build ROCm 7.2 (gfx1151) probada end-to-end, lo que lo convierte en una opcion para laboratorios con GPUs AMD y sin CUDA.
- Prototipado offline en CPU: las pruebas end-to-end del autor cubren CPU aparte de ROCm; con Gyro-M-fast (10,64 GiB) es viable aunque con latencia alta, para validar prompts antes de pasar a GPU.
- Generacion aumentada por recuperacion (RAG) con contexto local: aunque la longitud de contexto no esta publicada, un MoE disperso de este tamano sobre GPU de consumo permite mantener un servidor privado de respuesta sobre documentos internos sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones propias de fidelidad de cuantizacion: divergencia KL media de la distribucion del siguiente token frente a la referencia de 8 bits del autor (menor es mejor), sobre el mismo build y configuracion.

| Tipo de texto | Gyro-L | unsloth UD-Q2_K_XL | unsloth UD-IQ2_M | ISTA-DASLab IQ3_S |
|---|---:|---:|---:|---:|
| Texto reservado (held-out) | 0,0713 | 0,0864 | 0,1010 | 0,1045 |
| Codigo | 0,0306 | 0,0356 | 0,0410 | 0,0405 |
| Transcripciones de tool calls | 0,1813 | 0,2734 | 0,3249 | 0,3232 |
| Web | 0,0539 | 0,0715 | 0,0843 | 0,0741 |
| Fuera de dominio | 0,0644 | 0,0861 | 0,0995 | 0,0858 |
| Tamano del fichero de pesos | 16,9 GB | 16,2 GB | 15,1 GB | 16,6 GB* |

\* incluye un embedding en precision completa de 1,0 GB.

| Tipo de texto | Gyro-L (16,9 GB) | Gyro-M (12,2 GB) |
|---|---:|---:|
| Texto reservado | 0,0713 | 0,1828 |
| Codigo | 0,0306 | 0,0770 |
| Transcripciones de tool calls | 0,1813 | 0,2950 |
| Web | 0,0539 | 0,1742 |
| Fuera de dominio | 0,0644 | 0,1946 |

Tasa de coincidencia con el token top de la referencia para Gyro-L: 88,4 % en texto reservado, 96,8 % en codigo, 89,2 % en tool calls, 89,7 % en web y 90,6 % fuera de dominio. Como referencia, la cuantizacion AP-Q4_K_XL de 23,1 GB del mismo autor obtiene 0,0364 en texto reservado y es compatible con llama.cpp v1.1.1 o superior. Aceleracion de las variantes fast: aproximadamente +18 % en Gyro-L fast y +20 % en Gyro-M fast, con 0,8 GB menos de fichero.

## Requisitos de hardware

- VRAM estimada: Gyro-L-fast (15,01 GiB de pesos) mas la tabla PLE Q8_0 (20,27 GiB) si se codifica en 8 bits, mas la cache KV; el autor no publica cifras de VRAM agregada, solo tamanos de fichero.
- Gyro-M-fast (10,64 GiB) es la variante mas ligera y la unica que deja espacio razonable para cache KV en tarjetas de 16 GB, segun los tamanos de fichero publicados.
- GPU recomendadas: no hay recomendacion explicita del autor. Por tamano de pesos, Gyro-L exige una GPU de 24 GB o superior (RTX 4090, A100 40 GB, H100) si se quiere mantener contexto amplio; Gyro-M cabe en GPU de 16 GB de gama alta de consumo.
- Estado de soporte por plataforma: AMD GPU (ROCm 7.2, gfx1151) y CPU probados end-to-end por el autor. NVIDIA (CUDA 12 y 13): compila en CI pero no se ha ejecutado aun en GPU NVIDIA, segun la propia ficha.
- Despliegue: exclusivamente mediante el fork agentionai/Strata, release `v0.2.40-gyro1` (`./setup.sh --family qwen4 --model Agention-Gyro-M`, o `Agention-Gyro-M-fast`, `Agention-Gyro-L`, `Agention-Gyro-L-fast`). Incluye binarios precompilados Linux x86_64 para CUDA 13, CUDA 12 y ROCm 7.2.
- No compatible con llama.cpp upstream ni con Strata upstream para los ficheros Gyro. Para llama.cpp upstream hay que usar el repo `agentionai/Qwen4-35B-A3B-AP-GGUF` (Q4_K_XL, 23,1 GB), que requiere llama.cpp v1.1.1 o superior.
- Latencia y throughput: no se publican valores absolutos en tokens por segundo; solo incrementos relativos de decodificacion (+18 % y +20 % en las variantes fast).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL en held-out) | Tamano de pesos | Licencia | Motor |
|---|---|---|---|---|---|---|
| Gyro-L (este) | 35,9 B MoE (~3 B activos) | No disponible | 0,0713 | 16,9 GB | Apache 2.0 | Strata fork v0.2.40-gyro1 |
| Gyro-M (este) | 35,9 B MoE (~3 B activos) | No disponible | 0,1828 | 12,2 GB | Apache 2.0 | Strata fork v0.2.40-gyro1 |
| AP-Q4_K_XL (agentionai) | 35,9 B MoE (~3 B activos) | No disponible | 0,0364 | 23,1 GB | Apache 2.0 | llama.cpp >= v1.1.1 |
| unsloth UD-Q2_K_XL | 35,9 B MoE (~3 B activos) | No disponible | 0,0864 | 16,2 GB | Apache 2.0 (derivada) | llama.cpp |
| unsloth UD-IQ2_M | 35,9 B MoE (~3 B activos) | No disponible | 0,1010 | 15,1 GB | Apache 2.0 (derivada) | llama.cpp |
| ISTA-DASLab IQ3_S | 35,9 B MoE (~3 B activos) | No disponible | 0,1045 | 16,6 GB* | Apache 2.0 (derivada) | llama.cpp |

\* incluye embedding en precision completa de 1,0 GB. Todos los modelos comparados derivan del mismo base Qwen/Qwen4-35B-A3B; la comparativa es de cuantizaciones, no de modelos fundacionales distintos.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros Gyro requieren el fork agentionai/Strata en la release `v0.2.40-gyro1`; llama.cpp upstream, Ollama, vLLM y TGI no los cargan con los tipos tensoriales actuales.
- Soporte NVIDIA incompleto: el propio autor declara que los builds CUDA compilan en CI pero no se han probado en una GPU NVIDIA, solo en ROCm y CPU.
- Dependencia de dos ficheros: los GGUF Gyro no incluyen la tabla PLE; sin descargar `Qwen4-35B-A3B-Q8_0-PLE.gguf` (20,27 GiB) del repo AP el modelo no funciona correctamente.
- La tabla PLE pesa mas que el fichero de pesos principal en algunas combinaciones (20,27 GiB frente a 15,01 GiB de Gyro-L-fast), por lo que el ahorro real de memoria y disco es menor del que sugiere el tamano del fichero de pesos.
- Gyro-M pierde bastante fidelidad: la divergencia KL sube de 0,0713 a 0,1828 en texto reservado y de 0,1813 a 0,2950 en transcripciones de tool calls; el autor recomienda Gyro-L si cabe en memoria.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad, sesgo ni seguridad; las mediciones son exclusivamente de fidelidad de cuantizacion frente a la referencia de 8 bits.
- Longitud de contexto no publicada: no se puede planificar el uso en escenarios de contexto largo sin consultar la model card del modelo base.
- Idiomas no declarados: los tags del Hub no listan idiomas, por lo que no hay garantia documentada de cobertura multilingue.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens en produccion si no se desactiva.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion derivada conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Cifras de rendimiento de agente (121/119 de 152 tareas, 90 sesiones sin bucles) proceden del propio publisher, sin suite ni metodologia publicada de forma independiente.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repo AP (tabla PLE y fichero compatible con llama.cpp): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de inferencia (release v0.2.40-gyro1): https://github.com/agentionai/Strata/releases/tag/v0.2.40-gyro1
- Documentacion tecnica Gyro del fork: https://github.com/agentionai/Strata/blob/v0.2.40-gyro1/docs/GYRO.md
- Issues del fork: https://github.com/agentionai/Strata/issues
- Sitio del publisher: https://www.agention.ai/
