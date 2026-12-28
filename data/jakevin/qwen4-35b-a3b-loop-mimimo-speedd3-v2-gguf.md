# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF

## Resumen
Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF es una cuantización en formato GGUF publicada por Jakevin a partir del checkpoint BF16 Qwen4-35B-A3B-loop-MiMiMo-BF16. El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer MoE híbrido con atención GDN+QSA+4-HC, al que se han aplicado técnicas de "looping" de bloques y "expert-tied" para profundizar el cómputo efectivo sin añadir parámetros nuevos.

La versión v2.1 incorpora un cabezal MTP v2 alineado (bloque 48) y un router dinámico de profundidad RL-1 basado en contextual bandit, empaquetado aparte como script Python de solo biblioteca estándar. El resultado principal declarado por el autor es que corre en llama.cpp estándar (b12973+) sin parches en C++, alcanzando 86,17% en MC-1070 y 95,0% en GSM8K-100 con una ventana de contexto indicada de 128K en rutas experimentales de paging KV.

La relevancia radica en explorar la extensión de profundidad en modelos MoE mediante looped-LLMs y en demostrar que un router de profundidad dinámica puede mejorar accuracy y velocidad de decodificación manteniendo compatibilidad con el ecosistema llama.cpp. El repo de GGUF acumula 4.680 descargas y un tamaño total de 49,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención GDN+QSA+4-HC), looped-LLM con bloques 16..23 repetidos (40→48 capas), expert-tied, cabezal MTP v2 |
| Parametros totales | 63.175.741.952 (según metadatos del Hub) |
| Parametros activos | ~3B (A3B, según nombre del modelo) |
| Longitud de contexto | 8192 por defecto en el comando de ejemplo; 128K en la ruta experimental Loop-HKV (MLX) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (variantes exactas no detalladas); el autor referencia también FP8 y MLX en benchmarks |
| Idiomas soportados | No disponible (se mencionan pruebas EN y ZH) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en BF16 |

## Arquitectura y entrenamiento
El modelo es una variante "looped" de Qwen4-35B-A3B: un MoE híbrido con capas de atención GDN (gated delta network), QSA y 4 cabezales HC. La innovación principal es la repetición de los bloques de capa L16..L23, pasando de 40 a 48 capas efectivas sin añadir expertos nuevos (expert-tied), de modo que el flujo de activación atraviesa dos veces los mismos pesos en el tramo repetido. El checkpoint BF16 base fue el punto de partida; el autor aplica una fase de alineación de 150 pasos con pérdida KL/CE sobre el cabezal MTP v2 (bloque 48) y una normalización RMSNorm zero-centered (+1,0 fold), lo que según sus métricas sube la concordancia con PyTorch de 85,94% a 87,86% y supera a la referencia "Stock 40L" (86,11%).

Adicionalmente se incluye un router RL-1 de profundidad dinámica implementado como contextual bandit Exact-PG, evaluado con validación cruzada de 5 folds sobre OLMoE-1B-7B, Qwen1.5-MoE-A2.7B y el propio Qwen4-35B-A3B. En Qwen4-35B-A3B (GGUF) el router reporta 85,51% de accuracy a un 19,9% de cómputo y 60,59 tok/s (p_40 = 5,6e-5), y en MLX 82,15% a 3,1% de cómputo con 1,539× de speedup. También se menciona la compatibilidad con decodificación especulativa MTP (draft-mtp con n=1) y una variante de paging de KV a NVMe (Loop-HKV) para contexto largo.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat (tag "conversational").
- Razonamiento matemático (GSM8K, MATH) y problemas de conocimiento (MMLU, ARC) según los benchmarks del autor.
- Capacidad multimodal declarada en los tags ("multimodal"), aunque la model card no detalla modalidades concretas.
- Decodificación especulativa MTP (multi-token prediction) con draft-mtp en llama.cpp.
- Router dinámico de profundidad por instancia para ajustar el número de aplicaciones del bucle y el coste de cómputo (script `adaptive_loop_router.py`).
- Soporte multilingüe parcial: existen pruebas declaradas en EN y ZH.
- Compatibilidad con servidor HTTP de llama.cpp (`llama-server`) y endpoints compatibles, adecuado para tool calling vía API OpenAI-like (esta capacidad no se detalla explícitamente en la card).
- Scheduling con GBNF (grammar-constrained decoding), usado en la prueba MC-1070.

## Casos de uso
- Servicio de chat de bajo coste en clúster: el modelo se sirve con `llama-server -ngl 99 -c 8192 --spec-type draft-mtp --spec-draft-n-max 1` y decodifica a ~54 tok/s en M4 Pro con aceptación MTP superior al 94%, lo que reduce el número de pasos de decodificación frente a un modelo sin MTP.
- Ajuste dinámico de coste en producción: el router RL-1 permite elegir profundidad por instancia con un umbral λ configurable (`--lam 0.05`), reduciendo cómputo en consultas simples y activando el bucle en consultas complejas, con evidencia de 85,51% a ~20% de cómputo en el benchmark MC-1070.
- Evaluación académica de looped-LLMs: el checkpoint y el script de routing permiten reproducir los resultados del preprint Zenodo v8 y comparar arquitecturas MoE (OLMoE, Qwen1.5-MoE) sin acceso a GPU.
- Tareas de conocimiento y math sobre lotes off-line: las métricas de GSM8K-100 (95,0%) y MATH-500 (80,0%) justifican su uso en pipelines de evaluación o generación batch con cuantización GGUF en GPU consumer.
- Contexto largo con paging KV en NVMe: la variante Loop-HKV permite atender prompts de hasta 128K en Apple Silicon usando KV en disco (61,41 MiB GPU QSA KV a 128K, reanudación cifrada AES-256-GCM de 32K en ~0,56 s frente a 78,7 s en frío).
- Despliegue en entornos sin GPU: el router de profundidad es Python estándar puro (`math`), por lo que puede ejecutarse en un nodo de control CPU para decidir la configuración antes de invocar el servidor llama.cpp.
- Integración de decodificación restringida (JSON/gramática): la puntuación del test MC-1070 con GBNF (86,17%) avala la generación estructurada para salidas validables por esquema.

## Benchmarks y rendimiento

| Modelo | EN WT-2 20c | ZH 10c | MC-1070 (GBNF) | GSM8K-100 | MATH-500 (50) | Aceptación MTP (G/M) | Decode (G/M) |
|---|---|---|---|---|---|---|---|
| 40L Base (SpeedD3-v2) | 8,4498 | 10,9989 | 82,15% | 96,0% | 82,0% (41/50) | 93,71% / 92,64% | 62,26 / 61,04 tok/s |
| 48L Full-Tied (0-train ctrl) | 8,7093 | 11,0876 | 82,52% | 98,0% | 76,0% (38/50) | 93,76% / 93,13% | 54,05 / 53,18 tok/s |
| 48L Std v2 (MTP v2, actual) | 7,4848 | 9,0476 | 86,17% (MMLU 80,9% / ARC 92,2%) | 95,0% | 80,0% (40/50) | 94,25% / 93,36% | 54,20 / 51,27 tok/s |

Resultados de routing dinámico RL-1 (5-fold OOF):

| Arquitectura MoE | Loop span | Stock | RL-1 Exact-PG Bandit |
|---|---|---|---|
| OLMoE-1B-7B (3 seeds) | L6..9 (16→20L) | 50,75% | 55,29% @ 43,0% (p_T1=0,028) |
| Qwen1.5-MoE-A2.7B (3 seeds) | L8..13 (24→30L) | 57,75% | 64,00% @ 18,6% (p_T2=0,0188) |
| Qwen4-35B-A3B (GGUF) | L16..23 (40→48L) | 82,15% | 85,51% @ 19,9% (60,59 tok/s, p_40=5,6e-5) |
| Qwen4-35B-A3B (MLX) | L16..23 (40→48L) | 81,31% | 82,15% @ 3,1% (1,539× speedup, p_40=0,035) |

Nota: todos los números proceden de la model card del autor y se midieron en Apple Silicon M4 Pro 64 GB con llama-b12973 y MTP n=1; no se han verificado de forma independiente.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Con 35B-A3B en GGUF (repo de 49,7 GB), una cuantización de 4 bits rondaría los 18–20 GB en disco; no se especifica el tamaño exacto de cada variante.
- GPU recomendadas: no disponibles en la información proporcionada; las mediciones se realizaron en Apple Silicon M4 Pro 64 GB con llama.cpp (Metal).
- GPU consumer: no se aportan datos; el modelo requiere memoria unificada de al menos 64 GB en el escenario medido.
- Despliegue: llama.cpp b12973+ (`llama-server`), con opciones `-ngl 99 -c 8192 --spec-type draft-mtp --spec-draft-n-max 1`; ruta experimental Loop-HKV para MLX y 128K de contexto; también se citan FP8 (T1 train) y MLX.
- Rendimiento observado: 54,20 tok/s (GPU/Metal) y 51,27 tok/s (Metal) en decodificación con MTP n=1; 62,26 / 61,04 tok/s para la base 40L; 60,59 tok/s con router RL-1 en GGUF.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2 (este) | 63,2B / ~3B | 8K nativo; 128K experimental Loop-HKV | MC-1070 86,17%, GSM8K-100 95,0%, MATH-500 80,0% | Apache-2.0 | GGUF en HF, 4.680 descargas |
| Qwen4-35B-A3B Stock 40L | no disponible | no disponible | MC-1070 82,15%, GSM8K-100 96,0% | no disponible | línea base citada |
| OLMoE-1B-7B | 6,9B / 1,3B (aprox., no confirmado en la ficha) | no disponible | RL-1 55,29% | no disponible | modelo público de referencia |
| Qwen1.5-MoE-A2.7B | no disponible | no disponible | RL-1 64,00% | no disponible | modelo público de referencia |

## Limitaciones y advertencias
- Todos los benchmarks proceden de la model card del autor; no hay evaluación independiente publicada.
- El idioma de entrenamiento y la cobertura multilingüe no están detallados; solo se reportan pruebas en inglés y chino.
- No se detallan sesgos conocidos ni tasas de alucinación.
- La arquitectura looped y expert-tied puede no estar soportada por stacks distintos de llama.cpp b12973+; las rutas MLX y Loop-HKV son experimentales.
- El contexto por defecto del ejemplo es de 8192 tokens; la ventana de 128K requiere el sistema Loop-HKV con paging NVMe y no está disponible vía llama.cpp estándar.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas, pero el autor no publica una cláusula de uso responsable.
- El router RL-1 es un componente adicional separado del GGUF; su correctitud depende de pesos y script empaquetados junto al repo y no del propio modelo.
- Los datos de seguridad y RLVR aparecen solo como figuras (fig6) sin valores numéricos en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF
- Modelo base BF16: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Colección de las 5 releases: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-loop-mimimo-6b2e8c01ddc4d4b8846c6757
- Preprint Zenodo v8: https://zenodo.org/records/25677659
- DOI: https://doi.org/10.5281/zenodo.25677659 (Concept DOI: 10.5281/zenodo.25646608)
- Repositorio Loop-HKV (MLX, paging KV NVMe): https://github.com/Jakevin/loop-hkv
