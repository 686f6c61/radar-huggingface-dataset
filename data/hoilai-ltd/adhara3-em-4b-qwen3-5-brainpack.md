# hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack

## Resumen

Adhara3-EM-4B-Qwen3.5-BrainPack es el repositorio ligero de adaptadores y memoria episódica de Adhara3-EM-4B-Qwen3.5, un sistema de memoria episódica ("brain pack") desarrollado por Xi'an Hoilai Technology (Hoilai & StarLife AI) sobre el modelo base Qwen/Qwen3.5-4B de Alibaba Qwen Team. No es un modelo completo: contiene un paquete de memoria de 33,86 MiB (`brain.pt`, 9,84 M de parámetros de adaptador registrados) y un LoRA de identidad de etapa 1 de 81 MiB con un script de fusión determinista en BF16, pensado para usuarios que ya tienen Qwen3.5-4B (revisión `851bf6e8`) en local.

El problema que resuelve es la persistencia de memoria episódica y la gestión de escrituras en memoria de largo plazo sin reentrenar el backbone congelado: añade un router episódico híbrido con 2.048 slots (1.024 escribibles) y ramas de habilidad condicionales de 4 capas. La versión V4.4 (commit `1140f2e`) mejora el write-gate con supervisión query-as-negative, anclaje semántico SVD mu-ortogonal y InfoNCE multi-vista, reduciendo la tasa de falsa escritura por consulta de usuario del 22,67 % al 0,00 % en su conjunto de evaluación.

Es relevante ahora porque propone un patrón de "memoria externa acoplada" a un LLM de 4B ejecutable en hardware de consumo, con verificación bit-exacta por SHA-256 del proceso de reconstrucción y licencia Apache-2.0. El repositorio tiene 88 descargas y 0 likes, con fecha de creación 2026-12-27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B congelado + adaptador de memoria episódica (Brain Pack V4.4) de 4 capas condicionales y router híbrido; "residual bifurcation" con ramas de habilidad condicionales |
| Parametros totales | No disponible para el modelo fusionado; el Brain Pack registra 9,84 M de parámetros de adaptador; el LoRA de identidad ocupa 81,0 MiB en safetensors |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible explícitamente en la model card; el script de fusión trabaja en BF16 (`merge4.py` produce bases BF16) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA de identidad), PyTorch `brain.pt` (33,86 MiB, SHA-256 `fdec3f0f81905c393ee3c21220b4dd5a2734240edd32c1712416dcb188b0b565`), JSON de configuración `EMConfig` |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) |
| Configuracion de memoria | 2.048 slots (1.024 escribibles), `d_k = 512`, híbrido `K_cand = 16`, `alpha = 0.25` |
| Libreria | transformers (con `trust_remote_code=True` en el repo principal) |
| Pipeline | text-generation |
| Tipo de adapter | Adapter de aprendizaje continuo + memoria episódica (episodic-memory) + continual-learning |

## Arquitectura y entrenamiento

El sistema mantiene congelado el backbone de Qwen3.5-4B en BF16 (etapa 1) y acopla dos componentes: un LoRA de identidad de etapa 1 que se fusiona de forma determinista para reconstruir la base bit-exacta, y un "brain pack" V4.4 de 33,86 MiB que contiene el router episódico y las ramas de habilidad condicionales de 4 capas (idénticas bit a bit a V4.3). La fusión de etapa 1 corre en CPU en aproximadamente 95 segundos, deja 297 tensores de la torre visual sin cambios bit a bit y valida dos SHA-256 de fragmentos. El paquete de código `adhara_em/` (commit `1140f2e`, Apache-2.0) contiene los módulos `config`, `memory`, `bifurcation`, `graft` y `backbones`.

La innovación destacable de V4.4 (SHA-256 `fdec3f0f…`) es la actualización del router y la cabecera de escritura: supervisión query-as-negative en el write-gate (`--query-neg-weight 0.75`), anclaje semántico SVD mu-ortogonal sobre el backbone congelado (`--sem-preserve-weight 0.20`) con autoalineación lectura-escritura (`--self-align-weight 0.30`), InfoNCE multi-vista por parafraseo con `group_key`, y un prefiltro léxico híbrido más suave en `retrieve_from_vector`. No se indica el número de tokens de entrenamiento ni la composición del dataset; sí hay una evaluación sobre 599 ejemplos held-out y un stream fijo de 100 casos. No se documenta uso de RLHF ni DPO, solo entrenamiento de adaptadores con `lr=1e-4` (`Q0_s42`).

## Capacidades

- Generación de texto multilingüe en chino (zh) e inglés (en) sobre el backbone Qwen3.5-4B.
- Memoria episódica de largo plazo: almacenamiento y recuperación sobre 2.048 slots (1.024 escribibles) con `d_k = 512`.
- Router híbrido de recuperación y write-gate con control de falsas escrituras (0,00 % en consultas de usuario en el conjunto de evaluación V4.4).
- Ramas de habilidad condicionales de 4 capas acopladas al backbone congelado (bifurcación residual).
- Aprendizaje continuo mediante adaptadores sin recablear el modelo base completo.
- Reconstrucción determinista de la base BF16 verificable por SHA-256.
- Soporte de `trust_remote_code=True` en el repositorio principal para montaje automático.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente (busca agentes de memoria episódica).
- Modo de razonamiento tipo thinking: no disponible.
- Capacidades de visión: el script de fusión preserva 297 tensores de la torre visual del Qwen3.5-4B base, pero no se detallan capacidades multimodales en la model card.

## Casos de uso

- Agentes conversacionales con memoria persistente: el brain pack mantiene 2.048 slots con 1.024 escribibles y un write-gate que reduce las escrituras erróneas (0,00 % de falsa escritura por consulta en V4.4), lo que permite recordar hechos de usuario entre sesiones en un modelo de 4B en hardware local.
- Atención al cliente multi-turno: el router híbrido recupera recuerdos con prefiltro léxico y recall de span de hecho único del 95,33 %, útil para recuperar datos concretos del cliente sin recargar la ventana de contexto.
- Sistemas de memoria de equipo de desarrollo: aprendizaje continuo por adaptadores sin reentrenar Qwen3.5-4B, integrándolo sobre una base local ya descargada y replicando el resultado bit a bit con `merge4.py` y los SHA-256 verificados.
- Prototipado de investigación en memoria episódica: la configuración (`K_cand = 16`, `alpha = 0.25`, `d_k = 512`, 4 capas condicionales) y el código Apache-2.0 permiten experimentar con routers y gates sobre un backbone pequeño y reproducible.
- Despliegue de asistentes en dispositivos de consumo: el paquete añade solo 33,86 MiB al modelo base, por lo que el incremento de VRAM y de almacenamiento es pequeño en comparación con reentrenar o duplicar un checkpoint completo.
- Replicación exacta de experimentos: el flujo de dos pasos (fusión de LoRA de identidad + montaje de `brain.pt`) con hashes de integridad permite auditar resultados de referencia en trabajos comparativos sobre modelos de 4B.
- Integración en pipelines de CI/CD de modelos: los scripts `merge4.py` y `attach_to_local_qwen35.py` se ejecutan en CPU (unos 95 segundos la fusión) y verifican integridad, lo que encaja en un pipeline de validación antes de servir el modelo.

## Benchmarks y rendimiento

| Metrica (Held-Out 599 Eval + Fixed-100 Stream) | V4.3 (`91673697…`) | V4.4 (`fdec3f0f…`) | Delta |
|---|---:|---:|---:|
| Positive Write Rate | 96,67 % | 96,67 % | 0,00 pp |
| Negative False-Write Rate (menor es mejor) | 1,67 % | 1,34 % | -0,33 pp |
| User Query False-Write Rate (menor es mejor) | 22,67 % (68/300) | 0,00 % (0/300) | -22,67 pp |
| Single-Fact Span Recall | 95,00 % | 95,33 % | +0,33 pp |
| Update-Gate FPR (menor es mejor) | 2,94 % | 1,68 % | -1,26 pp |
| Fixed-100 Non-Correction Overwrites (menor es mejor) | 0 | 0 | 0 |
| Fixed-100 Stream Top-1 | 80 % | 83 % | +3 pp |
| Fixed-100 Stream Top-4 | 85 % | 88 % | +3 pp |
| Fixed-100 Exact Single-Slot | 69 % | 75 % | +6 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo fusionado en la información disponible. Los datos anteriores son métricas propietarias de memoria episódica del autor.

## Requisitos de hardware

- El Brain Pack añade 33,86 MiB y el LoRA de identidad 81,0 MiB sobre el backbone Qwen3.5-4B; el requisito de VRAM dominante es el del modelo base y depende de su dtype y cuantización, datos no disponibles en la model card.
- GPU recomendadas: no disponible; el repo no especifica GPU de referencia (la fusión de etapa 1 corre en CPU en ~95 s).
- Cabe en GPU de consumo: no disponible explícitamente, aunque al ser un backbone de 4B es plausible en GPUs consumer con cuantización, siempre que Qwen3.5-4B se sirva aparte; no se confirma en la información proporcionada.
- Opciones de despliegue: `transformers` (flujo documentado con `merge4.py` + `attach_to_local_qwen35.py`), y el repo principal `hoilai-ltd/Adhara3-EM-4B-Qwen3.5` permite `from_pretrained` con `trust_remote_code=True`. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adhara3-EM-4B-Qwen3.5-BrainPack | Brain Pack 9,84 M adaptador + base Qwen3.5-4B | No disponible | Memoria episódica: Span Recall 95,33 %, User Query FPR 0,00 % (V4.4) | Apache-2.0 | Hugging Face y ModelScope |
| Adhara3-EM-4B-Qwen3.5 (repo principal) | Mismo sistema con pesos completos | No disponible | Mismos resultados V4.4 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B (según nomenclatura) | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face (revisión `851bf6e8`) |
| Otros modelos de memoria episódica sobre LLM de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo está etiquetado para zh y en; el rendimiento en castellano u otros idiomas no está documentado.
- La model card es un repositorio de artefactos de adaptador, no un checkpoint autónomo: requiere descargar Qwen/Qwen3.5-4B en la revisión exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`; otra revisión puede romper la reconstrucción bit-exacta.
- La reconstrucción depende de SHA-256 fijos; cualquier edición de los ficheros o del base invalida la verificación.
- Requiere ejecutar código propio del repositorio (`trust_remote_code=True` en el repo principal, scripts `merge4.py` y `adhara_em/`); conviene auditar los ficheros antes de desplegar en producción.
- Riesgo de alucinación del backbone Qwen3.5-4B no cuantificado en la información disponible.
- Las métricas publicadas son internas al autor (599 eval + stream fijo de 100) y no son comparables con benchmarks estándar; el FPR de update-gate de 1,68 % implica escrituras incorrectas residuales.
- El paquete de identidad es de etapa 1 y el brain pack está congelado en V4.4; no se documenta compatibilidad con la torre visual más allá de la preservación bit a bit de 297 tensores.
- Licencia Apache-2.0 declarada por Xi'an Hoilai Technology Co., Ltd.; el modelo base es Apache-2.0 de Alibaba Qwen Team. No se indican restricciones comerciales adicionales.
- Repositorio joven (creado 2026-12-27, 0 likes) y sin evaluaciones independientes conocidas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack
- Repositorio principal con pesos completos: https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5
- Espejo en ModelScope: https://modelscope.cn/models/Hoilai/Adhara3-EM-4B-Qwen3.5-BrainPack
- Código principal (Apache-2.0, commit `1140f2e`): https://github.com/umr-xiaomai/Adhara
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
