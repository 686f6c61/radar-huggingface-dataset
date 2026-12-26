# hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4

## Resumen
Adhara3-EM-35B-A3B-Qwen4 es una variante de Qwen/Qwen4-35B-A3B-FP8 desarrollada por Xi'an Hoilai Technology Co., Ltd. (HoiLai & StarLife AI) que añade un Brain Pack de 22,1 MiB (`6.563.210` parámetros de adaptador) sobre el modelo base congelado. El objetivo es dotar a un MoE de 35B nominales (3B activos) de aprendizaje continuo posterior al despliegue sin reentrenar los pesos base: memoria episódica en línea y ramas residuales condicionales para habilidades concretas.

La propuesta técnica se apoya en dos mecanismos. El primero es una memoria episódica (128 slots escribibles y 896 slots bloqueados) que usa características de la capa 40 del modelo base con cabeceras de escritura y actualización, y un motor de recuperación simétrico con un slot `null` para abstenerse cuando no hay coincidencia. El segundo son cuatro ramas SwiGLU residuales ancladas en las capas `.mlp` 15, 19, 27 y 35, que se activan solo en entradas que activan la habilidad aprendida.

Es relevante ahora porque mantiene la licencia Apache 2.0 del modelo base, conserva los pesos base sin modificar (drift cero en el paso 0, `max |Δlogits| = 0.0`) y permite una actualización persistente de apenas 22 MiB en lugar de rehacer el modelo completo. El contexto y la ventana de tokens no se indican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) sobre Qwen4-35B-A3B-FP8, con Brain Pack de adaptador (memoria episódica y ramas residuales condicionales) |
| Parametros totales | 56.823.261.843 parámetros de pesos completos (metadatos del Hub); Brain Pack adicional de 6.563.210 parámetros |
| Parametros activos | 3B (nominal, según el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 56,07 GiB) + `brain_pack/brain.pt` (22,09 MiB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen4-35B-A3B-FP8` (revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`), que permanece congelado sin cambios. Sobre él se monta un Brain Pack de 23.162.259 bytes (`6.563.210` parámetros más `12.292` buffers, SHA-256 `82798643bcc8d835113b6e8aac9b64b3785e1f224cd85d73ef62d996c1692e85`) en el formato `V3.5-ACL B42`. El Brain Pack implementa memoria episódica en línea usando características de la capa 40 del modelo base, cabeceras de escritura/actualización con puertas (`write_beta` / `update_beta`) y un motor de recuperación de doble torre con un sink `null` que se abstiene cuando no hay recuperación válida.

El segundo mecanismo son cuatro ramas residuales SwiGLU condicionales, ancladas en las capas `.mlp` 15, 19, 27 y 35, identificadas por localización de conflicto de gradiente. Estas ramas se activan de forma condicional para mejorar la precisión en la habilidad aprendida sin afectar a entradas generales no relacionadas. El despliegue requiere `transformers >= 5.x` con `trust_remote_code=True`; los motores que ignoran `auto_map` (como `vLLM` o `SGLang` por defecto) cargan solo los pesos base congelados sin los ganchos de Adhara-EM. El runtime aplica una asignación n-grama residente en host para un único GPU de 48 GB.

## Capacidades
- Generación de texto en chino e inglés con el modelo base MoE de 35B nominales / 3B activos.
- Memoria episódica en línea: escritura de hechos, recuperación sin historial de conversación (cold recall) y corrección en el sitio (sobrescritura con `update_beta >= 0.5`).
- Mecanismo de abstención mediante slot `null` cuando no existe un episodio relevante.
- Habilidades condicionales mediante ramas residuales de 4 capas, con activación controlada.
- Persistencia determinista entre procesos del Brain Pack actualizado (`save_brain_pack` / `brain_pack_path`).
- Compatibilidad con el pipeline de `text-generation` e integración en `transformers` con `AutoModelForCausalLM`.

## Casos de uso
- Memoria conversacional persistente en un asistente: usar `remember` para almacenar datos del usuario (por ejemplo, el nombre de una mascota o un código de proyecto) y `chat_with_memory` para recuperarlos sin pasar historial en la ventana de contexto.
- Corrección de hechos registrados: sobrescribir un dato previamente guardado con una nueva escritura y verificar la actualización en la siguiente consulta, gracias a la escritura con `update_beta >= 0.5` y umbral de 0,80.
- Agentes multi-turno ligeros: guardar el estado de las tareas en el Brain Pack y recuperarlo entre sesiones sin reenviar todo el transcript.
- Servicio de atención al cliente con fichas de usuario: almacenar preferencias y detalles concretos de cada cliente en los slots escribibles y consultarlos en cero historial.
- Aprendizaje continuo sobre un modelo base congelado: añadir una habilidad concreta mediante ramas condicionales sin reentrenar los 56 GiB de pesos base, reduciendo el coste de despliegue a 22,1 MiB.
- Despliegue en un único GPU de 48 GB (L40S/A6000): ejecutar el modelo con `adhara_max_gpu_gb=36` y al menos 64 GB de RAM de host, manteniendo la tabla n-grama y las capas 38-39 en CPU.
- Persistencia y reutilización del estado: guardar el Brain Pack actualizado tras una sesión y recargarlo en otro proceso mediante `brain_pack_path`.

## Benchmarks y rendimiento
Datos verificados en `V3.5-ACL` sobre un único NVIDIA L40S de 48 GB, con `n = 300` episodios no vistos:

| Sistema | Span Recall | Post-hoc Blind Gemini Accuracy | Notas |
|---|---:|---:|---|
| Base congelado (`Qwen4-35B-A3B-FP8`) | — | 0,67% (0,33% auditado) | Sin memoria episódica |
| `Oracle-Pure` (span gold forzado, sin ramas) | Oracle | 89,00% (`267/300`) | Base puro con características de capa 40 |

El resto de resultados del informe no aparece en la información disponible; no se publican cifras de MMLU, HumanEval, GSM8K ni de los sistemas completos en el contenido facilitado.

## Requisitos de hardware
- VRAM estimada: la configuración de referencia cabe en un único GPU de 48 GB (L40S o A6000), con `adhara_max_gpu_gb=36` y al menos 64 GB de RAM de host (la tabla n-grama y las capas 38-39 residen en CPU).
- GPU recomendadas: NVIDIA L40S o A6000 de 48 GB según la evaluación del informe. No se indican otros modelos en la información disponible.
- Uso en GPU de consumo: no disponible; no se especifica si el modelo cabe en una RTX 4090 u otras GPUs de consumo.
- Despliegue: `transformers >= 5.x` con `trust_remote_code=True`, `accelerate`, `tiktoken` y `xgrammar`. Con `vLLM`/`SGLang` por defecto se carga solo el modelo base congelado sin los ganchos de Adhara-EM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Memoria continua | Idiomas |
|---|---|---|---|---|---|
| Adhara3-EM-35B-A3B-Qwen4 | 56,82B (metadatos) / 3B | No disponible | Apache 2.0 | Sí (Brain Pack 22,1 MiB) | zh, en |
| Qwen4-35B-A3B-FP8 (base) | 35B nominales / 3B | No disponible | Apache 2.0 | No | No disponible |
| Adhara3-EM-35B-A3B-Qwen4-BrainPack | 6,56M parámetros de adaptador | No disponible | Apache 2.0 | Sí | zh, en |
| Otras alternativas MoE comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: el mecanismo de abstención mediante slot `null` existe, pero no hay datos de evaluaciones completas sobre tasas de error en entradas ambiguas.
- Idiomas: solo se declaran chino e inglés; no se indican capacidades en castellano.
- Licencia: Apache 2.0 para modelo base, Brain Pack y código, lo que permite uso comercial; verificar si el modelo base Qwen4-35B-A3B-FP8 mantiene Apache 2.0 en la revisión citada.
- Dependencias de despliegue: requiere `trust_remote_code=True` y `transformers >= 5.x`; con `trust_remote_code=False` o en motores que ignoran `auto_map` (vLLM/SGLang por defecto) se pierden las capacidades de Adhara-EM.
- Contenido no verificado: el escenario `Oracle-Pure` es un oráculo de span forzado, no un modo de producción.
- Repositorio sin señales de adopción: 0 descargas y 0 likes en el momento de la ficha; el proyecto es muy reciente.

## Enlaces
- Hugging Face: https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4
- Brain Pack acompañante: https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4-BrainPack
- Código fuente: https://github.com/umr-xiaomai/Adhara
- ModelScope (mirror): https://modelscope.cn/models/Hoilai/Adhara3-EM-35B-A3B-Qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`)
- Paper: *Adhara-EM: A Plug-in Continual Brain Pack for Frozen Sparse MoE Models* (informe técnico de HoiLai & StarLife AI, 2026); sin URL específica disponible.
