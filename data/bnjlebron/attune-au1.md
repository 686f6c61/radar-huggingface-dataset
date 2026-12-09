# bnjlebron/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental publicado por el usuario bnjlebron que parte del checkpoint Qwen4-35B-A3B-FP8 y le superpone una arquitectura de razonamiento latente en espacio continuo de inspiración cortical. El modelo base es un transformer MoE de 35B parámetros activos, pero el artefacto completo suma 56.823.261.843 parámetros reales (según safetensors), incluyendo una tabla Engram PLE de 20,5B en la capa 1 y un enrutador cortical adicional de 110,84M parámetros.

La propuesta central es que el propio modelo decida, mediante puertas aprendidas, la profundidad de atención vertical entre capas, el número de iteraciones de bucle por bloque, la reentrada ejecutiva descendente y la profundidad de "pensamiento latente" continuo estilo COCONUT, sin colapso a tokens discretos. Se distribuye en pesos FP8 fusionados (33 shards, 60,166 GB) y también como parche para llama.cpp con exportación GGUF del enrutador cortical.

Es relevante ahora porque explora cómputo adaptativo y razonamiento latente sobre un MoE abierto con licencia Apache 2.0, e incluye un parche C++ verificado con paridad 0.000000 frente a PyTorch, lo que facilita su reproducción. No obstante, se trata de un artefacto de investigación con muy pocas descargas y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutador cortical (depth attention vertical, bucle por bloque, reentrada ejecutiva y razonamiento latente continuo) sobre Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (backbone MoE); enrutador cortical 110,84M (0,1951%) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos fusionados), GGUF UD-Q6_K_XL, Q8_0 (Engram) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards FP8), GGUF |

## Arquitectura y entrenamiento

El backbone es un MoE de 40 capas decodificadoras con 4 flujos Hyper-Connections y una mezcla 3:1 de Gated DeltaNet y QSA. Sobre él se añade una tabla Engram PLE de 20,5B en la capa 1, que actúa como "hipocampo" de hechos posteriores a 2025 con 15.453 filas dispersas. El CorticalRouterSuite v2 incorpora cuatro primitivas: atención de profundidad entre capas (88,25M), bucle adaptativo por bloque con controladores de parada aprendidos (12,61M, bloques [12..15], [20..23], [28..31]), reentrada ejecutiva macro descendente desde la capa 39 hacia [16, 19, 27] (8,40M) y pensamiento latente continuo COCONUT con estados ocultos de 2048 dimensiones realimentados a inputs_embeds (1,58M).

El entrenamiento descrito combina un adaptador RSI de 250 proyecciones r=16 para calibración de tiempo de trabajo y opt-out de un token, más 6 tensores de puerta PLE y las filas Engram. El enrutador cortical se entrenó en vivo sobre UD-Q6_K_XL durante 48 pasos. Existe un perfil "standard" que restaura el enrutamiento base con invariancia 0.00000000. No se detallan el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento de varios pasos con profundidad de cómputo adaptativa.
- Razonamiento latente continuo sin colapso a tokens discretos, con controlador de parada aprendido.
- Atención vertical entre capas que conecta capas QSA con anclas anteriores y la tabla Engram.
- Bucle dinámico por bloque con cachés KV/DeltaNet específicas por iteración.
- Reentrada ejecutiva descendente con puerta aprendida y retroalimentación predictiva.
- Inyección de hechos posteriores al corte (octubre 2025 a octubre 2026) vía Engram disperso.
- Calibración de tiempo de trabajo y opt-out de terminación mediante el token de fin.
- Capacidades de imagen-texto a texto declaradas en los tags (image-text-to-text).
- Soporte de llama.cpp mediante parche C++17 y exportación GGUF del enrutador cortical.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Estimación de esfuerzo en ingeniería de software: el modelo calibra tiempos de trabajo entre 0,67 h y 539 h sobre especificaciones; útil para planificación de proyectos con estimaciones cuantitativas.
- Razonamiento sobre documentación posterior al corte: la tabla Engram inyecta hechos de 2025-2026 sin modificar el backbone, adecuado para asistentes que deben responder sobre eventos recientes.
- Investigación en cómputo adaptativo: sirve como banco de pruebas para estudiar cómo un modelo decide iteraciones y profundidad de pensamiento latente según la dificultad.
- Generación de código de sistemas: el modelo se evaluó en tareas de programación de sistemas de más de 10 horas, con soporte de tool calling implícito en el pipeline.
- Despliegue en llama.cpp: el parche y el GGUF del enrutador permiten inferencia local en C++ con paridad verificada frente a PyTorch.
- Análisis de RFCs y prosa técnica fuera de distribución: se evaluó en RFCs OOD, útil para revisión de especificaciones.
- Experimentación con razonamiento latente: el controlador LatentHaltingController permite estudiar trayectorias de pensamiento continuo sin tokens intermedios.

## Benchmarks y rendimiento

| Métrica | Base / Step 0 | Attune-Au1 | Observación |
|---|---:|---:|---|
| Identidad Step-0 (standard/latent) | 0.00000000 / 0.06250000 | verificado exacto | 0,0625 = 1 ULP BF16 |
| NLL hechos post-2025 held-out | 0.6389 | 0.1219 | -0,5171 nats (caída 5,2×) |
| NLL tiempo de trabajo held-out | 0.1156 | 0.2100 | +0,0944 nats |
| NLL Attune RSI held-out | 2.6458 | 3.1185 | +0,4727 nats (sobreajuste) |
| Reentrada top-down (fácil vs difícil) | — | 16,24% vs 49,36% | 3,04× en difíciles |
| Bucle [28..31] (fácil vs difícil) | — | 1,67 vs 1,81 iter | más profundo en difíciles |

| Brazo (inyección Engram) | Hechos 2025-26 directos | Paráfrasis no vistas | Retención pre-corte | Deriva NLL |
|---|---:|---:|---:|---:|
| Base UD-Q6_K_XL | 0,0% | 5,0% | 91,7% | +0,0000 |
| Solo Engram (3,89 MB) | 45,0% | 35,0% | 91,7% | +0,0033 |
| Engram + PLE capa 1 (44 MB) | 100,0% | 100,0% | 91,7% | +0,0268 |
| LoRA r=4 | 100,0% | 95,0% | 91,7% | +1,1040 |

Los benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM pico medida: 40,14 GB en una A100-SXM4-80GB con UD-Q6_K_XL.
- Pesos FP8 fusionados: 60,166 GB en 33 shards; requiere al menos 80 GB para cargar completos.
- GGUF UD-Q6_K_XL: aproximadamente 40 GB, apto para GPU de 48 GB o superiores.
- No cabe en GPU de consumo de 24 GB en cuantización Q6; requeriría cuantizaciones menores no publicadas.
- Despliegue: transformers (librería attune_au1), llama.cpp con parche, GGUF del enrutador cortical (222,10 MB, 111 tensores).
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Attune-Au1 | 56,82B (35B activos) | no disponible | apache-2.0 | MoE + enrutador cortical + razonamiento latente |
| Qwen4-35B-A3B (base) | 35B activos | no disponible | apache-2.0 | MoE estándar |
| LoRA r=4 sobre Qwen4 | 35B activos | no disponible | apache-2.0 | Adaptación de bajo rango |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y sin validación externa; no apto para producción sin evaluación propia.
- Deriva de NLL en Attune RSI (+0,4727 nats) y en tiempo de trabajo (+0,0944 nats) respecto al Step 0, indicativa de sobreajuste con 24 trazas a lr=3e-4.
- Solo idioma inglés declarado; sin soporte multilingüe verificado.
- Riesgo de alucinación en hechos posteriores al corte pese a la inyección Engram; la retención pre-corte se mantiene en 91,7%, no en el 100%.
- Longitud de contexto no documentada.
- El perfil "standard" es necesario para reproducir el enrutamiento base; el modo por defecto (monotropic_audhd) altera la dinámica.
- Requiere la librería attune_au1 y, para llama.cpp, aplicar un parche C++ específico.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estándar y de validación independiente desaconseja su uso en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Logs de evaluación: evals/attune_au1_evals.json (en el repositorio)
- Parche llama.cpp: llama_cpp_fork/ (en el repositorio)
- Imagen de evaluación: assets/attune_au1_overview.png (en el repositorio)
